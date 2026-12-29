# Curriculum Quality Register

Current standard: [PDV lesson standard v1.1.0](PDV_LESSON_STANDARD.md); Wave 1 was reviewed under v1.0.0 · Initialized 29 December 2026

This editorial ledger tracks packages against the new instructional standard, independently of app progress or publication status. Baseline: catalog 1.4.5, [commit 313b3d1](https://github.com/builtlocalmedia/projectdavinci/commit/313b3d19c86b53bb4f0021b2a37fdd137157e71a). 386 packages and 1,736 lesson entries (which include reused readings) are in scope. Specialized atlas packages use their separate modernization workflow. Do not infer compliance from publication, a previous style review, or a passing schema validator. At initialization all gate states were unreviewed; later updates below record evidence and progress, not an assessment of overall existing lesson quality.

## How to maintain the register

- One row per stable catalog course ID, including standalone briefings. Keep archived rows and record ID migrations rather than silently losing history.
- Reconcile against the current catalog when adding, removing or updating packages. Record the actual inspected package version and immutable commit. A changed package requires re-review of affected gates; changes in shared assets or canonical reused lessons may affect multiple packages.
- Gate values: **U** = not yet reviewed; **W** = work/review underway; **P** = passed with evidence; **B** = blocked (explain why); **N/A** = genuinely not applicable (record rationale). No gate passes without evidence for the specific revision.
- A gate is P only when the entire package or an explicitly described affected subset has been reviewed; retain individual lesson status and unresolved issues in the linked evidence. The package cannot be certified while any required work remains outstanding. N/A is appropriate only for a genuinely inapplicable gate, e.g. graphics not needed in a particular reading; do not use it to bypass release requirements.
- **Scope** = outline/prerequisites/overlap/ID check; **R** = research; **Wrt** = instructional writing; **G** = graphics and rights; **F** = fact and technical verification; **E** = editorial/readability review; **V** = release validation; **Pub** = remote publication verification.
- Evidence column: link a review note, PR, or commit containing the reviewed content revision and standard version, dated source/claim checks, lesson-level findings, reviewer/pass details, calculation/visual checks, script results and app testing status. Record blockers, exceptions and next action. No private learner data. Before publishing, the first seven gates must pass or be justified N/A; Pub passes after verifying main. A package is modernized only when all gates are satisfied.
- Update the ledger in the same review/release workflow as the content, with the immutable reviewed revision and new version. If the final publication commit cannot be known before merge, append a follow-up evidence link. A docs-only initialization is not a content release.

## Pilot sequence

Power Grids is the nominated first discipline. The [Phase 2 pilot audit and modernization plan](POWER_GRIDS_MODERNIZATION_PLAN.md) inventories all 29 packages and 160 lesson entries at the pinned catalog 1.4.5 snapshot. Scope work is underway (W), with targeted factual/technical verification begun on selected packages. Wave 1 production is recorded in the [release review](POWER_GRIDS_WAVE_1.md). 17 canonical original lessons replace 41 reading entries in 17 packages; 23 new original graphics. P on mixed-package validation means the complete package technically validates, not that its unchanged lessons pass instructional gates. Pub verified on remote main at [942b5da](https://github.com/builtlocalmedia/projectdavinci/commit/942b5da249e104e419c0d5ac7764d48e6994faec); remote tree matched the validated release snapshot. Wave 2 production is recorded in the [Wave 2 release review](POWER_GRIDS_WAVE_2.md): 32 canonical readings, 51 reading entries in 17 packages. Pub verified on remote main at [518f373](https://github.com/builtlocalmedia/projectdavinci/commit/518f373d40525d1989721e05c7820d7d471d88a3); remote tree matched the validated snapshot. The country-related Cuba package was entirely excluded, leaving its existing copy unchanged. Wave 3 production is recorded in the [Wave 3 release review](POWER_GRIDS_WAVE_3.md): 47 canonical readings, 55 entries across 14 packages, 90 new figures. Pub verified on remote main at [97c3367](https://github.com/builtlocalmedia/projectdavinci/commit/97c33670a5cf79d87e7f1d5956b166a1b34d7b04); remote tree matched the validated snapshot. Wave 4 production is recorded in the [Wave 4 release review](POWER_GRIDS_WAVE_4.md): 4 canonical readings, 18 entries across 14 packages, 17 new figures. Pub verified on remote main at [7c02389](https://github.com/builtlocalmedia/projectdavinci/commit/7c02389dca17a08d9f78b35244aa39b9e3a6fafb); remote tree matched the validated snapshot. The [final editorial and integration audit](POWER_GRIDS_FINAL_AUDIT.md) reconciles all 160 pilot entries, modernizes the 16 remaining connections via 11 canonical readings and preserves ID compatibility. Pub verified on remote main at [6319ad7](https://github.com/builtlocalmedia/projectdavinci/commit/6319ad781e5166d5aded012594378acc043d31b6); remote tree matched the validated snapshot. Scope and release-validation gates pass; other gates retain their evidence-bound status, not blanket independent fact certification. The [Priority 1 review](PRIORITY1_MODERNIZATION.md) covers Energy, Critical Materials and Commodity Markets & Trading; six previously rewritten canonical lessons are preserved. The evidence ledger distinguishes all rewritten entries, retained connections, and excluded Cuba copy. Pub verified on remote main at [05d70ab](https://github.com/builtlocalmedia/projectdavinci/commit/05d70ab2004831aa9772b27b2ce42cff01a911f1); remote tree exactly matched the validated content snapshot. The [Priority 1 final connection audit](PRIORITY1_FINAL_AUDIT.md) replaces the 48 remaining external-origin readings via 33 canonical source lessons and synchronizes 175 entries plus the previously excluded Cuba Oil markets copy. All 162 Priority 1 entries now use modernized reading bodies; mixed-package gates still reflect scope and independent verification limitations. Pub verified on remote main at [1bd8445](https://github.com/builtlocalmedia/projectdavinci/commit/1bd844575dc97922cf7a1b33f86942cf4d28646b); remote tree exactly matched the validated snapshot. Unchanged packages remain at their previously reviewed baseline. Do not mark reference examples as reviewed just because they are linked in the standard.

## Baseline register

Each link opens the package manifest. The stable ID is the link label; rows are grouped by primary discipline. V is the package version at initialization, not an audited revision.

### Geopolitics (16)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-geography-of-power](courses/geography-of-power/course.json) | The Geography of Power | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-geography-of-power-short](courses/geography-of-power-short/course.json) | Geography of power | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-united-states](courses/united-states/course.json) | United States | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-china](courses/china/course.json) | China | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-russia](courses/russia/course.json) | Russia | 1.6.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-cuba](courses/cuba/course.json) | Cuba | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-north-korea](courses/north-korea/course.json) | North Korea | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-mexico](courses/mexico/course.json) | Mexico | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-south-america](courses/south-america/course.json) | South America | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-europe](courses/europe/course.json) | Europe | 1.6.0 | W | W | W | W | W | W | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-middle-east](courses/middle-east/course.json) | Middle East | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-india](courses/india/course.json) | India | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-africa](courses/africa/course.json) | Africa | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-arctic](courses/arctic/course.json) | Arctic | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-taiwan](courses/taiwan/course.json) | Taiwan | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-greenland](courses/greenland/course.json) | Greenland | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved) |

### Trade & logistics (18)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-global-shipping](courses/global-shipping/course.json) | Global shipping | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-containerization](courses/containerization/course.json) | Containerization | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-container-ship-economics](courses/container-ship-economics/course.json) | Container ship economics | 1.5.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-marine-insurance-and-freight](courses/marine-insurance-and-freight/course.json) | Marine insurance and freight | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-shipping-lanes](courses/shipping-lanes/course.json) | Shipping lanes | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-strait-of-hormuz](courses/strait-of-hormuz/course.json) | Strait of Hormuz | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; other entries preserved) |
| [course-strait-of-malacca](courses/strait-of-malacca/course.json) | Strait of Malacca | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved) |
| [course-suez-canal](courses/suez-canal/course.json) | Suez Canal | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-panama-canal](courses/panama-canal/course.json) | Panama Canal | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-turkish-straits](courses/turkish-straits/course.json) | Turkish Straits | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-bab-el-mandeb](courses/bab-el-mandeb/course.json) | Bab el Mandeb | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-ports](courses/ports/course.json) | Ports | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-us-freight-rail](courses/us-freight-rail/course.json) | US freight rail | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-air-cargo](courses/air-cargo/course.json) | Air cargo | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-just-in-time-manufacturing](courses/just-in-time-manufacturing/course.json) | Just in time manufacturing | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-supply-chain-resilience](courses/supply-chain-resilience/course.json) | Supply chain resilience | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-nearshoring-and-reshoring](courses/nearshoring-and-reshoring/course.json) | Nearshoring and reshoring | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-flags-of-convenience](courses/flags-of-convenience/course.json) | Flags of convenience | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |

