# Power Grids & Electricity — Wave 3: Markets and risk

29 December 2026 · Catalog 1.7.0 · [PDV lesson standard](PDV_LESSON_STANDARD.md), v1.1.0.

Baseline: [main e9b1562](https://github.com/builtlocalmedia/projectdavinci/commit/e9b15626c22148edb368aaf403747a1474e1f90f), catalog 1.6.0. Continues the [modernization plan](POWER_GRIDS_MODERNIZATION_PLAN.md), [Wave 1](POWER_GRIDS_WAVE_1.md) and [Wave 2](POWER_GRIDS_WAVE_2.md).

## Scope and pedagogical design

Wave 3 moves from physics and cost-constrained dispatch to the institutions, economic arrangements and uncertainty that turn reliable electricity into a financially managed service. There are 47 canonical readings: 39 rewritten and eight capstone chapters retained and illustrated. All 47 now have at least two local explanatory figures, including the capstone's four preexisting figures. The 90 new figures are original, not external artwork; reproducible renderers are provided. Technical explanations, historical context and fictional classroom numerical examples are distinguished from current operating conditions or investment recommendations.

- **Eastern, Western and Texas interconnections; Who runs the US grid (11 chapters):** distinguish physical synchronism from legal jurisdiction, utility ownership, reliability standards, market organization and regional operations. Examine US operators and Georgia's regulated utility model, including dated institutional changes and the Georgia PSC's 2025 resource-plan decision.
- **Power markets; Wholesale power and settlement (eight chapters):** build from Wave 2's cost stack. Differentiate physical dispatch, marginal prices, financial settlement, congestion and losses; compare energy, reserve, capacity, power purchase agreements and contracted hourly shapes.
- **Hedging on the power desk (nine chapters):** link heat rate to gross margin, then forwards, futures, swaps, location/volume/weather residual risk, tail loss, counterparty exposure, market integrity and collateral. Distinguish financial settlement from physical obligations and cash from economic profit.
- **Power forecasting and market analytics (nine chapters):** develop load and price forecasts, weather features, wind power curves, time series, regression, Monte Carlo, rolling evaluation and a historical case from the 2021 cold-weather outage investigation. Use a deliberately small invented dataset to teach what a forecast can and cannot establish.
- **Six hours on a power desk (eight chapters):** preserve the original six-hour original case and its reproducible inputs, arithmetic and prose; add 12 new explanatory graphics alongside four existing ones, and clarify the one-hour MW/MWh convention. The original $31,958 settlement and the two defensible attribution paths remain unchanged.

No country profile or Electricity Basics content changed. The geopolitics Europe topic is a reused non-country reading package, not an Atlas country profile; only its Power Markets reading is synchronized. Preserve original lesson IDs, order, related links, existing quiz-free structure, schema version 1.0.0 and application contract. Superseded source records with IDs and package provenance are preserved in [retired-sources.json](examples/power-wave-3/retired-sources.json). Active Resources footers and sources.json match one-to-one.

## Research and technical review

The three authored research notes record the primary sources opened, dated context, verified claims and arithmetic for institutions, wholesale markets and hedging. Links are preserved in lesson Resources footers:

- [Institutions evidence](examples/power-wave-3/evidence_inst.md)
- [Wholesale evidence](examples/power-wave-3/evidence_market.md)
- [Hedging evidence](examples/power-wave-3/evidence_hedge.md)

In particular, FERC's 2024 Energy Primer describes regulated and organized markets, not a common universal tariff; EIA's heat-rate and wholesale/retail explanations distinguish price from cost; PJM documentation is treated as market-specific. The historical FERC enforcement case distinguishes the agency's findings, settlement and the respondent's position. All financial examples are simplified and fictional; not trading advice or a tariff calculation.

The independent release cross-check covers the following numerical anchors: lossless constrained dispatch changes variable cost from $5,850 to $6,300 while congestion surplus is $1,800; a hedged 650 MWh position leaves a $41,250 expense with basis and volume exposures; simulated cash margin ties up $10,500 even though a production hedge can ultimately make a positive contribution. Institutional examples preserve the distinction between reserve needs and contracted capability, and between individual and coincident peaks; US market boundaries and corporate roles are not physical network diagrams.

### Forecast evidence

| Chapter | Primary source and numerical anchors |
| --- | --- |
| 001 Load forecasting | EIA April 2020 Grid Monitor explanation, Hyndman & Athanasopoulos forecasting toolbox and rolling-origin evaluation; forecast 6,860 MWh and realization 6,960 MWh across fictional four-hour blocks; average absolute block error 7.5 MW. |
| 002 Price forecasting | FERC 2015 Energy Primer, wholesale pricing; fictional 150/150/100 MW stack, $30/45/65 per MWh; weighted scenario price $57/MWh vs price at mean load $65/MWh. |
| 003 Degree days | EIA definitions and population weighting, Hyndman & Athanasopoulos regression evaluation; base 65°F; 50°F = 15 HDD, 80°F = 15 CDD; toy model 325 and 332.5 MW. |
| 004 Wind | NREL 2012 wind forecasting and DOE turbine power curve teaching materials; fictional 100 MW aggregate curve, 7.2/8.0/8.8 m/s → 20.4/28.5/38.5 MW. Average 29.1 MW differs from evaluation at average wind. |
| 005 Time series | EIA April 2020 and forecasting textbook rolling origins; 14 fictional dates, issued daily temperature available before target; observed temperature not used as prior knowledge. |
| 006 Regression | Forecasting textbook regression evaluation, EIA degree days. Least squares using first eight dates: 277.3692 + 3.26972×HDD + 3.550999×CDD; day 9 forecast ~348.4 MW versus 354 MW; training RMS residual ~1.009 MW, not a test estimate. |
| 007 Monte Carlo | NIST covariance propagation, forecasting textbook aggregate uncertainty; gross/renewable errors SD 12 and 15 MW, correlations −0.6/0/+0.6 yield net-load SD ~24.2/19.2/12.4 MW, conditional on fictional normal-error assumptions. |
| 008 Backtesting | Forecasting textbook rolling-origin evaluation and benchmarks; six later targets: weather model MAE 4.59 MW, RMSE 5.50 MW, actual-minus-predicted bias +4.59 MW; persistence MAE 17.50, RMSE 19.38, bias −6.17 MW. Too few fictional days to establish general superiority. |
| 009 Texas 2021 | FERC/NERC/regional entities December 2021 final report and November 16 public release; cold increased customer needs while reducing available supply, with interactions across fuel and generation. Fictional balance comparison only, not historical telemetry or operating instructions. |

The [forecast.csv](examples/power-wave-3/forecast.csv) fictional dataset has 14 daily targets, each the average gross MW in the 16–20 block. Issued means are treated as weather forecasts available at noon prior to delivery; model origins are 21:00 after the preceding day's target block. Only earlier observations and issued predictors enter each fit. The end-of-day actual weather observation is included for a pedagogical leakage contrast and is not a predictor used in the model. Model and simulation outputs are calculated using NumPy. No actual forecast performance is represented.

### Capstone evidence

FERC 2024 Energy Primer, EIA Grid Monitor methodology and PJM's FTR explainer were reopened. The original [hourly inputs and settlement script](examples/power-desk/) retain six one-hour periods: 600 MWh scheduled, 620 MWh metered, $28,800 advance cost and $3,158 signed deviation cost. The local invoice is $31,958. Perfect scheduling at the local point costs $29,708; actual schedule at hub prices costs $25,941; perfect schedule at hub prices costs $24,870. Two paths to the $7,088 combined difference are $2,250 timing + $4,838 location or $1,071 hub timing + $6,017 location; the $1,179 interaction makes mixing the largest figures invalid. The separate flat-schedule comparison costs $33,248. These are mathematical attributions relative to explicitly defined benchmarks, not universal invoice line items.

## Synchronized package versions

| Package | Version | Wave 3 entries | Total entries |
| --- | --- | ---: | ---: |
| [Europe](courses/europe/course.json) | 1.4.0 | 1 | 4 |
| [European energy security](courses/european-energy-security/course.json) | 1.4.0 | 1 | 4 |
| [Solar and wind economics](courses/solar-and-wind-economics/course.json) | 1.5.0 | 1 | 4 |
| [HVDC](courses/hvdc/course.json) | 1.5.0 | 1 | 4 |
| [US electric grid](courses/us-electric-grid/course.json) | 1.6.0 | 1 | 4 |
| [Eastern Western and Texas interconnections](courses/eastern-western-and-texas-interconnections/course.json) | 1.5.0 | 2 | 4 |
| [Baseload and peak demand](courses/baseload-and-peak-demand/course.json) | 1.5.0 | 1 | 4 |
| [Power markets](courses/power-markets/course.json) | 1.6.0 | 1 | 4 |
| [Desalination](courses/desalination/course.json) | 1.4.0 | 1 | 4 |
| [Who runs the US grid](courses/study-who-runs-the-us-grid/course.json) | 1.1.0 | 11 | 11 |
| [Wholesale power and settlement](courses/study-wholesale-power-and-settlement/course.json) | 1.1.0 | 8 | 8 |
| [Hedging on the power desk](courses/study-hedging-on-the-power-desk/course.json) | 1.1.0 | 9 | 9 |
| [Power forecasting and market analytics](courses/study-power-forecasting-and-market-analytics/course.json) | 1.1.0 | 9 | 9 |
| [Six hours on a power desk](courses/power-desk-six-hours/course.json) | 1.1.0 | 8 | 8 |

## Reproduce and review

Run from repository root using Python 3, NumPy and Matplotlib:

```sh
python examples/power-wave-3/render_inst.py
python examples/power-wave-3/render_market.py
python examples/power-wave-3/render_hedge.py
python examples/power-wave-3/render_forecast.py
python examples/power-wave-3/check.py
python examples/power-desk/settle.py
```

Contributors checked all new graphics at reduced widths, corrected label/overlap issues, and documented data assumptions; the release reviewer independently recomputed representative numerical examples and checked source and asset parity. This is an internal editorial and technical review, not an external expert audit of all sentences. In particular, market manuals and exchange product rules may change. Native iOS and web rendering and deployed cache refresh have not been exercised. No claim of full modernization is made for unchanged lessons within mixed packages.

Validation passed: 26 disciplines, 443 subjects, 446 packages, 2,096 reading layouts, 336 shared assets; Wave 1 (41 entries), Wave 2 (51 entries), Wave 3 (55 entries and 90 new graphics), the original Power Desk settlement and edition 1.4 companion calculations all passed. The 47 canonical readings contain approximately 43,171 words before Resources. Published on remote main at [97c3367](https://github.com/builtlocalmedia/projectdavinci/commit/97c33670a5cf79d87e7f1d5956b166a1b34d7b04). The fetched remote Git tree `65556829a3fb8fd0095999b170656ba1dade98a3` matched the validated local tree exactly; both staged and working-tree diffs against the fetched release were empty, and its catalog reports 1.7.0. Next proposed sequence: Wave 4, growth and emerging infrastructure, subject to approval.
