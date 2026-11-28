# Metadata record - Lab 10 screening project

| Field | Content |
|---|---|
| Project / purpose | `project/lab-10.qgz`: straight-line screening of six fictional buildings against an inspection office at 800 m and 1,000 m, and review of a draft finding |
| Data source / authorization | `inspection_office.csv` and `buildings.csv`, fictional data supplied for Lab 10; no real locations, no personal or Indigenous data; used for a course exercise only |
| CRS and units | EPSG:32612 WGS 84 / UTM zone 12N; metres |
| Inputs | `data/input/inspection_office.csv` (1 record), `data/input/buildings.csv` (6 records) |
| Outputs | `inspection_office_working.gpkg`, `buildings_working.gpkg`, `office_buffer_800m.gpkg`, `office_buffer_1000m.gpkg`, `building_classification.gpkg`, `buildings_inside_on_800m.gpkg`, `buildings_outside_800m.gpkg`, `buildings_inside_on_1000m.gpkg`, `buildings_outside_1000m.gpkg`, `comparison_800_vs_1000.csv` (all in `data/output`), map `maps/lab10_screening_map.pdf` |
| Distances | 800 m (baseline), 1,000 m (comparison); buffers use 5 segments per quarter circle |
| Predicate / calculation | Select by Location "intersect" with the buffer (cross-check); coordinate distance d = sqrt(dx^2 + dy^2) decides |
| Boundary rule | distance <= threshold = inside/on; distance > threshold = outside |
| Main validation checks | CRS/units; unique IDs; no missing/empty/invalid geometry; counts reconcile to 6; independent distance calculation; buffer-vs-distance agreement; nearest-to-threshold buildings 100 m away |
| Intended use | Teaching exercise; preliminary screening discussion only |
| Known limitations | Straight-line distance only; no roads, access, staffing or building condition; fictional data; thresholds are assumptions |