### Energy (17)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-oil-markets](courses/oil-markets/course.json) | Oil markets | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-oil-extraction](courses/oil-extraction/course.json) | Oil extraction | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-oil-refining](courses/oil-refining/course.json) | Oil refining | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-brent-and-wti](courses/brent-and-wti/course.json) | Brent and WTI | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-opec-plus](courses/opec-plus/course.json) | OPEC plus | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-strategic-petroleum-reserves](courses/strategic-petroleum-reserves/course.json) | Strategic petroleum reserves | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; core + connections reconciled) |
| [course-us-shale](courses/us-shale/course.json) | US shale | 1.4.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (4 rewritten entries; 0 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-natural-gas-production](courses/natural-gas-production/course.json) | Natural gas production | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-liquefied-natural-gas](courses/liquefied-natural-gas/course.json) | Liquefied natural gas | 1.6.0 | P | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-gas-pipelines](courses/gas-pipelines/course.json) | Gas pipelines | 1.6.0 | P | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-european-energy-security](courses/european-energy-security/course.json) | European energy security | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-nuclear-fuel-cycle](courses/nuclear-fuel-cycle/course.json) | Nuclear fuel cycle | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (0 rewritten entries; 4 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-coal-and-industry](courses/coal-and-industry/course.json) | Coal and industry | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-solar-and-wind-economics](courses/solar-and-wind-economics/course.json) | Solar and wind economics | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (0 rewritten entries; 4 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-battery-storage](courses/battery-storage/course.json) | Battery storage | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-hydrogen-economics](courses/hydrogen-economics/course.json) | Hydrogen economics | 1.6.0 | P | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-freshwater-geopolitics](courses/freshwater-geopolitics/course.json) | Freshwater geopolitics | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |

### Critical materials (15)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-copper](courses/copper/course.json) | Copper | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (1/4 entries); [Wave 4](./POWER_GRIDS_WAVE_4.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (0 rewritten entries; 4 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-lithium](courses/lithium/course.json) | Lithium | 1.6.0 | P | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-cobalt](courses/cobalt/course.json) | Cobalt | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-nickel](courses/nickel/course.json) | Nickel | 1.5.0 | P | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (3 rewritten entries; 1 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-rare-earths](courses/rare-earths/course.json) | Rare earths | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-gallium](courses/gallium/course.json) | Gallium | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-germanium](courses/germanium/course.json) | Germanium | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-helium](courses/helium/course.json) | Helium | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; core + connections reconciled) |
| [course-uranium](courses/uranium/course.json) | Uranium | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (0 rewritten entries; 4 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-graphite](courses/graphite/course.json) | Graphite | 1.6.0 | P | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; core + connections reconciled) |
| [course-potash](courses/potash/course.json) | Potash | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-phosphate-rock](courses/phosphate-rock/course.json) | Phosphate rock | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-neon-gas](courses/neon-gas/course.json) | Neon gas | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-titanium](courses/titanium/course.json) | Titanium | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |
| [course-high-purity-quartz](courses/high-purity-quartz/course.json) | High purity quartz | 1.5.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; core + connections reconciled) |

