# File manifest

| File | Contents |
|---|---|
| `README.md` | Question, answer in brief, how to open the project, method, checks, limitations |
| `manifest.md` | This list of files |
| `project/lab-10.qgz` | QGIS project (relative paths, EPSG:32612) with print layout 'Lab10 Screening Map' |
| `data/input/inspection_office.csv` | Supplied fictional office (1 record), unchanged |
| `data/input/buildings.csv` | Supplied fictional buildings (6 records), unchanged |
| `data/output/inspection_office_working.gpkg` | Persistent working copy of the office point |
| `data/output/buildings_working.gpkg` | Persistent working copy of the six buildings |
| `data/output/office_buffer_800m.gpkg` | 800 m buffer around the office |
| `data/output/office_buffer_1000m.gpkg` | 1,000 m buffer around the office |
| `data/output/building_classification.gpkg` | All six buildings with distance and status at both thresholds |
| `data/output/buildings_inside_on_800m.gpkg` | Inside/on 800 m (B1, B2) |
| `data/output/buildings_outside_800m.gpkg` | Outside 800 m (B3, B4, B5, B6) |
| `data/output/buildings_inside_on_1000m.gpkg` | Inside/on 1,000 m (B1, B2, B3) |
| `data/output/buildings_outside_1000m.gpkg` | Outside 1,000 m (B4, B5, B6) |
| `data/output/comparison_800_vs_1000.csv` | Threshold comparison with distances, statuses and buffer cross-check |
| `maps/lab10_screening_map.pdf` | Map exported from the QGIS print layout |
| `documentation/validation-plan.md` | Part A validation plan, Markdown |
| `documentation/validation-plan.pdf` | Part A validation plan, PDF |
| `documentation/part-a-initial-test-notes.md` | Part A initial buffer test notes |
| `documentation/evidence/part_a_initial_test.png` | Generated record of the initial test settings and checks (not a QGIS screenshot) |
| `documentation/feedback-and-review-record.md` | Self-review record and place for classmate feedback |
| `documentation/validation-record.md` | CRS, geometry, ID, count and boundary checks |
| `documentation/draft-review-note.md` | Claim-by-claim review of the draft finding and corrected finding |
| `documentation/draft-review-note.pdf` | Draft review note, PDF |
| `documentation/results-text-equivalent.md` | Text/table equivalent of the map and results |
| `documentation/decision-note.md` | Corrected decision note, Markdown |
| `documentation/decision-note.pdf` | Corrected decision note, PDF |
| `documentation/metadata.md` | Metadata record |
| `documentation/processing-history.md` | Steps to repeat in QGIS |
| `documentation/retrospective.md` | Short retrospective (draft) |
| `documentation/ai-use-declaration.md` | AI-use declaration |
| `documentation/final-extraction-test-record.md` | Result of the clean-extraction test |
