#!/usr/bin/env python3
"""Write the pages that list the downloads, from the manifest the split made.

  build_pages.py --manifest dist/manifest.json [--originals-dir ~/Downloads/bharatlas/originals]

Writes: manifest.json (a copy, at the repo root), states/<state>/README.md (one page per state), docs/DOWNLOADS.md (every file),
        the state table and the coverage table inside README.md (between their markers), and with --originals-dir also docs/LAYERS.md (columns of each layer).
"""
import argparse, json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "ashutoshsinghai/india-boundaries"
DL = f"https://github.com/{REPO}/releases/latest/download/"
LAYER_TITLE = {"states": "State outline", "districts": "Districts", "subdistricts": "Sub-districts", "blocks": "Blocks", "panchayats": "Gram panchayats", "villages": "Villages",
               "ulbs": "Towns and cities (ULBs)", "wards": "Urban wards"}
FORMAT_TITLE = {"shp": "Shapefile", "geojson": "GeoJSON", "parquet": "Parquet"}
EXT = {"shp": "shp", "geojson": "geojson", "parquet": "parquet"}


def mb(n):
    return f"{n / 1e6:.1f} MB" if n >= 1e5 else f"{max(n / 1e3, 0.1):.0f} KB"


def title(name):      # "ANDAMAN & NICOBAR" -> "Andaman & Nicobar"
    return re.sub(r"[A-Za-z]+", lambda m: m.group(0).capitalize(), name).replace(",", ", ").replace("  ", " ")


def n_rows(per):      # rows of a layer in a state: the same in every format the layer comes in
    return max(per.values()) if per else 0


def state_page(code, m, man):
    name = title(m["name"]); L = man["layers"]; rows = m["rows"]
    out = [f"# {name}", "", f"LGD state code **{int(code)}** · files made {man['made']} from [bharatlas](https://bharatlas.com)", "", "## Download", "",
           "| Format | File | Size | Layers inside |", "|---|---|---:|---|"]
    for f in man["formats"]:
        inside = [LAYER_TITLE[l] for l in L if f in L[l]["formats"] and rows[l].get(f)]
        out.append(f"| **{FORMAT_TITLE[f]}** | [`{m['files'][f]['name']}`]({DL}{m['files'][f]['name']}) | {mb(m['files'][f]['bytes'])} | {len(inside)}: {', '.join(inside)} |")
    out += ["", "## What is inside", "", "| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |", "|---|---:|---|---|---|---|"]
    for l in L:
        n = n_rows(rows[l]); made = L[l].get("made_here", {})
        cell = lambda f: (f"`{L[l]['file']}.{EXT[f]}`" + (" ¹" if f in made else "") if rows[l].get(f) else ("not published by bharatlas" if f not in L[l]["formats"] else "no rows"))
        out.append(f"| [{LAYER_TITLE[l]}]({L[l]['page']}) | {n:,} | {cell('shp')} | {cell('parquet')} | {cell('geojson')} | {L[l]['licence']} |")
    if any(L[l].get("made_here") and n_rows(rows[l]) for l in L):
        out += ["", "¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, "
                "and is checked against it. Everything else is cut from bharatlas's own file of that format."]
    empty = [LAYER_TITLE[l] for l in L if not n_rows(rows[l])]
    if empty: out += ["", f"**No rows for this state in bharatlas's files:** {', '.join(empty)}. The layer is left out of the downloads."]
    out += ["", "## Check a download", "", "```", *[f"{m['files'][f]['sha256']}  {m['files'][f]['name']}" for f in man["formats"]], "```", "",
            "Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.", "",
            "---", "", "Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)", ""]
    return "\n".join(out)