### Power grids (29)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-electricity-basics](courses/electricity-basics/course.json) | Electricity basics | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (3/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 1 unused downloads removed) |
| [course-generators](courses/generators/course.json) | Generators | 1.5.1 | P | P | P | P | P | P | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (2/4 entries); [Wave 2](./POWER_GRIDS_WAVE_2.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-ac-and-dc](courses/ac-and-dc/course.json) | AC and DC | 1.4.1 | P | P | P | P | P | P | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (4/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-three-phase-power](courses/three-phase-power/course.json) | Three phase power | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (3/4 entries); [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-transformers-and-substations](courses/transformers-and-substations/course.json) | Transformers and substations | 1.5.1 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (3/4 entries); [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-high-voltage-transmission](courses/high-voltage-transmission/course.json) | High voltage transmission | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (3/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 1 unused downloads removed) |
| [course-hvdc](courses/hvdc/course.json) | HVDC | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (2/4 entries); [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-us-electric-grid](courses/us-electric-grid/course.json) | US electric grid | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (2/4 entries); [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-eastern-western-and-texas-interconnections](courses/eastern-western-and-texas-interconnections/course.json) | Eastern Western and Texas interconnections | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (2/4 entries); [Wave 3](./POWER_GRIDS_WAVE_3.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-frequency-synchronization](courses/frequency-synchronization/course.json) | Frequency synchronization | 1.5.1 | P | P | P | P | P | P | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (1/4 entries); [Wave 2](./POWER_GRIDS_WAVE_2.md) (3/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-baseload-and-peak-demand](courses/baseload-and-peak-demand/course.json) | Baseload and peak demand | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 1 unused downloads removed) |
| [course-power-markets](courses/power-markets/course.json) | Power markets | 1.7.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (1/4 entries); [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 1 unused downloads removed) |
| [course-grid-inertia](courses/grid-inertia/course.json) | Grid inertia | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (3/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 2 unused downloads removed) |
| [course-cascading-blackouts](courses/cascading-blackouts/course.json) | Cascading blackouts | 1.4.1 | P | P | P | P | P | P | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (4/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-black-start](courses/black-start/course.json) | Black start | 1.5.0 | P | P | P | P | P | P | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (1/4 entries); [Wave 2](./POWER_GRIDS_WAVE_2.md) (3/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-transformer-shortages](courses/transformer-shortages/course.json) | Transformer shortages | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (1/4 entries); [Wave 4](./POWER_GRIDS_WAVE_4.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-data-center-power-distribution](courses/data-center-power-distribution/course.json) | Data center power distribution | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Wave 4](./POWER_GRIDS_WAVE_4.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-ai-electricity-demand](courses/ai-electricity-demand/course.json) | AI electricity demand | 1.6.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries); [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 1 unused downloads removed) |
| [course-small-modular-reactors](courses/small-modular-reactors/course.json) | Small modular reactors | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (3 rewritten entries; 0 unused downloads removed) |
| [course-microgrids](courses/microgrids/course.json) | Microgrids | 1.5.0 | P | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 1 unused downloads removed) |
| [course-study-circuit-theory-for-the-trading-desk](courses/study-circuit-theory-for-the-trading-desk/course.json) | Circuit theory for the trading desk | 1.1.1 | P | P | P | P | P | P | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (9/9 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-study-power-from-fuel-to-busbar](courses/study-power-from-fuel-to-busbar/course.json) | Power from fuel to busbar | 1.1.0 | P | P | P | P | P | P | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (9/9 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-study-dispatch-and-the-cost-of-a-megawatt](courses/study-dispatch-and-the-cost-of-a-megawatt/course.json) | Dispatch and the cost of a megawatt | 1.1.1 | P | P | P | P | P | P | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (8/8 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-study-operating-a-synchronized-system](courses/study-operating-a-synchronized-system/course.json) | Operating a synchronized system | 1.1.0 | P | P | P | P | P | P | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (9/9 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-study-who-runs-the-us-grid](courses/study-who-runs-the-us-grid/course.json) | Who runs the US grid | 1.1.0 | P | P | P | P | P | P | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (11/11 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-study-wholesale-power-and-settlement](courses/study-wholesale-power-and-settlement/course.json) | Wholesale power and settlement | 1.1.0 | P | P | P | P | P | P | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (8/8 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-study-hedging-on-the-power-desk](courses/study-hedging-on-the-power-desk/course.json) | Hedging on the power desk | 1.1.0 | P | P | P | P | P | P | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (9/9 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |
| [course-study-power-forecasting-and-market-analytics](courses/study-power-forecasting-and-market-analytics/course.json) | Power forecasting and market analytics | 1.1.1 | P | P | P | P | P | P | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (9/9 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 1 unused downloads removed) |
| [course-power-desk-six-hours](courses/power-desk-six-hours/course.json) | Six hours on a power desk | 1.1.0 | P | P | P | P | P | P | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (8/8 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (0 rewritten entries; 0 unused downloads removed) |

### Artificial intelligence (46)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-ai-history](courses/ai-history/course.json) | AI history | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-machine-learning](courses/machine-learning/course.json) | Machine learning | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-supervised-and-unsupervised-learning](courses/supervised-and-unsupervised-learning/course.json) | Supervised and unsupervised learning | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-neural-networks](courses/neural-networks/course.json) | Neural networks | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-weights-and-biases](courses/weights-and-biases/course.json) | Weights and biases | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-gradient-descent](courses/gradient-descent/course.json) | Gradient descent | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-backpropagation](courses/backpropagation/course.json) | Backpropagation | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-embeddings](courses/embeddings/course.json) | Embeddings | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-probability-and-prediction](courses/probability-and-prediction/course.json) | Probability and prediction | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-transformers](courses/transformers/course.json) | Transformers | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-attention-mechanisms](courses/attention-mechanisms/course.json) | Attention mechanisms | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-tokenization](courses/tokenization/course.json) | Tokenization | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-large-language-models](courses/large-language-models/course.json) | Large language models | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-context-windows](courses/context-windows/course.json) | Context windows | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-training-vs-inference](courses/training-vs-inference/course.json) | Training vs inference | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-reinforcement-learning](courses/reinforcement-learning/course.json) | Reinforcement learning | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-post-training-and-alignment](courses/post-training-and-alignment/course.json) | Post training and alignment | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-reasoning-models](courses/reasoning-models/course.json) | Reasoning models | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-mixture-of-experts](courses/mixture-of-experts/course.json) | Mixture of experts | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-multimodal-models](courses/multimodal-models/course.json) | Multimodal models | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-agents](courses/ai-agents/course.json) | AI agents | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-world-models](courses/world-models/course.json) | World models | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-robotics-and-physical-ai](courses/robotics-and-physical-ai/course.json) | Robotics and physical AI | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-gpu-architecture](courses/gpu-architecture/course.json) | GPU architecture | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-tensor-cores](courses/tensor-cores/course.json) | Tensor cores | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-high-bandwidth-memory](courses/high-bandwidth-memory/course.json) | High bandwidth memory | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-gpu-interconnects](courses/gpu-interconnects/course.json) | GPU interconnects | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-distributed-computing](courses/distributed-computing/course.json) | Distributed computing | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-distributed-model-training](courses/distributed-model-training/course.json) | Distributed model training | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-networking](courses/ai-networking/course.json) | AI networking | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-collective-communications](courses/collective-communications/course.json) | Collective communications | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-scale-up-and-scale-out](courses/scale-up-and-scale-out/course.json) | Scale up and scale out | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-ai-data-centers](courses/ai-data-centers/course.json) | AI data centers | 1.5.0 | W | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 0 unused downloads removed) |
| [course-liquid-cooling](courses/liquid-cooling/course.json) | Liquid cooling | 1.6.0 | W | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (2 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-inference-optimization](courses/inference-optimization/course.json) | Inference optimization | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-accelerators](courses/ai-accelerators/course.json) | AI accelerators | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-frontier-model-training-costs](courses/frontier-model-training-costs/course.json) | Frontier model training costs | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-inference-economics](courses/inference-economics/course.json) | Inference economics | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-open-weights-vs-proprietary-ai](courses/open-weights-vs-proprietary-ai/course.json) | Open weights vs proprietary AI | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-sovereign-ai](courses/sovereign-ai/course.json) | Sovereign AI | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-ai-and-employment](courses/ai-and-employment/course.json) | AI and employment | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-national-security](courses/ai-national-security/course.json) | AI national security | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-artificial-general-intelligence](courses/artificial-general-intelligence/course.json) | Artificial general intelligence | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-alignment-and-existential-risk](courses/ai-alignment-and-existential-risk/course.json) | AI alignment and existential risk | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-theories-of-intelligence](courses/theories-of-intelligence/course.json) | Theories of intelligence | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-scaling-limits](courses/ai-scaling-limits/course.json) | AI scaling limits | 1.4.0 | W | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries) |

