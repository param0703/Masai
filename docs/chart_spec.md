# Chart specification

## 1. On-time rate by cluster and time band

- **Question:** Which cluster-and-time combinations have the weakest on-time rate?
- **Chart and rule:** Horizontal ranked bar chart; comparison across discrete cells.
- **Axes:** Y = `cell` (cluster and time band); X = on-time orders, percent.
- **Baseline:** Zero. Starting at zero keeps differences in bar length honest; a truncated baseline would exaggerate them (lie factor above 1).
- **Colour:** One colour-blind-friendly blue hue for all cells, with darker saturation for lower on-time rates; no rainbow. Label values directly.
- **Values (`outputs/part_b_cell_table.csv`, selected lowest cells):**

| Cell | Orders | On-time rate (%) | Mean delivery (minutes) |
|---|---:|---:|---:|
| Andheri \| Evening | 472 | 8.2627 | 13.6377 |
| Koramangala \| Evening | 484 | 30.5785 | 11.8079 |
| Whitefield \| Lunch | 367 | 51.4986 | 10.4741 |
| Powai \| Evening | 466 | 70.1717 | 9.4871 |

## 2. Estimated minutes saved by candidate fix

- **Question:** How do the three modeled interventions compare in total estimated minutes saved?
- **Chart and rule:** Horizontal bar chart; comparison of three quantities.
- **Axes:** Y = intervention; X = estimated minutes saved over four weeks, minutes.
- **Baseline:** Zero, because bar length represents a quantity and a nonzero baseline would inflate perceived differences (lie factor above 1).
- **Colour:** A colour-blind-friendly sequential blue palette with saturation ordered by savings; no rainbow. Show that these are estimates in each label.
- **Values (`outputs/part_c_results.txt`):**

| Fix | Estimated minutes saved |
|---|---:|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## 3. Mean model residual by cluster

- **Question:** Which clusters remain slower or faster than the final model predicts?
- **Chart and rule:** Diverging horizontal bar chart; comparison of signed residuals around a meaningful zero.
- **Axes:** Y = cluster; X = mean residual, minutes (`actual − predicted`).
- **Baseline:** Zero is the no-error reference. The bars must extend left and right from zero; show the +0.5-minute investigation threshold as a reference line. Do not truncate the numeric scale because that would exaggerate differences (lie factor above 1).
- **Colour:** Colour-blind-friendly blue for negative residuals and orange for positive residuals, with saturation increasing by absolute magnitude; no rainbow.
- **Values (`outputs/part_c_residual_by_cluster.csv`):**

| Cluster | Mean residual (minutes) |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

## Dashboard arrangement

Use a tiled layout: the cell comparison across the top, candidate-fix savings below left, and residual-by-cluster below right. The cell chart should act as a filter for both lower charts so a reader can select a cluster or time band and inspect the related decision context. Provide a cluster filter and a time-band filter; default to all values and make it clear that the fix totals are model estimates, not causal effects.
