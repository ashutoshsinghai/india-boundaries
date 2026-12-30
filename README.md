<div align="center">

# 🗺️ india-boundaries

### India's administrative boundaries, one state at a time.

**Districts, sub-districts, blocks, gram panchayats, villages, towns and urban wards — cut state by state from [bharatlas](https://bharatlas.com), in Shapefile, GeoJSON and Parquet.**

[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE) [![Data: CC0 / CC-BY](https://img.shields.io/badge/data-CC0--1.0%20%2F%20CC--BY--4.0-green.svg)](LICENSE-DATA.md) [![Latest release](https://img.shields.io/github/v/release/ashutoshsinghai/india-boundaries?label=release)](../../releases/latest) [![States](https://img.shields.io/badge/states%20%2F%20UTs-36-orange.svg)](#download-a-state)

**Last updated: 30 December 2026** &nbsp;·&nbsp; release [`v2026.12.30`](../../releases/latest) &nbsp;·&nbsp; source files from bharatlas dated 15 Nov – 6 Dec 2026

**[⬇️ Download a state](#download-a-state)** &nbsp;·&nbsp; **[🧭 Layers](docs/LAYERS.md)** &nbsp;·&nbsp; **[📖 How to open the files](docs/USAGE.md)** &nbsp;·&nbsp; **[📦 All downloads](docs/DOWNLOADS.md)** &nbsp;·&nbsp; **[🙏 Credits](#credits)**

</div>

---

## Why this exists

bharatlas publishes each boundary layer as one file for **all of India**. That is the right shape for a national map, and a heavy one when you work on a single state: the village layer alone is about 600 MB.

This project cuts those files by state, so you download only your state, in the format your tool reads.

- **One state, one download.** Eight layers in a single ZIP, from 0.1 MB to a few hundred MB.
- **Three formats.** Shapefile for QGIS and ArcGIS, GeoJSON for web maps, Parquet for DuckDB, pandas and R.
- **Nothing altered.** Each format is cut from bharatlas's own file of that format. No shape is edited and no column renamed. The one addition is marked: [GeoJSON for villages and gram panchayats](#geojson-for-villages-and-gram-panchayats).
- **Checked.** Every file is compared with the original it was cut from: 2,875 checks, 0 failures in this release. See [How the files are checked](#how-the-files-are-checked).

## What is inside a state

| Layer | What it is | Boundaries as of | Last updated by bharatlas | Shapefile | Parquet | GeoJSON |
|---|---|:---:|:---:|:---:|:---:|:---:|
| State outline | The state itself | 2024 | 18 Nov 2026 | ✅ | ✅ | ✅ |
| Districts | | 2026 | 6 Dec 2026 | ✅ | ✅ | ✅ |
| Sub-districts | Tehsils, taluks, mandals | 2023 | 6 Dec 2026 | ✅ | ✅ | ✅ |
| Blocks | Development blocks | 2024 | 6 Dec 2026 | ✅ | ✅ | ✅ |
| Gram panchayats | | 2024 | 6 Dec 2026 | ✅ | ✅ | ✅ ¹ |
| Villages | | 2024 | 6 Dec 2026 | ✅ | ✅ | ✅ ¹ |
| Towns and cities | Urban local bodies (ULBs) | not stated | 15 Nov 2026 | ✅ | ✅ | ✅ |
| Urban wards | | not stated | 15 Nov 2026 | ✅ | ✅ | ✅ |

- **Boundaries as of** is the year bharatlas gives the layer on its page: the year the boundaries describe.
- **Last updated by bharatlas** is the day bharatlas last re-published its file. This release was cut from those files on **30 December 2026**.
- The layers are of different years, so they do not always line up with each other.

¹ Added by this project, not published by bharatlas. See below.

### GeoJSON for villages and gram panchayats

bharatlas publishes these two layers as Shapefile and Parquet only. **The GeoJSON files for them are made by this project**, from bharatlas's Parquet, so that a state's GeoJSON download has all eight layers.

- Every column is kept, and every point is written with all its digits.
- Each file is read back and compared with the Parquet, column for column and point for point.
- They are large: up to about 430 MB for one state (Maharashtra's villages). For these two layers, Parquet or Shapefile opens much faster.

Everything else in this project is cut from bharatlas's own file of the same format, with nothing converted.

Not every state has every layer: where bharatlas's files hold no rows for a state, the layer is left out. See [What is missing](#what-is-missing).

Columns of every layer: **[docs/LAYERS.md](docs/LAYERS.md)**.

## Download a state

Click a size to download. Click a state's name for its page: row counts, what is inside, and checksums.

<!-- states-table:start -->
| State / UT | LGD code | Districts | Villages | Urban wards | Shapefile | GeoJSON | Parquet |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Andaman & Nicobar](states/andaman-and-nicobar/) | 35 | 3 | 799 | 1 | [12.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-shp.zip) | [7.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-geojson.zip) | [10.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-35-andaman-and-nicobar-parquet.zip) |
| [Andhra Pradesh](states/andhra-pradesh/) | 28 | 28 | 15,443 | 3,378 | [55.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-shp.zip) | [40.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-geojson.zip) | [45.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-28-andhra-pradesh-parquet.zip) |
| [Arunachal Pradesh](states/arunachal-pradesh/) | 12 | 27 | 0 | 0 | [1.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-shp.zip) | [1.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-geojson.zip) | [1.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-12-arunachal-pradesh-parquet.zip) |
| [Assam](states/assam/) | 18 | 35 | 20,998 | 499 | [30.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-shp.zip) | [22.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-geojson.zip) | [25.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-18-assam-parquet.zip) |
| [Bihar](states/bihar/) | 10 | 38 | 43,332 | 2,502 | [55.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-shp.zip) | [40.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-geojson.zip) | [46.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-10-bihar-parquet.zip) |
| [Chandigarh](states/chandigarh/) | 4 | 1 | 22 | 35 | [0.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-shp.zip) | [0.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-geojson.zip) | [0.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-04-chandigarh-parquet.zip) |
| [Chhattisgarh](states/chhattisgarh/) | 22 | 33 | 20,761 | 3,253 | [62.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-shp.zip) | [44.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-geojson.zip) | [50.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-22-chhattisgarh-parquet.zip) |
| [Dadra, Nagar Haveli, Daman & Diu](states/dadra-nagar-haveli-daman-and-diu/) | 38 | 3 | 90 | 2 | [0.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-shp.zip) | [0.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-geojson.zip) | [0.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-38-dadra-nagar-haveli-daman-and-diu-parquet.zip) |
| [Delhi](states/delhi/) | 7 | 13 | 382 | 256 | [7.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-shp.zip) | [4.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-geojson.zip) | [5.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-07-delhi-parquet.zip) |
| [Goa](states/goa/) | 30 | 3 | 385 | 117 | [2.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-shp.zip) | [1.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-geojson.zip) | [2.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-30-goa-parquet.zip) |
| [Gujarat](states/gujarat/) | 24 | 34 | 18,763 | 1,619 | [85.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-shp.zip) | [60.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-geojson.zip) | [67.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-24-gujarat-parquet.zip) |
| [Haryana](states/haryana/) | 6 | 23 | 6,838 | 1,506 | [23.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-shp.zip) | [17.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-geojson.zip) | [20.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-06-haryana-parquet.zip) |
| [Himachal Pradesh](states/himachal-pradesh/) | 2 | 12 | 0 | 531 | [7.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-shp.zip) | [5.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-geojson.zip) | [6.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-02-himachal-pradesh-parquet.zip) |
| [Jammu & Kashmir](states/jammu-and-kashmir/) | 1 | 22 | 0 | 869 | [3.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-shp.zip) | [2.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-geojson.zip) | [3.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-01-jammu-and-kashmir-parquet.zip) |
| [Jharkhand](states/jharkhand/) | 20 | 24 | 32,931 | 868 | [37.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-shp.zip) | [27.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-geojson.zip) | [32.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-20-jharkhand-parquet.zip) |
| [Karnataka](states/karnataka/) | 29 | 31 | 30,416 | 6,736 | [54.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-shp.zip) | [39.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-geojson.zip) | [45.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-29-karnataka-parquet.zip) |
| [Kerala](states/kerala/) | 32 | 14 | 1,623 | 2,568 | [18.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-shp.zip) | [13.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-geojson.zip) | [14.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-32-kerala-parquet.zip) |
| [Ladakh](states/ladakh/) | 37 | 8 | 0 | 0 | [0.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-shp.zip) | [0.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-geojson.zip) | [0.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-37-ladakh-parquet.zip) |
| [Lakshadweep](states/lakshadweep/) | 31 | 1 | 27 | 0 | [0.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-shp.zip) | [93 KB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-geojson.zip) | [0.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-31-lakshadweep-parquet.zip) |
| [Madhya Pradesh](states/madhya-pradesh/) | 23 | 55 | 47,571 | 6,290 | [172.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-shp.zip) | [122.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-geojson.zip) | [135.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-23-madhya-pradesh-parquet.zip) |
| [Maharashtra](states/maharashtra/) | 27 | 36 | 48,610 | 6,671 | [271.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-shp.zip) | [189.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-geojson.zip) | [207.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-27-maharashtra-parquet.zip) |
| [Manipur](states/manipur/) | 14 | 16 | 0 | 0 | [3.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-shp.zip) | [2.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-geojson.zip) | [2.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-14-manipur-parquet.zip) |
| [Meghalaya](states/meghalaya/) | 17 | 12 | 0 | 0 | [2.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-shp.zip) | [1.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-geojson.zip) | [2.1 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-17-meghalaya-parquet.zip) |
| [Mizoram](states/mizoram/) | 15 | 11 | 0 | 0 | [3.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-shp.zip) | [2.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-geojson.zip) | [2.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-15-mizoram-parquet.zip) |
| [Nagaland](states/nagaland/) | 13 | 17 | 0 | 67 | [6.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-shp.zip) | [4.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-geojson.zip) | [4.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-13-nagaland-parquet.zip) |
| [Odisha](states/odisha/) | 21 | 30 | 52,663 | 1,752 | [78.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-shp.zip) | [57.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-geojson.zip) | [64.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-parquet.zip) |
| [Puducherry](states/puducherry/) | 34 | 2 | 130 | 76 | [0.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-shp.zip) | [0.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-geojson.zip) | [0.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-34-puducherry-parquet.zip) |
| [Punjab](states/punjab/) | 3 | 23 | 12,832 | 3,160 | [32.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-shp.zip) | [24.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-geojson.zip) | [28.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-03-punjab-parquet.zip) |
| [Rajasthan](states/rajasthan/) | 8 | 41 | 40,102 | 7,424 | [90.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-shp.zip) | [65.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-geojson.zip) | [74.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-08-rajasthan-parquet.zip) |
| [Sikkim](states/sikkim/) | 11 | 6 | 0 | 46 | [1.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-shp.zip) | [0.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-geojson.zip) | [1.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-11-sikkim-parquet.zip) |
| [Tamil Nadu](states/tamil-nadu/) | 33 | 38 | 18,159 | 3,752 | [59.6 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-shp.zip) | [42.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-geojson.zip) | [49.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-33-tamil-nadu-parquet.zip) |
| [Telangana](states/telangana/) | 36 | 33 | 10,738 | 3,411 | [34.0 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-shp.zip) | [25.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-geojson.zip) | [28.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-36-telangana-parquet.zip) |
| [Tripura](states/tripura/) | 16 | 8 | 880 | 0 | [7.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-shp.zip) | [5.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-geojson.zip) | [6.7 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-16-tripura-parquet.zip) |
| [Uttar Pradesh](states/uttar-pradesh/) | 9 | 75 | 101,729 | 11,843 | [170.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-shp.zip) | [125.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-geojson.zip) | [144.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-09-uttar-pradesh-parquet.zip) |
| [Uttarakhand](states/uttarakhand/) | 5 | 13 | 17,501 | 1,000 | [30.8 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-shp.zip) | [22.3 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-geojson.zip) | [25.5 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-05-uttarakhand-parquet.zip) |
| [West Bengal](states/west-bengal/) | 19 | 23 | 40,890 | 183 | [62.4 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-shp.zip) | [44.9 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-geojson.zip) | [52.2 MB](https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-19-west-bengal-parquet.zip) |
<!-- states-table:end -->

By script:

```bash
# one state, one format
curl -LO https://github.com/ashutoshsinghai/india-boundaries/releases/latest/download/boundaries-21-odisha-parquet.zip

# every state in one format (GitHub CLI)
gh release download --repo ashutoshsinghai/india-boundaries --pattern '*-parquet.zip'
```

File names are `boundaries-<LGD state code>-<state>-<format>.zip`. More in **[docs/DOWNLOADS.md](docs/DOWNLOADS.md)**.

## What is missing

Some layers have no rows for some states in bharatlas's files. Nothing is filled in here; those layers are simply absent from that state's downloads.
"No rows" means no row carries that state's code in the layer's state-code column, which is what the files are cut by.

<!-- coverage:start -->
| State / UT | Layers with no rows in bharatlas's files |
|---|---|
| [Andaman & Nicobar](states/andaman-and-nicobar/) | Towns and cities (ULBs) |
| [Arunachal Pradesh](states/arunachal-pradesh/) | Gram panchayats, Villages, Urban wards |
| [Himachal Pradesh](states/himachal-pradesh/) | Gram panchayats, Villages |
| [Jammu & Kashmir](states/jammu-and-kashmir/) | Gram panchayats, Villages |
| [Ladakh](states/ladakh/) | Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| [Lakshadweep](states/lakshadweep/) | Towns and cities (ULBs), Urban wards |
| [Manipur](states/manipur/) | Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| [Meghalaya](states/meghalaya/) | Villages, Towns and cities (ULBs), Urban wards |
| [Mizoram](states/mizoram/) | Gram panchayats, Villages, Towns and cities (ULBs), Urban wards |
| [Nagaland](states/nagaland/) | Gram panchayats, Villages |
| [Sikkim](states/sikkim/) | Gram panchayats, Villages |
| [Tripura](states/tripura/) | Towns and cities (ULBs), Urban wards |
| [West Bengal](states/west-bengal/) | Towns and cities (ULBs) |

The other 23 states and union territories have all eight layers.

**Rows that belong to no state:** 8 in Towns and cities (ULBs), 2 in Urban wards. bharatlas's file gives them no state code, so they are in no state's download; they are in bharatlas's all-India files.
<!-- coverage:end -->

### Rows filed under another state in the source

The files are cut by the state code each row carries. A few rows carry a code that does not match where they lie. They are left exactly as bharatlas has them, so they land in the download of the state their code names:

| What | Where it lies | Code it carries, so the download it is in |
|---|---|---|
| The town Leh and its 2 wards | Ladakh | 38, Dadra, Nagar Haveli, Daman & Diu. These are the only town and ward rows in that download |
| 1 town and 5 wards | outside Madhya Pradesh | 23, Madhya Pradesh |
| 1 gram panchayat (Dakhin Bholagaon, Kamrup) | on the Assam–Meghalaya border | 17, Meghalaya. It is Meghalaya's only gram panchayat row |

Found by comparing each row's position with the outline of the state its code names (read on 2026-12-30). If you need these right, check the row's position rather than its code.

## Need all of India at once?

Then you do not need this project. Download the all-India files straight from bharatlas. Each link below is the file itself, on bharatlas's server:
| Layer | Shapefile | GeoJSON | Parquet | bharatlas page |
|---|---|---|---|---|
| States | [11 MB](https://data.bharatlas.com/admin/states/LGD_States.shp.zip) | [26 MB](https://data.bharatlas.com/admin/states/LGD_States.geojson) | [8 MB](https://data.bharatlas.com/admin/states/LGD_States.148c41d7.parquet) | [lgd_states](https://bharatlas.com/view/lgd_states) |
| Districts | [52 MB](https://data.bharatlas.com/admin/districts/LGD_Districts.7c20380e.shp.zip) | [122 MB](https://data.bharatlas.com/admin/districts/LGD_Districts.b80d1427.geojson) | [54 MB](https://data.bharatlas.com/admin/districts/LGD_Districts.cca2669d.parquet) | [lgd_districts](https://bharatlas.com/view/lgd_districts) |
| Sub-districts | [106 MB](https://data.bharatlas.com/admin/subdistricts/LGD_Subdistricts.c52a8cca.shp.zip) | [271 MB](https://data.bharatlas.com/admin/subdistricts/LGD_Subdistricts.84cbe9f3.geojson) | [67 MB](https://data.bharatlas.com/admin/subdistricts/LGD_Subdistricts.1beccd3c.parquet) | [lgd_subdistricts](https://bharatlas.com/view/lgd_subdistricts) |
| Blocks | [111 MB](https://data.bharatlas.com/admin/blocks/LGD_Blocks.e564e96e.shp.zip) | [286 MB](https://data.bharatlas.com/admin/blocks/LGD_Blocks.46727fcf.geojson) | [71 MB](https://data.bharatlas.com/admin/blocks/LGD_Blocks.7689a0e3.parquet) | [lgd_blocks](https://bharatlas.com/view/lgd_blocks) |
| Gram panchayats | [457 MB](https://data.bharatlas.com/admin/panchayats/LGD_panchayats.2dc7d80c.shp.zip) | not published | [330 MB](https://data.bharatlas.com/admin/panchayats/LGD_panchayats.4d19ab39.parquet) | [lgd_panchayats](https://bharatlas.com/view/lgd_panchayats) |
| Villages | [577 MB](https://data.bharatlas.com/admin/villages/LGD_Villages.5e40364d.shp.zip) | not published | [421 MB](https://data.bharatlas.com/admin/villages/LGD_Villages.487fa00b.parquet) | [lgd_villages](https://bharatlas.com/view/lgd_villages) |
| Towns and cities (ULBs) | [18 MB](https://data.bharatlas.com/boundaries/sbm-ulbs/SBM_ULBs.shp.zip) | [44 MB](https://data.bharatlas.com/boundaries/sbm-ulbs/SBM_ULBs.geojson) | [14 MB](https://data.bharatlas.com/boundaries/sbm-ulbs/SBM_ULBs.parquet) | [sbm_ulbs](https://bharatlas.com/view/sbm_ulbs) |
| Urban wards | [81 MB](https://data.bharatlas.com/boundaries/sbm-wards/SBM_Wards.shp.zip) | [268 MB](https://data.bharatlas.com/boundaries/sbm-wards/SBM_Wards.geojson) | [64 MB](https://data.bharatlas.com/boundaries/sbm-wards/SBM_Wards.parquet) | [sbm_wards](https://bharatlas.com/view/sbm_wards) |
Links checked on 30 December 2026. bharatlas puts a version code in most file names, so a link stops working when it publishes a newer file; the page in the last column always has the current one. Each page also offers PMTiles, and KML for some layers. bharatlas has many layers this project does not carry.

## Quick start

**Python**

```python
import geopandas as gpd

villages = gpd.read_parquet("LGD_Villages.parquet")      # from boundaries-21-odisha-parquet.zip
districts = gpd.read_file("LGD_Districts.shp")           # from boundaries-21-odisha-shp.zip
```

**DuckDB**

```sql
INSTALL spatial; LOAD spatial;
SELECT count(*) FROM 'LGD_Villages.parquet';
```

**QGIS:** unzip, then drag the `.shp`, `.geojson` or `.parquet` file onto the map.

More, including R and how to tell which district a point is in: **[docs/USAGE.md](docs/USAGE.md)**.

## Good to know

- **Coordinates** are longitude and latitude on WGS 84, as in bharatlas's files.
- **Codes are LGD codes.** They join directly to [lgd-india](https://github.com/ashutoshsinghai/lgd-india), the Local Government Directory as one SQLite file.
- **Column names differ slightly between formats.** A Shapefile cuts names to 10 letters (`SHAPE_Length` becomes `SHAPE_Leng`). That is how bharatlas's files are; nothing is renamed here.
- **Ward quality varies by town.** bharatlas notes that some towns repeat wards or use an older delimitation.
- **Boundaries are for reference, not legal authority.**

## How the files are checked

Every per-state file is compared with the bharatlas original it was cut from. For this release (`v2026.12.30`):

| | |
|---|---:|
| Files checked | **108** ZIPs, 36 states × 3 formats |
| Checks run | **2,875** |
| Failures | **0** |
| Shapes compared point for point | about 992,000 |

What each check is:

| Format | What is checked |
|---|---|
| Shapefile | Same columns and column types, same values, shapes identical point for point, same coordinate system |
| Parquet | Same schema; the rows equal the original's rows of that state, value for value |
| GeoJSON | Valid JSON; every feature line is a line of the original, unchanged |
| GeoJSON made here (villages, gram panchayats) | Every feature equals the Parquet row it was made from, column for column and point for point |
| All | Rows of all states + rows with no state code = rows of the original; a state has the same row count in every format; each ZIP matches its SHA-256 |

Run it yourself with `scripts/verify.py`. The report of the run behind a release is attached to it as [`verify-report.json`](../../releases/latest/download/verify-report.json).

Three further checks were run once by hand for this release:

- **Recount with a different tool.** Rows per state, layer and format, counted with DuckDB straight from bharatlas's files: 0 mismatches against `manifest.json`.
- **Same features in every format.** Row ids and state codes are the same, in the same order, in the Shapefile, Parquet and GeoJSON of every layer.
- **Position against the state outline.** Districts, sub-districts and blocks: every row's centre lies inside the state its code names. Towns: 2 of 3,360 lie outside. Urban wards: 11 of 70,415 lie outside, 7 of them far. These are the rows listed under [Rows filed under another state in the source](#rows-filed-under-another-state-in-the-source).

**Not checked:** villages and gram panchayats were not put through the position test against the state outline (only a coarser bounding-box test, which found nothing). The files were opened with Python and DuckDB; they were not test-opened in QGIS, ArcGIS, or on Windows.

## Make the files yourself

```bash
pip install geopandas pyogrio pyarrow shapely

# 1. download bharatlas's all-India files (direct links under "Need all of India at once?"):
#    the eight shapefile ZIPs, unpacked into <layer>_unzipped/, and the .parquet and .geojson files into originals/
# 2. cut them by state
python scripts/split_by_state.py --shp-dir bharatlas --originals-dir bharatlas/originals --out-dir dist
# 3. check every file against its original
python scripts/verify.py --shp-dir bharatlas --originals-dir bharatlas/originals --dist dist
# 4. rebuild the state pages and tables
python scripts/build_pages.py --manifest dist/manifest.json --originals-dir bharatlas/originals
```

## Repository layout

```
README.md            this page
states/<state>/      one page per state: downloads, row counts, checksums
docs/                layers and columns, how to open the files, every download
scripts/             the split, the check, the page builder
manifest.json        rows, sizes, SHA-256 and sources of every file
LICENSE              MIT, for the code
LICENSE-DATA.md      the licence of each layer
ATTRIBUTION.md       who made the data and how to credit them
```

The data itself is in [Releases](../../releases/latest), not in the repository.

## Related datasets

Part of a family of open India datasets. The polygons here are what the others use for spatial joins and admin lookups.

- **[india-lgd](https://github.com/ashutoshsinghai/india-lgd)** — the Local Government Directory as a single SQLite file: every district, taluk, block, village, GP & ward (3.6M rows). The LGD codes attached to these polygons resolve there.
- **[india-pincodes](https://github.com/ashutoshsinghai/india-pincodes)** — India Post pincode directory (165,627 offices) enriched by point-in-polygon joins against **these** boundary files.
- **[india-schools](https://github.com/ashutoshsinghai/india-schools)** — every school in India, consolidated from UDISE+ (1.74M records).

## Licence

- **Code and documentation:** [MIT](LICENSE).
- **Data:** each layer keeps its own licence. Seven layers are **CC0-1.0**; the **districts** layer is **CC-BY-4.0**, so its licence asks you to credit the source. Details in [LICENSE-DATA.md](LICENSE-DATA.md).

This project is not affiliated with bharatlas or with any Government of India body.

## Credits

All the data is other people's work. This project only cuts it by state.

- **[bharatlas](https://bharatlas.com)** gathers these layers and publishes them for all of India in open formats. Every file here is cut from a bharatlas file.
- **[Local Government Directory (LGD)](https://lgdirectory.gov.in/)**, Ministry of Panchayati Raj, and **[NIC Bharatmaps](https://bharatmaps.gov.in/)** for the states, districts, sub-districts, blocks, gram panchayats and villages.
- **[Swachh Bharat Mission (Urban)](https://sbmurban.org/)**, Ministry of Housing and Urban Affairs, for the towns and urban wards.

If you use the data, please credit them. Suggested wording is in **[ATTRIBUTION.md](ATTRIBUTION.md)**.
