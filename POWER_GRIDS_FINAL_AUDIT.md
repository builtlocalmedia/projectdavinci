# Power Grids — final editorial and integration audit

Catalog 1.9.0 · 29 December 2026 · reviewed against [main ef9fdbe](https://github.com/builtlocalmedia/projectdavinci/commit/ef9fdbef6ee98c3047d22eed26f6dfa03320d18e) and reconciled against the original [1.4.5 pilot baseline](https://github.com/builtlocalmedia/projectdavinci/commit/19edeb2a1db71e987120e654b4dd85e431a966b2).

## Result

| Measure | Final result |
|---|---:|
| Pilot packages | 29 |
| Pilot reading entries changed from 1.4.5 | 160/160 |
| Distinct canonical readings within pilot | 111 |
| Distinct instructional words before Resources | 113,465 |
| Remaining legacy connections modernized | 16 |
| New canonical cross-disciplinary lessons | 11 |
| Canonical copies synchronized across library | 55 across 45 packages |
| New instructional words before Resources | 10,510 |
| Original new graphics across modernization (four waves + audit) | 216 |
| New audit graphics | 22 |
| Pilot image placements (including reused readings) | 325 |
| Pilot source references (including reused readings) | 597 |
| Extra redundant package downloads removed | 16 (global assets retained) |
| All updated packages, including inventory-only changes | 53 |
| Reading paths | 33 (one added; original 32 unchanged) |

The four production waves covered 100 canonical readings, and 144 of the 160 pilot entries. This release adds the 11 distinct origins of the remaining 16 entries; all 160 now contain original instructional material from the modernization effort. The 60 connection entries are intentionally repeated wherever they supply context to a short course. Exact byte and source parity is verified, so there are 111 distinct readings rather than 160 separate lessons. No country profile or geopolitics primary reading is changed; the only geopolitical changes are reused European energy security connections in Europe and Russia. Preserve the existing documented Cuba parity exception outside the pilot.

## Editorial treatment of the remaining connection readings

| Canonical reading | New emphasis | New visuals |
|---|---|---:|
| Electromagnetism | Fields, flux, Faraday and Lenz, mechanical work, Maxwell | 2 |
| Copper | Resistivity, area, equal-loss mass, fabrication bottlenecks | 2 |
| Solar and wind economics | Levelized cost versus time-weighted revenue, variability, capacity contribution | 2 |
| Battery storage | Usable energy boundary, duration, efficiency, competing obligations | 2 |
| European energy security | Fuel flows, power markets, seasonal inventory, the 2022 gas shock | 2 |
| Liquid cooling | Heat path, flow and temperature rise, rejection, water versus coolant | 2 |
| AI data centers | Complementary resources, bottlenecks, utilization and facility power | 2 |
| Jevons paradox | Intensity versus activity, rebound, counterfactual | 2 |
| Nuclear fuel cycle | Civilian commercial stages, delivery constraints, licensed use and disposition | 2 |
| Uranium | Origin, material delivery and contract timing versus electricity cost | 2 |
| Economies of scale | Fixed cost, long-run scale, learning, stepwise capacity commitments | 2 |

All are newly written lessons, not excerpts or expanded glossary entries. Each has two original visuals, a fully worked example, a coherent scope, limits and resources. The [evidence ledger](examples/power-final-audit/evidence.md) identifies source documents, the claims checked, caveats and calculations. No operational specifications, current tariffs, commodity recommendations or live price forecasts are implied by hypothetical calculations.

## Sequencing and integration

- **Foundational:** electricity, fields, circuit theory, generators, alternating current, three phase, transformers and transmission. The nine-part circuit course explains impedance after junction and loop laws; introduces inductance and capacitance before deeper power factor and AC power. The introductory Electricity Basics primary body remains byte-identical to Wave 1 in accordance with user feedback. Earlier Wave 1 graphics are retained; 11 distinct Wave 1 readings have one explanatory visual each. The post-Wave-1 preference for two or more is forward-looking, not a retroactive numerical quota.
- **Intermediate:** generation, conversion losses, capacity factor, the dispatch stack, frequency and inertia, voltage, network constraints, black start, storage and variable resources. The existing generation → dispatch → operating course progression remains defensible: dispatch introduces balancing and reserve basics; operating then develops the physical network and controls. These overlapping notions are intentional scaffolding: the generation course teaches the plant, dispatch teaches the portfolio decision, operating teaches the network and response.
- **Advanced:** institutional boundaries precede market products and financial settlement; hedging follows physical exposure; analytics separates forecast publication time from hindsight; the six-hour case integrates the independent ledgers without changing the original results. The deeper optional path [From Ohm's law to the power desk](paths.json) stays unchanged.
- **Emerging infrastructure:** a new optional, 20-step reading path (From electricity to AI infrastructure and modular reactors) uses only canonical primary lesson IDs. This avoids repeated connection copies and establishes fields → generation → network → balancing → economics → industrial constraints → AI facilities and cooling → aggregate demand/rebound → uranium, fuel services, scale and SMRs. All pre-existing path steps and completion identities remain unchanged.
- **Distinctions audited:** MW versus MWh; real versus apparent power; synchronous interconnection versus market/ownership boundary; energy cost versus time/location-specific market value; instantaneous power limit versus usable storage; fuel inventory versus flow; conditional projections versus realized consumption; intensity versus aggregate demand; capital, energy and capacity economics; material deliveries versus whole-cycle fuel cost. Review across the prior wave course outlines, targeted complete readings, prior source/check evidence and the new readings confirms their complementary roles; repeated full bodies are retained solely as intentional connections.
- **Sources and metadata:** 160/160 pilot files have one final Resources section, one or more descriptive source records and at least one image. Every pilot connection matches its origin byte-for-byte; new canonical copies match across all 45 consumer packages, with per-entry IDs retained. Active source labels/URLs match Resources in order. Archived source IDs are not active or recycled.
- **Asset downloads:** 16 unused shared-asset references were removed from pilot package lists after checking Markdown and metadata. Covers, thumbnails, other referenced graphics, shared files and global records remain. No deleted assets, lesson IDs, source provenance, quizzes, programmatic assessment, schema or client changes. Patch version for download-only changes; minor version for content changes.
- **Rights:** the prior Wave 3 credit section was missing from CONTENT_CREDITS.md; restored a release-specific record. New graphics are original, reproduced by the checked-in renderer. The 110 superseded records remain in the archive.

## Evidence and verification

The [per-entry ledger](examples/power-final-audit/lesson-ledger.json) records all 160 lesson IDs, canonical origins, titles, word and figure counts, source counts and body SHA-256 digests. [Package changes](examples/power-final-audit/package-changes.json), [pruned assets](examples/power-final-audit/pruned-package-assets.json), [numerical and parity check](examples/power-final-audit/check.py), and the [source/claims evidence](examples/power-final-audit/evidence.md) are machine-readable or reproducible.

All course/lesson IDs, roles, ordering, chapter definitions and related links were compared against 1.8.0. All 160 lesson bodies were compared against 1.4.5. The 11 new canonical readings received a fresh source, calculation and prose check; all 22 graphics were rendered and inspected as small previews, with corrected electricity/gas branching, currency labels and storage-chart spacing. Previous wave review evidence remains linked rather than treating the new inventory check as independent review of every prior fact. Full repository validators passed (26 disciplines, 443 subjects, 446 packages, 2,096 lessons, 375 assets), every reading layout, Waves 1–4 regression, final audit regression, Power Desk and edition 1.4 companion checks.

**Status:** editorial production coverage and integration closure pass. The discipline is a candidate for the instructional reference standard, not externally certified. The cumulative author/source and check evidence supports the texts at their stated dates, but a new independent sentence-by-sentence factual re-audit of the 100 previously modernized canonical readings and client/device rendering were not performed in this pass. Accordingly the register's scope and validation gates pass, while evidence-limited gates retain W; do not imply blanket factual or visual certification. No native SwiftUI or local web client was run.

Published and fetched from remote main at [6319ad7](https://github.com/builtlocalmedia/projectdavinci/commit/6319ad781e5166d5aded012594378acc043d31b6); Git tree `d1779413f14526951d15739cd34bcdc9905e52e5` exactly matches the validated local snapshot.
