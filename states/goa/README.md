# Goa

LGD state code **30** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-30-goa-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-shp.zip) | 2.5 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **GeoJSON** | [`boundaries-30-goa-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-geojson.zip) | 1.8 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **Parquet** | [`boundaries-30-goa-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-parquet.zip) | 2.4 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 3 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 12 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 12 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 230 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 385 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 12 | `SBM_ULBs.shp` | `SBM_ULBs.parquet` | `SBM_ULBs.geojson` | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 117 | `SBM_Wards.shp` | `SBM_Wards.parquet` | `SBM_Wards.geojson` | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

## Check a download

```
a94b0dfc722e910e5fa1e075360528409492c03840a7f70420813979597b5fe2  boundaries-30-goa-shp.zip
613161a6a43b73f3849e82ffe91654eb420115845a96c38cfb3ee07069e91ced  boundaries-30-goa-geojson.zip
e5773213f383eee51955ee28403d4c4e09143acd6f9a1e4c8cd2f3a9ef1f0fc2  boundaries-30-goa-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
