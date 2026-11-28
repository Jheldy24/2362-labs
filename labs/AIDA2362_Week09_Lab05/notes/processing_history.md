# Processing history (QGIS operations, in order)

**Provenance note:** the files in `outputs/` were produced by an equivalent script (GEOS geometry operations). The steps below are the QGIS Processing Toolbox steps that reproduce them. The assignment requires QGIS, so re-run them in QGIS 3.44 and overwrite the outputs, then check counts against `outputs/validation_log.md`.

| # | Operation | Input layer(s) | Key parameters | Output | Purpose |
|---|---|---|---|---|---|
| 1 | Add Delimited Text Layer x3 | data/*.csv | X=x, Y=y, CRS EPSG:26912 | demand_sites, existing_equipment, candidate_sites | Import points |
| 2 | Buffer | existing_equipment | 900 m, dissolve checked | current_coverage_900m.gpkg | Current coverage area |
| 3 | Intersection | demand_sites; current_coverage_900m | defaults | current_covered_demand_900m.gpkg | Covered demand |
| 4 | Difference | demand_sites; current_coverage_900m | defaults | uncovered_demand_900m.gpkg | Uncovered demand |
| 5 | Buffer | candidate_sites | 900 m, dissolve unchecked | candidate_buffers_900m.gpkg | One buffer per candidate |
| 6 | Intersection | uncovered_demand_900m; candidate_buffers_900m | defaults | candidate_new_coverage_900m.gpkg | Candidate-demand pairs (new coverage) |
| 7 | Buffer | existing_equipment | 1200 m, dissolve checked | current_coverage_1200m.gpkg | Sensitivity: coverage |
| 8 | Intersection | demand_sites; current_coverage_1200m | defaults | current_covered_demand_1200m.gpkg | Covered demand at 1200 m |
| 9 | Difference | demand_sites; current_coverage_1200m | defaults | uncovered_demand_1200m.gpkg | Uncovered demand at 1200 m |
| 10 | Buffer | candidate_sites | 1200 m, dissolve unchecked | candidate_buffers_1200m.gpkg | Candidate buffers at 1200 m |
| 11 | Intersection | uncovered_demand_1200m; candidate_buffers_1200m | defaults | candidate_new_coverage_1200m.gpkg | Candidate-demand pairs at 1200 m |
| 12 | Statistics / attribute-table sums | covered and uncovered layers | sum of demand_weight, by service_zone | outputs/zone_coverage_900m.csv | Coverage by zone |
| 13 | Print Layout export | project/lab05_final.qgz | A4 landscape | maps/lab05_final_coverage_map.pdf | Final map |
