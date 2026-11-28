# Final extraction test record

**Test:** the ZIP was extracted into a new, separate folder and checked.

**Checked on the extracted copy**
- All 32 files listed in `manifest.md` are present (the ZIP contains exactly these files).
- `project/lab-10.qgz` has relative paths; every layer source resolves to a file inside the extracted folder.
- The project CRS is EPSG:32612.
- Reading the extracted GeoPackages gives: office 1, buildings 6; outside 800 m = B3, B4, B5, B6 (4); inside/on 800 m = B1, B2 (2); outside 1,000 m = B4, B5, B6 (3); inside/on 1,000 m = B1, B2, B3 (3). These agree with the documented IDs and counts.
- Result: PASS, no broken paths found.

**Also done in QGIS 3.44.14:** `project/lab-10.qgz` was opened from the lab-10 folder; all layers loaded and the layout `Lab10 Screening Map` was exported to `maps/lab10_screening_map.pdf`.

**Still for you:** QGIS was not opened on the extracted copy itself. Before uploading, extract the ZIP elsewhere, open `project/lab-10.qgz` in QGIS, confirm the layers load, and note it here.
