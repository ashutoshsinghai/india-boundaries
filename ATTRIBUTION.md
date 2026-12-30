# Attribution

This project only splits other people's work by state. The credit belongs to them.

## Who made the data

| Who | What they did |
|---|---|
| **[Local Government Directory (LGD)](https://lgdirectory.gov.in/)**, Ministry of Panchayati Raj, Government of India | The official codes and names of states, districts, sub-districts, blocks, gram panchayats and villages |
| **[NIC Bharatmaps](https://bharatmaps.gov.in/)**, National Informatics Centre | The boundaries drawn for the LGD units |
| **[Swachh Bharat Mission (Urban)](https://sbmurban.org/)**, Ministry of Housing and Urban Affairs | The town (ULB) and urban ward boundaries |
| **[bharatlas](https://bharatlas.com)** | Gathers these layers, cleans them, and publishes each one for all of India as Shapefile, Parquet and GeoJSON. Every file here is cut from a bharatlas file (the GeoJSON of villages and gram panchayats is made here from bharatlas's Parquet) |

## How to credit

The **districts** layer is CC-BY-4.0, and that licence asks for credit. For the other layers, credit is appreciated. This wording covers all of them:

> Boundaries: Local Government Directory (LGD) and NIC Bharatmaps; Swachh Bharat Mission (Urban), MoHUA. Published by bharatlas (bharatlas.com). State-wise files from github.com/ashutoshsinghai/india-boundaries.

## Inside every download

Each ZIP carries an `ATTRIBUTION.txt` with the makers, licences and original pages of the layers in it, and a `manifest.json` with row counts.

## The exact files each layer was cut from

See `manifest.json` in the release: for every layer it lists the bharatlas file name in each format, the number of rows it had, and the layer's page.
