# Text equivalent of maps/lab05_final_coverage_map.pdf

**Title:** Lab 5 final map - emergency-equipment coverage and candidate sites. **SYNTHETIC DATA** (fictional locations and weights).
**CRS / units:** EPSG:26912 NAD83 / UTM zone 12N, metres. **Coverage rule:** 900 m straight-line distance from an existing cabinet (exercise assumption).
**Layout:** the study area runs about 5.7 km east-west by 1.9 km north-south. Three existing cabinets are spread west, centre and east. Each has a circular coverage area.

### Existing cabinets
| ID | Name | Easting | Northing |
|---|---|---|---|
| E01 | West Public Cabinet | 370100 | 5800000 |
| E02 | Central Public Cabinet | 373200 | 5800200 |
| E03 | East Public Cabinet | 375700 | 5800700 |

### Demand sites (symbol: black dot = covered; red circle with X = uncovered)
| ID | Name | Zone | Weight | Status at 900 m |
|---|---|---|---|---|
| D01 | West Transit Hub | West | 60 | Covered |
| D02 | North Library | West | 50 | Covered |
| D03 | Riverside Recreation Centre | North | 45 | UNCOVERED |
| D04 | Central Community Hall | Central | 70 | Covered |
| D05 | South Clinic | South | 80 | UNCOVERED |
| D06 | East Library | East | 55 | Covered |
| D07 | East Transit Terminal | East | 65 | Covered |
| D08 | Hilltop Seniors Centre | North | 40 | UNCOVERED |

### Candidate sites (symbol: green open diamond = eligible; purple plus = ineligible)
| ID | Name | Eligibility | Easting | Northing | New coverage at 900 m |
|---|---|---|---|---|---|
| C01 | Recreation Annex | ELIGIBLE | 372000 | 5800000 | D03 (+45) |
| C02 | South Service Annex | ELIGIBLE | 373800 | 5799400 | D05 (+80) |
| C03 | Hilltop Library Annex | ELIGIBLE | 372100 | 5801300 | D08 (+40) |
| C04 | Private Storage Yard | INELIGIBLE | 372600 | 5800650 | D03, D08 (+85) |

### Pattern
The three uncovered demand sites are D03 (45), D05 (80) and D08 (40), total weight 165, i.e. 35.5% of the 465 total. D03 and D08 are in the North zone, between the west and central cabinets; D05 is in the South zone, south-east of the central cabinet. The West, Central and East zones are fully covered. Current weighted coverage is 300/465 = 64.5%.
C01 and C02 sit exactly on D03 and D05; C03 sits exactly on D08. C04 (ineligible) lies between D03 and D08 and would reach both, but it must not be recommended.

### Major limitation
Distance is straight-line only and the data and weights are synthetic; the map says nothing about real walking access, barriers, winter conditions, hours or equipment condition.