### Semiconductors (18)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-transistor-history](courses/transistor-history/course.json) | Transistor history | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-semiconductor-physics](courses/semiconductor-physics/course.json) | Semiconductor physics | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-silicon-wafers](courses/silicon-wafers/course.json) | Silicon wafers | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; other entries preserved) |
| [course-photolithography](courses/photolithography/course.json) | Photolithography | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-asml-euv](courses/asml-euv/course.json) | ASML EUV | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-chip-fabrication](courses/chip-fabrication/course.json) | Chip fabrication | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (4 entries rewritten here; other entries preserved) |
| [course-process-nodes](courses/process-nodes/course.json) | Process nodes | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-manufacturing-yield](courses/manufacturing-yield/course.json) | Manufacturing yield | 1.5.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-advanced-packaging](courses/advanced-packaging/course.json) | Advanced packaging | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-chiplets](courses/chiplets/course.json) | Chiplets | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-hbm-manufacturing](courses/hbm-manufacturing/course.json) | HBM manufacturing | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-tsmc-samsung-intel](courses/tsmc-samsung-intel/course.json) | TSMC Samsung Intel | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-fabless-business-model](courses/fabless-business-model/course.json) | Fabless business model | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-broadcom](courses/broadcom/course.json) | Broadcom | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-chipmaking-equipment](courses/chipmaking-equipment/course.json) | Chipmaking equipment | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-china-semiconductor-industry](courses/china-semiconductor-industry/course.json) | China semiconductor industry | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-chip-export-controls](courses/chip-export-controls/course.json) | Chip export controls | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-moores-law](courses/moores-law/course.json) | Moore’s law | 1.3.0 | U | U | U | U | U | U | U | U | — |

