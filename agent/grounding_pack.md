# Grounding pack

## Grounding data

1. The raw dataset has 9,060 rows — `outputs/fingerprint.txt`.
2. The clean dataset has 8,734 rows — `outputs/part_a_results.txt`, `rows_clean`.
3. The inclusive on-time rate is 77.9025% using delivery time ≤ 10 minutes — `outputs/part_a_results.txt`, `on_time_pct`.
4. The strict under-10-minute rate is 65.0905% — `outputs/part_a_results.txt`, `on_time_pct_strict`.
5. There are 4,349 Mumbai clean orders and 4,385 Bengaluru clean orders — `outputs/part_a_results.txt`.
6. Andheri | Evening is the worst eligible cell at 8.2627% on time — `outputs/part_b_results.txt`.
7. Koramangala | Evening is 30.5785% and Whitefield | Lunch is 51.4986% on time — `outputs/part_b_results.txt`.
8. Evening is the lowest band at 54.2256%; Fruits & Vegetables is the lowest category at 62.8239% — `outputs/part_b_results.txt`.
9. The selected bottleneck versus rest Welch test gives one-tailed p = 0.0000 and rejects H0 at alpha 0.05, with selection-bias caution — `outputs/part_b_results.txt` and `docs/part_b_findings.md`.
10. Final model R² = 0.6790; riders and evening peak correlation = −0.9607 — `outputs/part_c_results.txt`.
11. Modeled four-week fix ranking: shorter radius 0.5 km, 9,028.5037 estimated minutes; evening capacity, 7,017.7456; fruits/vegetables picking, 2,960.5123 — `outputs/part_c_results.txt`.
12. Andheri mean residual is +0.9345 minutes and exceeds the +0.5 flag — `outputs/part_c_results.txt`.

## Decision guidelines

- Read the fix ranking as modeled minutes saved over this four-week sample, not guaranteed savings.
- Distinguish the inclusive ≤10-minute SLA from the strict <10-minute rate.
- Treat p < 0.05 as evidence under the stated test assumptions; the selected worst cells create selection bias.
- Do not infer a cause from cell comparisons or regression; identify a plausible confounder and test interventions.
- Do not recommend a broad rollout on a single metric; use a randomized experiment with guardrails.
- Investigate Andheri's positive residual as unexplained slowness, not as proof of a specific cause.

## Guardrails

- Do not paste personally identifiable information into a cloud assistant; use only synthetic or aggregated data.
- Never invent values or infer actual Blinkit performance from this synthetic dataset.
- Clearly label correlation, regression and estimated savings as non-causal unless confirmed experimentally.
- Require human review before staffing or service changes.
