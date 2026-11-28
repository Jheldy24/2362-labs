# Part A checkpoint - AIDA 2362 Lab 5

## A1. Decision question
Using straight-line distance in QGIS (EPSG:26912, metres), which of the three eligible candidate sites (C01 Recreation Annex, C02 South Service Annex, C03 Hilltop Library Annex) would bring the largest additional synthetic demand weight inside the starting 900 m coverage rule of the three existing cabinets (E01-E03), given that the 8 demand sites (D01-D08) are compared by `demand_weight`? Ineligible candidate C04 is mapped but excluded from any recommendation.

## A2. Source inventory
| File | Records | One record represents | Geometry after import | CRS | Units | Fields used | Important limitations |
|---|---|---|---|---|---|---|---|
| demand_sites.csv | 8 | One synthetic public-service demand location | Point | EPSG:26912 NAD83 / UTM 12N | metres | demand_id, site_name, service_zone, demand_weight, x, y | Synthetic; `demand_weight` is a planning weight, not people or incidents |
| existing_equipment.csv | 3 | One synthetic existing emergency-equipment cabinet | Point | EPSG:26912 | metres | equipment_id, equipment_name, x, y | Synthetic; no information on access hours, condition or maintenance |
| candidate_sites.csv | 4 | One possible host site | Point | EPSG:26912 | metres | candidate_id, candidate_name, eligibility_status, constraint_note, x, y | Synthetic; C04 is INELIGIBLE; constraints are one-line notes only |

## A3. Import
Each CSV was added with Layer > Add Layer > Add Delimited Text Layer, X field = x, Y field = y, geometry CRS EPSG:26912, and renamed `demand_sites`, `existing_equipment`, `candidate_sites`. Project saved as `project/lab05_working.qgz` (relative paths).

## A4. Input checks
| Check | demand_sites | existing_equipment | candidate_sites |
|---|---|---|---|
| Feature count | 8 | 3 | 4 |
| IDs present and unique | Yes (D01-D08) | Yes (E01-E03) | Yes (C01-C04) |
| Blank required values | None | None | None |
| Blank / invalid coordinates | None | None | None |
| Empty / invalid geometry | None | None | None |
| CRS / units | EPSG:26912 / metres | EPSG:26912 / metres | EPSG:26912 / metres |

- Same study area: yes. All points fall within Easting 370,000-375,700 and Northing 5,799,400-5,801,300 (about 5.7 km by 1.9 km).
- Suitable scale: a small, local, teaching-level coverage exercise. The points are synthetic and do **not** identify real facilities, and they do not support any region-wide service guarantee.
- Weights: 40-80, all positive integers; total demand weight = 465.

## A5. Current 900 m coverage
Buffer, input `existing_equipment`, distance 900, **Dissolve result checked**, saved as `outputs/current_coverage_900m.gpkg`, layer renamed `current_coverage_900m` (3 inputs -> 1 dissolved polygon).

**Why dissolve:** the question is "Is a demand site covered by at least one existing cabinet?" - a yes/no per site. Dissolving merges the three buffers into one coverage polygon, so a site inside any buffer (or inside an overlap) is simply "inside coverage" and is counted once. Without dissolving, a site in two overlapping buffers would appear twice in the overlay and its weight could be double counted. (Here no buffers actually overlap, but the method must not depend on that.)

## A6. Covered demand (Intersection: demand_sites x current_coverage_900m)
- Output: `outputs/current_covered_demand_900m.gpkg`, **5 features**
- Covered IDs: **D01, D02, D04, D06, D07**
- Covered weight: D01 60 + D02 50 + D04 70 + D06 55 + D07 65 = **300**
- Duplicate demand IDs: none. Because the coverage layer is dissolved into one polygon, each demand point can intersect only one overlay feature.
- Note: the dissolved layer keeps the attributes of its first feature (E01), so the `equipment_id` column in this output does not say which cabinet actually covers a site. Do not read it that way.

## A7. Uncovered demand (Difference: demand_sites - current_coverage_900m)
- Output: `outputs/uncovered_demand_900m.gpkg`, **3 features**
- Uncovered IDs: **D03, D05, D08**
- Uncovered weight: D03 45 + D05 80 + D08 40 = **165**
- Reconciliation: 300 + 165 = 465 = total weight 465. OK. Feature counts: 5 + 3 = 8 demand sites. OK.

## A8. Weighted coverage
Weighted coverage (%) = covered weight / total weight x 100 = 300 / 465 x 100 = **64.5%**

In this exercise, 64.5% of the total synthetic planning weight sits at demand sites within 900 m straight-line distance of an existing cabinet. The weight is a supplied planning-priority weight, not a number of people, incidents or service requests, so the percentage describes the exercise data only.

## A9. First map
`maps/part_a_checkpoint_map.pdf` shows existing cabinets (blue triangles), the dissolved 900 m coverage (blue hatched area), covered demand (black dots), uncovered demand (red circles with an X), eligible candidates (green open diamonds), and ineligible C04 (purple plus). Symbols and a legend are used so colour is not the only cue; the synthetic-data note, source and assumption note are on the page.

## A10. Plan for the Part B changed-variable test
Change **only** the buffer distance, 900 m -> 1,200 m. Keep unchanged: input data, CRS (EPSG:26912), eligibility, weights, tools (Buffer, Intersection, Difference), and the coverage formula. Rerun current coverage, covered/uncovered and candidate comparison, save outputs with `1200m` in the filename, and compare covered weight, coverage rate, candidate gains and whether the preferred eligible candidate changes. Both distances are stated in advance; no other distance will be tried.

## Peer-review response plan
Ask one peer to answer the five assignment questions about my map, validation log and decision record. For each comment I will record the feedback, my response (accept / revise / reject), the evidence or reason, and any change made, in `notes/peer_review_response.md`. I will not copy another student's work; I remain responsible for my own checks and conclusion.