### Global finance (35)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-history-of-money](courses/history-of-money/course.json) | History of money | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-bank-money-creation](courses/bank-money-creation/course.json) | Bank money creation | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-central-banking](courses/central-banking/course.json) | Central banking | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-federal-reserve](courses/federal-reserve/course.json) | Federal Reserve | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-monetary-policy](courses/monetary-policy/course.json) | Monetary policy | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-inflation-and-deflation](courses/inflation-and-deflation/course.json) | Inflation and deflation | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-treasury-bonds](courses/treasury-bonds/course.json) | Treasury bonds | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-sovereign-debt](courses/sovereign-debt/course.json) | Sovereign debt | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-reserve-currencies](courses/reserve-currencies/course.json) | Reserve currencies | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-petrodollar](courses/petrodollar/course.json) | Petrodollar | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-foreign-exchange](courses/foreign-exchange/course.json) | Foreign exchange | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-trade-deficits](courses/trade-deficits/course.json) | Trade deficits | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-balance-of-payments](courses/balance-of-payments/course.json) | Balance of payments | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-quantitative-easing-and-tightening](courses/quantitative-easing-and-tightening/course.json) | Quantitative easing and tightening | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-economic-sanctions](courses/economic-sanctions/course.json) | Economic sanctions | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-swift-settlement](courses/swift-settlement/course.json) | SWIFT settlement | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-de-dollarization](courses/de-dollarization/course.json) | De-dollarization | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-sovereign-wealth-funds](courses/sovereign-wealth-funds/course.json) | Sovereign wealth funds | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-private-equity](courses/private-equity/course.json) | Private equity | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-banking-crises](courses/banking-crises/course.json) | Banking crises | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-tariffs](courses/tariffs/course.json) | Tariffs | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-productivity-and-growth](courses/productivity-and-growth/course.json) | Productivity and growth | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-study-borrowing-against-a-home](courses/study-borrowing-against-a-home/course.json) | Borrowing against a home | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-real-estate-credit-and-leverage](courses/study-real-estate-credit-and-leverage/course.json) | Real estate credit and leverage | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-personal-capital-allocation](courses/study-personal-capital-allocation/course.json) | Personal capital allocation | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-reading-a-company-from-its-accounts](courses/study-reading-a-company-from-its-accounts/course.json) | Reading a company from its accounts | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-earnings-quality-and-the-annual-report](courses/study-earnings-quality-and-the-annual-report/course.json) | Earnings quality and the annual report | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-how-a-stock-changes-hands](courses/study-how-a-stock-changes-hands/course.json) | How a stock changes hands | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-who-owns-the-market](courses/study-who-owns-the-market/course.json) | Who owns the market | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-derivatives-and-portfolio-risk](courses/study-derivatives-and-portfolio-risk/course.json) | Derivatives and portfolio risk | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-what-a-business-is-worth](courses/study-what-a-business-is-worth/course.json) | What a business is worth | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-valuation-across-industries](courses/study-valuation-across-industries/course.json) | Valuation across industries | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-rates-and-the-global-cycle](courses/study-rates-and-the-global-cycle/course.json) | Rates and the global cycle | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-event-driven-investing](courses/study-event-driven-investing/course.json) | Event-driven investing | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-from-world-events-to-earnings](courses/study-from-world-events-to-earnings/course.json) | From world events to earnings | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Strategy (18)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-military-strategy](courses/military-strategy/course.json) | Military strategy | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-military-logistics](courses/military-logistics/course.json) | Military logistics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-sea-power](courses/sea-power/course.json) | Sea power | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-aircraft-carriers](courses/aircraft-carriers/course.json) | Aircraft carriers | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-submarines-and-deterrence](courses/submarines-and-deterrence/course.json) | Submarines and deterrence | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-air-superiority](courses/air-superiority/course.json) | Air superiority | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-nuclear-deterrence](courses/nuclear-deterrence/course.json) | Nuclear deterrence | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-mutual-assured-destruction](courses/mutual-assured-destruction/course.json) | Mutual assured destruction | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-nato-collective-defense](courses/nato-collective-defense/course.json) | NATO collective defense | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-military-alliances](courses/military-alliances/course.json) | Military alliances | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-us-overseas-bases](courses/us-overseas-bases/course.json) | US overseas bases | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-intelligence-agencies](courses/intelligence-agencies/course.json) | Intelligence agencies | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-economic-warfare](courses/economic-warfare/course.json) | Economic warfare | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-hybrid-warfare](courses/hybrid-warfare/course.json) | Hybrid warfare | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-defense-industrial-base](courses/defense-industrial-base/course.json) | Defense industrial base | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-drone-warfare-history](courses/drone-warfare-history/course.json) | Drone warfare history | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-space-security](courses/space-security/course.json) | Space security | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-defense-procurement](courses/defense-procurement/course.json) | Defense procurement | 1.3.0 | U | U | U | U | U | U | U | U | — |

### Connectivity (15)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-submarine-cables](courses/submarine-cables/course.json) | Submarine cables | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-cable-landing-stations](courses/cable-landing-stations/course.json) | Cable landing stations | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-internet-exchange-points](courses/internet-exchange-points/course.json) | Internet exchange points | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-internet-governance](courses/internet-governance/course.json) | Internet governance | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-telecom-carriers](courses/telecom-carriers/course.json) | Telecom carriers | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-satellite-communications](courses/satellite-communications/course.json) | Satellite communications | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-leo-constellations](courses/leo-constellations/course.json) | LEO constellations | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-gps-alternatives](courses/gps-alternatives/course.json) | GPS alternatives | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-atomic-clocks](courses/atomic-clocks/course.json) | Atomic clocks | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-spectrum-allocation](courses/spectrum-allocation/course.json) | Spectrum allocation | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-telecommunications-sovereignty](courses/telecommunications-sovereignty/course.json) | Telecommunications sovereignty | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-internet-fragmentation](courses/internet-fragmentation/course.json) | Internet fragmentation | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-cloud-infrastructure](courses/cloud-infrastructure/course.json) | Cloud infrastructure | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-data-sovereignty](courses/data-sovereignty/course.json) | Data sovereignty | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-financial-network-infrastructure](courses/financial-network-infrastructure/course.json) | Financial network infrastructure | 1.3.0 | U | U | U | U | U | U | U | U | — |

