#!/usr/bin/env python3
"""Split bharatlas's all-India boundary files into per-state downloads, format by format.

  split_by_state.py --shp-dir ~/Downloads/bharatlas --originals-dir ~/Downloads/bharatlas/originals --out-dir OUT [--only odisha]

Each format is cut from bharatlas's own file of that format. Nothing is converted from one format into another:
  Shapefile  <- bharatlas's shapefile   (the state's records copied out of the .shp and .dbf as they are, byte for byte)
  Parquet    <- bharatlas's Parquet     (rows of the state, same schema, same compression)
  GeoJSON    <- bharatlas's GeoJSON     (the state's feature lines copied as they are, byte for byte)
One exception, marked wherever it shows: bharatlas publishes no GeoJSON for gram panchayats and villages, so for those two layers the GeoJSON is
made here from bharatlas's Parquet (every column, every point at full precision) and is checked against it.

Output, per state:  boundaries-<LGD code>-<state>-{shp,geojson,parquet}.zip   and manifest.json (rows, sizes, SHA-256, sources, licences).
States and their codes are read from the States layer; rows are selected by the state code each layer carries.
"""
import argparse, hashlib, json, mmap, re, shutil, struct, warnings, zipfile
from datetime import date
from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
import pyogrio
import shapely
import shapely.geometry

warnings.filterwarnings("ignore")
# layer -> (file stem, field holding the state's LGD code, licence, page, upstream publisher)
LAYERS = {
    "states":       ("LGD_States",       "State_LGD", "CC0-1.0",   "https://bharatlas.com/view/lgd_states",       "Local Government Directory (LGD), boundaries from NIC Bharatmaps"),
    "districts":    ("LGD_Districts",    "state_lgd", "CC-BY-4.0", "https://bharatlas.com/view/lgd_districts",    "Local Government Directory (LGD), boundaries from NIC Bharatmaps"),
    "subdistricts": ("LGD_Subdistricts", "state_lgd", "CC0-1.0",   "https://bharatlas.com/view/lgd_subdistricts", "Local Government Directory (LGD), boundaries from NIC Bharatmaps"),
    "blocks":       ("LGD_Blocks",       "state_lgd", "CC0-1.0",   "https://bharatlas.com/view/lgd_blocks",       "Local Government Directory (LGD), boundaries from NIC Bharatmaps"),
    "panchayats":   ("LGD_panchayats",   "st_lgd",    "CC0-1.0",   "https://bharatlas.com/view/lgd_panchayats",   "Local Government Directory (LGD), boundaries from NIC Bharatmaps"),
    "villages":     ("LGD_Villages",     "state_lgd", "CC0-1.0",   "https://bharatlas.com/view/lgd_villages",     "Local Government Directory (LGD), boundaries from NIC Bharatmaps"),
    "ulbs":         ("SBM_ULBs",         "stcode",    "CC0-1.0",   "https://bharatlas.com/view/sbm_ulbs",         "Swachh Bharat Mission (Urban), MoHUA"),
    "wards":        ("SBM_Wards",        "statecode", "CC0-1.0",   "https://bharatlas.com/view/sbm_wards",        "Swachh Bharat Mission (Urban), MoHUA"),
}
FORMATS = ("shp", "geojson", "parquet")
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", str(s).lower().replace("&", "and")).strip("-")


def code_of(v):
    try: return int(float(v))
    except (TypeError, ValueError): return None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()


def original(folder, stem, ext):
    """bharatlas's file of a layer in one format: <stem>.<ext> or <stem>.<version code>.<ext>. None if it does not publish one."""
    hits = [p for p in Path(folder).glob("*") if re.fullmatch(re.escape(stem) + r"(\.[0-9a-f]{8})?\." + re.escape(ext), p.name, re.I)]
    if len(hits) > 1: raise SystemExit(f"more than one {stem} .{ext} in {folder}: {[p.name for p in hits]}")
    return hits[0] if hits else None


