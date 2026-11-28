# Review of the draft finding

**Draft:** "At 800 metres, buildings B3, B4, B5, and B6 are outside the screening area. At 1,000 metres, only B5 and B6 remain outside. These results identify the buildings that cannot receive an inspection."

**My evidence** (straight-line distance from O1 at 510000, 5810000; rule: <= threshold is inside/on):

| ID | Distance (m) | 800 m | 1,000 m |
|---|---|---|---|
| B1 | 350 | inside/on | inside/on |
| B2 | 650 | inside/on | inside/on |
| B3 | 900 | outside | inside/on |
| B4 | 1,100 | outside | outside |
| B5 | 1,400 | outside | outside |
| B6 | 1,700 | outside | outside |

## Claim-by-claim

| Draft claim | Verdict | Evidence |
|---|---|---|
| 800 m: outside = B3, B4, B5, B6 | **Supported** (IDs and count of 4 are correct) | 900, 1,100, 1,400, 1,700 m are all > 800 |
| 1,000 m: only B5 and B6 remain outside | **Incorrect: B4 is omitted** | B4 is 1,100 m (> 1,000), so it stays outside. Correct list: **B4, B5, B6 (3 buildings)**, not 2 |
| "...identify the buildings that cannot receive an inspection" | **Goes beyond the method** | Straight-line distance shows geometry only; it does not show access, staffing, condition or whether an inspection is available |

## Corrected finding
- **800 m:** outside = B3, B4, B5, B6 (4); inside/on = B1, B2 (2).
- **1,000 m:** outside = B4, B5, B6 (3); inside/on = B1, B2, B3 (3).
- **Changed:** only **B3** (900 m): flagged at 800 m, not at 1,000 m.
- The review list is a *preliminary screening list*, not a list of buildings that cannot be inspected.

## Likely source of the draft error (inference)
The draft's 1,000 m list drops B3 correctly but also drops B4, which suggests B4 (1,100 m) was misclassified as inside, perhaps by comparing it to the wrong distance. I cannot confirm the cause; the data were not changed to fit the draft.