### World history (29)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-renaissance](courses/renaissance/course.json) | The Renaissance in Florence | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-assyria-and-judah](courses/assyria-and-judah/course.json) | Assyria and the kingdom of Judah | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-first-civilizations](courses/first-civilizations/course.json) | First civilizations | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-mesopotamia](courses/mesopotamia/course.json) | Mesopotamia | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-ancient-egypt](courses/ancient-egypt/course.json) | Ancient Egypt | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-assyrian-empire](courses/assyrian-empire/course.json) | Assyrian Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-babylonian-empire](courses/babylonian-empire/course.json) | Babylonian Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-persian-empire](courses/persian-empire/course.json) | Persian Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ancient-greece](courses/ancient-greece/course.json) | Ancient Greece | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-alexander-the-great](courses/alexander-the-great/course.json) | Alexander the Great | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-roman-republic-and-empire](courses/roman-republic-and-empire/course.json) | Roman Republic and Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-byzantine-empire](courses/byzantine-empire/course.json) | Byzantine Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-islamic-golden-age](courses/islamic-golden-age/course.json) | Islamic Golden Age | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-mongol-empire](courses/mongol-empire/course.json) | Mongol Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ottoman-empire](courses/ottoman-empire/course.json) | Ottoman Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-renaissance-short](courses/renaissance-short/course.json) | Renaissance | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-age-of-exploration](courses/age-of-exploration/course.json) | Age of exploration | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-enlightenment](courses/enlightenment/course.json) | Enlightenment | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-industrial-revolution](courses/industrial-revolution/course.json) | Industrial Revolution | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-british-empire](courses/british-empire/course.json) | British Empire | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-american-revolution](courses/american-revolution/course.json) | American Revolution | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-napoleonic-wars](courses/napoleonic-wars/course.json) | Napoleonic Wars | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-world-war-i](courses/world-war-i/course.json) | World War I | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-world-war-ii](courses/world-war-ii/course.json) | World War II | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-cold-war](courses/cold-war/course.json) | Cold War | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-soviet-collapse](courses/soviet-collapse/course.json) | Soviet collapse | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-post-cold-war-order](courses/post-cold-war-order/course.json) | Post Cold War order | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-history-of-commerce-and-credit](courses/history-of-commerce-and-credit/course.json) | The History of Commerce and Credit | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-history-of-knowledge-and-technology](courses/history-of-knowledge-and-technology/course.json) | The History of Knowledge and Technology | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Physics & engineering (22)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-classical-mechanics](courses/classical-mechanics/course.json) | Classical mechanics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-thermodynamics](courses/thermodynamics/course.json) | Thermodynamics | 1.5.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-entropy](courses/entropy/course.json) | Entropy | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-electromagnetism](courses/electromagnetism/course.json) | Electromagnetism | 1.6.0 | W | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (2/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-nuclear-fission-and-fusion](courses/nuclear-fission-and-fusion/course.json) | Nuclear fission and fusion | 1.6.0 | W | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-quantum-mechanics](courses/quantum-mechanics/course.json) | Quantum mechanics | 1.5.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-general-and-special-relativity](courses/general-and-special-relativity/course.json) | General and special relativity | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-nature-of-time](courses/nature-of-time/course.json) | Nature of time | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-rocket-propulsion](courses/rocket-propulsion/course.json) | Rocket propulsion | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-jet-engines](courses/jet-engines/course.json) | Jet engines | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-aerodynamics](courses/aerodynamics/course.json) | Aerodynamics | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-radar](courses/radar/course.json) | Radar | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-sonar](courses/sonar/course.json) | Sonar | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-lasers](courses/lasers/course.json) | Lasers | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-fiber-optics](courses/fiber-optics/course.json) | Fiber optics | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-structural-engineering](courses/structural-engineering/course.json) | Structural engineering | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-megaprojects](courses/megaprojects/course.json) | Megaprojects | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-materials-science](courses/materials-science/course.json) | Materials science | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-robotics-and-automation](courses/robotics-and-automation/course.json) | Robotics and automation | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-study-motion-and-the-forces-in-a-fluid](courses/study-motion-and-the-forces-in-a-fluid/course.json) | Motion and the forces in a fluid | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-heat-fields-and-matter](courses/study-heat-fields-and-matter/course.json) | Heat, fields and matter | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-from-atoms-to-structures](courses/study-from-atoms-to-structures/course.json) | From atoms to structures | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Space (16)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-orbital-mechanics](courses/orbital-mechanics/course.json) | Orbital mechanics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-satellites-in-orbit](courses/satellites-in-orbit/course.json) | Satellites in orbit | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-orbital-regimes](courses/orbital-regimes/course.json) | Orbital regimes | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-reusable-rockets](courses/reusable-rockets/course.json) | Reusable rockets | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-launch-economics](courses/launch-economics/course.json) | Launch economics | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-apollo-program](courses/apollo-program/course.json) | Apollo program | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-space-race](courses/space-race/course.json) | Space race | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-spacex-commercial-spaceflight](courses/spacex-commercial-spaceflight/course.json) | SpaceX commercial spaceflight | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-china-space-program](courses/china-space-program/course.json) | China space program | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-lunar-economics](courses/lunar-economics/course.json) | Lunar economics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-asteroid-mining](courses/asteroid-mining/course.json) | Asteroid mining | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved) |
| [course-space-debris](courses/space-debris/course.json) | Space debris | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-planetary-defense](courses/planetary-defense/course.json) | Planetary defense | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-space-solar-power](courses/space-solar-power/course.json) | Space solar power | 1.5.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-mars-colonization](courses/mars-colonization/course.json) | Mars colonization | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-extraterrestrial-intelligence](courses/extraterrestrial-intelligence/course.json) | Extraterrestrial intelligence | 1.3.0 | U | U | U | U | U | U | U | U | — |

