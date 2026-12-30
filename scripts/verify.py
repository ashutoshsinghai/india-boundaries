#!/usr/bin/env python3
"""Check every per-state file against bharatlas's original it was cut from.

  verify.py --shp-dir ~/Downloads/bharatlas --originals-dir ~/Downloads/bharatlas/originals --dist dist [--only odisha]

For every state and layer:
  ZIP        the SHA-256 and size in manifest.json match the file
  Shapefile  same columns and column types as the original; same values; same shapes, point for point; same coordinate system
  Parquet    same schema as the original; the rows equal the original's rows of that state, value for value
  GeoJSON    valid JSON; every feature line is a line of the original, unchanged.
             For the layers whose GeoJSON is made here from the Parquet (bharatlas publishes none): every feature equals the Parquet row,
             column for column and point for point
And for every layer and format:
  totals     rows of all states + rows that carry no state code = rows of the original
  formats    a state has the same number of rows in every format the layer comes in
Exit code 0 when everything holds. Writes verify-report.json into the dist folder.
"""
import argparse, hashlib, json, re, sys, tempfile, warnings, zipfile
from pathlib import Path

import geopandas as gpd
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
import pyogrio
import shapely

sys.path.insert(0, str(Path(__file__).resolve().parent))
from split_by_state import FORMATS, LAYERS, code_of, original, slug

warnings.filterwarnings("ignore")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()


