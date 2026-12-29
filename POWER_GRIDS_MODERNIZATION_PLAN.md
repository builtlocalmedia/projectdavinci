# Power Grids & Electricity — modernization pilot audit and production plan

Version 1.0 · 29 December 2026 · Phase 2 audit deliverable; content production not yet started

## Scope and evidence

Standard: [PDV_LESSON_STANDARD.md](PDV_LESSON_STANDARD.md). Audit snapshot: catalog 1.4.5, [main 19edeb2](https://github.com/builtlocalmedia/projectdavinci/commit/19edeb2a1db71e987120e654b4dd85e431a966b2). This report scopes the pilot to all catalog packages with discipline-power-grids. It is not a certification or an approval to delete/reassign lesson IDs. Existing content is unchanged.

Inventory retrieved from the pinned repository: all 29 course manifests, all 160 lesson Markdown files and all 29 source lists. Compared complete body blob hashes, inspected lesson roles, opening paragraphs, headings, Resources, imagery references and source metadata. Reviewed selected complete bodies across the discipline for editorial/technical defects, checked targeted claims against independent references and independently recomputed the capstone data. This is a comprehensive inventory and targeted editorial/technical gap assessment, not a line-by-line independent fact-check of all 111 distinct texts, graphic rendering, license clearance, current tariff audit or device test. Those remain production gates.

### Inventory and findings

| Measure | Result |
| --- | ---: |
| Course packages | 29 (20 short courses, 9 extended courses) |
| Lesson entries | 160 (80 short-course entries, 80 extended-course chapters) |
| Distinct exact Markdown blobs | 111 |
| Connection-role entries | 60 (37.5% of entries) |
| Extra byte-identical occurrences within pilot | 49 (30.6%); 21 duplicate groups |
| Entries with Wikipedia contributor attribution in Resources | 149 (93.1%); 102 distinct blobs |
| Entries without that attribution | 11; 9 distinct blobs (Black Start and 8 capstone chapters) |
| Entries with embedded local graphics | 25 (15.6%); 14 distinct image-bearing blobs |
| Distinct Markdown image targets within pilot | 14 |
| Packages with no manifest assets | 10 of 29 |
| Source records | 354; 79 labels are bare domains |

An attribution signal is not evidence of error; it identifies reference-based material requiring editorial review. Exact file hashes detect identical files, not paraphrases or conceptual overlap. A manifest asset count is not a teaching-visual quality check. All counts exclude external packages, though external-origin copies within the pilot are counted. No gate is passed by these statistics.

The 20 short packages each contain one primary and three connection readings. The nine extended packages have a useful pre-existing path, but eight of the nine rely extensively on reference selections. The main exception is the capstone, which is deliberately cumulative. The appropriate strategy is to preserve the successful pedagogical architecture and original examples, replace assembled reference prose with coherent instruction, and add depth where actual gaps exist.

### Material to preserve

- [Black Start](courses/black-start/lessons/001.md): coherent historical hook and explanation of station service, startup dependencies, frequency/phase and cold-load pickup. Preserve the narrative and phase image, verify the historical evidence and clarify remaining restoration details.
- [Six Hours on a Power Desk](courses/power-desk-six-hours/course.json): eight purpose-written chapters, a local six-row fictional dataset, transparent assumptions and reproducible arithmetic. Reconcile independently before publication, but do not rewrite for the sake of rewriting.
- Existing short-course worked examples (e.g., 2 kW duty cycle, three-phase 400 V/100 A, transmission loss versus voltage, generator torque, PUE, modular tooling economics). Retain correct arithmetic and develop the conceptual teaching around it.
- Existing extended course examples (heat rate conversion, fleet dispatch, ramp rate, two-node congestion, swap/basis cash flows, rolling forecast origin and data leakage). Build the whole lesson and cross-lesson transition from the example.
- Existing [From Ohm’s law to the power desk path](paths.json), which already sequences nine extended courses. Preserve path/lesson IDs and provide an optional introductory route rather than forcing a single reading order.

### Independent capstone check

Recomputed the [six fictional rows](examples/power-desk/hourly.csv) without running or relying on the companion script output. For each hour, day-ahead cost = scheduled MWh × local DA USD/MWh; real-time adjustment = (metered − scheduled) MWh × local RT USD/MWh; perfect-local benchmark = metered × original local DA price. Hub benchmark uses the same schedule and deviations at hub prices. All rows are one hour. This is an arithmetic check, not tariff validation.

| Metric | Independently calculated |
| --- | ---: |
| Actual MWh | 620 |
| Day-ahead charge | $28,800 |
| Real-time adjustment | $3,158 |
| Total | $31,958 |
| Effective price | $51.55/MWh |
| Excess vs perfect local schedule | $2,250 |
| Excess vs same schedule at hub | $6,017 |
| Combined difference vs perfect hub | $7,088 |
| Overlap if effects added naively | $1,179 |
| Mean absolute hourly energy error | 5.67 MWh (equivalent average MW over one hour) |
| Flat 100 MW schedule | $33,248 |

Core totals agree with the case and its [README](examples/power-desk/README.md). Preserve fictional labels; check the actual script, per-hour numbers, metric units and graphics separately during release.

## Concrete findings and verification queue

| Severity | Location | Defect or gap | Required resolution/evidence |
| --- | --- | --- | --- |
| P0 | [Electricity basics](courses/electricity-basics/lessons/001.md), Electromagnetic fields | An isolated sentence refers to a scalar result and a Poynting vector without preceding formula or definition. This is a confirmed editorial break. | Teach power/energy first; remove dangling fragment or explain field energy properly using [OpenStax, energy carried by EM waves](https://openstax.org/books/university-physics-volume-2/pages/16-3-energy-carried-by-electromagnetic-waves); propagate to copies. |
| P0 | [Electrical impedance](courses/study-circuit-theory-for-the-trading-desk/lessons/005.md), Inductive reactance | The text attributes increasing inductive reactance to a time-averaged rate of change proportional to frequency. A periodic sinusoidal current has zero signed average derivative over a cycle. | Derive v = L di/dt for ideal inductor; voltage amplitude scales with angular frequency at fixed current amplitude; X_L = 2πfL, in ohms. [OpenStax equations](https://openstax.org/books/university-physics-volume-2/pages/15-key-equations). |
| P0 | [Power factor](courses/study-circuit-theory-for-the-trading-desk/lessons/008.md), Definition and calculation | The cosine relationship is stated without sufficient qualification despite discussion of nonlinear loads; the Power triangle section lacks the full explanatory diagram/equations. | Define true PF = real power/(RMS voltage × RMS current) for applicable single-phase measurement; displacement cosine applies to sinusoidal voltage/current. Show distortion case and explain sinusoidal-only power triangle. [OpenStax AC equations](https://openstax.org/books/university-physics-volume-2/pages/15-key-equations) supports sinusoidal relationship; reopen engineering power-quality source for nonsinusoidal treatment. Existing 40 A/50 A example is correct under stated RMS/PF interpretation. |
| P0 | [Three phase power](courses/three-phase-power/lessons/001.md), Principle | Fourth conductor described as combined ground and neutral, which is not universal; earlier paragraph separately identifies protective earth. Cancellation conditions need consistent treatment. | Explain neutral and protective earth are different functions; combined PEN arrangements depend on system and jurisdiction. Teach why balanced sinusoidal current cancels, and when harmonics or imbalance prevent it; no wiring instructions. Verify with applicable standards before teaching jurisdiction-specific details. |
| P0 | [Marginal cost](courses/study-wholesale-power-and-settlement/lessons/003.md), Cost functions | announces cost function and derivative, defines symbols, but no equations are present. Confirmed missing teaching step. | Supply explicit TC=FC+VC(Q), MC=dTC/dQ or finite difference, clarify model assumptions, then derive the two-node price example with congestion and explain loss treatment. Use the [FERC Energy Primer](https://www.ferc.gov/media/energy-primer-handbook-energy-market-basics) and tariff-specific examples. |
| P0 | [Transformer shortages](courses/transformer-shortages/lessons/001.md) | Opening introduces specialized supply constraints, main body describes substations rather than shortage economics; no primary shortage evidence in visible Resources. | Explain supply chain and differences between large power and distribution units, quantify dated data with methodology. DOE [Supply Chain and Market Analysis](https://www.energy.gov/oe/supply-chain-and-market-analysis) reports distribution-transformer lead time changes between 2019 and 2023; do not generalize those numbers to all transformer types or assume current conditions. |
| P0 | [AI electricity demand](courses/ai-electricity-demand/lessons/001.md) | Opening calls PUE a facility overhead ratio rather than total/IT ratio; later definition is more precise. Scope shifts from grid load to prompt/environmental benchmarks. | Explicit total facility power vs IT power basis (PUE measured over comparable interval); separate connection capacity, occupancy, energy, peak demand and phased delivery. Anchor estimates and scenario ranges to dated [LBNL 2024 data center energy report](https://datacenters.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report) and current primary evidence at authoring time. Verify any benchmark and system boundary or move it to appropriate AI reading. |
| P0 | [Small modular reactors](courses/small-modular-reactors/lessons/001.md) | Opening defines less than 300 MWe while later passage says up to 300; model-specific cost and licensing statements need scope and dates. | IAEA [Small Modular Reactors, section 1.1.1](https://nucleus.iaea.org/sites/smr/Shared%20Documents/Small%20Modular%20Reactors%20a%20new%20nuclear%20energy%20paradigm.pdf#page=9) describes designs typically up to 300 MWe. Use dated regulator-specific terminology, verify current NRC rules; separate physical size, modularity, vendor claims and empirical first-of-a-kind costs. |
| P0 | [2021 Texas power crisis](courses/study-power-forecasting-and-market-analytics/lessons/009.md) | Narrative provides political commentary and several dated numbers but does not execute the promised forecast/availability reconstruction; footer has a generic primer and Wikipedia selection. | Teach from the [FERC/NERC joint February 2021 cold weather outage report](https://www.nerc.com/globalassets/our-work/reports/event-reports/february_2021_cold_weather_report.pdf); verify outage time series, demand forecasts as issued where available, capacity losses by cause and fuel interaction, counterfactuals and dates. No hindsight presented as an available forecast. |
| P0 | [FERC](courses/study-who-runs-the-us-grid/lessons/001.md) and regional profiles | Statutory authority, orders, jurisdiction, penalty counts, project inventories and regional footprints are dynamic; some lack observation dates and distinctions between jurisdiction/ownership/operation. | Check actual current orders/tariffs/agency records and Georgia PSC materials before stating current policy. [2024 FERC Energy Primer](https://www.ferc.gov/media/energy-primer-handbook-energy-market-basics) for orientation, not sole authority for later rules. |
| P1 | [AC and DC](courses/ac-and-dc/lessons/001.md), Effects at high frequencies | Skin-effect passage uses a sweeping radiation explanation; no frequency/conductor-dependence illustration. | Derive current redistribution from time-varying fields and conductor properties; show skin depth dependence and assumptions, not blanket claims about perfect/real conductors. Reopen electromagnetic engineering primary reference. |
| P1 | [Grid inertia](courses/grid-inertia/lessons/001.md), [Frequency synchronization](courses/frequency-synchronization/lessons/001.md) | Introductory material covers inertia but needs a consistent frequency-response sequence, distinct from voltage stability or local phase-angle differences. | Define inertia constant, kinetic energy, rate of change, nadir, primary response and reserves. Distinguish frequency support and grid-forming control from physical rotor inertia; verify [NERC inverter-based resource performance guideline, chapter 7](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/irpwg/inverter-based_resource_performance_guideline.pdf#page=66) and latest applicable guidance. |

P0 denotes a high-priority correction or sourcing gap, not evidence that every existing claim is false. P1 denotes substantive modernization; P2 denotes preserve and targeted refinement. Verification here supports the specific identified concerns, not all claims in the cited lessons. Final author must reopen the cited source/edition and capture page/table, date, mechanism and calculations; any inaccessible source remains an unresolved gate. Avoid unsafe practical electrical work instructions; conceptual examples are not field operating procedures.

## Proposed course-by-course production plan

F = foundational, I = intermediate, A = advanced (editorial labels only; no schema/difficulty change). Columns R and G count attribution-marked and image-bearing entries within the package, including reused readings. Priority is sequencing guidance, not a quality grade. Every package has a specific scope, review and visual plan.

| Existing package | Level/priority | Entries / R / G | Instructional treatment | Proposed visual evidence |
| --- | --- | ---: | --- | --- |
| [Electricity basics](courses/electricity-basics/course.json) | F / P0 | 4 / 4 / 1 | Rebuild around one 2 kW appliance and one electric bill. Differentiate voltage, current, resistance, energy, power, AC/DC and load; introduce field energy only after explaining it. Keep heater example; remove dangling Poynting-vector sentence until taught. | Circuit with charge/energy arrows; power vs energy; daily load curve. |
| [Generators](courses/generators/course.json) | F / P1 | 4 / 4 / 1 | Rebuild around Faraday induction, magnetic flux, a rotating coil, opposing torque and prime movers. Distinguish synchronous and induction generators, pole count and excitation; connect the load to mechanical torque. | Rotating coil in successive positions; shaft-to-electricity energy flow. |
| [AC and DC](courses/ac-and-dc/course.json) | F / P0 | 4 / 4 / 1 | Start from a battery and a sinusoidal source; define hertz, amplitude, RMS, phase and rectification. Explain switching converters separately; qualify skin-effect explanation and neutral-current assumptions. | DC and AC traces with RMS; rectifier and inverter block sequence. |
| [Three phase power](courses/three-phase-power/course.json) | F/I / P0 | 4 / 4 / 0 | Derive balanced phase cancellation and constant total power, then distinction between line and phase voltage/current (wye/delta). Clarify neutral vs protective earth and nonlinear loads. Preserve 400 V/100 A calculation. | Three phase waveforms, phasors, wye/delta and power-time graph. |
| [Transformers and substations](courses/transformers-and-substations/course.json) | F/I / P1 | 4 / 4 / 1 | Explain induction, turns ratio, ideal vs real losses, saturation, nameplate kVA, impedance and cooling; then trace one substation with busbars, breakers, relays, voltage regulation and faults conceptually. | Labeled winding/core cutaway; simplified substation one-line. |
| [High voltage transmission](courses/high-voltage-transmission/course.json) | I / P1 | 4 / 4 / 1 | Retain 100 MW DC loss example; expand to balanced AC and power factor. Explain thermal, voltage and stability limits, conductor material, line charging and meshed power flows. Distinguish capacity rating from available transfer capability. | Same-power current/loss comparison; meshed network and layered constraints. |
| [HVDC](courses/hvdc/course.json) | I / P1 | 4 / 4 / 0 | Make AC vs HVDC a design decision rather than a definition; show converters, cables, overhead lines, controlled transfers and asynchronous operation; quantify illustrative terminal cost/loss crossover without implying a universal distance. | AC/DC/AC block diagram; illustrative cost-vs-distance comparison. |
| [US electric grid](courses/us-electric-grid/course.json) | F / P1 | 4 / 4 / 0 | Follow energy from generator to meter, differentiating owners, operators and regulators. Explain bulk and distribution boundaries and local outages; avoid confusing the physical grid with market regions. | End-to-end grid one-line; dated physical US interconnection overview. |
| [Eastern Western and Texas interconnections](courses/eastern-western-and-texas-interconnections/course.json) | I / P1 | 4 / 4 / 0 | Build on grid overview; explain three major contiguous-US synchronous regions, ties and limited transfers; qualify geography including non-contiguous systems. Contrast synchronous footprint with RTO/ISO territory and verify dated tie capacities. | Two distinct maps: physical synchronous regions and markets; conceptual tie constraint. |
| [Frequency synchronization](courses/frequency-synchronization/course.json) | I / P0 | 4 / 4 / 1 | Distinguish nominal frequency, instantaneous phase and synchronization conditions before connection; explain generator pole/speed relation, imbalance, governor action and restoration. Avoid conflating voltage, power and frequency. | Two waveforms with phase drift; frequency response stages. |
| [Baseload and peak demand](courses/baseload-and-peak-demand/course.json) | I / P1 | 4 / 4 / 1 | Define gross load, net load, peak, minimum/firm capacity, capacity factor and ramp. Build one load-duration curve and one hourly net-load curve; compare same annual energy with different system needs. | Hourly load and net load; duration curve; evening ramp. |
| [Power markets](courses/power-markets/course.json) | F/I / P1 | 4 / 4 / 1 | Retain supply stack example but define bid, offer, dispatch, clearing price, congestion and day-ahead/real-time settlement; contrast organized and bilateral models in Georgia. Link deeper pricing and hedging courses. | Merit-order stack; two-node congestion; energy/financial flow. |
| [Grid inertia](courses/grid-inertia/course.json) | I/A / P0 | 4 / 4 / 2 | Teach rotating kinetic energy, inertia constant, rate of change of frequency, nadir, primary response vs fast inverter response; distinguish energy storage, headroom, current limits and grid-forming controls. Use illustrative frequency trajectories. | Frequency/time curve with response intervals; stored-energy comparison. |
| [Cascading blackouts](courses/cascading-blackouts/course.json) | I / P0 | 4 / 3 / 2 | Replace generic cascade material with documented 2003 event, distinguishing initiating condition, redistribution, protection, visibility and restoration. Explain N-1 and reserves vs transmission without operational exploitation details. | Abstract three-path network and flow redistribution; event cause/response diagram. |
| [Black start](courses/black-start/course.json) | I / P1 | 4 / 3 / 1 | Preserve original narrative, causal transitions, calculations and phase graphic. Check dated Cuba event and sources, expand actual restoration evidence where available. Review duplicated consumers; add black-start path/auxiliary diagram if helpful. | Preserve phase image; illustrate energy dependencies from starter source to receiving plant. |
| [Transformer shortages](courses/transformer-shortages/course.json) | I/A / P0 | 4 / 4 / 0 | Replace generic substation excerpt with actual manufacturing steps, electrical steel, copper, winding, drying/testing, qualification, transportation and interchangeability. Separate distribution transformers from large power transformers; date lead-times and observed data. | Production/supply chain sequence; compatibility matrix; dated lead-time chart. |
| [Data center power distribution](courses/data-center-power-distribution/course.json) | I/A / P1 | 4 / 4 / 0 | Explain utility supply to racks, voltage conversion, UPS, batteries, generators, PDU, redundancy and common-mode failures. Teach power vs energy/PUE and capacity limits; avoid generic UPS manual as main content. | Power one-line with UPS bypass; N/N+1/2N fault-domain comparison. |
| [AI electricity demand](courses/ai-electricity-demand/course.json) | I/A / P0 | 4 / 4 / 1 | Define IT load, facility load, connection rating, measured PUE and utilization distinctly. Build phased fictional campus and dated LBNL/other verified demand scenarios; emphasize grid connection and local energy vs request-level figures. | Phased load and annual-energy comparison; capacity timeline and regional context. |
| [Small modular reactors](courses/small-modular-reactors/course.json) | I/A / P0 | 4 / 4 / 0 | Rebuild around power conversion, design families, modularity vs unit scale, financing, licensing status and construction milestones. Verify inclusive IAEA typical size, distinguish projects from commercial availability and qualify competing cost models. | Thermal vs electrical path; one large vs multiple modules; illustrative unit-cost learning. |
| [Microgrids](courses/microgrids/course.json) | I/A / P1 | 4 / 3 / 2 | Explain local grid components, grid-connected/islanded operation, restart, controls, dispatch and protection conceptually; example hospital or campus with essential load, energy reserve and losses. Link batteries and black start rather than reusing entire introductions. | Grid-connected vs islanded block diagrams; load-shedding and storage timeline. |
| [Circuit theory for the trading desk](courses/study-circuit-theory-for-the-trading-desk/course.json) | F/I / P0 | 9 / 9 / 1 | Preserve nine stable lesson IDs. Rebuild from voltage/current through Ohm/Kirchhoff, then define sinusoidal steady state, inductance/capacitance before complex impedance (teach their prerequisites in place or adjust order only after checking reader semantics). Derive reactance and RMS, true vs displacement PF, kW/kVA/kvar, loss implications and mathematically correct examples. | Circuit loop, node, RLC, phasors, power triangle and nonlinear waveform. |
| [Power from fuel to busbar](courses/study-power-from-fuel-to-busbar/course.json) | I / P1 | 9 / 9 / 0 | Nine existing generation readings become nine coherent plant-mechanism lessons. Follow energy, gross/net output, heat or resource constraints, ramp and outages across coal, gas, combined cycle, nuclear, hydro, solar, wind, geothermal and pumped storage. Compare efficiency and capacity factor only on stated basis. | Original energy-flow diagrams for each distinct technology, comparative dispatch table. |
| [Dispatch and the cost of a megawatt](courses/study-dispatch-and-the-cost-of-a-megawatt/course.json) | I/A / P1 | 8 / 8 / 1 | Create a single fictional fleet across eight lessons: heat rate, capacity factor, peak, peaker economics, economic dispatch, startup/minimum run constraints, balancing and reserves. Add ramp and network limitations before market application. | Fleet assumptions table, merit order, startup break-even, load/ramp, reserve time. |
| [Operating a synchronized system](courses/study-operating-a-synchronized-system/course.json) | I/A / P1 | 9 / 9 / 0 | Nine lessons: retain distribution/transmission/voltage regulation/AGC/synchronous grid/storage/renewables/demand response/variability topics but tie together through a day of grid operation. Add active/reactive power, voltage versus frequency, time scales, inverter controls, forecasting and constraints. Fix overlap with primary infrastructure readings. | Grid one-line; voltage/VAR causality; response timeline; storage state-of-charge and net load. |
| [Who runs the US grid](courses/study-who-runs-the-us-grid/course.json) | I / P0 | 11 / 11 / 0 | Eleven lessons retain FERC, NERC, RTO concepts and regional organizations. Replace institutional profiles with who decides, owns, operates, pays and bears risk; compare Georgia vertically integrated/bilateral setting with market regions. Date all jurisdiction, footprint, tariff and institutional changes. | Physical vs market maps, institutional responsibility matrix and regional case comparisons. |
| [Wholesale power and settlement](courses/study-wholesale-power-and-settlement/course.json) | I/A / P0 | 8 / 8 / 1 | Unify eight lessons with recurring two-node buyer/generator scenario, dated tariff examples, LMP energy/congestion/losses, day-ahead/real-time differences, reserves, negative prices, capacity vs energy, PPAs and block hours (last lesson title currently electricity generation). Fill missing marginal-cost formula; separate wholesale and retail billing. | Supply stack, two-node line, invoice and price-component/timing diagram. |
| [Hedging on the power desk](courses/study-hedging-on-the-power-desk/course.json) | A / P1 | 9 / 9 / 1 | Preserve nine risk topics but teach ongoing fictional generator/retailer rather than generic swaps/definitions. Reconcile physical and financial exposures, basis, volume, outages, VaR limitations, credit and collateral; date enforcement cases, distinguish allegation from findings. | Cash flow under hedge and outage; price/basis scenario table; collateral timeline. |
| [Power forecasting and market analytics](courses/study-power-forecasting-and-market-analytics/course.json) | A / P0 | 9 / 9 / 1 | Nine lessons build one rolling-origin forecast dataset. Explain issue-time/weather availability, baseline, load and price drivers, degree days, wind curve, residuals, regression, scenario correlation and backtesting; 2021 Texas case grounded in joint report and dated dispatch evidence rather than political claims. | Time series, forecast-vs-actual, residuals, forecast intervals; Texas load/availability chronology. |
| [Six hours on a power desk](courses/power-desk-six-hours/course.json) | A / P2 | 8 / 0 / 4 | Preserve all eight purpose-written chapters and reproducible six-hour case. Independent arithmetic confirmed core ledger. Check source/tariff assumptions, terminology (hourly MWh vs MW), graphics/captions and final note; add missing prerequisites/optional paths after review. No wholesale rewrite. | Retain all four existing graphics; add narrowly useful ledger bridge only if review finds need. |

## Curriculum architecture: make the existing sequence teach a system

The nine-course power-desk path is a good advanced spine, not something to discard. Arrange supplemental material in optional stages. The learner may enter at any stage. Teach terms before using them, but do not require progress or tests.

| Stage / proposed route | Existing anchors | What a reader should understand; missing depth to integrate |
| --- | --- | --- |
| 1. Electricity from first principles | Electricity basics, AC and DC, Generators, Three phase power, Circuit theory for the trading desk | Charge/field/potential, current, circuits and conservation, power vs energy, RMS/frequency/phase, magnetism, induction, impedance, three-phase and PF; bridge to industry metrics. |
| 2. From energy source to the meter | Power from fuel to busbar, Transformers and substations, High voltage transmission, HVDC, US electric grid | Compare plant energy chains, gross/net output, transform and transport, distribution feeders, circuit rating, power quality and protection principles. Distinguish generator nameplate, availability, demand and delivered energy. |
| 3. Balance and survive disturbance | Frequency synchronization, Grid inertia, Operating a synchronized system, Cascading blackouts, Black start, Microgrids | Active power/frequency vs reactive power/voltage, power-flow constraints, primary/secondary response and AGC, contingency/reserve, inertia vs inverter controls, capacity/energy, failure and restoration mechanisms. |
| 4. Supply, dispatch and investment | Baseload and peak demand, Dispatch and the cost of a megawatt, Power from fuel to busbar | Economic dispatch and commitment, constraints, heat rate, capacity factor, cost and opportunity cost, ramp, storage, capacity adequacy and reliability (not synonymous with energy production). |
| 5. Institutions and physical boundaries | Eastern Western and Texas interconnections, Who runs the US grid, US electric grid | Geography and transfer constraints, utility ownership, federal/state regulation, reliability standards, balancing areas and markets. Compare Georgia with ERCOT/PJM/CAISO without equating markets with synchronized regions. |
| 6. Markets and invoices | Power markets, Wholesale power and settlement | Explain why a marginal price differs by time/location, bilateral vs organized procurement, day-ahead and real-time ledger, congestion/losses, charges not in energy price, capacity/ancillary service and PPA terms. |
| 7. Risk, forecasting and operations | Hedging on the power desk, Power forecasting and market analytics, Six hours on a power desk | Basis, volume and credit exposure, scenario-based forecasts, honest historical backtest, consequence of forecast error, physically plausible market ledger. |
| 8. The future grid | Transformer shortages, AI electricity demand, Data center power distribution, Small modular reactors, Microgrids | Time- and location-dependent load growth, project development and queues, grid hardware supply, resilient campus power, emerging generation and control technologies; evidence vs aspirations. |

### Gaps to teach inside existing packages first

1. **Grid reliability and physical limits:** conceptual one-line diagrams, bus/feeder topology, fault isolation, protection purpose, ground/neutral distinction, contingency and restoration. No operational settings or live-work instructions. Explain voltage collapse/VAR and frequency imbalance separately. Distinguish thermal limit, stability limit and deliverability.
2. **Grid-forming vs grid-following inverters:** control behavior, available power/energy/headroom and limits; explain why neither batteries nor rotating mass alone is a complete answer. Use time-scale illustrations.
3. **Planning and construction:** resource adequacy versus operational reserve; congestion, permitting, land, transmission and interconnection studies/queues, transformer lead times, capacity and phased commissioning. Use dated local examples and actual sourced roles. Do not assert current project or regulatory timelines without official verification.
4. **Country and regional energy mix versus reliability:** annual generation share does not establish instant availability or transferable capacity. Use consistent observation periods and explain weather correlation and fuel delivery. Teach comparisons via real datasets rather than arbitrary rankings.
5. **Retail utility economics:** distinguish wholesale spot price from household/commercial tariff, demand charge, capital cost/recovery and fixed network costs; compare regulated utility and ISO case with dated tariffs and clear scope.
6. **Historical case studies:** Faraday induction, early electrification and AC/DC economics; 2003 North American blackout, 2021 Texas cold weather outages, 2024 Cuba blackout; documented grid modernization or interconnection case. Teach causes, decisions and failure/response without reducing history to dates or unattributed anecdotes.
7. **Advanced quantitative illustrations:** derive examples with defined notation and assumptions, use original diagrams, compare scenarios rather than unrelated short calculations. Add a cumulative fictional Middle Georgia utility/campus load story alongside preserved six-hour desk capstone; no learner quizzes.

Only create new packages or permanent IDs if a gap cannot be taught coherently through existing content. This audit does not approve schema changes, deletion, forced progress migration, new courses or app work. If a changed order/role could make old bookmarks or completion semantics ambiguous, propose a compatibility migration before editing. Keep existing course titles and IDs unless a safe title-only editorial improvement is explicitly documented. Source and asset changes must be versioned per affected package.

## Duplication and canonical ownership

For the 21 exact duplicate groups, a later writer must compare every occurrence against the canonical originalCourseId and use a global repository body/manifest search before any content update. Some canonical owners sit in other disciplines; do not silently rewrite those courses outside the pilot. Coordinate any required changes across the relevant packages and preserve licenses. Possible approach: maintain existing connection IDs and synchronized copies initially; later link to canonical readings only if the current SwiftUI semantics allow it. Do not make a structural migration just to eliminate duplicate bytes. The counts below are within the pilot, not a claim of global exclusivity.

| Repeated reading | Origin course ID | Pilot occurrences |
| --- | --- | ---: |
| Cascading blackouts | course-cascading-blackouts | 5 |
| Generators | course-generators | 5 |
| High voltage transmission | course-high-voltage-transmission | 5 |
| Transformers and substations | course-transformers-and-substations | 5 |
| AC and DC | course-ac-and-dc | 4 |
| Frequency synchronization | course-frequency-synchronization | 4 |
| Grid inertia | course-grid-inertia | 4 |
| AI electricity demand | course-ai-electricity-demand | 3 |
| Baseload and peak demand | course-baseload-and-peak-demand | 3 |
| Battery storage | course-battery-storage | 3 |
| Black start | course-black-start | 3 |
| Eastern Western and Texas interconnections | course-eastern-western-and-texas-interconnections | 3 |
| Electricity basics | course-electricity-basics | 3 |
| HVDC | course-hvdc | 3 |
| Microgrids | course-microgrids | 3 |
| Power markets | course-power-markets | 3 |
| Solar and wind economics | course-solar-and-wind-economics | 3 |
| Copper | course-copper | 2 |
| Data center power distribution | course-data-center-power-distribution | 2 |
| Transformer shortages | course-transformer-shortages | 2 |
| US electric grid | course-us-electric-grid | 2 |

## Production waves and acceptance

**Wave 1 — foundations and transmission:** Electricity basics, Generators, AC and DC, Three phase, Circuit theory, Transformers/substations, High voltage transmission, HVDC, US electric grid. Establish graphic and prose benchmark early; deliver one gold-standard original lesson before scaling. Fix confirmed P0 issues immediately in this wave.

**Wave 2 — physical operations and generation:** Power from fuel to busbar, Frequency synchronization, Grid inertia, Operating a synchronized system, Cascading blackouts, Black start, Microgrids, Baseload/peak and Dispatch. Maintain common examples across lessons; preserve strong Black Start. Include failure cases and dated sources.

**Wave 3 — markets and risk:** Interconnections, Who runs the US grid, Power markets, Wholesale power, Hedging, Forecasting, Six Hours capstone. Build from Wave 2 examples; preserve capstone and reproduce numbers. Apply source accuracy gates to market, tariff and policy facts.

**Wave 4 — growth and emerging infrastructure:** Transformer shortages, Data center power distribution, AI electricity demand, SMRs. Use source dates and evidence cutoffs; distinguish observed facts, estimates, projects, proposals and forecasts; connect to constraints already developed.

Production waves are logical dependencies, not a deadline or a promise to replace 160 entries independently. Earlier priority factual fixes can be performed as a narrow patch if authorized with full copy synchronization; do not postpone serious confirmed defects solely for a later wave. Each wave requires scoped review, research, original writing, verified visuals or justified N/A, independent technical/factual verification, editorial read-through, scripts and release verification. Record evidence at lesson granularity in the register; no gate passed merely by completing this audit. Avoid mass production until the first exemplar is read and feedback incorporated.

### Source starter list (reopen and check current edition before use)

- [OpenStax University Physics, AC circuits equations](https://openstax.org/books/university-physics-volume-2/pages/15-key-equations) — circuit fundamentals.
- [OpenStax electromagnetic energy](https://openstax.org/books/university-physics-volume-2/pages/16-3-energy-carried-by-electromagnetic-waves) — optional field interpretation.
- [DOE Advanced Transmission Technologies](https://www.energy.gov/oe/articles/advanced-transmission-technologies-report) — physical grid architecture, dated context.
- [FERC Energy Primer, 2024](https://www.ferc.gov/media/energy-primer-handbook-energy-market-basics) — organized and bilateral markets, terminology; use current regional tariffs and official manuals for specific rules.
- [NERC Inverter-Based Resource Performance Guideline, 2018](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/irpwg/inverter-based_resource_performance_guideline.pdf) — control modes, current limits; check more recent applicable guidance.
- [FERC/NERC 2021 cold-weather outage investigation](https://www.nerc.com/globalassets/our-work/reports/event-reports/february_2021_cold_weather_report.pdf) — primary event findings and remedies.
- [DOE Supply Chain and Market Analysis](https://www.energy.gov/oe/supply-chain-and-market-analysis) — dated distribution-transformer lead times.
- [LBNL US data center energy usage report, 2024](https://datacenters.lbl.gov/publications/2024-lbnl-data-center-energy-usage-report) — estimates and scenario ranges, not observed future demand.
- [IAEA small modular reactors, section 1.1.1](https://nucleus.iaea.org/sites/smr/Shared%20Documents/Small%20Modular%20Reactors%20a%20new%20nuclear%20energy%20paradigm.pdf#page=9) — general design definition and categories, not a current project status record.
- Existing [capstone dataset and script](examples/power-desk/README.md). For production, obtain primary historical records, regional ISO/RTO tariffs, EIA data/methodology, Georgia PSC orders and interconnection rules, manufacturer or engineering technical references, and rights-cleared visuals. Not all have been researched in this audit; no unsupported current claims are treated as confirmed.

## Appendix: pinned lesson inventory and triage

One row for all 160 entries, grouped by course. R means footer attributes a Wikipedia selection; O means that attribution marker was absent (not a guarantee of originality or accuracy). G is count of inline Markdown images. Hash is first 12 characters of complete Git blob SHA as fetched at snapshot; duplicate counts are computed using full hash. The scope decision is prospective: **Rewrite/synthesize** = replace reference prose and preserve useful examples after verification; **Synchronize/link** = coordinate exact reused body with canonical origin (no immediate ID change); **Preserve/review** = keep coherent purpose-written narrative subject to full gates. A connection row with an external origin may need a compatibility decision, not an unauthorized external rewrite.

| Lesson (stable ID) | Role | R/O | G | Blob prefix | Pilot copies | Triage |
| --- | --- | --- | ---: | --- | ---: | --- |
| [lesson-electricity-basics-001](courses/electricity-basics/lessons/001.md) | primary | R | 0 | d48cf6aa18c0 | 3 | Rewrite/synthesize |
| [lesson-electricity-basics-002](courses/electricity-basics/lessons/002.md) | connection | R | 0 | f0b425d775ad | 1 | Synchronize/link |
| [lesson-electricity-basics-003](courses/electricity-basics/lessons/003.md) | connection | R | 0 | ed809e8f4098 | 5 | Synchronize/link |
| [lesson-electricity-basics-004](courses/electricity-basics/lessons/004.md) | connection | R | 1 | a03d282ea8e2 | 5 | Synchronize/link |
| [lesson-generators-001](courses/generators/lessons/001.md) | primary | R | 0 | ed809e8f4098 | 5 | Rewrite/synthesize |
| [lesson-generators-002](courses/generators/lessons/002.md) | connection | R | 0 | d48cf6aa18c0 | 3 | Synchronize/link |
| [lesson-generators-003](courses/generators/lessons/003.md) | connection | R | 1 | 6d0629f4e547 | 4 | Synchronize/link |
| [lesson-generators-004](courses/generators/lessons/004.md) | connection | R | 0 | bb87e9f7201a | 4 | Synchronize/link |
| [lesson-ac-and-dc-001](courses/ac-and-dc/lessons/001.md) | primary | R | 0 | 8bfeec479d1d | 4 | Rewrite/synthesize |
| [lesson-ac-and-dc-002](courses/ac-and-dc/lessons/002.md) | connection | R | 0 | 060bc47e26f5 | 5 | Synchronize/link |
| [lesson-ac-and-dc-003](courses/ac-and-dc/lessons/003.md) | connection | R | 0 | b89951b6c0e6 | 3 | Synchronize/link |
| [lesson-ac-and-dc-004](courses/ac-and-dc/lessons/004.md) | connection | R | 1 | a03d282ea8e2 | 5 | Synchronize/link |
| [lesson-three-phase-power-001](courses/three-phase-power/lessons/001.md) | primary | R | 0 | 2ad010deac54 | 1 | Rewrite/synthesize |
| [lesson-three-phase-power-002](courses/three-phase-power/lessons/002.md) | connection | R | 0 | 8bfeec479d1d | 4 | Synchronize/link |
| [lesson-three-phase-power-003](courses/three-phase-power/lessons/003.md) | connection | R | 0 | ed809e8f4098 | 5 | Synchronize/link |
| [lesson-three-phase-power-004](courses/three-phase-power/lessons/004.md) | connection | R | 0 | e9eaf3d3d2ba | 2 | Synchronize/link |
| [lesson-transformers-and-substations-001](courses/transformers-and-substations/lessons/001.md) | primary | R | 0 | 060bc47e26f5 | 5 | Rewrite/synthesize |
| [lesson-transformers-and-substations-002](courses/transformers-and-substations/lessons/002.md) | connection | R | 0 | 8bfeec479d1d | 4 | Synchronize/link |
| [lesson-transformers-and-substations-003](courses/transformers-and-substations/lessons/003.md) | connection | R | 1 | a03d282ea8e2 | 5 | Synchronize/link |
| [lesson-transformers-and-substations-004](courses/transformers-and-substations/lessons/004.md) | connection | R | 0 | 8363d4391753 | 2 | Synchronize/link |
| [lesson-high-voltage-transmission-001](courses/high-voltage-transmission/lessons/001.md) | primary | R | 1 | a03d282ea8e2 | 5 | Rewrite/synthesize |
| [lesson-high-voltage-transmission-002](courses/high-voltage-transmission/lessons/002.md) | connection | R | 0 | d48cf6aa18c0 | 3 | Synchronize/link |
| [lesson-high-voltage-transmission-003](courses/high-voltage-transmission/lessons/003.md) | connection | R | 0 | 060bc47e26f5 | 5 | Synchronize/link |
| [lesson-high-voltage-transmission-004](courses/high-voltage-transmission/lessons/004.md) | connection | R | 0 | 4dec814c488f | 2 | Synchronize/link |
| [lesson-hvdc-001](courses/hvdc/lessons/001.md) | primary | R | 0 | b89951b6c0e6 | 3 | Rewrite/synthesize |
| [lesson-hvdc-002](courses/hvdc/lessons/002.md) | connection | R | 0 | 8bfeec479d1d | 4 | Synchronize/link |
| [lesson-hvdc-003](courses/hvdc/lessons/003.md) | connection | R | 0 | a461c504136f | 3 | Synchronize/link |
| [lesson-hvdc-004](courses/hvdc/lessons/004.md) | connection | R | 0 | 07ca21d80cbd | 3 | Synchronize/link |
| [lesson-us-electric-grid-001](courses/us-electric-grid/lessons/001.md) | primary | R | 0 | 4f465b285c5b | 2 | Rewrite/synthesize |
| [lesson-us-electric-grid-002](courses/us-electric-grid/lessons/002.md) | connection | R | 0 | 060bc47e26f5 | 5 | Synchronize/link |
| [lesson-us-electric-grid-003](courses/us-electric-grid/lessons/003.md) | connection | R | 0 | a461c504136f | 3 | Synchronize/link |
| [lesson-us-electric-grid-004](courses/us-electric-grid/lessons/004.md) | connection | R | 0 | 03702d591dc1 | 5 | Synchronize/link |
| [lesson-eastern-western-and-texas-interconnections-001](courses/eastern-western-and-texas-interconnections/lessons/001.md) | primary | R | 0 | a461c504136f | 3 | Rewrite/synthesize |
| [lesson-eastern-western-and-texas-interconnections-002](courses/eastern-western-and-texas-interconnections/lessons/002.md) | connection | R | 0 | 4f465b285c5b | 2 | Synchronize/link |
| [lesson-eastern-western-and-texas-interconnections-003](courses/eastern-western-and-texas-interconnections/lessons/003.md) | connection | R | 0 | b89951b6c0e6 | 3 | Synchronize/link |
| [lesson-eastern-western-and-texas-interconnections-004](courses/eastern-western-and-texas-interconnections/lessons/004.md) | connection | R | 0 | 546e68c8749a | 3 | Synchronize/link |
| [lesson-frequency-synchronization-001](courses/frequency-synchronization/lessons/001.md) | primary | R | 1 | 6d0629f4e547 | 4 | Rewrite/synthesize |
| [lesson-frequency-synchronization-002](courses/frequency-synchronization/lessons/002.md) | connection | R | 0 | ed809e8f4098 | 5 | Synchronize/link |
| [lesson-frequency-synchronization-003](courses/frequency-synchronization/lessons/003.md) | connection | R | 0 | bb87e9f7201a | 4 | Synchronize/link |
| [lesson-frequency-synchronization-004](courses/frequency-synchronization/lessons/004.md) | connection | R | 0 | 03702d591dc1 | 5 | Synchronize/link |
| [lesson-baseload-and-peak-demand-001](courses/baseload-and-peak-demand/lessons/001.md) | primary | R | 0 | 335184c025bd | 3 | Rewrite/synthesize |
| [lesson-baseload-and-peak-demand-002](courses/baseload-and-peak-demand/lessons/002.md) | connection | R | 0 | 546e68c8749a | 3 | Synchronize/link |
| [lesson-baseload-and-peak-demand-003](courses/baseload-and-peak-demand/lessons/003.md) | connection | R | 0 | 07ca21d80cbd | 3 | Synchronize/link |
| [lesson-baseload-and-peak-demand-004](courses/baseload-and-peak-demand/lessons/004.md) | connection | R | 1 | 0143fa5480d6 | 3 | Synchronize/link |
| [lesson-power-markets-001](courses/power-markets/lessons/001.md) | primary | R | 0 | 546e68c8749a | 3 | Rewrite/synthesize |
| [lesson-power-markets-002](courses/power-markets/lessons/002.md) | connection | R | 0 | 335184c025bd | 3 | Synchronize/link |
| [lesson-power-markets-003](courses/power-markets/lessons/003.md) | connection | R | 1 | a03d282ea8e2 | 5 | Synchronize/link |
| [lesson-power-markets-004](courses/power-markets/lessons/004.md) | connection | R | 0 | 5a1ec7abe7d3 | 1 | Synchronize/link |
| [lesson-grid-inertia-001](courses/grid-inertia/lessons/001.md) | primary | R | 0 | bb87e9f7201a | 4 | Rewrite/synthesize |
| [lesson-grid-inertia-002](courses/grid-inertia/lessons/002.md) | connection | R | 1 | 6d0629f4e547 | 4 | Synchronize/link |
| [lesson-grid-inertia-003](courses/grid-inertia/lessons/003.md) | connection | R | 0 | 03702d591dc1 | 5 | Synchronize/link |
| [lesson-grid-inertia-004](courses/grid-inertia/lessons/004.md) | connection | R | 1 | 0143fa5480d6 | 3 | Synchronize/link |
| [lesson-cascading-blackouts-001](courses/cascading-blackouts/lessons/001.md) | primary | R | 0 | 03702d591dc1 | 5 | Rewrite/synthesize |
| [lesson-cascading-blackouts-002](courses/cascading-blackouts/lessons/002.md) | connection | R | 1 | 6d0629f4e547 | 4 | Synchronize/link |
| [lesson-cascading-blackouts-003](courses/cascading-blackouts/lessons/003.md) | connection | R | 0 | bb87e9f7201a | 4 | Synchronize/link |
| [lesson-cascading-blackouts-004](courses/cascading-blackouts/lessons/004.md) | connection | O | 1 | cacc164712a1 | 3 | Synchronize/link |
| [lesson-black-start-001](courses/black-start/lessons/001.md) | primary | O | 1 | cacc164712a1 | 3 | Preserve/review |
| [lesson-black-start-002](courses/black-start/lessons/002.md) | connection | R | 0 | 03702d591dc1 | 5 | Synchronize/link |
| [lesson-black-start-003](courses/black-start/lessons/003.md) | connection | R | 0 | ed809e8f4098 | 5 | Synchronize/link |
| [lesson-black-start-004](courses/black-start/lessons/004.md) | connection | R | 0 | 543400d14ee5 | 3 | Synchronize/link |
| [lesson-transformer-shortages-001](courses/transformer-shortages/lessons/001.md) | primary | R | 0 | 8363d4391753 | 2 | Rewrite/synthesize |
| [lesson-transformer-shortages-002](courses/transformer-shortages/lessons/002.md) | connection | R | 0 | 060bc47e26f5 | 5 | Synchronize/link |
| [lesson-transformer-shortages-003](courses/transformer-shortages/lessons/003.md) | connection | R | 0 | 4dec814c488f | 2 | Synchronize/link |
| [lesson-transformer-shortages-004](courses/transformer-shortages/lessons/004.md) | connection | R | 0 | 8b66678d05cd | 3 | Synchronize/link |
| [lesson-data-center-power-distribution-001](courses/data-center-power-distribution/lessons/001.md) | primary | R | 0 | e9eaf3d3d2ba | 2 | Rewrite/synthesize |
| [lesson-data-center-power-distribution-002](courses/data-center-power-distribution/lessons/002.md) | connection | R | 0 | 8b66678d05cd | 3 | Synchronize/link |
| [lesson-data-center-power-distribution-003](courses/data-center-power-distribution/lessons/003.md) | connection | R | 0 | d314006d35af | 1 | Synchronize/link |
| [lesson-data-center-power-distribution-004](courses/data-center-power-distribution/lessons/004.md) | connection | R | 0 | 543400d14ee5 | 3 | Synchronize/link |
| [lesson-ai-electricity-demand-001](courses/ai-electricity-demand/lessons/001.md) | primary | R | 0 | 8b66678d05cd | 3 | Rewrite/synthesize |
| [lesson-ai-electricity-demand-002](courses/ai-electricity-demand/lessons/002.md) | connection | R | 0 | 41893ab0c709 | 1 | Synchronize/link |
| [lesson-ai-electricity-demand-003](courses/ai-electricity-demand/lessons/003.md) | connection | R | 0 | 335184c025bd | 3 | Synchronize/link |
| [lesson-ai-electricity-demand-004](courses/ai-electricity-demand/lessons/004.md) | connection | R | 1 | d90263c87521 | 1 | Synchronize/link |
| [lesson-small-modular-reactors-001](courses/small-modular-reactors/lessons/001.md) | primary | R | 0 | b4ba68605483 | 1 | Rewrite/synthesize |
| [lesson-small-modular-reactors-002](courses/small-modular-reactors/lessons/002.md) | connection | R | 0 | 67f06a903135 | 1 | Synchronize/link |
| [lesson-small-modular-reactors-003](courses/small-modular-reactors/lessons/003.md) | connection | R | 0 | 1c26c3a873e2 | 1 | Synchronize/link |
| [lesson-small-modular-reactors-004](courses/small-modular-reactors/lessons/004.md) | connection | R | 0 | fdf2745db1f2 | 1 | Synchronize/link |
| [lesson-microgrids-001](courses/microgrids/lessons/001.md) | primary | R | 0 | 543400d14ee5 | 3 | Rewrite/synthesize |
| [lesson-microgrids-002](courses/microgrids/lessons/002.md) | connection | R | 1 | 0143fa5480d6 | 3 | Synchronize/link |
| [lesson-microgrids-003](courses/microgrids/lessons/003.md) | connection | O | 1 | cacc164712a1 | 3 | Synchronize/link |
| [lesson-microgrids-004](courses/microgrids/lessons/004.md) | connection | R | 0 | 07ca21d80cbd | 3 | Synchronize/link |
| [lesson-study-circuit-theory-for-the-trading-desk-001](courses/study-circuit-theory-for-the-trading-desk/lessons/001.md) | chapter | R | 0 | 016f776736dd | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-002](courses/study-circuit-theory-for-the-trading-desk/lessons/002.md) | chapter | R | 0 | 401564344e04 | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-003](courses/study-circuit-theory-for-the-trading-desk/lessons/003.md) | chapter | R | 0 | a0e219cad932 | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-004](courses/study-circuit-theory-for-the-trading-desk/lessons/004.md) | chapter | R | 0 | 35516c542444 | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-005](courses/study-circuit-theory-for-the-trading-desk/lessons/005.md) | chapter | R | 0 | dda07dfd41d5 | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-006](courses/study-circuit-theory-for-the-trading-desk/lessons/006.md) | chapter | R | 0 | 38bac1ba5e5a | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-007](courses/study-circuit-theory-for-the-trading-desk/lessons/007.md) | chapter | R | 0 | 0ca1853e490f | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-008](courses/study-circuit-theory-for-the-trading-desk/lessons/008.md) | chapter | R | 1 | 680a93aa2ec9 | 1 | Rewrite/synthesize |
| [lesson-study-circuit-theory-for-the-trading-desk-009](courses/study-circuit-theory-for-the-trading-desk/lessons/009.md) | chapter | R | 0 | 5ed48d4142d0 | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-001](courses/study-power-from-fuel-to-busbar/lessons/001.md) | chapter | R | 0 | c2bdc0389e2e | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-002](courses/study-power-from-fuel-to-busbar/lessons/002.md) | chapter | R | 0 | d971f61dd937 | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-003](courses/study-power-from-fuel-to-busbar/lessons/003.md) | chapter | R | 0 | 800db791b86f | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-004](courses/study-power-from-fuel-to-busbar/lessons/004.md) | chapter | R | 0 | 3069fa426773 | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-005](courses/study-power-from-fuel-to-busbar/lessons/005.md) | chapter | R | 0 | 8769dfe706f0 | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-006](courses/study-power-from-fuel-to-busbar/lessons/006.md) | chapter | R | 0 | 4eaad0bdcd84 | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-007](courses/study-power-from-fuel-to-busbar/lessons/007.md) | chapter | R | 0 | 971423619b26 | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-008](courses/study-power-from-fuel-to-busbar/lessons/008.md) | chapter | R | 0 | f7121b3f2c6f | 1 | Rewrite/synthesize |
| [lesson-study-power-from-fuel-to-busbar-009](courses/study-power-from-fuel-to-busbar/lessons/009.md) | chapter | R | 0 | 39311d6337f0 | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-001](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/001.md) | chapter | R | 0 | d7cb9267a31f | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-002](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/002.md) | chapter | R | 0 | 4400795e580a | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-003](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/003.md) | chapter | R | 1 | 5e341363f63f | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-004](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/004.md) | chapter | R | 0 | d7df199a6a12 | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-005](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/005.md) | chapter | R | 0 | ceb952930040 | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-006](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/006.md) | chapter | R | 0 | dffd9b0f2fac | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-007](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/007.md) | chapter | R | 0 | aa4f0f577496 | 1 | Rewrite/synthesize |
| [lesson-study-dispatch-and-the-cost-of-a-megawatt-008](courses/study-dispatch-and-the-cost-of-a-megawatt/lessons/008.md) | chapter | R | 0 | 6a851e1f92ac | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-001](courses/study-operating-a-synchronized-system/lessons/001.md) | chapter | R | 0 | 7ecd0c282835 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-002](courses/study-operating-a-synchronized-system/lessons/002.md) | chapter | R | 0 | 366c4d4c31b4 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-003](courses/study-operating-a-synchronized-system/lessons/003.md) | chapter | R | 0 | eb096f4d30f7 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-004](courses/study-operating-a-synchronized-system/lessons/004.md) | chapter | R | 0 | 36d0235dc575 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-005](courses/study-operating-a-synchronized-system/lessons/005.md) | chapter | R | 0 | aae5019de6a3 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-006](courses/study-operating-a-synchronized-system/lessons/006.md) | chapter | R | 0 | 3ed68ae6f219 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-007](courses/study-operating-a-synchronized-system/lessons/007.md) | chapter | R | 0 | 6366e4e1778d | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-008](courses/study-operating-a-synchronized-system/lessons/008.md) | chapter | R | 0 | 70f86d975567 | 1 | Rewrite/synthesize |
| [lesson-study-operating-a-synchronized-system-009](courses/study-operating-a-synchronized-system/lessons/009.md) | chapter | R | 0 | 6ad1adaba685 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-001](courses/study-who-runs-the-us-grid/lessons/001.md) | chapter | R | 0 | 886a4fe426f9 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-002](courses/study-who-runs-the-us-grid/lessons/002.md) | chapter | R | 0 | 842e1c57ecc8 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-003](courses/study-who-runs-the-us-grid/lessons/003.md) | chapter | R | 0 | b32295b6a626 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-004](courses/study-who-runs-the-us-grid/lessons/004.md) | chapter | R | 0 | 5925d6c1f39a | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-005](courses/study-who-runs-the-us-grid/lessons/005.md) | chapter | R | 0 | 1b310aec1e0a | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-006](courses/study-who-runs-the-us-grid/lessons/006.md) | chapter | R | 0 | ca0665099ee9 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-007](courses/study-who-runs-the-us-grid/lessons/007.md) | chapter | R | 0 | a33785382cd1 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-008](courses/study-who-runs-the-us-grid/lessons/008.md) | chapter | R | 0 | 7181d050cd4e | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-009](courses/study-who-runs-the-us-grid/lessons/009.md) | chapter | R | 0 | ae6a57b16cc8 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-010](courses/study-who-runs-the-us-grid/lessons/010.md) | chapter | R | 0 | 774e2e059695 | 1 | Rewrite/synthesize |
| [lesson-study-who-runs-the-us-grid-011](courses/study-who-runs-the-us-grid/lessons/011.md) | chapter | R | 0 | fc294030ee74 | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-001](courses/study-wholesale-power-and-settlement/lessons/001.md) | chapter | R | 1 | 384d7b509dd0 | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-002](courses/study-wholesale-power-and-settlement/lessons/002.md) | chapter | R | 0 | 710df3560bd4 | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-003](courses/study-wholesale-power-and-settlement/lessons/003.md) | chapter | R | 0 | 3fa6ac0ecd44 | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-004](courses/study-wholesale-power-and-settlement/lessons/004.md) | chapter | R | 0 | c744756a668f | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-005](courses/study-wholesale-power-and-settlement/lessons/005.md) | chapter | R | 0 | a9ef003f8f5c | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-006](courses/study-wholesale-power-and-settlement/lessons/006.md) | chapter | R | 0 | 3fde40bbfaf2 | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-007](courses/study-wholesale-power-and-settlement/lessons/007.md) | chapter | R | 0 | 1bde9133a48b | 1 | Rewrite/synthesize |
| [lesson-study-wholesale-power-and-settlement-008](courses/study-wholesale-power-and-settlement/lessons/008.md) | chapter | R | 0 | a271b8debc8b | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-001](courses/study-hedging-on-the-power-desk/lessons/001.md) | chapter | R | 1 | 63335cc712b2 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-002](courses/study-hedging-on-the-power-desk/lessons/002.md) | chapter | R | 0 | 290d7d883051 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-003](courses/study-hedging-on-the-power-desk/lessons/003.md) | chapter | R | 0 | 9c9930ef8e38 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-004](courses/study-hedging-on-the-power-desk/lessons/004.md) | chapter | R | 0 | 59eebc6c6d6d | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-005](courses/study-hedging-on-the-power-desk/lessons/005.md) | chapter | R | 0 | 28e6cfff61b6 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-006](courses/study-hedging-on-the-power-desk/lessons/006.md) | chapter | R | 0 | 9b22e94c96a7 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-007](courses/study-hedging-on-the-power-desk/lessons/007.md) | chapter | R | 0 | d75b413b39e0 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-008](courses/study-hedging-on-the-power-desk/lessons/008.md) | chapter | R | 0 | 0d9c03fb8538 | 1 | Rewrite/synthesize |
| [lesson-study-hedging-on-the-power-desk-009](courses/study-hedging-on-the-power-desk/lessons/009.md) | chapter | R | 0 | dce837c7e73a | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-001](courses/study-power-forecasting-and-market-analytics/lessons/001.md) | chapter | R | 0 | a47f9565f8e8 | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-002](courses/study-power-forecasting-and-market-analytics/lessons/002.md) | chapter | R | 0 | 8a68f707ed89 | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-003](courses/study-power-forecasting-and-market-analytics/lessons/003.md) | chapter | R | 1 | bffc33e97436 | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-004](courses/study-power-forecasting-and-market-analytics/lessons/004.md) | chapter | R | 0 | 27fb2b239f71 | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-005](courses/study-power-forecasting-and-market-analytics/lessons/005.md) | chapter | R | 0 | db756ee1374d | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-006](courses/study-power-forecasting-and-market-analytics/lessons/006.md) | chapter | R | 0 | a99587e3e08f | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-007](courses/study-power-forecasting-and-market-analytics/lessons/007.md) | chapter | R | 0 | 6e8a5abd9368 | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-008](courses/study-power-forecasting-and-market-analytics/lessons/008.md) | chapter | R | 0 | 24b6dbac30ea | 1 | Rewrite/synthesize |
| [lesson-study-power-forecasting-and-market-analytics-009](courses/study-power-forecasting-and-market-analytics/lessons/009.md) | chapter | R | 0 | cb1e07d88b97 | 1 | Rewrite/synthesize |
| [lesson-power-desk-six-hours-001](courses/power-desk-six-hours/lessons/001.md) | chapter | O | 1 | 9a7dbe44f436 | 1 | Preserve/review |
| [lesson-power-desk-six-hours-002](courses/power-desk-six-hours/lessons/002.md) | chapter | O | 1 | 419acb85ed71 | 1 | Preserve/review |
| [lesson-power-desk-six-hours-003](courses/power-desk-six-hours/lessons/003.md) | chapter | O | 1 | 8f5f610e920e | 1 | Preserve/review |
| [lesson-power-desk-six-hours-004](courses/power-desk-six-hours/lessons/004.md) | chapter | O | 0 | c6d5a00e21ca | 1 | Preserve/review |
| [lesson-power-desk-six-hours-005](courses/power-desk-six-hours/lessons/005.md) | chapter | O | 1 | 7951df4f0bb9 | 1 | Preserve/review |
| [lesson-power-desk-six-hours-006](courses/power-desk-six-hours/lessons/006.md) | chapter | O | 0 | 6f4ec92bc348 | 1 | Preserve/review |
| [lesson-power-desk-six-hours-007](courses/power-desk-six-hours/lessons/007.md) | chapter | O | 0 | 1fab90c34cf9 | 1 | Preserve/review |
| [lesson-power-desk-six-hours-008](courses/power-desk-six-hours/lessons/008.md) | chapter | O | 0 | caeb5a433787 | 1 | Preserve/review |

