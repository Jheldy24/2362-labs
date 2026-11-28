# Processing history (QGIS 3.44.14 + Python)
| # | Step | Parameters | Output |
|---|---|---|---|
| 1 | Load CSVs (WKT / x-y) | EPSG:32612 | layers |
| 2 | native:savefeatures | GeoPackage | `inspection_districts_working`, `buildings_working` |
| 3 | native:checkvalidity | districts | 3 valid, 0 invalid |
| 4 | native:joinattributesbylocation | predicate within, one-to-many, keep unmatched | `buildings_within_districts` |
| 5 | native:joinattributesbylocation | predicate intersects | `buildings_intersects_districts` |
| 6 | native:fieldcalculator | overlay_within / overlay_intersects, `map_class` | `buildings_status` |
| 7 | native:extractbyexpression | map_class starts with REVIEW | `buildings_needing_review` |
| 8 | Python `building_district_join.py` | GeoPandas sjoin how=left | `python_within.csv`, `python_intersects.csv`, `python_checks.txt` |
| 9 | Python `compare_qgis_python.py` | by building ID | comparison files |
| 10 | QgsLayoutExporter | layout | `maps/lab8_district_assignment_map.pdf` |
QGIS steps: `project/qgis_console_script.py` (delete old `.gpkg` before rerunning). Log: `qgis_run_log.txt`.
