# Blinkit delivery SLA diagnostic (synthetic data)

This repository analyzes only the synthetic orders created by `generate_data.py`; it does not describe Blinkit's real operations.

## Run from the repository root

```powershell
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

Install dependencies with `python -m pip install -r requirements.txt`. I led the project work and made the analysis and documentation decisions; AI assistance contributed about 70% through coding and drafting support, while I contributed about 30% through direction, review, and project decisions. I ran the scripts and checked the outputs against the brief.

## Data fingerprint

```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Cleaning rationale

- Exact duplicate rows are dropped because they repeat an already represented order and would overweight its contribution.
- Defect counts are taken after deduplication so each remaining record contributes once.
- Cluster and category spellings are standardized because case, whitespace, and equivalent words should not split operational groups.
- Delivery times above 90 and distances above 10 km are replaced by the median of valid values because the planted errors are implausible and a median is resistant to extreme values.
- The replacement medians (9.0000 minutes and 1.8000 km) are calculated on the deduplicated table before either column is changed.
- Blank delivery times are dropped because no defensible SLA outcome can be inferred for them.
- The SLA uses `delivery_min <= 10`, so an order exactly at ten minutes meets the promise.
- The four time bands make hour-of-day patterns readable while retaining the original hour for traceability.

Detailed outputs are in `outputs/`; Parts A–C explanations are in `docs/`.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── generate_data.py
├── helpers.py
├── code/
│   ├── part_a.py
│   ├── part_b.py
│   └── part_c.py
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_results.txt
│   ├── part_c_results.txt
│   ├── part_b_cell_table.csv
│   ├── part_b_band_table.csv
│   ├── part_b_category_table.csv
│   ├── part_b_cluster_table.csv
│   ├── part_c_regression.csv
│   └── part_c_residual_by_cluster.csv
├── docs/
│   ├── kpi_tree.md
│   ├── data_dictionary.md
│   ├── part_b_findings.md
│   ├── part_c_findings.md
│   ├── chart_spec.md
│   ├── executive_memo.md
│   └── Project walkthrough.docx
└── agent/
    ├── agent_spec.md
    ├── grounding_pack.md
    ├── baseline_run.md
    ├── run_1.md
    └── verification_log.md
```
