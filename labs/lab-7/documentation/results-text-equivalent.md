# Text / table equivalent of the map

All distances are **straight-line** (planar) distances in metres, EPSG:32612, from depot D2 (510000, 5805000). Data are fictional.
**Boundary rule:** distance equal to the threshold is inside; only a greater distance is outside.

| ID | Facility | Distance (m) | Within 1,000 m | Within 1,200 m | Changes? |
|---|---|---|---|---|---|
| G1 | Equipment store | 400 | yes | yes | no |
| G2 | Operations office | 800 | yes | yes | no |
| G3 | Training centre | 1,000 | yes (on threshold) | yes | no |
| G6 | Workshop | 1,081.7 | no | yes | **yes** |
| G4 | Supply building | 1,100 | no | yes | **yes** |
| G5 | Vehicle shed | 1,500 | no | no | no |

- **1,000 m result:** G1, G2, G3 (3 facilities).
- **1,200 m result:** G1, G2, G3, G4, G6 (5 facilities).
- **Records that change:** G4 and G6 (added at 1,200 m). G5 is outside both.
- **Map:** the depot (star) at the centre; the 1,000 m buffer (hatched), the 1,200 m buffer (dashed line); G1, G2, G3 are circles inside the hatched area (G3 on its western edge); G6 (north-east) and G4 (east) are diamonds between the two buffers; G5 (far south) is an X outside both.
- **Distance type:** straight-line, not driving distance.
