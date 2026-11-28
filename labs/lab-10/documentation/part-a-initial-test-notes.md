# Part A - Initial QGIS test notes

- **Tool:** Processing Toolbox -> Buffer (native:buffer)
- **Input:** `inspection_office_working` (1 point), EPSG:32612, metres
- **Distance:** 800 m, segments 5
- **Output:** `data/output/office_buffer_800m.gpkg` (1 polygon)
- **Inspection:** the buffer is centred on O1; B1 (350 m) and B2 (650 m) are inside; B3, B4, B5 and B6 are outside.
- **Check:** B3 = (509100, 5810000), office = (510000, 5810000): dx = -900, dy = 0, distance 900.000 m > 800, so B3 is outside at 800 m. The buffer does not contain B3 either, so they agree.
- **Evidence:** `evidence/part_a_initial_test.png` is a generated record of these settings and checks, not a QGIS screenshot. Add your own screenshots if needed.
- **Project:** `project/lab-10.qgz`
