# Lab 9: Spatial Screening and Decision Handoff

**Course:** AIDA 2362 | **Author:** Kiara | **Software:** QGIS Desktop 3.44 LTR | **Data:** fictional, supplied for this lab

## Question
Which of six community buildings are more than 800 m, in a straight line, from the Central Inspection Office, and how does the list change at 1,000 m?

## Answer in brief
Outside 800 m: **B4 (900 m), B5 (1,000 m), B6 (1,400 m)** = 3. Outside 1,000 m: **B6** = 1. B4 and B5 change classification. Boundary rule: distance equal to the threshold is inside/on; only greater distances are outside. This is a preliminary screening list, not a confirmed service problem.

## How to open the project
1. Unzip the folder anywhere.
2. In QGIS 3.44 LTR open `project/lab-9.qgz`. Paths are relative, so it works from any location.
3. Project CRS: EPSG:32612 WGS 84 / UTM zone 12N (metres). The print layout is `Lab9 Screening Map` (Project -> Layouts).

## Inputs
`data/input/inspection_office.csv` (1 record) and `data/input/buildings.csv` (6 records), unchanged copies of the supplied files.

## Method and parameters
Buffer of the office point at 800 m and at 1,000 m (5 segments); coordinate-based distance d = sqrt(dx^2 + dy^2) as the deciding rule; buffer intersection as a cross-check; boundary rule `distance <= threshold` = inside/on.

## Checks
CRS and units, unique IDs, no missing coordinates, no empty or invalid geometry, counts add to 6 at both thresholds, boundary cases B3 (800 m) and B5 (1,000 m) verified. See `documentation/validation-record.md`.

## Where to find things
- Map: `maps/lab9_screening_map.pdf`; text equivalent: `documentation/results-text-equivalent.md`
- Decision note: `documentation/decision-note.pdf` (and `.md`)
- Part A proposal: `documentation/part-a-proposal.pdf`; initial test: `documentation/part-a-initial-test-notes.md` and `documentation/evidence/`
- Persistent outputs: `data/output/`; comparison table: `data/output/comparison_800_vs_1000.csv`
- Review record, retrospective, AI declaration, processing history, extraction test: `documentation/`

## Limitations
Straight-line distance is a screening measure; it does not show roads, travel time, access, staffing or building condition. The data are fictional. No Indigenous data are included; a real project would require distinctions-based Indigenous data authority and engagement.
