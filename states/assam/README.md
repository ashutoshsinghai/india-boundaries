# Assam

LGD state code **18** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-18-assam-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-shp.zip) | 30.2 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **GeoJSON** | [`boundaries-18-assam-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-geojson.zip) | 22.1 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **Parquet** | [`boundaries-18-assam-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-parquet.zip) | 25.8 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 35 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 172 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 232 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 7,865 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 20,998 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 70 | `SBM_ULBs.shp` | `SBM_ULBs.parquet` | `SBM_ULBs.geojson` | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 499 | `SBM_Wards.shp` | `SBM_Wards.parquet` | `SBM_Wards.geojson` | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

## Check a download

```
40720354e29965e8eae56d751651d25ed929aa7c0454a974841b71e6479a8405  boundaries-18-assam-shp.zip
46aea3979a1d920583ff5aff954386a857fbbd7b80b3fb2f93290fb860c8f08e  boundaries-18-assam-geojson.zip
fb971b6a35fcfc28470f36aedb9544b14ed90754f2a0b0b856f35c8ced542c40  boundaries-18-assam-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
