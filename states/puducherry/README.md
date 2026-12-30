# Puducherry

LGD state code **34** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-34-puducherry-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-shp.zip) | 0.6 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **GeoJSON** | [`boundaries-34-puducherry-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-geojson.zip) | 0.4 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **Parquet** | [`boundaries-34-puducherry-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-parquet.zip) | 0.7 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 2 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 8 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 7 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 112 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 130 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 2 | `SBM_ULBs.shp` | `SBM_ULBs.parquet` | `SBM_ULBs.geojson` | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 76 | `SBM_Wards.shp` | `SBM_Wards.parquet` | `SBM_Wards.geojson` | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

## Check a download

```
64a08789437c9a590e02f3be47747aeb34db7120b40b0254a3f0e96a290d1d0c  boundaries-34-puducherry-shp.zip
8eb939a5c6f9691845115a69265f3d63776badde21c816fc424d2982ae8afda4  boundaries-34-puducherry-geojson.zip
ae81920fe0312e8d0bc7d267fc046857f82a73feb4f9caa7e73877fb93934002  boundaries-34-puducherry-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
