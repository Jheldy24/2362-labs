# Lab 7 - Part A Proposal: Facilities near the service depot

Author: Kiara | AIDA 2362 | QGIS Desktop 3.44 LTR | Data: fictional, supplied for this lab

## A1. Decision
**Decision.** The facilities manager wants a *preliminary* list of buildings within 1,000 m (straight line) of the maintenance depot, and wants to know what changes at 1,200 m.
**Users.** The facilities manager, and colleagues who may reuse the project.
**Features.** One point is the Service depot (D2). Six points (G1-G6) are facilities such as an equipment store, an operations office and a workshop. All are fictional, in EPSG:32612 (metres).
**Scope.** One depot, six facilities, two straight-line thresholds (1,000 m baseline, 1,200 m test).
**Can establish:** which facilities are geometrically near the depot and how sensitive the list is to the threshold. **Cannot establish:** driving distance, travel time, road access, staff availability, maintenance capacity or guaranteed service coverage. The spatial result is the first screen the manager can use to decide where to look more closely.

## A2. Data load and assessment
| Item | depot.csv | facilities.csv |
|---|---|---|
| Source / authorization | Fictional, supplied for Lab 7 | same |
| CRS / units | EPSG:32612, metres | same |
| Records | 1 | 6 |
| IDs | D2 | G1-G6 |
| X / Y fields | easting / northing | easting / northing |
| Missing values / geometry concerns | none; all points valid | none |
The data are suitable for the stated question: all points share one projected CRS in metres at a local scale. They would not suit road or travel questions.

## A3. Workflow and justification
- **Inputs:** `depot_working`, `facilities_working` (saved GeoPackage copies of the CSV layers).
- **Baseline distance:** 1,000 m. **Test distance:** 1,200 m.
- **Operations:** Buffer the depot (1,000 m, then 1,200 m; separate outputs); calculate each facility's distance with the field calculator; extract facilities by expression `dist_m <= threshold`; cross-check with Extract by Location.
- **Predicate:** *intersects* with the buffer polygon (cross-check only).
- **Boundary rule:** a facility exactly at the threshold is *inside* (distance <= threshold); only greater distances are outside. The instructions do not state this rule, so it is my documented choice. A buffer is a many-sided polygon, so the calculated distance is the deciding rule and the buffer is a visual and cross-check.
- **Expected outputs:** two buffers, a distance table with status at both thresholds, selected-facility layers for 1,000 m and 1,200 m, a map, a text equivalent and a decision note.
- **Why suitable:** the buffer shows the reach of each threshold; the distance calculation classifies every facility exactly, including any on the boundary; and the two lists can be compared by ID.

## A4. Validation and responsible sharing
**Checks:** CRS and distance units (EPSG:32612, metres); geometry validity and empty geometry; unique IDs; counts (1 depot, 6 facilities; selected + not selected = 6); whether outputs make sense (buffer centred on the depot; selected IDs are the ones inside it); map, tables and note agree.
**1,200 m test:** change only the distance; keep the data, CRS, predicate and boundary rule; compare the selected IDs and counts and name the records that change.
**Privacy / responsible sharing:** fictional points; in a real project share only the minimum location detail necessary, since facility and depot locations can be sensitive.
**Community impact / interpretation:** a facility outside the list may be wrongly read as "not served" or "low priority"; a larger distance may make a list look better than the service really is.
**Indigenous data authority (distinctions-based):** these data contain none. A real project involving First Nations, Metis or Inuit lands, communities or data would need each Nation's or community's own governance and agreement before data are collected, used or shared (for example OCAP(R) for First Nations).

## A5. Initial QGIS test
See `initial-test-evidence.md`. Feedback plan: `feedback-and-review-record.md`.
