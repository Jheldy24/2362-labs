# Lab 8 - Building-to-district assignment (AIDA 2362)
Within vs intersects joins in QGIS 3.44 and Python/GeoPandas; CRS EPSG:32612. Fictional data.

## Result
within: 8 rows (B1-B5 assigned; B6, B7, B8 unmatched). intersects: 10 rows for 8 buildings (B6 = D1+D2, B7 = D1+D3, B8 none). Review: B6, B7, B8. QGIS and Python agree.

## Open
`project/lab-8.qgz` in QGIS (relative paths).

## Python
From this folder: `pip install geopandas pandas shapely`, then `python python/building_district_join.py` and `python python/compare_qgis_python.py` (course environment: Python 3.12; tested on 3.13).

## Rerun QGIS steps
Python Console: `exec(open(r"<path>\project\qgis_console_script.py").read(), {})`; edit `BASE`; delete old `.gpkg` in `data/output` first.

## Folders
`project/`, `data/input/` (unchanged CSVs), `data/output/`, `python/`, `maps/`, `documentation/`, `evidence/` (generated record, not a screenshot).

## To complete yourself
Peer review, retrospective, AI declaration; real screenshots if required.