def read_shp(path):
    return pyogrio.read_dataframe(path, use_arrow=True, arrow_to_pandas_kwargs={"types_mapper": pd.ArrowDtype})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--shp-dir", required=True); ap.add_argument("--originals-dir", required=True); ap.add_argument("--dist", required=True); ap.add_argument("--only")
    a = ap.parse_args(); shp_dir, orig, dist = Path(a.shp_dir).expanduser(), Path(a.originals_dir).expanduser(), Path(a.dist).expanduser()
    man = json.loads((dist / (f"manifest-{slug(a.only)}.json" if a.only else "manifest.json")).read_text())
    states = {int(c): m for c, m in man["states"].items()}; fails, checks = [], 0
    def check(ok, what):
        nonlocal checks
        checks += 1
        if not ok: fails.append(what); print("  FAIL", what, flush=True)

    tmp = Path(tempfile.mkdtemp(prefix="verify_"))
    for c, m in states.items():                                           # 1. the ZIPs are the ones the manifest describes; unpack them
        for f in FORMATS:
            z = dist / m["files"][f]["name"]
            check(z.exists() and z.stat().st_size == m["files"][f]["bytes"] and sha256(z) == m["files"][f]["sha256"], f"{m['name']} {f}: ZIP does not match the manifest")
            with zipfile.ZipFile(z) as zz: zz.extractall(tmp / f"{c:02d}" / f)
    print(f"ZIPs match the manifest: {len(states) * len(FORMATS)} files", flush=True)

    for layer, (stem, field, *_r) in LAYERS.items():
        L = man["layers"][layer]; rows = {f: {c: m["rows"][layer].get(f, 0) for c, m in states.items()} for f in L["formats"]}
        for c, m in states.items(): check(len(set(m["rows"][layer].values())) <= 1, f"{m['name']} {layer}: row counts differ between formats {m['rows'][layer]}")
        if not a.only:
            for f in L["formats"]: check(sum(rows[f].values()) + L["rows_without_a_state"][f] == L["rows_in_source"][f], f"{layer} {f}: rows of all states + rows without a state != rows of the original")

        src = read_shp(original(shp_dir / f"{layer}_unzipped", stem, "shp")); codes = src[field].map(code_of); info = pyogrio.read_info(original(shp_dir / f"{layer}_unzipped", stem, "shp"))
        for c, m in states.items():                                       # 2. shapefile
            p = tmp / f"{c:02d}" / "shp" / f"{stem}.shp"; want = src[codes == c].reset_index(drop=True)
            if not len(want): check(not p.exists(), f"{m['name']} {layer} shp: a file exists though the original has no rows"); continue
            got = read_shp(p); gi = pyogrio.read_info(p)
            check(list(zip(info["fields"], info["dtypes"])) == list(zip(gi["fields"], gi["dtypes"])), f"{m['name']} {layer} shp: columns or types differ")
            check(str(want.crs) == str(got.crs), f"{m['name']} {layer} shp: coordinate system differs")
            check(len(want) == len(got) and want.drop(columns="geometry").astype(str).equals(got.drop(columns="geometry").astype(str)), f"{m['name']} {layer} shp: values differ")
            check(len(want) == len(got) and bool((want.geometry.geom_equals_exact(got.geometry, 0) | (want.geometry.isna() & got.geometry.isna())).all()), f"{m['name']} {layer} shp: shapes differ")
        del src

        t = pq.read_table(original(orig, stem, "parquet")); pc_codes = pa.array([code_of(v) for v in t.column(field).to_pylist()], pa.int64())
        for c, m in states.items():                                       # 3. Parquet
            p = tmp / f"{c:02d}" / "parquet" / f"{stem}.parquet"; want = t.filter(pc.equal(pc_codes, c))
            if not want.num_rows: check(not p.exists(), f"{m['name']} {layer} parquet: a file exists though the original has no rows"); continue
            got = pq.read_table(p)
            check(got.schema.equals(t.schema), f"{m['name']} {layer} parquet: schema differs")
            check(got.replace_schema_metadata(None).equals(want.replace_schema_metadata(None)), f"{m['name']} {layer} parquet: rows differ")
            check(len(gpd.read_parquet(p)) == want.num_rows, f"{m['name']} {layer} parquet: does not open as a GeoParquet file")
        del t

        gj = original(orig, stem, "geojson")
        if gj is None and "geojson" in L.get("made_here", {}):               # 4a. GeoJSON made here from the Parquet: equal to the Parquet rows
            t = pq.read_table(original(orig, stem, "parquet")); pc_codes = pa.array([code_of(v) for v in t.column(field).to_pylist()], pa.int64())
            for c, m in states.items():
                p = tmp / f"{c:02d}" / "geojson" / f"{stem}.geojson"; want = t.filter(pc.equal(pc_codes, c))
                if not want.num_rows: check(not p.exists(), f"{m['name']} {layer} geojson: a file exists though the original has no rows"); continue
                try: feats = json.loads(p.read_text(encoding="utf-8"))["features"]
                except ValueError: feats = None
                check(feats is not None and len(feats) == want.num_rows, f"{m['name']} {layer} geojson: not valid JSON or wrong number of features")
                if feats is None or len(feats) != want.num_rows: continue
                props = [n for n in want.column_names if n != "geometry"]; cols = {n: want.column(n).to_pylist() for n in props}
                same = all(list(f["properties"]) == props and all((f["properties"][n] == cols[n][i]) or (cols[n][i] != cols[n][i] and f["properties"][n] is None) for n in props) for i, f in enumerate(feats))
                check(same, f"{m['name']} {layer} geojson: a column value differs from the Parquet")
                a_ = shapely.from_wkb(want.column("geometry").to_pylist()); b_ = shapely.from_geojson([json.dumps(f["geometry"]) if f["geometry"] else None for f in feats])
                ok = all((x is None or x.is_empty) and y is None or (x is not None and y is not None and x.equals_exact(y, 0)) for x, y in zip(a_, b_))
                check(ok, f"{m['name']} {layer} geojson: a shape differs from the Parquet")
            del t
        elif gj is None:
            for c, m in states.items(): check(not (tmp / f"{c:02d}" / "geojson" / f"{stem}.geojson").exists(), f"{m['name']} {layer} geojson: made though bharatlas publishes none")
        else:                                                             # 4. GeoJSON
            lines = {}
            for line in open(gj, encoding="utf-8"):
                s = line.strip().rstrip(",")
                if s.startswith("{") and '"Feature"' in s[:40]: lines[hashlib.md5(s.encode()).digest()] = lines.get(hashlib.md5(s.encode()).digest(), 0) + 1
            for c, m in states.items():
                p = tmp / f"{c:02d}" / "geojson" / f"{stem}.geojson"
                if not rows["geojson"][c]: check(not p.exists(), f"{m['name']} {layer} geojson: a file exists though the original has no rows"); continue
                text = p.read_text(encoding="utf-8"); feats = [s.strip().rstrip(",") for s in text.split("\n") if s.strip().startswith("{") and '"Feature"' in s[:40]]
                try: n = len(json.loads(text)["features"])
                except ValueError: n = -1
                check(n == len(feats) == rows["geojson"][c], f"{m['name']} {layer} geojson: not valid JSON or wrong number of features")
                check(all(hashlib.md5(s.encode()).digest() in lines for s in feats), f"{m['name']} {layer} geojson: a feature line is not in the original")
        print(f"{layer}: checked {L['formats']} for {len(states)} states | failures so far {len(fails)}", flush=True)

    report = {"checked": man["made"], "states": len(states), "checks": checks, "failures": fails}
    (dist / ("verify-report.json" if not a.only else f"verify-report-{slug(a.only)}.json")).write_text(json.dumps(report, indent=1))
    print(f"{checks} checks, {len(fails)} failures" + ("" if fails else " - every file matches bharatlas's original"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
