# Processing history (QGIS 3.44.14 LTR)

The steps were run with the Processing algorithms through the QGIS Python Console using `project/qgis_console_script.py` (`exec(open(r"<path>").read(), {})`). Delete existing `.gpkg` files in `data/output` first if you rerun it.

| # | Algorithm | Input | Parameters | Output |
|---|---|---|---|---|
| 1 | Add delimited text layer (code) | `depot.csv`, `facilities.csv` | X = easting, Y = northing, EPSG:32612 | layers `depot`, `facilities` |
| 2 | native:savefeatures | the two CSV layers | GeoPackage | `depot_working.gpkg`, `facilities_working.gpkg` |
| 3 | native:buffer | `depot_working` | 1000 m, 5 segments, no dissolve | `depot_buffer_1000m.gpkg` |
| 4 | native:buffer | `depot_working` | 1200 m, 5 segments | `depot_buffer_1200m.gpkg` |
| 5 | native:fieldcalculator (x4) | `facilities_working` | `dist_m = distance($geometry, depot geometry)`; `status_1000`, `status_1200` (`dist_m <= threshold`); `map_class` | `facilities_distance.gpkg` |
| 6 | native:extractbyexpression | `facilities_distance` | `"dist_m" <= 1000` / `<= 1200` | `facilities_selected_1000m.gpkg`, `facilities_selected_1200m.gpkg` |
| 7 | native:extractbylocation | `facilities_distance`, buffer | predicate: intersect | `facilities_buffer_check_1000m.gpkg`, `facilities_buffer_check_1200m.gpkg` |
| 8 | QgsLayoutExporter | layout `Lab7 Service Area Map` | PDF | `maps/lab7_service_area_map.pdf` |

Run log: `qgis_run_log.txt`. The project `project/lab-7.qgz` was assembled to load these outputs with relative paths.