All package Scope gates are now W in the register; the evidence here captures the initial audit and proposed architecture. F is W only on directly examined targeted verification packages. All other gates remain U. This documentation does not certify content or update catalog versions. Wave 1 production is documented in [POWER_GRIDS_WAVE_1.md](POWER_GRIDS_WAVE_1.md). Wave 2 production is documented in [POWER_GRIDS_WAVE_2.md](POWER_GRIDS_WAVE_2.md), covering generation, synchronization, reliability, and dispatch fundamentals; Electricity Basics remains unchanged by request. Wave 3 production is documented in [POWER_GRIDS_WAVE_3.md](POWER_GRIDS_WAVE_3.md), covering institutions, markets, risk, forecasting and the preserved Power Desk capstone. Wave 4 production is documented in [POWER_GRIDS_WAVE_4.md](POWER_GRIDS_WAVE_4.md), completing the four approved production waves. Scope reconciliation finds 144 of 160 entries changed within the pilot discipline and all 100 canonical pilot readings covered. Sixteen external-origin connection readings remain outside these waves; a final discipline-wide editorial audit and modernization of remaining connections are separate follow-up work, subject to approval.


Final editorial and integration audit: [POWER_GRIDS_FINAL_AUDIT.md](POWER_GRIDS_FINAL_AUDIT.md). All 16 remaining connection entries (11 canonical origins) were modernized; all 160 pilot entries reconciled and validated. Prior evidence and limitations are retained.
