# Validation log - Lab 5

## 1. CRS and units for layers used in distance calculations
All layers used in Buffer / overlay steps: EPSG:26912 NAD83 / UTM zone 12N, units metres. Project CRS is also EPSG:26912, so no reprojection or transformation was used. Buffer distances 900 and 1200 are in metres.

## 2. Feature counts per operation
| # | Operation | Input features | Output features | Output |
|---|---|---|---|---|
| 1 | Buffer 900 m, dissolve ON | existing_equipment 3 | 1 | current_coverage_900m |
| 2 | Intersection demand_sites x coverage | 8 x 1 | 5 | current_covered_demand_900m |
| 3 | Difference demand_sites - coverage | 8 | 3 | uncovered_demand_900m |
| 4 | Buffer 900 m, dissolve OFF | candidate_sites 4 | 4 | candidate_buffers_900m |
| 5 | Intersection uncovered x candidate buffers | 3 x 4 | 5 | candidate_new_coverage_900m |
| 6 | Buffer 1200 m, dissolve ON | existing_equipment 3 | 1 | current_coverage_1200m |
| 7 | Intersection demand_sites x coverage | 8 x 1 | 6 | current_covered_demand_1200m |
| 8 | Difference demand_sites - coverage | 8 | 2 | uncovered_demand_1200m |
| 9 | Buffer 1200 m, dissolve OFF | candidate_sites 4 | 4 | candidate_buffers_1200m |
| 10 | Intersection uncovered x candidate buffers | 2 x 4 | 4 | candidate_new_coverage_1200m |

## 3. Geometry
No empty or invalid geometries in any input or output (all point inputs; buffers are valid polygons).

## 4. IDs
No missing IDs. demand_id, equipment_id and candidate_id are unique in their source layers.

## 5. Weight reconciliation
| Distance | Covered | Uncovered | Sum | Total | Reconciles |
|---|---|---|---|---|---|
| 900 m | 300 | 165 | 465 | 465 | Yes |
| 1200 m | 380 | 85 | 465 | 465 | Yes |

Covered + uncovered feature counts also equal 8 at both distances.

## 6. Overlays with multiple rows per demand ID
- Covered-demand overlays (steps 2, 7): **no** duplicates (one row per demand ID).
- Candidate overlays: **yes, expected.**
  - 900 m (5 rows): D03 appears twice (C01, C04) and D08 twice (C03, C04); D05 once (C02).
  - 1200 m (4 rows): D03 twice (C01, C04) and D08 twice (C03, C04).

**How expected vs unintended was determined:** the candidate overlay's grain is one candidate-demand pair. Each repeated demand ID was checked against a different `candidate_id` in the same table, so every extra row is a different alternative, not a repeated row. Duplicated (demand_id, candidate_id) pairs: none. The repeated IDs also match geometry: C04 lies within the buffer reach of both D03 and D08. Weights are summed per candidate separately, never across candidates.

## 7. Processing issues
- The dissolved coverage layer keeps the first feature's attributes (equipment E01), so `equipment_id` in the covered-demand outputs is not meaningful. It is not used in any calculation.
- Intersection renames clashing overlay fields with a `_2` suffix (x_2, y_2). This is expected.
- The 1200 m run changed D05 from uncovered to covered; that is a real change from the distance, not a processing error (see decision_record.md).
- Provenance: the output files in this package were generated with equivalent GEOS buffer/overlay operations (same engine as QGIS, 5 segments per quarter circle) and not by clicking through the QGIS Processing Toolbox. Re-run the steps in `notes/processing_history.md` in QGIS and compare feature counts and weights to this log before submitting.
