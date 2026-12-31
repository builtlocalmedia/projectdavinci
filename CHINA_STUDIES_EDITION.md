# Edition 1.18.0 — China Studies

The approved three-tier China-specific interdisciplinary curriculum adds 19 new casebooks, four newly written chapters per course and two original teaching figures per chapter. The tiers are optional reading sequences rather than prerequisites. The new discipline makes the casebooks discoverable together without moving the original regional and technical courses.

## Curriculum

### Tier 1 — Economic foundations

- [China’s Great Economic Transformation](courses/china-great-economic-transformation/course.json) — Follow rural reform, industrialization, trade integration and the transition towards higher productivity.
- [Inside China’s Manufacturing Machine](courses/inside-chinas-manufacturing-machine/course.json) — Understand industrial clusters, scale, yield, automation and delivered costs.
- [Understanding China’s Financial System](courses/understanding-chinas-financial-system/course.json) — Trace bank balance sheets, monetary policy, nonbank credit and currency markets.
- [China’s Property Market and Debt Problem](courses/chinas-property-market-and-debt-problem/course.json) — Explain land rights, developer funding, local-government debt and balance-sheet adjustment.
- [China’s Demographic Future](courses/chinas-demographic-future/course.json) — Understand fertility, migration, aging, pensions and productivity scenarios.

### Tier 2 — Industrial systems and resources

- [China’s Electric Vehicle Revolution](courses/chinas-electric-vehicle-revolution/course.json) — Explore demand, battery technology, vertically integrated manufacturing and trade.
- [China’s Critical Materials Empire](courses/chinas-critical-materials-empire/course.json) — Follow mineral extraction through processing, industrial demand and recycling.
- [China’s Energy and Power Systems](courses/chinas-energy-and-power-systems/course.json) — Connect electricity generation, grid economics, demand and fuel markets.
- [China’s Quest for Technological Self-Sufficiency](courses/chinas-quest-for-technological-self-sufficiency/course.json) — Examine technological capability, semiconductor ecosystems, automation and research policy.
- [China’s Infrastructure Revolution](courses/chinas-infrastructure-revolution/course.json) — Investigate transport networks, urban investment, project finance and lifecycle economics.
- [China’s Food and Water Security](courses/chinas-food-and-water-security/course.json) — Connect farming productivity, imported feed, water allocation and resilience.

### Tier 3 — Institutions, global relations and society

- [How China Is Governed](courses/how-china-is-governed/course.json) — Understand party-state institutions, regional implementation, policy planning and accountability.
- [State Capitalism: The Chinese Model](courses/state-capitalism-the-chinese-model/course.json) — Distinguish state ownership, corporate control, public investment and private-sector competition.
- [China and the Global South](courses/china-and-the-global-south/course.json) — Explore infrastructure finance, sovereign debt and commodity trade across regions.
- [The US–China Economic Relationship](courses/the-us-china-economic-relationship/course.json) — Explain trade balances, jobs, tariffs, technology restrictions and diversification.
- [China and Its Neighbors](courses/china-and-its-neighbors/course.json) — Compare regional production, trade integration and energy relationships.
- [China’s Maritime Economy](courses/chinas-maritime-economy/course.json) — Follow ports, shipbuilding, terminal financial results and resource freight economics.
- [The Chinese Consumer Economy](courses/the-chinese-consumer-economy/course.json) — Connect household income, consumption, digital commerce and retail incentives.
- [The History of Modern China](courses/the-history-of-modern-china/course.json) — Trace the late Qing, Republican era, Mao-era institutions and reform-era transformation.

## Overlap and scope

Existing China geopolitics, the Atlas profile, China demographics, the semiconductor industry, the China space program and the China telecommunications/cybersecurity readings are retained without changes. The new casebooks expand the mechanisms: rural and industrial reform, credit and property cash flow, demographics and productivity, battery chemistry and manufacturing economics, processing and energy economics, infrastructure returns, food and water, the party-state and enterprise ownership, regional trade, firm accounts, consumer demand and historical institutional change. The chronology course situates earlier and later political systems without assuming all economic outcomes had one cause. The lesson-level related references connect to canonical existing package IDs; new-course connections and optional paths link the studies without duplicate embedded readings. The new course labels are introductory in the existing schema, not claims of mastery or exhaustive country coverage.

Readers get original explanatory diagrams and dated observations, source-linked worked examples, limitations, alternative explanations and a natural progression across chapters. These figures explain concepts and historical aggregates rather than mapping sensitive real-world infrastructure. No quizzes, mandatory exercises, platform-specific markup or app changes are introduced. The exact source records mirror the reader-facing Resources sections.

## Evidence and reproducibility

- [Economic foundations](examples/china-economy/EVIDENCE.md) — source and arithmetic evidence; [renderer](examples/china-economy/render.py).
- [Industrial and resource systems](examples/china-industry/EVIDENCE.md) — source and arithmetic evidence; [renderer](examples/china-industry/render.py).
- [Governance, state capital and foreign relations](examples/china-governance/EVIDENCE.md) — source and arithmetic evidence; [renderer](examples/china-governance/render.py).
- [Maritime, consumer and historical society](examples/china-society/EVIDENCE.md) — source evidence; [renderer](examples/china-society/render.py), [arithmetic verifier](examples/china-society/verify.py).
- [Baseline ledger](examples/china-integration/baseline.json), [lesson ledger](examples/china-integration/lesson-ledger.json), [integration verifier](examples/china-integration/check.py), and [builder](examples/china-integration/build.py) pin the prior tree and check new content.

Historical statistics have specific dates and definitions. Official government records are useful but not infallible; competing interpretations and independent evidence are used where relevant. Hypothetical cash flows, economic scenarios and diagrams are not historical measurements nor predictions. Visual and source-based factual reviews are performed by the producing tracks and integration editor; this is not a blanket independent domain-expert certification. Native iOS and local web rendering are not runtime-tested in this release.

## Verification

Validated release totals: 471 packages, 2,202 lesson entries, 28 disciplines, 468 subjects, 1,381 shared assets and 37 optional paths. The edition adds 78,209 indexed words (including headings, alt text and resources), 225 source references and 153 lesson-level links to existing canonical courses.

PASS: additive ledger (all 452 original catalog records and 2,126 previous lesson IDs preserved), full schema and file digest validator, all 2,202 layouts, original figure ledger, track arithmetic checks and historical integration regressions. Published and verified on GitHub main at [b24f4b6](https://github.com/builtlocalmedia/projectdavinci/commit/b24f4b67dcc81c6b6ad01256db9c8e7af2332fd1); exact content tree `cf2774b08f8c30b06983a2c3d1338c82bec3b85c` matched the validated local Git tree, including all 152 new PNG blob hashes. Track authors and integration editor inspected contact sheets; source URL corrections and consumer-policy diagram clarification included.
