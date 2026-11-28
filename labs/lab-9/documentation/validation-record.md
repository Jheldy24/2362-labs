# Validation record

| Check | Result |
|---|---|
| Source | Fictional data supplied in lab-9-input-data.zip; CSVs copied unchanged into `data/input` |
| CRS and units | EPSG:32612 WGS 84 / UTM zone 12N, metres, for the project, both CSV layers, working copies and buffers |
| Feature counts in | `inspection_office.csv` = 1; `buildings.csv` = 6 |
| Feature counts out | `inspection_office_working` = 1; `buildings_working` = 6; `office_buffer_800m` = 1; `office_buffer_1000m` = 1; `building_classification` = 6 |
| Duplicate IDs | none (O1; B1-B6 all unique) |
| Missing coordinates | none |
| Empty or invalid geometry | none (6 of 6 buildings and the office are valid points; both buffers are valid polygons) |
| Counts at 800 m | inside/on = 3 (B1, B2, B3); outside = 3 (B4, B5, B6); 3 + 3 = 6 |
| Counts at 1,000 m | inside/on = 5 (B1-B5); outside = 1 (B6); 5 + 1 = 6 |

## Independent distance check (d = sqrt(dx^2 + dy^2), office = 510000, 5810000)

| ID | dx | dy | distance (m) | 800 m rule | 1,000 m rule |
|---|---|---|---|---|---|
| B1 | +300 | 0 | 300 | inside/on | inside/on |
| B2 | 0 | +700 | 700 | inside/on | inside/on |
| B3 | -800 | 0 | **800 (on threshold)** | inside/on | inside/on |
| B4 | 0 | -900 | 900 | outside | inside/on |
| B5 | +1000 | 0 | **1,000 (on threshold)** | outside | inside/on |
| B6 | 0 | -1400 | 1,400 | outside | outside |

## Boundary / near-boundary checks
- **B3 at exactly 800 m:** distance 800.000 <= 800, so it is inside/on. The 800 m buffer (polygon approximation of a circle) intersects B3, because B3 lies due west of the office, where the buffer has a vertex exactly at 800 m.
- **B5 at exactly 1,000 m:** distance 1,000 <= 1,000, so it is inside/on at 1,000 m (and outside at 800 m, since 1,000 > 800). The 1,000 m buffer intersects it for the same reason.
- **Buffer vs distance cross-check:** for all 6 buildings at both thresholds, the "buffer intersects" result agrees with the distance rule (see `comparison_800_vs_1000.csv`, columns `in_buf800_intersects` and `in_buf1000_intersects`).
- **Why a buffer alone can fail:** the buffer is a polygon whose edges are straight chords between vertices, so between vertices it lies slightly *inside* the true circle. A point exactly at 800 m at an angle that is not a vertex could fall just outside the polygon and be misclassified. Here the on-threshold points are at vertices, but the distance rule would have caught the problem anyway.

## Agreement between outputs
IDs and counts in the map, the comparison table, the text equivalent and the decision note all match: outside 800 m = B4, B5, B6 (3); outside 1,000 m = B6 (1); changed = B4, B5.

## Processing errors
None. No correction was needed.

## Honest note on how the outputs were produced
The buffers, selections and classifications were generated with GeoPandas/Shapely (GEOS) scripts that mirror the QGIS Buffer and Select by Location tools, and the QGIS project was assembled to load them. You can repeat the same steps in the QGIS Processing Toolbox (see `processing-history.md`) and the results should match.
