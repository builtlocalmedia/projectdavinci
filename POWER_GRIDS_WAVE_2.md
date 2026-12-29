# Power Grids & Electricity — Wave 2: Physical operations and generation

29 December 2026 · Catalog 1.6.0 · Standard [PDV_LESSON_STANDARD.md](PDV_LESSON_STANDARD.md), version 1.1.0

Baseline: [main f76673b](https://github.com/builtlocalmedia/projectdavinci/commit/f76673bcf69a3f2c2a6c13d50de9a8980a23136d), catalog 1.5.0. Follow the [modernization plan](POWER_GRIDS_MODERNIZATION_PLAN.md) and [Wave 1 release](POWER_GRIDS_WAVE_1.md).

## Scope and editorial decisions

The learner requested more graphics going forward, not a retroactive rewrite of Electricity Basics. The standard now prefers two distinct explanatory visuals for technical lessons when useful. Each Wave 2 canonical reading has at least two local teaching graphics (including the retained Black Start synchronization illustration). All new visualizations are original, conceptually or numerically grounded, and placed at the relevant points in the lesson body; they are not equipment operating diagrams.

- **Power from fuel to busbar**: nine mechanism-focused lessons covering coal, simple-cycle gas, combined cycle, nuclear, hydro, photovoltaic, wind, geothermal and pumped-storage power. Follow the energy conversion chain and identify the limits that distinguish nameplate capacity, net output, efficiency, fuel, water, resource availability and dispatchability.
- **Frequency synchronization and grid inertia**: separate voltage magnitude, rate of phase advance, phase angle, rotational energy and frequency response. Explain the initial rate of change, nadir and later recovery rather than treating these as interchangeable. Include inverter capabilities and limits.
- **Operating a synchronized system**: nine lessons develop distribution, transmission, voltage regulation, generation control, interconnection, storage, variable renewables, demand response and variability.
- **Cascading blackouts and Black Start**: use the 2003 US–Canada outage report to examine systemic and institutional failure at a high level; retain the original Black Start narrative and existing phase graphic with an additional restoration dependency illustration and dated reporting on the Cuban outage.
- **Microgrids**: distinguish grid-connected and islanded systems, resource/control compatibility, critical load and power/energy/duration. Study a hypothetical campus and a documented DOE simulation rather than provide operating procedures.
- **Baseload and peak demand** and **Dispatch and the cost of a megawatt**: build a coherent fictional example from load curves through energy, capacity factor, thermal efficiency, capacity limits, economic dispatch, unit commitment, balancing and reserve. Illustrative costs are not actual market prices or tariffs.

Wave 2 changes 32 canonical readings: 31 rewritten and one enhanced (Black Start). In-scope copies are synchronized by originalCourseId, without deleting/reordering lesson IDs or changing progress semantics. Electricity Basics and all Atlas country-profile packages remain untouched. The geopolitics Cuba package is also entirely excluded; its existing Black Start copy remains at the previous revision. This is a documented exception to canonical-copy parity, retained to honor the country-content boundary.

## One continuous teaching example

The [scenario](examples/power-wave-2/scenario.json) is a fictional balancing-area-scale Middle Georgia case. These deliberately invented inputs compare four-hour average blocks across one day; they are not actual Georgia load, tariffs, ratings, operating limits or forecasts. The simplified baseline omits losses, imports, outages, minimum generation, ramps and storage; later readings introduce defined variations.

| Interval | Gross load (MW) | Wind + solar (MW) | Net load (MW) |
| --- | ---: | ---: | ---: |
| 00–04 | 220 | 40 | 180 |
| 04–08 | 240 | 60 | 180 |
| 08–12 | 300 | 140 | 160 |
| 12–16 | 320 | 120 | 200 |
| 16–20 | 380 | 40 | 340 |
| 20–24 | 280 | 40 | 240 |

The gross-day energy is 6,960 MWh, of which 1,760 MWh is supplied by the assumed wind and solar generation and 5,200 MWh by dispatchable resources. In the baseline cost-order allocation, a 150 MW coal unit produces 3,600 MWh, a 150 MW combined-cycle unit produces 1,440 MWh, and a 100 MW simple cycle produces 160 MWh. With variable costs of $30, $45 and $65 per MWh respectively, their combined variable cost is $183,200. Real systems require chronological dispatch, reserve, commitment, transmission, safety and system-control constraints. The case is instructional, not a complete market simulation.

## Primary technical review

| Reading | Evidence and checks |
| --- | --- |
| Frequency synchronization | EPRI Power Systems Dynamics Tutorial, synchronizing variables (p. 139 of linked PDF); 0.05 Hz × 360 = 18°/s, 180° in 10 s; distinct phase and frequency; no equipment settings. |
| Grid inertia | NREL May 2020 *Inertia and the Power Grid*; GE/NREL machine-inertia convention; 500 MJ ≈ 0.139 MWh; 100 MW loss over 5,000 versus 10,000 MJ gives −0.6 versus −0.3 Hz/s initial coherent-system approximation, not nadir forecast. DOE inverter services material supports control discussion. |
| Cascading blackouts | US–Canada Task Force April 2004 final report, introduction and findings: about 50 million people lived in affected area, multiple system/institutional shortcomings documented; no actual operational sequence or vulnerability map. NERC 2011 LTRA for conceptual N−1 explanation, not a current regulatory assertion. |
| Black Start | Retains original narrative and existing phase illustration. DOE 2019 Hydropower Plants as Black Start Resources and Reuters October 18–19, 2024 reporting support cranking-energy dependencies and partial restoration context; described restart plans are not confirmed outcomes. |
| Microgrids | DOE microgrid definition, 2021 FEMP simulation and inverter-services explanation; 4 MWh usable at 1 MW = 4 h; 1.5 MW battery cannot support 3 MW full load; assumed compatible control and power limits. |
| Baseload and peak demand | EIA June 21, 2023 California duck-curve explanation; independent six-block energy ledger and duration-curve sort; no universal daily load shape or observed Georgia load asserted. |

## Expanded course review

The three study courses are authored as connected chapters, not reference excerpts. Each contains two original explanatory diagrams and explicit illustrative assumptions. Research/writing was divided across three parallel contributors; integration, cross-course scenario and calculation checks, source/asset parity and release verification were centralized. The following evidence identifies the source institutions and selected reproducible claims; complete links are in each reading's Resources footer.

| Chapter | Evidence and numerical anchors |
| --- | --- |
| Fuel 001 — coal | EIA heat rates and net generation, EPA coal residuals; 1,000 MW thermal → 375 MW gross − 25 MW station use = 350 MW net, 35% efficiency, 9,749 Btu/kWh. |
| Fuel 002 — gas turbine | DOE and NETL plant mechanics; NREL ambient-temperature derating. Fictional 100 MW rating becomes 85 MW available; 95 MW schedule gap × 2 h = 20 MWh. |
| Fuel 003 — combined cycle | EIA technology comparison; equal 1,000 MW thermal input yields 350 versus 550 MW net, heat rates 9,749 and 6,204 Btu/kWh. |
| Fuel 004 — nuclear | NRC reactor types and decay heat; EIA Vogtle 4 commercial operation in 2024. Fictional 1,000 MW × 648 h = 648,000 MWh, 90% monthly capacity factor. |
| Fuel 005 — hydro | DOE hydraulic generation and Reclamation Lake Mead case. 90% × density × gravity × 100 m³/s × 50 m = 44.145 MW; 40 m gives 35.316 MW. |
| Fuel 006 — PV | DOE PV/inverter mechanics and EIA 2023 California duck curve. 130 MW DC/100 MW AC; five illustrative intervals give 440 MWh available DC and 400 MWh exported ignoring conversion losses. |
| Fuel 007 — wind | DOE turbine mechanics. At fixed density, rotor area and coefficients, (8/6)³ = 2.37; a fictional 60 m radius rotor gives approximately 1.348 vs 0.569 MW. |
| Fuel 008 — geothermal | DOE geothermal technology and historic generation. Ideal heat-engine ceiling 1 − 303.15/423.15 ≈ 28.36%; illustrative 6 MW gross − 1 MW station use = 5 MW net. |
| Fuel 009 — pumped storage | DOE storage and Dominion Bath County. 1 million m³ at 100 m head stores 272.5 MWh gravitational potential; 90% discharge conversion ≈ 245.25 MWh. Distinct arbitrage example: $3,000 input versus $2,800 proceeds. |
| Operating 001 — distribution | DOE distribution concepts; 60/50 kVA loading ratio = 1.2, illustrative winding heat ratio = 1.44. Example feeder topology is fictional. |
| Operating 002 — transmission | DOE power-angle principles and 2003 task force report. 100 MW at 115/230 kV gives ~502/251 A; equal-resistance loss ~1.512/0.378 MW. |
| Operating 003 — voltage | DOE voltage and NREL PV integration; simplified short-feeder drop 8.3 + 10 ≈ 18.3 V; 100 kVA inverter at 80 kW leaves 60 kvar under the stated rating model. |
| Operating 004 — AGC | NERC ACE and frequency control; stated sign convention yields interchange −5 MW, frequency term −4 MW, ACE −9 MW. |
| Operating 005 — synchronous grid | DOE HVDC, NERC inertia and FERC cold-weather investigation. Hypothetical initial deficits 0.3 vs 0.6 Hz/s before response. |
| Operating 006 — storage | EIA energy storage and duck curve; 40 MWh charging → 36 MWh stored → 32.4 MWh returned, 81% round-trip efficiency; energy-only margin $1,230. |
| Operating 007 — renewables | EIA duck curve and NREL integration studies; 100 MW × 8,760 h × 35% = 306,600 MWh; compare equal-energy profiles with different peak-hour contribution. |
| Operating 008 — demand response | FERC 2024 demand response assessment, NREL integration; 5 MW one-hour shift preserves 580 MWh total over two blocks and reduces illustrative variable cost by $100. |
| Operating 009 — intermittency | CAISO April 2024 eclipse post-analysis and NREL forecasting. Distinct high-resolution variant: 40 MW/hour = 0.667 MW/min; 25 MW forecast error for half an hour = 12.5 MWh. |
| Dispatch 001 — heat rate | EIA technology performance and conversion definitions; 30/45/65 $/MWh hypothetical variable costs, efficiencies 34.1/45.5/28.4%. |
| Dispatch 002 — capacity factor | EIA utilization definitions; daily output 3,600/1,440/160 MWh, rated capacity factors 100/40/6.67%. |
| Dispatch 003 — peak load | DOE duck curve, FERC/NERC Winter Storm Elliott inquiry; gross and net load factors about 76.3%/63.7%, 90 MW/10 minute ramp variant. |
| Dispatch 004 — peaking plants | EIA construction and utilization analysis; trade-off between fictional fixed and variable costs crosses at 200,000 MWh or 2,000 equivalent full-load hours. |
| Dispatch 005 — economic dispatch | FERC Energy Primer and NREL reserve analysis; $183,200 simplified day, evening average $40.74/MWh versus $65/MWh marginal; $600/h congestion premium in a variant. |
| Dispatch 006 — unit commitment | FERC Energy Primer and NREL; separate minimum-output variant adds $3,000 across the three binding blocks. |
| Dispatch 007 — balancing | DOE essential reliability services and NREL grid services; 20 MW step, 3 MW/min response takes 6.67 min; idealized triangular battery discharge ≈ 1.11 MWh. |
| Dispatch 008 — reserve | NREL grid services and reserve costs, FERC Energy Primer; hypothetical 50 MW/10 minute response, 20 MW battery for 40 min requires 13.33 MWh; separate dispatch with reserve costs $700/h more. |

## Package synchronization and scope

| Package | Version | Wave 2 entries | Total entries |
| --- | --- | ---: | ---: |
| [Solar and wind economics](courses/solar-and-wind-economics/course.json) | 1.4.0 | 1 | 4 |
| [Battery storage](courses/battery-storage/course.json) | 1.4.0 | 1 | 4 |
| [Generators](courses/generators/course.json) | 1.5.0 | 2 | 4 |
| [US electric grid](courses/us-electric-grid/course.json) | 1.5.0 | 1 | 4 |
| [Frequency synchronization](courses/frequency-synchronization/course.json) | 1.5.0 | 3 | 4 |
| [Baseload and peak demand](courses/baseload-and-peak-demand/course.json) | 1.4.0 | 1 | 4 |
| [Power markets](courses/power-markets/course.json) | 1.5.0 | 1 | 4 |
| [Grid inertia](courses/grid-inertia/course.json) | 1.4.0 | 3 | 4 |
| [Cascading blackouts](courses/cascading-blackouts/course.json) | 1.4.0 | 4 | 4 |
| [Black start](courses/black-start/course.json) | 1.5.0 | 3 | 4 |
| [Data center power distribution](courses/data-center-power-distribution/course.json) | 1.4.0 | 1 | 4 |
| [AI electricity demand](courses/ai-electricity-demand/course.json) | 1.4.0 | 1 | 4 |
| [Microgrids](courses/microgrids/course.json) | 1.4.0 | 2 | 4 |
| [Complex systems](courses/complex-systems/course.json) | 1.4.0 | 1 | 4 |
| [Power from fuel to busbar](courses/study-power-from-fuel-to-busbar/course.json) | 1.1.0 | 9 | 9 |
| [Dispatch and the cost of a megawatt](courses/study-dispatch-and-the-cost-of-a-megawatt/course.json) | 1.1.0 | 8 | 8 |
| [Operating a synchronized system](courses/study-operating-a-synchronized-system/course.json) | 1.1.0 | 9 | 9 |

Retired records retain prior URLs, source IDs and original lesson IDs in [retired-sources.json](examples/power-wave-2/retired-sources.json), outside client packages. New Resources citations match active sources.json and lesson source IDs; unaffected reference excerpts retain their attribution. Shared legacy assets remain available. Package and catalog metadata, estimated time, bytes and SHA-256 inventories are rebuilt; schema 1.0.0 and application contract unchanged.

## Verification

- Catalog and package validation passed: 26 disciplines, 443 subjects, 446 packages, 2,096 stable reading entries and 246 shared assets.
- Reading layout validation passed all 2,096 entries. Wave 1 regression passed all 41 entries; Wave 2 regression passed all 51 entries, canonical-copy/source parity, 64 new referenced local graphics and numerical anchors. Power Desk settlement and edition 1.4 county/math companion reproductions also passed.
- The 32 readings contain 32,406 words before Resources, including original captions. Original visual scripts were executed and all 64 new figures inspected in narrow-width montages; several label/layout issues were corrected and re-inspected. The visual preference is now recorded in the editorial standard.
- Published on main at [518f373](https://github.com/builtlocalmedia/projectdavinci/commit/518f373d40525d1989721e05c7820d7d471d88a3). The fetched remote Git tree `9bdc863d24b3b58740482b30112d34de66759008` matched the locally validated tree exactly; the fetched catalog reports 1.6.0, and staged and working-tree diffs against the fetched snapshot were empty.

The package-level register marks the reviewed subset and retains Wave 1 evidence where relevant. No package is deemed fully modernized when its canonical-origin connection readings remain outside the two completed waves. Native iOS and web reader rendering have not been exercised; local illustration review is not device testing. Next: Wave 3, markets and risk, after approval.
