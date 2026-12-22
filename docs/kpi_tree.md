# KPI tree

| Level / metric | Formula and current value | Owner | How it moves or can be harmed |
|---|---|---|---|
| North Star: on-time delivery rate | `mean(on_time) × 100` = **77.9025%** (`outputs/part_a_results.txt`) | Regional delivery operations | Raise the share delivered in 10 minutes or less. |
| Evening peak share | `evening_peak_orders / rows_clean` = 2757 / 8734 = **31.5660%** | Workforce planning | Better capacity in this high-load window can improve the North Star. |
| Fruits and vegetables share | `fruits_veg_orders / rows_clean` = 1891 / 8734 = **21.6533%** | Category operations | More efficient picking reduces category-related delay. |
| Mean delivery time | `mean_delivery_min` = **8.7362 minutes** | Last-mile operations | Lower travel and queue time should increase on-time share. |
| Strict on-time rate (guardrail) | `on_time_pct_strict` = **65.0905%** | SLA governance | A campaign that barely moves orders under the inclusive boundary may leave strict performance weak. |
| Median delivery time (guardrail) | `median_delivery_min` = **9.0000 minutes** | Last-mile operations | Improving only a small tail can leave the typical order unchanged. |
| Blank delivery share (guardrail) | `blank_delivery_min / rows_after_dedupe` = 266 / 9000 = **2.9556%** | Data operations | Missing outcomes can make reported performance look better if they are selectively excluded. |

This is a **descriptive** tree of current performance; Part C adds a predictive regression and estimated intervention sizes, with causal limits stated separately.
