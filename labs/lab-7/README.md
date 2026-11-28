# Lab 7 - Facilities near the service depot (AIDA 2362)

Preliminary straight-line screening of six fictional facilities around depot D2 at 1,000 m (baseline) and 1,200 m (test). CRS EPSG:32612 (metres). QGIS 3.44 LTR.

## Result
- 1,000 m: G1, G2, G3 (3). G3 is exactly 1,000 m away and counts as inside (rule: distance <= threshold).
- 1,200 m: G1, G2, G3, G4, G6 (5). G4 and G6 are added; G5 (1,500 m) is outside both.

## Open it
Open `project/lab-7.qgz` in QGIS. Paths are relative, so the folder can be moved or unzipped anywhere.

## Folders
- `project/` - `lab-7.qgz`, `qgis_console_script.py` (reproduces the processing)
- `data/input/` - original `depot.csv`, `facilities.csv` (unchanged)
- `data/output/` - working layers, 1000/1200 m buffers, `facilities_distance`, selected and buffer-check layers (GeoPackage)
- `maps/` - `lab7_service_area_map.pdf`
- `documentation/` - proposal, initial-test notes, feedback record, validation, text equivalent, decision note, processing history, retrospective, AI declaration, run log, extraction-test record
- `evidence/` - generated settings record (not a real screenshot)

## Rerun
In the QGIS Python Console: `exec(open(r"<path to project/qgis_console_script.py>").read(), {})`. Edit `BASE` at the top to your folder, and delete the old `.gpkg` files in `data/output` first.

## Limitations
Straight-line distance only; not driving distance, travel time, road access or capacity. Data are fictional.

## To complete yourself
Peer feedback, retrospective and AI declaration are drafts; add real QGIS screenshots if the instructor wants them.