### Food & water (16)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-global-food-production](courses/global-food-production/course.json) | Global food production | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-agricultural-economics](courses/agricultural-economics/course.json) | Agricultural economics | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; other entries preserved) |
| [course-grain-and-soybean-markets](courses/grain-and-soybean-markets/course.json) | Grain and soybean markets | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-fertilizer-production](courses/fertilizer-production/course.json) | Fertilizer production | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-haber-bosch-process](courses/haber-bosch-process/course.json) | Haber Bosch process | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (2 rewritten entries; 2 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-natural-gas-and-food-security](courses/natural-gas-and-food-security/course.json) | Natural gas and food security | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; other entries preserved) |
| [course-agricultural-supply-chains](courses/agricultural-supply-chains/course.json) | Agricultural supply chains | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-grain-exporters](courses/grain-exporters/course.json) | Grain exporters | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-ukrainian-agriculture](courses/ukrainian-agriculture/course.json) | Ukrainian agriculture | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-water-scarcity](courses/water-scarcity/course.json) | Water scarcity | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved) |
| [course-aquifer-depletion](courses/aquifer-depletion/course.json) | Aquifer depletion | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-desalination](courses/desalination/course.json) | Desalination | 1.5.0 | W | W | W | W | W | W | P | P | [Wave 3](./POWER_GRIDS_WAVE_3.md) (1/4 entries); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-transboundary-river-disputes](courses/transboundary-river-disputes/course.json) | Transboundary river disputes | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (3 entries rewritten here; other entries preserved) |
| [course-nile-water-politics](courses/nile-water-politics/course.json) | Nile water politics | 1.5.0 | W | W | W | W | W | W | P | P | [Wave 1](./POWER_GRIDS_WAVE_1.md) (1/4 entries); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-agricultural-automation](courses/agricultural-automation/course.json) | Agricultural automation | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-fisheries](courses/fisheries/course.json) | Fisheries | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |

### Demographics (15)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-population-growth-and-decline](courses/population-growth-and-decline/course.json) | Population growth and decline | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-fertility-rates](courses/fertility-rates/course.json) | Fertility rates | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-population-aging](courses/population-aging/course.json) | Population aging | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-china-demographics](courses/china-demographics/course.json) | China demographics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-japan-demographics](courses/japan-demographics/course.json) | Japan demographics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-india-demographics](courses/india-demographics/course.json) | India demographics | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-africa-population](courses/africa-population/course.json) | Africa population | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-migration](courses/migration/course.json) | Migration | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-urbanization](courses/urbanization/course.json) | Urbanization | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-labor-force-participation](courses/labor-force-participation/course.json) | Labor force participation | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-social-mobility](courses/social-mobility/course.json) | Social mobility | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-housing-affordability](courses/housing-affordability/course.json) | Housing affordability | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-pension-systems](courses/pension-systems/course.json) | Pension systems | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-automation-and-labor-shortages](courses/automation-and-labor-shortages/course.json) | Automation and labor shortages | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-demographics-and-military-power](courses/demographics-and-military-power/course.json) | Demographics and military power | 1.3.0 | U | U | U | U | U | U | U | U | — |

### Ideas & religion (18)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-western-philosophy-origins](courses/western-philosophy-origins/course.json) | Western philosophy origins | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-socrates-plato-aristotle](courses/socrates-plato-aristotle/course.json) | Socrates Plato Aristotle | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-stoicism](courses/stoicism/course.json) | Stoicism | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-epistemology](courses/epistemology/course.json) | Epistemology | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-logic](courses/logic/course.json) | Logic | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-christianity-history](courses/christianity-history/course.json) | Christianity history | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-biblical-archaeology](courses/biblical-archaeology/course.json) | Biblical archaeology | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-old-testament-historical-context](courses/old-testament-historical-context/course.json) | Old Testament historical context | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-islam-origins](courses/islam-origins/course.json) | Islam origins | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-judaism-history](courses/judaism-history/course.json) | Judaism history | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-protestant-reformation](courses/protestant-reformation/course.json) | Protestant Reformation | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-capitalism](courses/capitalism/course.json) | Capitalism | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-socialism-and-communism](courses/socialism-and-communism/course.json) | Socialism and communism | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-nationalism](courses/nationalism/course.json) | Nationalism | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-classical-liberalism](courses/classical-liberalism/course.json) | Classical liberalism | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-authoritarianism](courses/authoritarianism/course.json) | Authoritarianism | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-democracy-and-republicanism](courses/democracy-and-republicanism/course.json) | Democracy and republicanism | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-ai-ethics](courses/ai-ethics/course.json) | AI ethics | 1.3.0 | U | U | U | U | U | U | U | U | — |

