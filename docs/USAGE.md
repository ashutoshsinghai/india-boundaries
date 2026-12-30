# How to open the files

Unzip a download first. Each ZIP holds one file per layer (a Shapefile is five small files per layer) a `manifest.json` with row counts and sources, and an `ATTRIBUTION.txt` with makers and licences.

| Format | File names | Best for |
|---|---|---|
| Parquet | `LGD_Villages.parquet`, `SBM_Wards.parquet`, … | Analysis: DuckDB, pandas, R. Smallest and fastest |
| Shapefile | `LGD_Villages.shp` (+ `.dbf`, `.shx`, `.prj`, `.cpg`) | QGIS, ArcGIS |
| GeoJSON | `LGD_Districts.geojson`, … | Web maps, quick looks. Villages and gram panchayats are large in this format |

Coordinates are longitude and latitude on WGS 84.

## Python

```bash
pip install geopandas pyarrow
```

```python
import geopandas as gpd

districts = gpd.read_parquet("LGD_Districts.parquet")
villages  = gpd.read_parquet("LGD_Villages.parquet")
wards     = gpd.read_file("SBM_Wards.shp")
blocks    = gpd.read_file("LGD_Blocks.geojson")

print(len(villages), villages.columns.tolist())
districts.plot()
```

### Which district, block and village is a point in?

```python
from shapely.geometry import Point

p = Point(85.8245, 20.2961)                       # longitude, latitude
for name, layer in (("district", districts), ("village", villages)):
    hit = layer[layer.contains(p)]
    print(name, hit.drop(columns="geometry").to_dict("records"))
```

For many points use a spatial join:

```python
points = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.lon, df.lat), crs=districts.crs)
tagged = gpd.sjoin(points, villages, how="left", predicate="within")
```

## DuckDB

```sql
INSTALL spatial; LOAD spatial;

-- villages per district
SELECT dist_lgd, count(*) AS villages
FROM 'LGD_Villages.parquet'
GROUP BY 1 ORDER BY 2 DESC;

-- the geometry column is WKB
SELECT ST_Area(ST_GeomFromWKB(geometry)) FROM 'LGD_Districts.parquet' LIMIT 5;
```

Column names differ by layer; see [LAYERS.md](LAYERS.md).

## R

```r
library(sf)
districts <- st_read("LGD_Districts.shp")

library(arrow)
villages <- read_parquet("LGD_Villages.parquet")   # geometry comes as WKB; sf::st_as_sfc(villages$geometry) turns it into shapes
```

## QGIS

Unzip, then drag a `.shp`, `.geojson` or `.parquet` file onto the map. Reading Parquet needs QGIS 3.28 or newer.

## Joining to names and codes

The codes in these files are LGD codes. [lgd-india](https://github.com/ashutoshsinghai/lgd-india) has the full Local Government Directory as one SQLite file,
so a boundary joins to its official name, its parents, and its current status on the LGD code.

## Things to keep in mind

- A Shapefile cuts column names to 10 letters, so the same column can be `SHAPE_Length` in Parquet and `SHAPE_Leng` in the Shapefile.
- Some rows have no shape (an empty geometry). They are kept, as in the original.
- The layers come from different years and sources, so a ward may not sit exactly inside its town's outline. See each layer's page on bharatlas.
