# Final extraction test record

**Test:** the ZIP was extracted into a new, separate folder and checked.

**Checked on the extracted copy**
- All 29 files listed in `manifest.md` are present (the ZIP contains exactly these files).
- The project `project/lab-9.qgz` has `Absolute=false` (relative paths); every layer source resolves to a file inside the extracted folder (`../data/input/...`, `../data/output/...`).
- The project CRS is EPSG:32612.
- Reading the extracted GeoPackages gives: office 1 feature, buildings 6; outside 800 m = B4, B5, B6 (3); inside/on 800 m = B1, B2, B3 (3); outside 1,000 m = B6 (1); inside/on 1,000 m = B1-B5 (5). These agree with the documented IDs and counts.
- Result: PASS, no broken paths found.

**Also done in QGIS 3.44.14:** `project/lab-9.qgz` was opened from the lab-9 folder in QGIS; all layers loaded and the layout `Lab9 Screening Map` was exported to `maps/lab9_screening_map.pdf`.

**Still for you:** QGIS was not opened on the extracted copy itself. Before uploading, extract the ZIP somewhere else, open `project/lab-9.qgz` in QGIS and confirm the layers load, then note it here.
