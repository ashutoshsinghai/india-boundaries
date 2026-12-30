# Tripura

LGD state code **16** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-16-tripura-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-shp.zip) | 7.7 MB | 6: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages |
| **GeoJSON** | [`boundaries-16-tripura-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-geojson.zip) | 5.3 MB | 6: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages |
| **Parquet** | [`boundaries-16-tripura-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-parquet.zip) | 6.7 MB | 6: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 8 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 23 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 58 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 703 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 880 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 0 | no rows | no rows | no rows | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 0 | no rows | no rows | no rows | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

**No rows for this state in bharatlas's files:** Towns and cities (ULBs), Urban wards. The layer is left out of the downloads.

## Check a download

```
0d442cdd44cf135639364464bb6feca25b4d8d2cb8d7dbe7f6fc533662d180a3  boundaries-16-tripura-shp.zip
b53eb2bae9e77744f648c6c03bd1408e4ecf398f734ba0d9f945329abfcf6281  boundaries-16-tripura-geojson.zip
1759708282bc7478a0299b12181e31d3e4a4fea516da35c2a51612abdc946901  boundaries-16-tripura-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