def split_shp(src, field, states, work, stem):
    """-> ({code: rows}, rows in source, rows with no known state)
    The records of a state are copied out of the .shp and .dbf as they are, byte for byte; only the file headers and the index (.shx) are written anew.
    Nothing reads a shape and writes it again, so a shape cannot change, not even a malformed one."""
    src = Path(src); codes = [code_of(v) for v in pyogrio.read_dataframe(src, read_geometry=False, columns=[field])[field]]
    f_shp, f_dbf = open(src, "rb"), open(src.with_suffix(".dbf"), "rb")
    shp = mmap.mmap(f_shp.fileno(), 0, access=mmap.ACCESS_READ); dbf = mmap.mmap(f_dbf.fileno(), 0, access=mmap.ACCESS_READ)
    n_dbf, head_len, rec_len = struct.unpack("<IHH", dbf[4:12])
    recs, pos = [], 100                                         # (start, end) of every record in the .shp, header included
    while pos < len(shp):
        size = struct.unpack(">i", shp[pos + 4:pos + 8])[0] * 2; recs.append((pos, pos + 8 + size)); pos += 8 + size
    if not (len(recs) == n_dbf == len(codes)): raise SystemExit(f"{src.name}: {len(recs)} shapes, {n_dbf} table rows, {len(codes)} rows read: they must be equal")
    if any(dbf[head_len + i * rec_len:head_len + i * rec_len + 1] == b"*" for i in range(n_dbf)): raise SystemExit(f"{src.name}: has rows marked as deleted")
    by = {c: [] for c in states}
    for i, c in enumerate(codes):
        if c in by: by[c].append(i)
    for code, idx in by.items():
        if not idx: continue
        out = work / f"{code:02d}" / "shp" / f"{stem}.shp"; box = [float("inf"), float("inf"), float("-inf"), float("-inf")]; offsets = []; at = 100
        with open(out, "wb") as f:
            f.write(shp[:100])
            for n, i in enumerate(idx, 1):
                a, b = recs[i]; f.write(struct.pack(">i", n)); f.write(shp[a + 4:b]); offsets.append((at // 2, (b - a - 8) // 2)); at += b - a
                if struct.unpack("<i", shp[a + 8:a + 12])[0] != 0:          # not an empty shape: its box is the four numbers after the shape type
                    x0, y0, x1, y1 = struct.unpack("<4d", shp[a + 12:a + 44]); box = [min(box[0], x0), min(box[1], y0), max(box[2], x1), max(box[3], y1)]
            if box[0] == float("inf"): box = [0.0, 0.0, 0.0, 0.0]
            f.seek(24); f.write(struct.pack(">i", at // 2)); f.seek(36); f.write(struct.pack("<4d", *box))
        with open(out.with_suffix(".shx"), "wb") as f:
            f.write(shp[:100]); f.write(b"".join(struct.pack(">2i", o, l) for o, l in offsets))
            f.seek(24); f.write(struct.pack(">i", (100 + 8 * len(idx)) // 2)); f.seek(36); f.write(struct.pack("<4d", *box))
        with open(out.with_suffix(".dbf"), "wb") as f:
            f.write(dbf[:4]); f.write(struct.pack("<I", len(idx))); f.write(dbf[8:head_len])
            for i in idx: f.write(dbf[head_len + i * rec_len:head_len + (i + 1) * rec_len])
            f.write(b"\x1a")
        for ext in (".prj", ".cpg"):
            if src.with_suffix(ext).exists(): shutil.copy(src.with_suffix(ext), out.with_suffix(ext))
    known = set(states)
    return {c: len(v) for c, v in by.items()}, len(codes), sum(1 for c in codes if c not in known)


def split_parquet(src, field, states, work, stem):
    t = pq.read_table(src); comp = pq.ParquetFile(src).metadata.row_group(0).column(0).compression
    codes = [code_of(v) for v in t.column(field).to_pylist()]; c = pa.array(codes, pa.int64()); rows = {}; geo = json.loads((t.schema.metadata or {}).get(b"geo", b"{}"))
    for code in states:
        part = t.filter(pc.equal(c, code)); rows[code] = part.num_rows
        if not part.num_rows: continue
        g = json.loads(json.dumps(geo))
        for col in g.get("columns", {}).values():      # the file-level box said "all of India": give the state's own box where the layer carries one per row, else say nothing
            col.pop("bbox", None)
            if {"xmin", "ymin", "xmax", "ymax"} <= set(part.column_names):
                box = [pc.min(part["xmin"]).as_py(), pc.min(part["ymin"]).as_py(), pc.max(part["xmax"]).as_py(), pc.max(part["ymax"]).as_py()]
                if None not in box: col["bbox"] = box
        md = dict(t.schema.metadata or {})
        if geo: md[b"geo"] = json.dumps(g).encode()
        pq.write_table(part.replace_schema_metadata(md), work / f"{code:02d}" / "parquet" / f"{stem}.parquet", compression=comp.lower(), compression_level=9 if comp.lower() == "zstd" else None)      # same codec as the original, packed tighter than the default
    known = set(states)
    return rows, t.num_rows, sum(1 for v in codes if v not in known)


def split_geojson(src, field, states, work, stem):
    """bharatlas writes one feature per line. The lines of a state are copied unchanged; only the wrapper around them is rewritten."""
    pat = re.compile(r'"' + re.escape(field) + r'":\s*"?(-?\d+(?:\.\d+)?)"?'); head, feats, n, loose = [], {c: [] for c in states}, 0, 0; inside = False
    with open(src, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not inside:
                head.append(line); inside = s.endswith("[") and '"features"' in s; continue
            if not s.startswith("{"): continue          # the closing "]" and "}"
            n += 1; s = s.rstrip(","); props = s.split('"geometry"', 1)[0]; m = pat.search(props)
            code = code_of(m.group(1)) if m else code_of(json.loads(s)["properties"].get(field))
            if code in feats: feats[code].append(s)
            else: loose += 1
    if not inside: raise SystemExit(f"{src}: not laid out as one feature per line")
    for code, lines in feats.items():
        if lines: (work / f"{code:02d}" / "geojson" / f"{stem}.geojson").write_text("".join(head) + ",\n".join(lines) + "\n]\n}\n", encoding="utf-8")
    return {c: len(v) for c, v in feats.items()}, n, loose


def attribution(state, note):
    """The plain-text credit that travels inside every ZIP."""
    lines = [f"Boundaries of {state}", "=" * (14 + len(state)), "",
             "These files are cut, state by state, from the all-India boundary layers published by bharatlas (https://bharatlas.com).",
             "What was changed: only the rows of this state were taken out of each all-India file. No shape, column or value was changed.",
             "Each format is cut from bharatlas's own file of that format, except where a layer below carries a NOTE.", "", "Layers in this download, their makers and licences:", ""]
    for layer, L in note["layers"].items():
        if note["rows"].get(layer): lines += [f"  {L['file']}  ({note['rows'][layer]:,} rows)", f"    made by : {L['upstream']}", f"    licence : {L['licence']}", f"    original: {L['page']}",
                                              *([f"    NOTE    : this GeoJSON file was {L['note']}."] if L.get("note") else []), ""]
    lines += ["Licences: CC0-1.0 https://creativecommons.org/publicdomain/zero/1.0/ , CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/",
              "A layer under CC-BY-4.0 asks you to credit its maker when you use or share it. For CC0 layers credit is appreciated.", "",
              "Suggested credit:", "  Boundaries: Local Government Directory (LGD) and NIC Bharatmaps; Swachh Bharat Mission (Urban), MoHUA.",
              "  Published by bharatlas (bharatlas.com). State-wise files from github.com/ashutoshsinghai/india-boundaries.", "",
              "Boundaries are for reference, not legal authority. This project is not affiliated with bharatlas or any Government of India body.",
              f"Files made {note['made']}. More: https://github.com/ashutoshsinghai/india-boundaries", ""]
    return "\n".join(lines)


def geojson_from_parquet(src, field, states, work, stem):
    """For a layer bharatlas does not publish as GeoJSON: write the state's Parquet rows as GeoJSON, in the same one-feature-per-line layout.
    Every column becomes a property; every point is written with all its digits, so reading the file back gives the same numbers."""
    t = pq.read_table(src); codes = [code_of(v) for v in t.column(field).to_pylist()]; geom_col = json.loads(t.schema.metadata[b"geo"])["primary_column"]
    props = [n for n in t.column_names if n != geom_col]; cols = {n: t.column(n).to_pylist() for n in props}; wkb = t.column(geom_col).to_pylist()
    files, rows = {}, {c: 0 for c in states}
    for i, code in enumerate(codes):
        if code not in rows: continue
        if code not in files:
            files[code] = open(work / f"{code:02d}" / "geojson" / f"{stem}.geojson", "w", encoding="utf-8")
            files[code].write('{\n"type": "FeatureCollection",\n"name": ' + json.dumps(stem) + ',\n"features": [\n')
        g = shapely.from_wkb(wkb[i]) if wkb[i] is not None else None
        feat = {"type": "Feature", "properties": {n: (None if isinstance(v, float) and v != v else v) for n in props for v in (cols[n][i],)},
                "geometry": shapely.geometry.mapping(g) if g is not None and not g.is_empty else None}
        files[code].write((",\n" if rows[code] else "") + json.dumps(feat, ensure_ascii=False, allow_nan=False, default=str)); rows[code] += 1
    for f in files.values(): f.write("\n]\n}\n"); f.close()
    known = set(states)
    return rows, len(codes), sum(1 for c in codes if c not in known)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--shp-dir", required=True, help="folder with <layer>_unzipped/ (bharatlas's shapefile ZIPs, unpacked)")
    ap.add_argument("--originals-dir", required=True, help="folder with bharatlas's .parquet and .geojson files")
    ap.add_argument("--out-dir", required=True); ap.add_argument("--only", help="one state, for a trial"); a = ap.parse_args()
    shp_dir, orig, out = Path(a.shp_dir).expanduser(), Path(a.originals_dir).expanduser(), Path(a.out_dir).expanduser(); work = out / "_work"; shutil.rmtree(work, ignore_errors=True)
    st = pyogrio.read_dataframe(original(shp_dir / "states_unzipped", "LGD_States", "shp"), read_geometry=False)
    names = dict(sorted((code_of(c), str(n)) for c, n in zip(st["State_LGD"], st["STNAME"])))
    if a.only: names = {c: n for c, n in names.items() if slug(n) == slug(a.only)}
    states = list(names)
    for c in states:
        for f in FORMATS: (work / f"{c:02d}" / f).mkdir(parents=True)
    man = {"made": date.today().isoformat(), "source": "https://bharatlas.com", "formats": list(FORMATS),
           "layers": {k: {"file": v[0], "state_code_field": v[1], "licence": v[2], "page": v[3], "upstream": v[4], "formats": [], "source_files": {}, "rows_in_source": {}, "rows_without_a_state": {}, "made_here": {}} for k, v in LAYERS.items()},
           "states": {f"{c:02d}": {"name": n, "slug": slug(n), "rows": {}, "files": {}} for c, n in names.items()}, "row_counts_that_differ_between_formats": []}
    for layer, (stem, field, *_r) in LAYERS.items():
        L = man["layers"][layer]; got = {}
        for fmt, src, fn in (("shp", original(shp_dir / f"{layer}_unzipped", stem, "shp"), split_shp), ("parquet", original(orig, stem, "parquet"), split_parquet), ("geojson", original(orig, stem, "geojson"), split_geojson)):
            if src is None: continue
            rows, total, loose = fn(src, field, states, work, stem)
            L["formats"].append(fmt); L["source_files"][fmt] = src.name; L["rows_in_source"][fmt] = total; L["rows_without_a_state"][fmt] = loose; got[fmt] = rows
        if "geojson" not in got and original(orig, stem, "parquet") is not None:      # bharatlas publishes no GeoJSON for this layer: made here from its Parquet
            src = original(orig, stem, "parquet"); rows, total, loose = geojson_from_parquet(src, field, states, work, stem)
            L["formats"].append("geojson"); L["source_files"]["geojson"] = src.name; L["rows_in_source"]["geojson"] = total; L["rows_without_a_state"]["geojson"] = loose; got["geojson"] = rows
            L["made_here"]["geojson"] = f"made by this project from bharatlas's Parquet ({src.name}); bharatlas publishes no GeoJSON for this layer"
        for c in states:
            per = {f: got[f][c] for f in got}; man["states"][f"{c:02d}"]["rows"][layer] = per
            if len(set(per.values())) > 1: man["row_counts_that_differ_between_formats"].append({"state": names[c], "layer": layer, "rows": per})
        print(f"{layer}: formats {L['formats']} | rows in source {L['rows_in_source']} | written {({f: sum(got[f].values()) for f in got})} | no state {L['rows_without_a_state']}", flush=True)
    for c, n in names.items():
        m = man["states"][f"{c:02d}"]
        for f in FORMATS:
            target = out / f"boundaries-{c:02d}-{slug(n)}-{f}.zip"; files = sorted((work / f"{c:02d}" / f).iterdir())
            note = {"state": n, "lgd_code": c, "format": f, "made": man["made"], "source": man["source"], "rows": {l: r[f] for l, r in m["rows"].items() if f in r},
                    "layers": {l: {k: v for k, v in man["layers"][l].items() if k in ("file", "licence", "page", "upstream")} | ({"note": man["layers"][l]["made_here"][f]} if f in man["layers"][l]["made_here"] else {}) for l in LAYERS if f in man["layers"][l]["formats"]}}
            with zipfile.ZipFile(target, "w", zipfile.ZIP_STORED if f == "parquet" else zipfile.ZIP_DEFLATED) as z:
                for p in files: z.write(p, p.name)
                z.writestr("manifest.json", json.dumps(note, indent=1))
                z.writestr("ATTRIBUTION.txt", attribution(n, note))
            m["files"][f] = {"name": target.name, "bytes": target.stat().st_size, "sha256": sha256(target)}
        shutil.rmtree(work / f"{c:02d}")
        print(f"{c:02d} {n}: " + ", ".join(f"{f} {m['files'][f]['bytes'] / 1e6:.1f} MB" for f in FORMATS), flush=True)
    (out / ("manifest.json" if not a.only else f"manifest-{slug(a.only)}.json")).write_text(json.dumps(man, indent=1)); shutil.rmtree(work, ignore_errors=True)
    print("row counts that differ between formats:", len(man["row_counts_that_differ_between_formats"]))
    print("total MB:", {f: round(sum(m["files"][f]["bytes"] for m in man["states"].values()) / 1e6) for f in FORMATS})


if __name__ == "__main__":
    main()
