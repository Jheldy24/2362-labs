# Decision note: corrected preliminary review list

**To:** Inspection Coordinator | **From:** Kiara | **Data:** fictional, supplied for Lab 10 | **Method:** straight-line distance from the office, EPSG:32612 (metres)

## Recommendation in brief
Use the **800 m** list as the working preliminary review list: **B3, B4, B5, B6** (4 buildings). At 1,000 m the list is **B4, B5, B6** (3); only B3 drops off. Correct the draft: it omits B4 at 1,000 m and overstates what the result shows. Before changing any inspection arrangement, check real travel routes, access and building information for these buildings, starting with B3 because it is the only one that depends on the threshold.

## 1. Which draft claims are supported?
The 800 m claim (B3, B4, B5, B6) is **supported**: their distances are 900, 1,100, 1,400 and 1,700 m, all greater than 800. The 1,000 m claim ("only B5 and B6") is **incorrect**: B4 is 1,100 m away, so it is still outside; the correct list is B4, B5, B6. The statement that these are "buildings that cannot receive an inspection" is **not supported**: distance does not show access, staffing or availability. (Details in `draft-review-note.md`.)

## 2. What changes when the threshold increases?
Only **B3 (900 m)** changes: outside at 800 m, inside/on at 1,000 m, because 900 is greater than 800 but not greater than 1,000. The list falls from 4 buildings to 3. B3 has not moved; the cut-off has. Excluding B3 shortens the review, but a building that stops being flagged has not been shown to be adequately served.

## 3. What can the coordinator conclude?
That four buildings are more than 800 m from the office and three are more than 1,000 m, in a straight line. Not that any building lacks inspection coverage: whether an inspection can be provided depends on routes, staffing, scheduling and building factors that this analysis does not contain. I recommend using the 800 m list as the broader first screen (it keeps B3 visible) and treating the 1,000 m list as a narrower alternative if capacity is tight. Neither threshold is automatically correct; both are exercise assumptions. The broader list costs more review effort; the narrower list risks missing a building such as B3 on a cut-off alone.

## 4. How dependable is the evidence?
- **Specific check:** I calculated every distance from the coordinates (for example B4: dy = -1,100, d = 1,100 m) and compared them with the buffer intersections; the two agree for all six buildings at both thresholds.
- **Boundary check:** no building lies exactly on a threshold. The nearest are B3 and B4, each 100 m from a threshold. A buffer is a 20-sided polygon whose edge lies at most about 10-12 m inside the true circle, so its approximation cannot change any result here.
- **CRS/coordinates:** all layers use EPSG:32612 in metres; a coordinate error would need to exceed about 100 m to change a classification, and no such error was found.
- IDs unique, no missing or invalid geometry, counts add to 6 at both thresholds (`validation-record.md`).

## 5. What evidence is missing?
1. **Road distance and access.** A building 900 m away in a straight line may be a short drive or a long detour; this could reorder which buildings need attention. Road-network data and local knowledge would help.
2. **Building and operational information.** There is no building condition, use, risk, staffing or inspection history, so the list cannot show which buildings need an inspection. Facility records and inspector input would help.
3. **Privacy and community.** These points are fictional. In a real project, share only minimal location detail, and recognize that dropping a building from a list may reduce attention to the community that uses it.
4. **Indigenous data authority.** These data contain none. A real project involving First Nations, Metis or Inuit communities, lands or data would need each community's governance and agreement before data are collected, used or shared.

## Evidence
`data/output/comparison_800_vs_1000.csv`, `documentation/validation-record.md`, `documentation/results-text-equivalent.md`, `documentation/draft-review-note.md`, `maps/lab10_screening_map.pdf`.
