# Lakshadweep

LGD state code **31** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-31-lakshadweep-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-shp.zip) | 0.1 MB | 6: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages |
| **GeoJSON** | [`boundaries-31-lakshadweep-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-geojson.zip) | 93 KB | 6: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages |
| **Parquet** | [`boundaries-31-lakshadweep-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-parquet.zip) | 0.2 MB | 6: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 1 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 10 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 10 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 27 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 27 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 0 | no rows | no rows | no rows | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 0 | no rows | no rows | no rows | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

**No rows for this state in bharatlas's files:** Towns and cities (ULBs), Urban wards. The layer is left out of the downloads.

## Check a download

```
d91c1218d6e6e2379d9238e05945db4c019a17d45849b8083537898ebc5e6cef  boundaries-31-lakshadweep-shp.zip
e2f9705f62e3dd63600efed4b7967edbe6e66bb5d53ea54b9f59bc30fb276ee7  boundaries-31-lakshadweep-geojson.zip
5b6de00c8389cdbd0d6d50c8f6a0667e436e1df4c0d639ce8e048f9158b0b1e3  boundaries-31-lakshadweep-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
