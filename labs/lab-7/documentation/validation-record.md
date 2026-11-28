# Validation record

| Check | Result |
|---|---|
| Source / authorization | Fictional data supplied for Lab 7; CSVs unchanged in `data/input` |
| CRS and units | EPSG:32612 WGS 84 / UTM 12N, metres; suitable for a local study area about 3 km across |
| Counts | depot 1; facilities 6; buffers 1 polygon each |
| Duplicate IDs / missing values | none |
| Geometry | all points valid and non-empty |
| 1,000 m | selected G1, G2, G3 (3); not selected G4, G5, G6 (3); 3 + 3 = 6 |
| 1,200 m | selected G1, G2, G3, G4, G6 (5); not selected G5 (1); 5 + 1 = 6 |

## Distances calculated in QGIS (field calculator `distance()`), and by hand
| ID | d (m) | 1,000 m | 1,200 m |
|---|---|---|---|
| G1 | 400 | inside | inside |
| G2 | 800 | inside | inside |
| G3 | 1,000 (on threshold) | inside | inside |
| G4 | 1,100 | outside | inside |
| G5 | 1,500 | outside | outside |
| G6 | 1,081.665 (sqrt(900^2 + 600^2)) | outside | inside |

## Boundary and near-boundary checks
- **G3 at exactly 1,000 m:** inside under the rule (1,000 <= 1,000). The buffer (a 20-sided polygon) also includes it because G3 lies at a polygon vertex due west. Had the rule been strict (< 1,000), G3 would be outside and the 1,000 m list would be G1, G2 only; I note this as a sensitivity of the boundary rule.
- **Buffer approximation:** the polygon edge lies up to about 12 m (1,200 m buffer) inside the true circle. G6 (1,081.665 m) and G4 (1,100 m) are about 100 m from 1,000 and 1,200 m, so approximation cannot change their result.
- **Buffer vs distance:** the two methods agree for all six facilities at both thresholds (`facilities_buffer_check_*` match `facilities_selected_*`).
- **Reasonableness:** the buffers are centred on D2; the selected facilities lie inside them; G5 lies far to the south.

## Agreement
IDs and counts agree across the map, comparison table, text equivalent and decision note. No unexpected results; no correction needed.
