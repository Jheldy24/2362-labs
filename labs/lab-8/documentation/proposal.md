# Lab 8 - Proposal: Which inspection district does each building belong to?

Author: Kiara | AIDA 2362 | QGIS 3.44 LTR + Python/GeoPandas | Data: fictional

## Decision
An inspection coordinator needs a first list assigning each of 8 buildings (B1-B8) to one of 3 inspection districts (D1 Northwest, D2 Northeast, D3 South), and a list of buildings that need manual review.
**Can establish:** which district polygon contains or touches each building. **Cannot establish:** workload, travel time, staffing, building condition, or who owns a boundary building.

## Data
`buildings.csv` (8 points) and `inspection_districts.csv` (3 WKT polygons), EPSG:32612, metres, fictional. No missing values; IDs unique; 3 polygons valid.

## Workflow
1. Load CSVs, save working copies, check validity.
2. Join by location, **within** (building inside a district, boundary excluded), one-to-many, keep unmatched.
3. Join by location, **intersects** (inside or touching), one-to-many, keep unmatched.
4. Compare row counts and building IDs; classify each building; extract those needing review.
5. Repeat both joins in Python (GeoPandas `sjoin`, how="left") and compare pairs.
6. Map, text equivalent, decision note.
Why both predicates: *within* misses buildings exactly on a border; *intersects* returns a building once for each district it touches, which inflates row counts. The difference is the review signal.

## Validation and responsible sharing
Checks: CRS/units; polygon validity; counts (8 buildings; distinct IDs preserved); unmatched and multiple matches named; QGIS vs Python pairs. Privacy: fictional; real building locations need minimum detail. Community impact: a building left unassigned must not be read as "not inspected" or "low priority". Indigenous data authority: none here; a real project involving First Nations, Metis or Inuit lands or data requires the community's own governance and agreement (e.g. OCAP(R)).
