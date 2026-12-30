# Layers and columns

Eight layers. Each is cut from bharatlas's all-India file; columns are exactly bharatlas's.
The column lists below are read from the Parquet files. Shapefile column names are cut to 10 letters by that format (`SHAPE_Length` becomes `SHAPE_Leng`).

## State outline

- **Files:** `LGD_States` · **Formats:** Shapefile, GeoJSON, Parquet
- **Rows in all of India:** 36 · **Rows that carry no state code:** 0
- **State is told by the column:** `State_LGD`
- **Licence:** CC0-1.0 · **From:** Local Government Directory (LGD), boundaries from NIC Bharatmaps · [bharatlas page](https://bharatlas.com/view/lgd_states)
- **Cut from:** `LGD_States.shp`, `LGD_States.geojson`, `LGD_States.148c41d7.parquet`

| Column | Type |
|---|---|
| `OBJECTID` | int32 |
| `STNAME` | string |
| `STCODE11` | string |
| `State_LGD` | int32 |
| `Remarks` | string |
| `STNAME_SH` | string |
| `InPoly_FID` | int32 |
| `SimPgnFlag` | int32 |
| `MaxSimpTol` | int32 |
| `MinSimpTol` | int32 |
| `Shape_Length` | double |
| `Shape_Area` | double |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |

## Districts

- **Files:** `LGD_Districts` · **Formats:** Shapefile, GeoJSON, Parquet
- **Rows in all of India:** 792 · **Rows that carry no state code:** 0
- **State is told by the column:** `state_lgd`
- **Licence:** CC-BY-4.0 · **From:** Local Government Directory (LGD), boundaries from NIC Bharatmaps · [bharatlas page](https://bharatlas.com/view/lgd_districts)
- **Cut from:** `LGD_Districts.shp`, `LGD_Districts.b80d1427.geojson`, `LGD_Districts.cca2669d.parquet`

| Column | Type |
|---|---|
| `OBJECTID` | int32 |
| `dtname` | string |
| `stname` | string |
| `stcode11` | string |
| `dtcode11` | string |
| `year_stat` | string |
| `dist_lgd` | int32 |
| `state_lgd` | int32 |
| `SHAPE_Length` | double |
| `SHAPE_Area` | double |
| `remarks` | string |
| `d_pan_code` | int32 |
| `d_pan_name` | string |
| `New_Name` | string |
| `mached` | string |
| `note` | string |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |

## Sub-districts

- **Files:** `LGD_Subdistricts` · **Formats:** Shapefile, GeoJSON, Parquet
- **Rows in all of India:** 6,471 · **Rows that carry no state code:** 0
- **State is told by the column:** `state_lgd`
- **Licence:** CC0-1.0 · **From:** Local Government Directory (LGD), boundaries from NIC Bharatmaps · [bharatlas page](https://bharatlas.com/view/lgd_subdistricts)
- **Cut from:** `LGD_Subdistricts.shp`, `LGD_Subdistricts.84cbe9f3.geojson`, `LGD_Subdistricts.1beccd3c.parquet`

| Column | Type |
|---|---|
| `OBJECTID` | int32 |
| `stcode11` | string |
| `dtcode11` | string |
| `sdtcode11` | string |
| `stname` | string |
| `dtname` | string |
| `sdtname` | string |
| `subdt_lgd` | int32 |
| `dist_lgd` | int32 |
| `state_lgd` | int32 |
| `shape_Length` | double |
| `shape_Area` | double |
| `st_area_sh` | int32 |
| `st_length_` | int32 |
| `remarks` | string |
| `ac_no` | int32 |
| `test` | int32 |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |
| `lgd_status` | string |
| `lgd_name` | string |
| `dist_lgd_now` | int32 |
| `dtname_now` | string |
| `lgd_date` | string |

## Blocks

- **Files:** `LGD_Blocks` · **Formats:** Shapefile, GeoJSON, Parquet
- **Rows in all of India:** 7,146 · **Rows that carry no state code:** 0
- **State is told by the column:** `state_lgd`
- **Licence:** CC0-1.0 · **From:** Local Government Directory (LGD), boundaries from NIC Bharatmaps · [bharatlas page](https://bharatlas.com/view/lgd_blocks)
- **Cut from:** `LGD_Blocks.shp`, `LGD_Blocks.46727fcf.geojson`, `LGD_Blocks.7689a0e3.parquet`

| Column | Type |
|---|---|
| `OBJECTID` | int32 |
| `state` | string |
| `district` | string |
| `stcode11` | string |
| `dtcode11` | string |
| `blkcode11` | string |
| `block_name` | string |
| `code2011` | string |
| `block_lgd` | int32 |
| `block_ver` | int32 |
| `dist_lgd` | int32 |
| `b_pan_code` | int32 |
| `state_lgd` | int32 |
| `shape_Length` | double |
| `shape_Area` | double |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |
| `lgd_status` | string |
| `lgd_name` | string |
| `dist_lgd_now` | int32 |
| `dtname_now` | string |
| `lgd_date` | string |

## Gram panchayats

- **Files:** `LGD_panchayats` · **Formats:** Shapefile, GeoJSON, Parquet (the GeoJSON is made by this project from bharatlas's Parquet; bharatlas publishes none for this layer)
- **Rows in all of India:** 319,287 · **Rows that carry no state code:** 0
- **State is told by the column:** `st_lgd`
- **Licence:** CC0-1.0 · **From:** Local Government Directory (LGD), boundaries from NIC Bharatmaps · [bharatlas page](https://bharatlas.com/view/lgd_panchayats)
- **Cut from:** `LGD_panchayats.shp`, `LGD_panchayats.4d19ab39.parquet` (converted to GeoJSON), `LGD_panchayats.4d19ab39.parquet`

| Column | Type |
|---|---|
| `OBJECTID` | int32 |
| `gpcode` | string |
| `gpname` | string |
| `stname` | string |
| `dtname` | string |
| `sdtname` | string |
| `stcode11` | string |
| `dtcode11` | string |
| `sdtcode11` | string |
| `blklgdcode` | string |
| `blkname` | string |
| `dt_lgd` | int32 |
| `sdt_lgd` | int32 |
| `st_lgd` | int32 |
| `vilcode11` | int32 |
| `vilname11` | string |
| `pan_local` | string |
| `b_pan_code` | int32 |
| `b_pan_name` | string |
| `d_pan_code` | int32 |
| `d_pan_name` | string |
| `gp_code` | string |
| `gp_name` | string |
| `st_2011` | string |
| `dt_2011` | string |
| `sdt_2011` | string |
| `subdtname` | string |
| `block_name` | string |
| `blk_lgdcod` | string |
| `dtcode14` | string |
| `SHAPE_Length` | double |
| `SHAPE_Area` | double |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |
| `lgd_status` | string |
| `lgd_name` | string |
| `dist_lgd_now` | int32 |
| `dtname_now` | string |
| `lgd_date` | string |

## Villages

- **Files:** `LGD_Villages` · **Formats:** Shapefile, GeoJSON, Parquet (the GeoJSON is made by this project from bharatlas's Parquet; bharatlas publishes none for this layer)
- **Rows in all of India:** 584,615 · **Rows that carry no state code:** 0
- **State is told by the column:** `state_lgd`
- **Licence:** CC0-1.0 · **From:** Local Government Directory (LGD), boundaries from NIC Bharatmaps · [bharatlas page](https://bharatlas.com/view/lgd_villages)
- **Cut from:** `LGD_Villages.shp`, `LGD_Villages.487fa00b.parquet` (converted to GeoJSON), `LGD_Villages.487fa00b.parquet`

| Column | Type |
|---|---|
| `OBJECTID` | int32 |
| `vilnam_soi` | string |
| `stcode11` | string |
| `dtcode11` | string |
| `sdtcode11` | string |
| `vilcode11` | string |
| `stname` | string |
| `dtname` | string |
| `sdtname` | string |
| `vilname11` | string |
| `vil_lgd` | int32 |
| `dist_lgd` | int32 |
| `state_lgd` | int32 |
| `gp_code` | int32 |
| `gp_name` | string |
| `subdt_lgd` | int32 |
| `block_name` | string |
| `block_lgd` | int32 |
| `Remark` | string |
| `ac_no` | int32 |
| `test` | int32 |
| `shape_Length` | double |
| `shape_Area` | double |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |
| `lgd_status` | string |
| `lgd_name` | string |
| `dist_lgd_now` | int32 |
| `dtname_now` | string |
| `lgd_date` | string |

## Towns and cities (ULBs)

- **Files:** `SBM_ULBs` · **Formats:** Shapefile, GeoJSON, Parquet
- **Rows in all of India:** 3,368 · **Rows that carry no state code:** 8
- **State is told by the column:** `stcode`
- **Licence:** CC0-1.0 · **From:** Swachh Bharat Mission (Urban), MoHUA · [bharatlas page](https://bharatlas.com/view/sbm_ulbs)
- **Cut from:** `SBM_ULBs.shp`, `SBM_ULBs.geojson`, `SBM_ULBs.parquet`

| Column | Type |
|---|---|
| `objectid` | int32 |
| `stnm` | string |
| `stcode` | string |
| `distnm` | string |
| `distcode` | string |
| `ulbnm` | string |
| `ulbcode` | string |
| `remark` | string |
| `st_area(shape)` | double |
| `st_perimeter(shape)` | double |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |

## Urban wards

- **Files:** `SBM_Wards` · **Formats:** Shapefile, GeoJSON, Parquet
- **Rows in all of India:** 70,417 · **Rows that carry no state code:** 2
- **State is told by the column:** `statecode`
- **Licence:** CC0-1.0 · **From:** Swachh Bharat Mission (Urban), MoHUA · [bharatlas page](https://bharatlas.com/view/sbm_wards)
- **Cut from:** `SBM_Wards.shp`, `SBM_Wards.geojson`, `SBM_Wards.parquet`

| Column | Type |
|---|---|
| `objectid` | int32 |
| `statename` | string |
| `statecode` | string |
| `districtname` | string |
| `districtcode` | string |
| `ulbname` | string |
| `ulbcode` | string |
| `wardname` | string |
| `wardcode` | string |
| `id` | string |
| `status` | string |
| `misglobalid` | string |
| `approved_by` | string |
| `createdate` | int64 |
| `updateddate` | int64 |
| `globalid` | string |
| `gisglobalid` | string |
| `remark` | string |
| `st_area(shape)` | double |
| `st_perimeter(shape)` | double |
| `geometry` | binary |
| `xmin` | double |
| `ymin` | double |
| `xmax` | double |
| `ymax` | double |
