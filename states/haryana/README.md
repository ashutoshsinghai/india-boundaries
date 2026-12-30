# Haryana

LGD state code **6** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-06-haryana-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-shp.zip) | 23.8 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **GeoJSON** | [`boundaries-06-haryana-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-geojson.zip) | 17.3 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **Parquet** | [`boundaries-06-haryana-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-parquet.zip) | 20.3 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 23 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 82 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 142 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 6,331 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 6,838 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 84 | `SBM_ULBs.shp` | `SBM_ULBs.parquet` | `SBM_ULBs.geojson` | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 1,506 | `SBM_Wards.shp` | `SBM_Wards.parquet` | `SBM_Wards.geojson` | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

## Check a download

```
4ad0859bd987f8ffebf70ca29427fbeda03b40fd3a90c1b0a5421a891b7e03ce  boundaries-06-haryana-shp.zip
2b55aa580a395de24b399779a326ce7e59ec9d650d29a113e02307016b91bb64  boundaries-06-haryana-geojson.zip
c0d1ca56c4743cfa344d12f6e061883a8e4463be851ecdfc4c8c56a4337c3b28  boundaries-06-haryana-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
