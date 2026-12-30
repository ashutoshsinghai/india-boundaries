# Odisha

LGD state code **21** · files made 2026-12-30 from [bharatlas](https://bharatlas.com)

## Download

| Format | File | Size | Layers inside |
|---|---|---:|---|
| **Shapefile** | [`boundaries-21-odisha-shp.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-shp.zip) | 78.5 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **GeoJSON** | [`boundaries-21-odisha-geojson.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-geojson.zip) | 57.6 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| **Parquet** | [`boundaries-21-odisha-parquet.zip`](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-parquet.zip) | 64.7 MB | 8: State outline, Districts, Sub-districts, Blocks, Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |

## What is inside

| Layer | Rows | Shapefile | Parquet | GeoJSON | Licence |
|---|---:|---|---|---|---|
| [State outline](https://bharatlas.com/view/lgd_states) | 1 | `LGD_States.shp` | `LGD_States.parquet` | `LGD_States.geojson` | CC0-1.0 |
| [Districts](https://bharatlas.com/view/lgd_districts) | 30 | `LGD_Districts.shp` | `LGD_Districts.parquet` | `LGD_Districts.geojson` | CC-BY-4.0 |
| [Sub-districts](https://bharatlas.com/view/lgd_subdistricts) | 476 | `LGD_Subdistricts.shp` | `LGD_Subdistricts.parquet` | `LGD_Subdistricts.geojson` | CC0-1.0 |
| [Blocks](https://bharatlas.com/view/lgd_blocks) | 314 | `LGD_Blocks.shp` | `LGD_Blocks.parquet` | `LGD_Blocks.geojson` | CC0-1.0 |
| [Gram panchayats](https://bharatlas.com/view/lgd_panchayats) | 16,092 | `LGD_panchayats.shp` | `LGD_panchayats.parquet` | `LGD_panchayats.geojson` ¹ | CC0-1.0 |
| [Villages](https://bharatlas.com/view/lgd_villages) | 52,663 | `LGD_Villages.shp` | `LGD_Villages.parquet` | `LGD_Villages.geojson` ¹ | CC0-1.0 |
| [Towns and cities (ULBs)](https://bharatlas.com/view/sbm_ulbs) | 108 | `SBM_ULBs.shp` | `SBM_ULBs.parquet` | `SBM_ULBs.geojson` | CC0-1.0 |
| [Urban wards](https://bharatlas.com/view/sbm_wards) | 1,752 | `SBM_Wards.shp` | `SBM_Wards.parquet` | `SBM_Wards.geojson` | CC0-1.0 |

¹ bharatlas publishes no GeoJSON for this layer. This file was made by this project from bharatlas's Parquet, with every column and every point kept, and is checked against it. Everything else is cut from bharatlas's own file of that format.

## Check a download

```
4cf2150eb504b45636189c7ccf079366b931afb59ea34efc4f35e34273de561e  boundaries-21-odisha-shp.zip
c2afabdd32deeb9325354e050865d824929889feaacf3a699f2bed7d80bcfe1a  boundaries-21-odisha-geojson.zip
1d3bbe9e1c78cb74f69c5173c914e08e7bcae453a345521b08e496cab90cdd63  boundaries-21-odisha-parquet.zip
```

Save the three lines as `checksums.txt` and run `shasum -a 256 -c checksums.txt`.

---

Layer columns: [docs/LAYERS.md](../../docs/LAYERS.md) · How to open the files: [docs/USAGE.md](../../docs/USAGE.md) · Credit: [ATTRIBUTION.md](../../ATTRIBUTION.md) · [All states](../../README.md#download-a-state)
