# Lab 10 - Part A Validation Plan

Author: Kiara | AIDA 2362 | QGIS Desktop 3.44 LTR | Data: fictional, supplied for this lab

## A1. Decision and draft
**Audience:** the inspection coordinator of a fictional facilities organization.
**Decision:** which of six community buildings go on a *preliminary* review list because they are more than 800 m (straight line) from the office, and how that list changes at 1,000 m.
**Points:** one inspection office (O1) and six community buildings (B1-B6), fictional, projected metres (EPSG:32612).
**Scope:** straight-line screening at two thresholds only.
**Straight-line screening can tell** which buildings are geometrically far from the office and how the list depends on the threshold. **It cannot establish** travel time, road access, staffing, building condition, or whether an inspection can be provided.

**Draft claims to check (not assumed correct):**
1. "At 800 m, B3, B4, B5 and B6 are outside." - check IDs and count.
2. "At 1,000 m, only B5 and B6 remain outside." - check IDs and count.
3. "These results identify the buildings that cannot receive an inspection." - check whether the method can support this.

## A2. Data load and inspection
| Item | inspection_office.csv | buildings.csv |
|---|---|---|
| Source / authorization | Fictional data supplied for Lab 10; no real locations | same |
| Records | 1 | 6 |
| Identifier | office_id | building_id (B1-B6) |
| X / Y | easting / northing | easting / northing |
| CRS / units | EPSG:32612, metres | same |
| Duplicate IDs / missing values | none | none |
| Empty or invalid geometry | none | none |
The data fit the question (one projected CRS in metres, local scale). They do not fit any question about roads or real places. Note: Lab 10 building coordinates differ from Lab 9; only the Lab 10 files are used. Persistent working copies are saved as GeoPackage in `data/output`.

## A3. Validation plan
| What | How | Evidence |
|---|---|---|
| Geometry validity, missing/empty geometry | Check each feature is a valid, non-empty point; coordinates not blank | `validation-record.md` |
| IDs, duplicates, counts | 1 office, 6 unique building IDs; inside/on + outside = 6 at each threshold | counts table |
| CRS and units | Project, CSV layers, copies and buffers all EPSG:32612 (metres) | project properties |
| Buffer distances | Buffer on the office layer at 800 and 1,000 m, saved separately | output files |
| Spatial predicate | Select by Location: buildings *intersect* buffer (cross-check only) | selection results |
| Boundary / near-boundary buildings | Calculate d = sqrt(dx^2 + dy^2) for every building; examine buildings within about 150 m of each threshold | distance table |
| Rule (both thresholds) | distance <= threshold = inside/on; distance > threshold = outside | classification field |
| Map, tables, draft | Compare IDs and counts in the map, comparison table and draft | `draft-review-note.md` |
| Correction | Record any error, the evidence, and the corrected finding; never edit the data | review note |
| Extraction test | ZIP, extract elsewhere, open project, check layers and counts | `final-extraction-test-record.md` |

**Comparison plan:** one table with distance and status at 800 m and 1,000 m and a "changed" column.
**Privacy / responsible sharing:** fictional points; in a real project share only the minimum location detail needed for the decision.
**Community impact:** excluding a building from the review list may mean a community facility gets less attention; a long list may exceed inspection capacity.
**Indigenous data authority (distinctions-based):** these data contain none. A real project involving First Nations, Metis or Inuit communities, lands or data would need each community's own governance and agreement (for example OCAP(R) for First Nations) before collecting, using or sharing the data.

## A4. Initial QGIS test
Buffer, input `inspection_office_working`, 800 m, output `data/output/office_buffer_800m.gpkg`. See `part-a-initial-test-notes.md`.

## Feedback
No classmate review yet; see `feedback-and-review-record.md` for the self-review.
