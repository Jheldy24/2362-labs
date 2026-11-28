# Decision note: facilities near the service depot

**To:** Facilities Manager | **From:** Kiara | **Data:** fictional, supplied for Lab 7 | **Method:** straight-line distance from the depot, EPSG:32612 (metres)

## 1. Recommendation
Use the **1,000 m** result (G1, G2, G3) as the baseline preliminary review list and treat the **1,200 m** result (adds G4 and G6) as a sensitivity check. Before treating any facility as "near" or "far" for planning, confirm road routes and operating conditions. G5 (1,500 m) is outside both thresholds.

## 2. Evidence
Distances from D2: G1 400 m, G2 800 m, G3 1,000 m, G6 1,082 m, G4 1,100 m, G5 1,500 m. Facilities with distance <= 1,000 m are selected. See the map, `results-text-equivalent.md` and `validation-record.md`.

## 3. Changed-distance test
Only the distance changed (1,000 to 1,200 m). The list grows from 3 facilities to 5: **G4 and G6 are added**; G1, G2, G3 stay; G5 stays outside. Facilities G4 and G6 did not move; the threshold did.

## 4. Uncertainty and limitations
- G3 is exactly on the 1,000 m boundary and is included only because of the stated rule (<=). With a strict "less than" rule it would drop out. The result for G3 therefore depends on a rule choice.
- The thresholds are exercise assumptions. Straight-line distance is not driving distance, travel time, road access, staff availability, maintenance capacity or guaranteed service coverage.

## 5. Privacy and community considerations
These locations are fictional. In a real project, share only the minimum location detail needed. A facility outside the list should not be read as unimportant or unserved, and a wider threshold should not be read as better service.

## 6. Indigenous data authority
These data contain none. A real project involving First Nations, Metis or Inuit lands, communities or data would need each community's own governance and agreement before data are collected, used or shared.

## 7. Conditions for using the result
Use it only as a first screen to decide where to look more closely; state the boundary rule; keep the map's fictional-data and straight-line notes with any copy.

## 8. Evidence that could change the recommendation
Road-network distance and travel time; staff and maintenance capacity; facility use and condition; consultation with the people who use or maintain the sites.
