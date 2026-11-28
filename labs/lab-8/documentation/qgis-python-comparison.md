# QGIS vs Python pair comparison (by building ID)
Script: `python/compare_qgis_python.py`; table: `data/output/qgis_python_pair_comparison.csv`.

| Check | QGIS | Python | Match |
|---|---|---|---|
| within rows | 8 | 8 | yes |
| within pairs | B1-D1, B2-D1, B3-D2, B4-D3, B5-D3, B6/B7/B8 unmatched | same | yes |
| intersects rows | 10 | 10 | yes |
| intersects pairs | adds B6-D1, B6-D2, B7-D1, B7-D3; B8 unmatched | same | yes |
| distinct buildings | 8 | 8 | yes |
| multiple matches | B6, B7 | B6, B7 | yes |

No differences found. A mismatch would be explained by predicate choice, boundary handling, or a CRS mismatch.
