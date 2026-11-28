# Part A - Initial QGIS test (A5)

- **Project:** `project/lab-7.qgz`, CRS EPSG:32612, relative paths.
- **Input layer:** `depot_working` (1 point, saved from `depot.csv`), metres.
- **Tool:** Buffer (native:buffer), distance **1,000 m**, 5 segments, dissolve off.
- **Output:** `data/output/depot_buffer_1000m.gpkg` (1 polygon).
- **Inspection:** the buffer is centred on D2. G1, G2 and G3 are inside or on its edge; G4, G5 and G6 are outside.
- **Checks:** G3 = (509000, 5805000) is exactly 1,000 m west of D2, so it is on the boundary; the calculated distance is 1,000.000 m and the buffer also includes it. G5 is 1,500 m away and clearly outside.
- **Evidence image:** `evidence/part_a_initial_test.png` is a generated record of these settings, not a QGIS screenshot. The QGIS Python Console log is `qgis_run_log.txt`.
