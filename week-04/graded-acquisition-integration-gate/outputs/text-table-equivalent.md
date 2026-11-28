# Facility-to-service-zone result

## Claim

For the supplied fictional snapshot, each of the five facility points matches
exactly one service zone. The `within` and `intersects` predicates produced
the same five assignments. This is a course-only integration check, not
evidence for a live operational decision.

## Assignments

| Facility ID | Facility type | Service zone |
|---|---|---|
| FAC-001 | education | North service zone |
| FAC-002 | operations | North service zone |
| FAC-003 | community | East service zone |
| FAC-004 | warehouse | South service zone |
| FAC-005 | office | South service zone |

There are two facilities in the North service zone, one in the East service
zone, and two in the South service zone. Both predicates returned five
facilities; no IDs changed zones. See
`outputs/changed-variable-comparison.csv`.

## Method and limits

QGIS Processing **Join attributes by location** used `facilities` as the
input, `service_zones` as the join layer, and a one-to-one first-match
method. The baseline predicate was `within`; the comparison changed only the
predicate to `intersects`. The storage coordinates are EPSG:4326. No metric
distance or area was calculated.

The source points and polygons are synthetic. The legacy access-path source
remains quarantined, and the service-zone source still needs a
source-specific inventory record.

## Map

The matching map is `outputs/facility-zone-map.pdf`. It shows the three zones
(North and East side by side at the top, South below), with FAC-001 and
FAC-002 in the North zone, FAC-003 in the East zone and FAC-004 and FAC-005 in
the South zone. Shapes and patterns, not colour alone, identify facility types
and zones. Coordinates are EPSG:4326 (degrees); the scale bar is approximate.