### Mental models (20)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-game-theory](courses/game-theory/course.json) | Game theory | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-complex-systems](courses/complex-systems/course.json) | Complex systems | 1.4.0 | W | W | W | W | W | W | P | P | [Wave 2](./POWER_GRIDS_WAVE_2.md) (1/4 entries) |
| [course-butterfly-effect](courses/butterfly-effect/course.json) | Butterfly effect | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-network-effects](courses/network-effects/course.json) | Network effects | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-tragedy-of-the-commons](courses/tragedy-of-the-commons/course.json) | Tragedy of the commons | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-security-dilemma](courses/security-dilemma/course.json) | Security dilemma | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-resource-curse](courses/resource-curse/course.json) | Resource curse | 1.5.0 | U | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (1 rewritten entries; 3 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-dutch-disease](courses/dutch-disease/course.json) | Dutch disease | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-creative-destruction](courses/creative-destruction/course.json) | Creative destruction | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-middle-income-trap](courses/middle-income-trap/course.json) | Middle income trap | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-thucydides-trap](courses/thucydides-trap/course.json) | Thucydides trap | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-jevons-paradox](courses/jevons-paradox/course.json) | Jevons paradox | 1.5.0 | W | W | W | W | W | W | P | P | [Wave 4](./POWER_GRIDS_WAVE_4.md) (1/4 entries); [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-lindy-effect](courses/lindy-effect/course.json) | Lindy effect | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-black-swans](courses/black-swans/course.json) | Black swans | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-second-order-thinking](courses/second-order-thinking/course.json) | Second order thinking | 1.4.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed) |
| [course-bayesian-reasoning](courses/bayesian-reasoning/course.json) | Bayesian reasoning | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-information-asymmetry](courses/information-asymmetry/course.json) | Information asymmetry | 1.4.0 | U | W | W | W | W | W | P | P | [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (2 entries rewritten here; other entries preserved) |
| [course-comparative-advantage](courses/comparative-advantage/course.json) | Comparative advantage | 1.3.0 | U | U | U | U | U | U | U | U | — |
| [course-economies-of-scale](courses/economies-of-scale/course.json) | Economies of scale | 1.5.0 | U | W | W | W | W | W | P | P | [Final audit](./POWER_GRIDS_FINAL_AUDIT.md) (1 rewritten entries; 0 unused downloads removed); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (1 entries rewritten here; other entries preserved) |
| [course-path-dependence](courses/path-dependence/course.json) | Path dependence | 1.3.0 | U | U | U | U | U | U | U | U | — |

### Frontier engineering (4)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-study-vacuum-tube-transportation](courses/study-vacuum-tube-transportation/course.json) | Vacuum tube transportation | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-hyperloop](courses/study-hyperloop/course.json) | Hyperloop | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-transatlantic-tunnels](courses/study-transatlantic-tunnels/course.json) | Transatlantic tunnels | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-autonomous-shipping](courses/study-autonomous-shipping/course.json) | Autonomous shipping | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Commodity markets & trading (4)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-study-the-physical-commodity-desk](courses/study-the-physical-commodity-desk/course.json) | The physical commodity desk | 1.1.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (10 rewritten entries; 0 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-study-crude-gas-and-the-price-of-distance](courses/study-crude-gas-and-the-price-of-distance/course.json) | Crude, gas and the price of distance | 1.1.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (9 rewritten entries; 0 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-study-trading-metals-and-minerals](courses/study-trading-metals-and-minerals/course.json) | Trading metals and minerals | 1.1.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (7 rewritten entries; 0 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |
| [course-study-grain-storage-and-the-merchant-house](courses/study-grain-storage-and-the-merchant-house/course.json) | Grain, storage and the merchant house | 1.1.0 | P | W | W | W | W | W | P | P | [Priority 1 review](./PRIORITY1_MODERNIZATION.md) (8 rewritten entries; 0 preserved); [Priority 1 connection audit](./PRIORITY1_FINAL_AUDIT.md) (0 entries rewritten here; core + connections reconciled) |

### Economic geography (3)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-study-how-a-city-earns-its-location](courses/study-how-a-city-earns-its-location/course.json) | How a city earns its location | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-location-decisions-and-regional-wealth](courses/study-location-decisions-and-regional-wealth/course.json) | Location decisions and regional wealth | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-geography-of-opportunity](courses/geography-of-opportunity/course.json) | The Geography of Opportunity | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Strategic resources & industrial civilization (2)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-study-the-industrial-foundations-of-civilization](courses/study-the-industrial-foundations-of-civilization/course.json) | The industrial foundations of civilization | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-who-makes-the-machines](courses/study-who-makes-the-machines/course.json) | Who makes the machines | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Intelligence for consulting (2)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-study-intelligence-analysis-for-consultants](courses/study-intelligence-analysis-for-consultants/course.json) | Intelligence analysis for consultants | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-study-advising-a-client-under-uncertainty](courses/study-advising-a-client-under-uncertainty/course.json) | Advising a client under uncertainty | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Cybersecurity & cyber intelligence (6)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-cyber-russia-and-the-business-of-espionage](courses/cyber-russia-and-the-business-of-espionage/course.json) | Russia and the business of espionage | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-cyber-china-telecommunications-and-critical-services](courses/cyber-china-telecommunications-and-critical-services/course.json) | China, telecommunications and critical services | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-cyber-north-korea-iran-and-western-intelligence](courses/cyber-north-korea-iran-and-western-intelligence/course.json) | North Korea, Iran and Western intelligence | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-cyber-incidents-that-changed-risk-management](courses/cyber-incidents-that-changed-risk-management/course.json) | Incidents that changed risk management | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-cyber-threat-intelligence-and-defensive-decisions](courses/cyber-threat-intelligence-and-defensive-decisions/course.json) | Threat intelligence and defensive decisions | 1.0.0 | U | U | U | U | U | U | U | U | — |
| [course-cyber-cyber-exposure-in-a-consulting-engagement](courses/cyber-cyber-exposure-in-a-consulting-engagement/course.json) | Cyber exposure in a consulting engagement | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Strategic foresight & forecasting (1)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-strategic-foresight-and-forecasting](courses/strategic-foresight-and-forecasting/course.json) | Strategic Foresight & Forecasting | 1.0.0 | U | U | U | U | U | U | U | U | — |

### Human decision-making & behavioral economics (1)

| Course ID | Title | Version | Scope | R | Wrt | G | F | E | V | Pub | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [course-human-decision-making-and-behavioral-economics](courses/human-decision-making-and-behavioral-economics/course.json) | Human Decision-Making & Behavioral Economics | 1.0.0 | U | U | U | U | U | U | U | U | — |

