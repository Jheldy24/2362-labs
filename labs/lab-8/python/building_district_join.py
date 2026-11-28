"""Lab 8 - Python (GeoPandas) building-district join, to compare with the QGIS results.

Run from the lab-8 folder:   python python/building_district_join.py
Reads  data/input/*.csv  (unchanged) and writes tables to data/output/.
"""
import sys
from pathlib import Path
import pandas as pd
import geopandas as gpd
from shapely import wkt

ROOT = Path(__file__).resolve().parent.parent
IN, OUT = ROOT / "data" / "input", ROOT / "data" / "output"
CRS = "EPSG:32612"  # WGS 84 / UTM zone 12N, units metres (stated in the lab)

districts_df = pd.read_csv(IN / "inspection_districts.csv")
buildings_df = pd.read_csv(IN / "buildings.csv")

districts = gpd.GeoDataFrame(districts_df.drop(columns="wkt"),
                             geometry=districts_df["wkt"].apply(wkt.loads), crs=CRS)
buildings = gpd.GeoDataFrame(buildings_df,
                             geometry=gpd.points_from_xy(buildings_df["easting"], buildings_df["northing"]), crs=CRS)

# ---- checks ----
checks = []
checks.append(f"Python {sys.version.split()[0]}; geopandas {gpd.__version__}; pandas {pd.__version__}")
checks.append(f"Record counts: districts={len(districts)}, buildings={len(buildings)}")
checks.append(f"CRS: districts={districts.crs.to_string()}, buildings={buildings.crs.to_string()}; units={districts.crs.axis_info[0].unit_name}")
checks.append(f"Unique IDs: districts={districts.district_id.is_unique}, buildings={buildings.building_id.is_unique}")
checks.append(f"Missing values: districts={int(districts.isna().sum().sum())}, buildings={int(buildings.isna().sum().sum())}")
checks.append(f"Empty geometry: districts={int(districts.geometry.is_empty.sum())}, buildings={int(buildings.geometry.is_empty.sum())}")
checks.append(f"Invalid geometry: districts={int((~districts.geometry.is_valid).sum())}, buildings={int((~buildings.geometry.is_valid).sum())}")

def join(predicate):
    # left join keeps unmatched buildings; one row per building-district match
    j = gpd.sjoin(buildings, districts[["district_id", "district_name", "geometry"]], how="left", predicate=predicate)
    out = j[["building_id", "building_name", "district_id", "district_name"]].sort_values(["building_id", "district_id"], na_position="last")
    return out.reset_index(drop=True)

within = join("within")
inter = join("intersects")
within.to_csv(OUT / "python_within.csv", index=False)
inter.to_csv(OUT / "python_intersects.csv", index=False)

def summary(name, t):
    matched = t.dropna(subset=["district_id"])
    counts = matched.groupby("building_id").size()
    unmatched = sorted(set(t.building_id) - set(matched.building_id))
    multi = sorted(counts[counts > 1].index)
    checks.append(f"{name}: rows={len(t)}, distinct buildings={t.building_id.nunique()}, matched pairs={len(matched)}, "
                  f"unmatched={unmatched}, multiple matches={multi}")
summary("within", within)
summary("intersects", inter)

(OUT / "python_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(checks))
