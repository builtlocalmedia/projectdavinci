# Strategic technology casebook: lesson evidence

Reviewed 30 December 2026. Historical report vintages are intentionally fixed; model inputs explicitly illustrative, not company forecasts. All ten figures drawn from original Matplotlib code, with source or fictional caption. Reported data do not imply capacity utilization, AI-only depreciation, 2028 observed demand, universal productivity effects or causal subsidy impact.

| Lesson | Primary evidence | Calculation / scope review |
|---|---|---|
| 001 | TSMC 2024 annual report operating overview: 12.9m versus 12.0m twelve-inch-equivalent wafer shipments; 3 nm 18% of wafer revenue | 900m / 900k + 300 = 1,300; 900m / 500k + 300 = 2,100; 1300 / 80 = 16.25; 1300 / 65 = 20. |
| 002 | Microsoft FY2025 annual report, depreciation disclosures: FY2023 11.0bn, FY2024 15.2bn, FY2025 22.0bn | 100 × 8760 × 0.8 / 0.4 respectively 700,800 / 350,400 sold hours; 3m divided by sold hours + 1 ≈ 5.28 / 9.56. Not only AI depreciation. |
| 003 | December 2024 LBNL report / DOE summary: 58 TWh in 2014, 176 in 2023; 2028 scenario range 325–580 TWh; 2023 4.4%. Queue report distinguishes generators. | 70/90 × 8760 = 613,200 / 788,400 MWh; × 60 plus 10m = 46.792 / 57.304m. 76.31 / 72.68 per MWh. |
| 004 | NBER w31161 November 2023 revision (5,179 agents, 14%, 34%); NBER w25148; BLS definitions | 900 / 400 = 2.25; 1020 / 480 = 2.125; 1080 / 400 = 2.7. Separate invented workflow from observed study. |
| 005 | NIST November 2024 TSMC Arizona award and project overview: up to 6.6bn, then-planned >65bn, milestone conditions | -100 + 120 = 20; -100 + 160 - 15 = 45; -100 + 80 - 15 = -35. Transfer treatment and counterfactual limits explained. |

The markdown resources are the citation authority for each lesson. Reproduce graphics with `python examples/interdisciplinary-tech/render.py`. App-specific runtime not exercised here.
