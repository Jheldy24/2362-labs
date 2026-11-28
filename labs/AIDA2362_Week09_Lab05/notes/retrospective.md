# Retrospective

- **One thing that worked:** The weight reconciliation matched exactly at both thresholds (covered + uncovered = 465: 300 + 165 at 900 m and 380 + 85 at 1,200 m), and the feature counts summed to 8 demand sites in both runs. That gave me confidence the overlays were correct.

- **One problem encountered and how I resolved it:** The candidate overlay repeated some demand IDs (D03 with C01 and C04; D08 with C03 and C04), which first looked like a data error. I resolved it by checking that each repeated row matched a different `candidate_id`, confirming the table's grain is one candidate-demand pair, so the repeats are legitimate alternatives rather than duplicated rows (duplicated (demand_id, candidate_id) pairs: none).

- **One improvement with better data or more time:** Use network (road) walking distance instead of straight-line buffers, since the buffer overstates real coverage by ignoring streets, barriers, and access points.
