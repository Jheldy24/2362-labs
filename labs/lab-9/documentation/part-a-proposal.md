# Lab 9 - Part A Proposal: Spatial Screening and Decision Handoff

Author: Kiara | Course: AIDA 2362 | Software: QGIS Desktop 3.44 LTR | Data: fictional, supplied for this lab

## A1. Decision

**Who will use the result.** The inspection coordinator of a fictional facilities organization.

**Decision to consider.** Which of six community buildings should go on a *preliminary* review list because they are more than 800 m in a straight line from the inspection office, and how that list changes if the threshold is 1,000 m.

**What the points represent.** One point is the Central Inspection Office (O1). Six points are community buildings (B1-B6). All are fictional, in projected metres (EPSG:32612).

**Scope.** Six buildings, one office, two straight-line thresholds (800 m baseline, 1,000 m comparison). The result is a screening list for discussion, not an inspection schedule.

**What straight-line screening can tell the coordinator.** Which buildings are geometrically near or far from the office, and how sensitive the list is to the chosen threshold.

**What it cannot establish (at least two).**
1. Driving distance, road access or travel time - a building 700 m away in a straight line could be much farther by road.
2. Staffing capacity, building condition or whether an inspection can actually be provided.
3. Any service-eligibility rule - distance alone does not decide eligibility.

## A2. Data load and inspection (plan and result)

| Item | inspection_office.csv | buildings.csv |
|---|---|---|
| Source | Fictional, supplied for Lab 9 | Fictional, supplied for Lab 9 |
| Records | 1 | 6 |
| Identifier | office_id (O1) | building_id (B1-B6) |
| X / Y fields | easting / northing | easting / northing |
| CRS / units | EPSG:32612 WGS 84 / UTM 12N, metres | same |
| Duplicate IDs | none | none |
| Missing coordinates | none | none |
| Empty / invalid geometry | none | none |

The data are suitable for the question: all points are in one projected CRS in metres, so planar distances are valid at this local scale. They are not suitable for anything about real roads or real places.

Persistent working copies (GeoPackage) are saved in `data/output`: `inspection_office_working.gpkg` and `buildings_working.gpkg`; the project uses them for the analysis.

## A3. Method and checks (plan)

- **Inputs:** `inspection_office_working`, `buildings_working`.
- **Baseline:** 800 m. **Comparison:** 1,000 m.
- **Tools:** Processing Toolbox Buffer on the office point (800 m, then 1,000 m); Select by Location (buildings intersect buffer) plus a coordinate-based distance calculation, d = sqrt(dx^2 + dy^2), to classify every building.
- **Boundary rule:** distance <= threshold is *inside/on*; only distance > threshold is *outside*. A QGIS buffer is a many-sided polygon approximating a circle, so an intersection alone could misclassify a point exactly on the threshold. The distance calculation is therefore the deciding rule and the buffer is a cross-check.
- **Expected outputs:** two buffer layers, inside/on and outside layers for each threshold, a classification table, a map, a text equivalent and a decision note.
- **Why this answers the question:** each building gets one measured distance and one clear status at each threshold, and the two lists can be compared building by building.
- **Comparison plan:** a table with distance, status at 800 m and status at 1,000 m, and a "changed" column.
- **Checks:** CRS and units, geometry validity, unique IDs, input and output counts (1 office, 6 buildings; inside/on + outside = 6 at each threshold), boundary cases checked with coordinates, and map, table and note checked against each other.

**Limitation.** Straight-line distance ignores the road network and barriers.
**Privacy / responsible sharing.** These are fictional points. In a real project, building and staff locations could be sensitive; share only the minimum detail needed and avoid publishing exact locations of sensitive sites.
**Community impact.** A building left off a review list may be a community facility that then gets less attention; a list that is too long could stretch limited inspection capacity.
**Indigenous data authority (distinctions-based).** These data contain no Indigenous data. In a real project involving First Nations, Metis or Inuit lands, communities or data, each distinct Nation or community holds its own authority over its data; engagement and agreement (for example under OCAP(R) principles for First Nations) would be needed before collecting, using or sharing such data.

## A4. Initial QGIS result

Buffer tool, input `inspection_office_working`, distance 800 m, output `data/output/office_buffer_800m.gpkg`. Evidence: `documentation/evidence/part_a_initial_test.png` and `part-a-initial-test-notes.md`.

## Feedback plan

A classmate review has not been done yet. Until one is, I use the self-review in `feedback-and-review-record.md`.
