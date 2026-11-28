# Decision record - Lab 5

## Decision question
Which eligible candidate site (C01, C02, C03) should the fictional organization investigate first for an additional emergency-equipment cabinet, based on added synthetic demand weight inside a straight-line coverage rule? C04 is ineligible.

## Data and method
- Layers: demand_sites (8), existing_equipment (3), candidate_sites (4); synthetic CSV points.
- CRS / units: EPSG:26912 NAD83 / UTM 12N; metres. Project CRS the same.
- Buffer distances: 900 m (starting rule); 1,200 m (controlled sensitivity test, only the distance changed).
- Tools: Buffer (existing: dissolved; candidates: not dissolved), Intersection, Difference.
- Formula: weighted coverage (%) = covered demand weight / total demand weight x 100. Total weight = 465.

## Results
### Baseline (existing cabinets only)
| Distance | Covered IDs | Covered weight | Uncovered IDs | Uncovered weight | Coverage |
|---|---|---|---|---|---|
| 900 m | D01, D02, D04, D06, D07 | 300 | D03, D05, D08 | 165 | 64.5% |
| 1,200 m | D01, D02, D04, D05, D06, D07 | 380 | D03, D08 | 85 | 81.7% |

### Candidates at 900 m (choose one; gains are alternatives, not additive)
| Candidate | Eligibility | Newly covered demand IDs | New weight (marginal gain) | Resulting coverage | Remaining uncovered (weight) |
|---|---|---|---|---|---|
| C01 Recreation Annex | ELIGIBLE | D03 | 45 | 74.2% | D05, D08 (120) |
| C02 South Service Annex | ELIGIBLE | D05 | 80 | 81.7% | D03, D08 (85) |
| C03 Hilltop Library Annex | ELIGIBLE | D08 | 40 | 73.1% | D03, D05 (125) |
| C04 Private Storage Yard | INELIGIBLE | D03, D08 | 85 | 82.8% | D05 (80) |

### Candidates at 1,200 m
| Candidate | Eligibility | Newly covered demand IDs | New weight (marginal gain) | Resulting coverage | Remaining uncovered (weight) |
|---|---|---|---|---|---|
| C01 Recreation Annex | ELIGIBLE | D03 | 45 | 91.4% | D08 (40) |
| C02 South Service Annex | ELIGIBLE | none | 0 | 81.7% | D03, D08 (85) |
| C03 Hilltop Library Annex | ELIGIBLE | D08 | 40 | 90.3% | D03 (45) |
| C04 Private Storage Yard | INELIGIBLE | D03, D08 | 85 | 100.0% | none (0) |

### Comparison table
| Distance | Current covered weight | Current coverage | Candidate | Marginal gain | Resulting coverage | Eligibility | Preferred eligible candidate |
|---|---|---|---|---|---|---|---|
| 900 m | 300 | 64.5% | C01 | 45 | 74.2% | ELIGIBLE | C02 (gain 80) |
| 900 m | 300 | 64.5% | C02 | 80 | 81.7% | ELIGIBLE | C02 (gain 80) |
| 900 m | 300 | 64.5% | C03 | 40 | 73.1% | ELIGIBLE | C02 (gain 80) |
| 900 m | 300 | 64.5% | C04 | 85 | 82.8% | INELIGIBLE | C02 (gain 80) |
| 1200 m | 380 | 81.7% | C01 | 45 | 91.4% | ELIGIBLE | C01 (gain 45) |
| 1200 m | 380 | 81.7% | C02 | 0 | 81.7% | ELIGIBLE | C01 (gain 45) |
| 1200 m | 380 | 81.7% | C03 | 40 | 90.3% | ELIGIBLE | C01 (gain 45) |
| 1200 m | 380 | 81.7% | C04 | 85 | 100.0% | INELIGIBLE | C01 (gain 45) |

Does the preferred eligible candidate change? **Yes: C02 at 900 m, C01 at 1,200 m.**

### Service-zone comparison, existing 900 m coverage
| Service zone | Total weight | Covered | Uncovered | Weighted coverage rate |
|---|---|---|---|---|
| Central | 70 | 70 | 0 | 100.0% |
| East | 120 | 120 | 0 | 100.0% |
| North | 85 | 0 | 85 | 0.0% |
| South | 80 | 0 | 80 | 0.0% |
| West | 110 | 110 | 0 | 100.0% |

At 1,200 m the South zone becomes 100% covered (D05 enters coverage); North stays at 0%.

### Effect of changing the distance
Moving from 900 m to 1,200 m changed the classification of one demand site: D05 South Clinic (weight 80) moved from uncovered to covered. Existing coverage rose from 64.5% to 81.7%. This also changed the candidate comparison: C02, the largest eligible gain at 900 m (80), adds nothing at 1,200 m because D05 is already covered, while C01 (45, D03) becomes the largest eligible gain. D03 is only about 1,216 m from E02, so it sits just outside the 1,200 m rule. The result is sensitive to the threshold; neither distance was tuned for a preferred outcome.

## Recommendation
Under the stated 900 m rule, the evidence supports investigating **C02 South Service Annex** first (+80 weight, coverage 64.5% -> 81.7%), but the ranking is **not stable**: at 1,200 m it would be C01 Recreation Annex (+45, to 91.4%) and C02 would add no coverage. The proportionate next step is therefore a field and stakeholder review of C02 and C01 (and C03 as the remaining eligible option), not selecting a site. C04 Private Storage Yard reports the largest numerical gain at both distances but is INELIGIBLE (site not available) and is excluded. The North zone (D03, D08) has no existing coverage at either distance and deserves attention whichever site is reviewed. No candidate is described as the correct site.

## Limitations
Straight-line distance; synthetic data and weights (not people or risk); 8 demand points only; no routes, barriers, winter conditions, site hours, access control or maintenance; one cabinet added at a time; results are sensitive to the distance threshold. See `notes/limitations.md`.

## Next verification step
Before any real decision: replace the exercise distance with a justified service standard, test walking-route access, confirm site availability, hours and accessibility for C01-C03, and engage community members and relevant authorities (including Indigenous governments and communities where applicable) to validate demand and need.
