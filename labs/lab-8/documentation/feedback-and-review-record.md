# Feedback and review record
**Classmate review:** not obtained yet; add comments here if you get them.

## Self-review
| Question | Answer |
|---|---|
| Decision, audience, scope clear? | Yes (proposal, decision note) |
| CRS, predicates, join type justified? | Yes: EPSG:32612; within vs intersects; one-to-many keep unmatched |
| Map, tables, IDs, counts agree? | Yes: within 8 rows, intersects 10 rows, 8 distinct buildings |
| Predicate difference explained? | Yes: B6, B7 on borders; B8 outside all |
| Reproducible; limits and sharing stated? | Yes; extraction test and README |

## Issues and responses
| Issue | Response | Change |
|---|---|---|
| Intersects returns 10 rows and could be read as 10 buildings | Accept | Count distinct building IDs; state 8 |
| B6, B7 have no *within* match and could be dropped | Revise | Keep unmatched rows; classify as review |
| Python version differs (3.13 here vs 3.12 course) | Note | Re-run in the course environment |
