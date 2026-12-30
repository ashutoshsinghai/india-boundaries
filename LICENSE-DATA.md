# Data licence

The files in this project's **GitHub Releases** are bharatlas's all-India boundary layers, cut into one set per state. Nothing else is done to them:
no shape is edited and no column is renamed. Each format is cut from bharatlas's own file of that format, with one marked exception:
bharatlas publishes no GeoJSON for gram panchayats and villages, so those two GeoJSON files are made here from bharatlas's Parquet.

Only code and documentation live in this git repository; they are under the [MIT licence](LICENSE). The data keeps the licence of the layer it comes from.

## Licence of each layer

| Layer | Files | Licence | Upstream publisher | bharatlas page |
|---|---|---|---|---|
| States | `LGD_States` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Local Government Directory (LGD), boundaries from NIC Bharatmaps | [lgd_states](https://bharatlas.com/view/lgd_states) |
| Districts | `LGD_Districts` | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) | Local Government Directory (LGD), boundaries from NIC Bharatmaps | [lgd_districts](https://bharatlas.com/view/lgd_districts) |
| Sub-districts | `LGD_Subdistricts` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Local Government Directory (LGD), boundaries from NIC Bharatmaps | [lgd_subdistricts](https://bharatlas.com/view/lgd_subdistricts) |
| Blocks | `LGD_Blocks` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Local Government Directory (LGD), boundaries from NIC Bharatmaps | [lgd_blocks](https://bharatlas.com/view/lgd_blocks) |
| Gram panchayats | `LGD_panchayats` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Local Government Directory (LGD), boundaries from NIC Bharatmaps | [lgd_panchayats](https://bharatlas.com/view/lgd_panchayats) |
| Villages | `LGD_Villages` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Local Government Directory (LGD), boundaries from NIC Bharatmaps | [lgd_villages](https://bharatlas.com/view/lgd_villages) |
| Towns and cities (ULBs) | `SBM_ULBs` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Swachh Bharat Mission (Urban), MoHUA | [sbm_ulbs](https://bharatlas.com/view/sbm_ulbs) |
| Urban wards | `SBM_Wards` | [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/) | Swachh Bharat Mission (Urban), MoHUA | [sbm_wards](https://bharatlas.com/view/sbm_wards) |

These are the licences bharatlas states on each layer's page (read on 2026-12-30). If a page changes, the page is right and this table is out of date:
please open an issue.

## What the licences ask of you

- **CC0-1.0 (seven layers):** no conditions. Credit is appreciated, not required.
- **CC-BY-4.0 (districts):** the licence asks you to credit the source and to say if you changed the data. The wording in [ATTRIBUTION.md](ATTRIBUTION.md) is enough.

## Disclaimer

- This project is **not operated by or affiliated with** bharatlas, the Ministry of Panchayati Raj, NIC, MoHUA, or any Government of India body.
- Boundaries are **for reference, not legal authority**. For authoritative data, go to the official sources.
- A release reflects bharatlas's files on the date in its tag. No warranty is made about accuracy, completeness or timeliness.
- If anything here goes against the terms under which a layer is published, please open an issue and it will be removed or changed.
