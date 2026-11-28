# Lab 10: Validate and Prepare a GIS Decision Handoff

**Course:** AIDA 2362 | **Author:** Kiara | **Software:** QGIS Desktop 3.44 LTR | **Data:** fictional, supplied for this lab

## Question
Which of six community buildings are more than 800 m, in a straight line, from the inspection office, how does the list change at 1,000 m, and is the colleague's draft finding correct?

## Answer in brief
Outside 800 m: **B3 (900 m), B4 (1,100 m), B5 (1,400 m), B6 (1,700 m)** = 4. Outside 1,000 m: **B4, B5, B6** = 3. Only B3 changes. The draft's 800 m claim is supported; its 1,000 m claim wrongly omits B4; and its claim that the results show which buildings "cannot receive an inspection" goes beyond the method. Boundary rule: distance equal to the threshold is inside/on; only greater distances are outside.

## How to open the project
1. Unzip the folder anywhere.
2. In QGIS 3.44 LTR open `project/lab-10.qgz` (relative paths). Project CRS: EPSG:32612 WGS 84 / UTM zone 12N (metres). The print layout is `Lab10 Screening Map` (Project -> Layouts).

## Inputs
`data/input/inspection_office.csv` (1 record) and `data/input/buildings.csv` (6 records): unchanged copies of the supplied Lab 10 files.

## Method and parameters
Buffer of the office at 800 m and 1,000 m (5 segments); coordinate distance d = sqrt(dx^2 + dy^2) decides; buffer intersection is a cross-check; rule `distance <= threshold` = inside/on.

## Checks
CRS/units, unique IDs, no missing/empty/invalid geometry, counts reconcile to 6 at both thresholds, near-boundary buildings (100 m from a threshold) examined. See `documentation/validation-record.md`.

## Where to find things
- Map: `maps/lab10_screening_map.pdf`; text equivalent: `documentation/results-text-equivalent.md`
- Draft review: `documentation/draft-review-note.md`; decision note: `documentation/decision-note.pdf` (and `.md`)
- Part A: `documentation/validation-plan.pdf`, `part-a-initial-test-notes.md`, `evidence/`, `feedback-and-review-record.md`
- Metadata: `documentation/metadata.md`; outputs: `data/output/`
- Retrospective, AI declaration, processing history, extraction test: `documentation/`

## Limitations
Straight-line distance does not show roads, travel time, access, staffing, building condition or whether an inspection can be provided. Data are fictional and contain no Indigenous data; a real project would require distinctions-based Indigenous data authority and engagement.
