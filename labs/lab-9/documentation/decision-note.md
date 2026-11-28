# Decision note: preliminary inspection review list

**To:** Inspection Coordinator | **From:** Kiara | **Data:** fictional, supplied for Lab 9 | **Method:** straight-line distance from the office, EPSG:32612 (metres)

## Recommendation in brief
Use the **800 m** list (B4, B5, B6) as the working preliminary review list, and treat the **1,000 m** result (only B6) as a comparison, not a replacement. Before changing any inspection arrangement, check real travel routes and building information for B4, B5 and B6.

## 1. What does the baseline show?
At 800 m, three of the six buildings are outside: **B4 Equipment Store (900 m), B5 Recreation Building (1,000 m) and B6 Remote Workshop (1,400 m)**. B1 (300 m), B2 (700 m) and B3 (800 m, exactly on the threshold, so inside/on) are not flagged. This tells the coordinator which buildings are geometrically farthest from the office. It is a *preliminary review list*, not a confirmed service problem: nothing here shows that any building is poorly served (see table in `results-text-equivalent.md`).

## 2. What changes at 1,000 m?
The list shrinks from 3 buildings to 1. **B4 (900 m)** and **B5 (1,000 m)** are no longer flagged: B4 because 900 < 1,000, and B5 because its distance equals the threshold and the boundary rule treats equal distance as inside/on. **B6 (1,400 m)** remains outside. The change makes the list shorter, but B4 and B5 have not become closer to the office; only the cut-off moved. A building that stops being flagged has not been shown to be adequately served.

## 3. Which approach do I recommend?
I recommend starting with the **800 m** screening because it keeps B4 and B5 visible while the coordinator checks them; the cost is a longer list (3 buildings, half of the six). The 1,000 m threshold gives a narrower list (B6 only), which saves effort but could drop B4 and B5 because of a cut-off that is itself an exercise assumption. The larger threshold is not automatically better. The evidence supports "B6 is far under both rules; B4 and B5 depend on the threshold chosen". It does not establish service eligibility; distance alone cannot.

## 4. How reliable is the result?
- **Boundary check:** B3 is at exactly 800 m (dx = -800, dy = 0) and is inside/on. B5 is at exactly 1,000 m and is inside/on at 1,000 m but outside at 800 m. I computed distances from the coordinates and also checked them against the buffer intersection; the two agree for all six buildings at both thresholds.
- **Why that matters:** a buffer is a polygon of straight segments approximating a circle, so a point exactly on the threshold could be misclassified if it fell between vertices. Using the coordinate distance as the deciding rule removes that risk.
- **Other checks:** 1 office and 6 buildings, unique IDs, no missing coordinates, no empty or invalid geometry; inside/on + outside = 6 at both thresholds (see `validation-record.md`).
- **Remaining uncertainty:** an error of even a few metres in a coordinate could flip B3 or B5, because both sit exactly on a threshold.

## 5. What remains unknown?
1. **Road distance and access.** Straight-line distance ignores roads, barriers and travel time. B4 could be a short drive or a long detour; this could reverse which buildings deserve review. Road-network data and local knowledge would help.
2. **Building and operational information.** The data give no building condition, use, risk, staffing or inspection history, so the list cannot tell which buildings *need* inspection. Facility records and the inspectors' views would help.
3. **Privacy and community impact.** These points are fictional. In a real project, exact locations of community buildings and any information about who uses them should be shared minimally. A building dropped from a review list may serve a community that then gets less attention.
4. **Indigenous data authority.** These data contain no Indigenous data. If a real project involved First Nations, Metis or Inuit communities, lands or data, each distinct Nation or community would hold authority over its own data; its governance, and agreement, would need to be sought before collecting, using or sharing them.

## Evidence
`data/output/comparison_800_vs_1000.csv`, `documentation/validation-record.md`, `documentation/results-text-equivalent.md`, `maps/lab9_screening_map.pdf`.
