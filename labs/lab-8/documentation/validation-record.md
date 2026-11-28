# Validation record
| Check | Result |
|---|---|
| CRS / units | EPSG:32612, metres, all layers |
| Counts | 3 districts, 8 buildings |
| Validity | 3 valid polygons, 0 invalid |
| IDs | unique; no missing values |
| within | 8 rows; matched B1-B5; unmatched B6, B7, B8 |
| intersects | 10 rows; 8 distinct buildings; B6 and B7 twice; B8 unmatched |
| Boundary cases | B6 lies on the D1/D2 border (x = 521000); B7 on the D1/D3 border (y = 5810000); both touch two districts |
| Outside | B8 is outside all districts |
| QGIS vs Python | identical pairs for both predicates |
| Map vs tables | agree |
