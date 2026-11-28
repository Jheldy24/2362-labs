# Feedback and review record

**Classmate review:** not obtained yet. Add your classmate's comments below if you get them before submitting.

## Self-review (using the lab's four questions)

| Question | Answer | Evidence |
|---|---|---|
| Is the decision clear? | Yes: preliminary review list at 800 m, compared with 1,000 m | `decision-note.md` |
| Are data, CRS, method and boundary rule documented? | Yes | `README.md`, `validation-record.md` |
| Do map, table and note agree? | Yes: outside 800 m = B4, B5, B6 (3); outside 1,000 m = B6 (1); changed = B4, B5 | `results-text-equivalent.md`, map PDF, `data/output/comparison_800_vs_1000.csv` |
| Can another person open and reproduce the work? | Checked by the clean-extraction test | `final-extraction-test-record.md` |

## Issues found, and what I did

| Issue | Response | Reason | Change made |
|---|---|---|---|
| B3 (800 m) and B5 (1,000 m) lie exactly on a threshold, so a buffer alone could misclassify them | Accepted | The rule says equal distance is inside/on | Distances are the deciding rule; the buffer is only a cross-check |
| Part A said I would use Select by Location as the main method | Revised | Boundary points need exact distances | Added the coordinate distance table as the primary classification |
| Map labels could cover points | Revised | Readability | Labels sit beside points with a white outline |

## Changes from the Part A proposal
The distance calculation became the primary classification and the buffer selection became a cross-check (see the second row above). Nothing else changed.
