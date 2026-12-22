# Part B findings

The three worst eligible cells are **Andheri | Evening (8.2627%)**, **Koramangala | Evening (30.5785%)**, and **Whitefield | Lunch (51.4986%)**. The fourth cell, Powai | Evening, is 70.1717%, which is 61.9090 percentage points above the worst cell (70.1717 − 8.2627).

Evening is the lowest band at 54.2256%, Fruits & Vegetables is the lowest category at 62.8239%, and Andheri is the lowest cluster at 64.9351%. Cluster averages hide the hour interaction: Andheri's evening cell is much worse than its cluster-wide average.

The inclusive definition is `delivery_min <= 10`; the strict rate is 65.0905%, versus 77.9025% inclusive. The exact-ten-minute boundary changes classification, so every report must state which definition it uses.

For Test 1, H0 is that the non-bottleneck mean is at least the bottleneck mean; H1 is that it is lower. At alpha = 0.05, p = 0.0000, so reject H0; means are 8.1374 and 12.0907 minutes. A Type I error would wrongly tell operations that the selected bottleneck orders are slower when they are not. The p-value overstates evidence because the three cells were selected for looking worst, so this comparison is not an independent coin-toss test.

For Test 2, p = 0.2697 and we fail to reject H0 at alpha = 0.05. This is not proof Thane and Powai are equal; a Type II error would miss a real faster-Thane difference. Cells show where the promise breaks, not why: category mix or order load may be lurking variables, and these associations do not establish causation.
