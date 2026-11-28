# Part A - Initial QGIS test notes

- **Tool:** Processing Toolbox -> Buffer (native:buffer)
- **Input:** `inspection_office_working` (1 point), CRS EPSG:32612, units metres
- **Distance:** 800 m, segments 5, dissolve not needed (one input feature)
- **Output:** `data/output/office_buffer_800m.gpkg` (layer `office_buffer_800m`, 1 polygon)
- **Visual inspection:** the buffer is centred on O1. B1, B2 and B3 are inside or on its edge; B4, B5 and B6 are outside.
- **Check performed:** B3 = (509200, 5810000), office = (510000, 5810000): dx = -800, dy = 0, distance = 800.000 m. Rule: 800 <= 800, so B3 is inside/on. The buffer intersects B3 too, so the buffer and the calculation agree.
- **Evidence image:** `evidence/part_a_initial_test.png` is a generated record of these settings and results, not a QGIS screenshot. Replace or add real screenshots of your own QGIS session if your instructor wants screenshots.
- **Project saved:** `project/lab-9.qgz`