def states_table(man):
    out = ["| State / UT | LGD code | Districts | Villages | Urban wards | Shapefile | GeoJSON | Parquet |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for code, m in sorted(man["states"].items(), key=lambda x: x[1]["name"]):
        r = m["rows"]; link = lambda f: f"[{mb(m['files'][f]['bytes'])}]({DL}{m['files'][f]['name']})"
        out.append(f"| [{title(m['name'])}](states/{m['slug']}/) | {int(code)} | {n_rows(r['districts']):,} | {n_rows(r['villages']):,} | {n_rows(r['wards']):,} | {link('shp')} | {link('geojson')} | {link('parquet')} |")
    return "\n".join(out)


def coverage(man):
    L = man["layers"]; out = ["| State / UT | Layers with no rows in bharatlas's files |", "|---|---|"]
    for _, m in sorted(man["states"].items(), key=lambda x: x[1]["name"]):
        gone = [LAYER_TITLE[l] for l in L if not n_rows(m["rows"][l])]
        if gone: out.append(f"| [{title(m['name'])}](states/{m['slug']}/) | {', '.join(gone)} |")
    loose = {LAYER_TITLE[l]: max(L[l]["rows_without_a_state"].values()) for l in L if max(L[l]["rows_without_a_state"].values())}
    full = len(man["states"]) - (len(out) - 2)
    out += ["", f"The other {full} states and union territories have all eight layers."]
    if loose: out += ["", "**Rows that belong to no state:** " + ", ".join(f"{n} in {k}" for k, n in loose.items()) + ". bharatlas's file gives them no state code, so they are in no state's download; they are in bharatlas's all-India files."]
    return "\n".join(out)


def downloads_page(man):
    total = {f: sum(m["files"][f]["bytes"] for m in man["states"].values()) for f in man["formats"]}
    out = ["# Downloads", "", f"Files made {man['made']}. Every link points at the latest release.", "",
           f"All states together: Shapefile {total['shp'] / 1e9:.2f} GB, GeoJSON {total['geojson'] / 1e9:.2f} GB, Parquet {total['parquet'] / 1e9:.2f} GB. "
           "If you want the whole country, download bharatlas's all-India files instead: [direct links for every layer and format](../README.md#need-all-of-india-at-once).", "",
           "## File names", "", "```", "boundaries-<LGD state code>-<state>-<format>.zip", "```", "",
           "The LGD state code is in the name so that a script can pick a state without guessing how its name is spelled.", "", "## By script", "", "```bash",
           "# one state, one format", f"curl -LO {DL}boundaries-21-odisha-parquet.zip", "", "# every state in one format (GitHub CLI)",
           f"gh release download --repo {REPO} --pattern '*-parquet.zip'", "```", "", "## Every file", "",
           "| State / UT | Code | Format | File | Size | SHA-256 |", "|---|---:|---|---|---:|---|"]
    for code, m in sorted(man["states"].items(), key=lambda x: x[1]["name"]):
        for f in man["formats"]:
            out.append(f"| {title(m['name'])} | {int(code)} | {FORMAT_TITLE[f]} | [`{m['files'][f]['name']}`]({DL}{m['files'][f]['name']}) | {mb(m['files'][f]['bytes'])} | `{m['files'][f]['sha256'][:16]}…` |")
    out += ["", f"Full checksums: [`checksums.txt`]({DL}checksums.txt) · Everything in one file: [`manifest.json`]({DL}manifest.json)", ""]
    return "\n".join(out)


def layers_page(man, originals):
    import pyarrow.parquet as pq
    out = ["# Layers and columns", "", "Eight layers. Each is cut from bharatlas's all-India file; columns are exactly bharatlas's.",
           "The column lists below are read from the Parquet files. Shapefile column names are cut to 10 letters by that format (`SHAPE_Length` becomes `SHAPE_Leng`).", ""]
    for l, L in man["layers"].items():
        src = L["source_files"]; total = L["rows_in_source"]
        out += [f"## {LAYER_TITLE[l]}", "", f"- **Files:** `{L['file']}` · **Formats:** {', '.join(FORMAT_TITLE[f] for f in man['formats'] if f in L['formats'])}"
                + (" (the GeoJSON is made by this project from bharatlas's Parquet; bharatlas publishes none for this layer)" if "geojson" in L.get("made_here", {}) else ""),
                f"- **Rows in all of India:** {total.get('parquet', total.get('shp')):,} · **Rows that carry no state code:** {L['rows_without_a_state'].get('parquet', 0):,}",
                f"- **State is told by the column:** `{L['state_code_field']}`", f"- **Licence:** {L['licence']} · **From:** {L['upstream']} · [bharatlas page]({L['page']})",
                f"- **Cut from:** " + ", ".join(f"`{src[f]}`" + (" (converted to GeoJSON)" if f in L.get("made_here", {}) else "") for f in man["formats"] if f in src), ""]
        if originals and "parquet" in src and (Path(originals) / src["parquet"]).exists():
            s = pq.read_schema(Path(originals) / src["parquet"])
            out += ["| Column | Type |", "|---|---|", *[f"| `{n}` | {t} |" for n, t in zip(s.names, s.types)], ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", required=True); ap.add_argument("--originals-dir"); a = ap.parse_args()
    man = json.loads(Path(a.manifest).read_text()); shutil.copy(a.manifest, ROOT / "manifest.json")
    shutil.rmtree(ROOT / "states", ignore_errors=True)
    for code, m in man["states"].items():
        d = ROOT / "states" / m["slug"]; d.mkdir(parents=True); (d / "README.md").write_text(state_page(code, m, man))
    (ROOT / "docs").mkdir(exist_ok=True); (ROOT / "docs" / "DOWNLOADS.md").write_text(downloads_page(man))
    if a.originals_dir: (ROOT / "docs" / "LAYERS.md").write_text(layers_page(man, Path(a.originals_dir).expanduser()))
    readme = ROOT / "README.md"
    if readme.exists():
        s = readme.read_text(); a_, b_ = "<!-- states-table:start -->", "<!-- states-table:end -->"
        if a_ in s and b_ in s: s = s.split(a_)[0] + a_ + "\n" + states_table(man) + "\n" + b_ + s.split(b_)[1]
        a_, b_ = "<!-- coverage:start -->", "<!-- coverage:end -->"
        if a_ in s and b_ in s: s = s.split(a_)[0] + a_ + "\n" + coverage(man) + "\n" + b_ + s.split(b_)[1]
        readme.write_text(s)
    (ROOT / "dist" / "checksums.txt").write_text("".join(f"{m['files'][f]['sha256']}  {m['files'][f]['name']}\n" for _, m in sorted(man["states"].items()) for f in man["formats"]))
    print(f"pages for {len(man['states'])} states; docs/DOWNLOADS.md; manifest.json; dist/checksums.txt")


if __name__ == "__main__":
    main()
