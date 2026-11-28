# Feedback and review record

**Classmate review:** not obtained yet. Add comments below if you get them before submitting.

## Self-review (the five lab questions)
| Question | Answer | Evidence |
|---|---|---|
| 1. Decision, audience and scope clear? | Yes | `proposal.md` A1, `decision-note.md` |
| 2. CRS, units, distance and relationship appropriate and explained? | Yes: EPSG:32612 metres; intersects as cross-check; distance decides | `validation-record.md` |
| 3. Map, tables and IDs and counts agree? | Yes: 1,000 m = G1, G2, G3 (3); 1,200 m = G1, G2, G3, G4, G6 (5) | map, `results-text-equivalent.md`, `qgis_run_log.txt` |
| 4. Changed-distance result explained accurately? | Yes: G4 and G6 are added | `decision-note.md` |
| 5. Reproducible, with limitations and sharing rules? | Yes; checked by extraction test | `README.md`, `final-extraction-test-record.md` |

## Issues and responses
| Issue | Response | Reason | Change |
|---|---|---|---|
| G3 sits exactly on 1,000 m; a buffer could misclassify it | Accept | Rule is distance <= threshold | Distance calculation decides; buffer is a cross-check |
| Boundary rule is not given in the instructions | Revise | Needed a consistent rule | Rule documented in the proposal and note; effect of a strict rule explained |
| Map labels could cover points | Revise | Readability | Labels beside points with white outline |

## Change from the Part A proposal
The distance calculation became the deciding classification and the buffer selection a cross-check (as in the first row).
