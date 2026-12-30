# Priority 3 modernization — Global Finance
Catalog 1.13.0 · 29 December 2026 · PDV lesson standard v1.1.0

## Scope and instructional structure

The verified 1.12.0 baseline is commit [4da2448](https://github.com/builtlocalmedia/projectdavinci/commit/4da2448289b966af297d5c2cd85f709b25f7b0c2), tree `3a1a1be3df7066e3b022d3b0194a8188993b98da`. This release reconciles all 35 Global Finance course packages and their 198 reading entries, including the 110 chapters of the 13 study courses. 181 entries require new writing; 17 retain earlier modernized bodies. Six outside-discipline origins are included so legacy reused readings do not persist. The 134 canonical readings synchronize to 219 entries in 62 packages, with no Atlas changes.

| Track | Canonical readings | New original figures |
| --- | ---: | ---: |
| Monetary, fiscal, international and interdisciplinary foundations | 24 | 48 |
| Borrowing against a home; real-estate credit; personal capital; global rates | 36 | 72 |
| Company accounts, earnings quality, business valuation and industry valuation | 33 | 66 |
| Equity-market mechanics, ownership, derivatives, event-driven analysis and worldwide earnings transmission | 41 | 82 |
| Total | 134 | 268 |

The six external origin readings are Dutch disease, comparative advantage, economic warfare, financial network infrastructure, second order thinking and labor force participation. Existing versions, primary/connection roles, chapter order, stable lesson IDs, paths, relationships and schema stay compatible. A chapter is its own canonical origin, unlike a short-course connection whose source is the primary reading of the referenced course.

## Pedagogy and verification

- Finance is taught as an institutional and mathematical system: start with a concrete puzzle, define terms, explain the mechanism, demonstrate with worked numbers and graphics, establish constraints and connect to dated evidence.
- Scenarios and invented numerical examples are explicitly educational, not investment recommendations or predictions. Financial and legal claims are scoped to the jurisdiction and date where applicable.
- Focused briefings and chapters frequently fall below the standard’s typical 800–1,500 words, without padding; the lesson-specific worked examples, causal explanations, limits and visual models are retained. Two original graphics support each rewritten reading: visualized accounting and balance-sheet relationships, settlement diagrams, rate/price relationships, comparisons, leverage scenarios, valuation sensitivities and transmission pathways. Hypothetical figures distinguish teaching inputs from empirical observations.
- Dated observations are matched to public official or primary sources. Source selection and arithmetic checks do not amount to independent certification of every factual sentence. No assessments or learner scoring introduced.

## Reproducible evidence

- [Scope plan](examples/priority3-integration/scope-plan.json), [scope ledger](examples/priority3-integration/scope-ledger.json) and [lesson ledger](examples/priority3-integration/lesson-ledger.json) identify every entry and content hash.
- [Package changes](examples/priority3-integration/package-changes.json), [retired sources](examples/priority3-integration/retired-sources.json), [pruned package assets](examples/priority3-integration/pruned-package-assets.json) retain change history. No shared assets deleted globally.
- [Integration script](examples/priority3-integration/integrate.py) and [verification script](examples/priority3-integration/check.py).
- [Macro evidence](examples/priority3-macro/EVIDENCE.md) and [renderer](examples/priority3-macro/render.py).
- [Credit track](examples/priority3-credit), [corporate track](examples/priority3-corp), [markets track](examples/priority3-market) include source/check evidence and reproducible graphics.
- Mixed-subject packages outside Global Finance have only the affected connections or external origins updated. This does not certify the other lessons within those packages.

## Release testing
Validation passed: all 446 packages, 2,096 lessons, 969 shared assets and 2,096 reading layouts; 134 canonical hashes, 219 synchronized reading hashes, all 198 scoped entries, 268 figures, 151 distinct resource URLs, 311 canonical source mentions, 465 retired source records, nine pruned package references, 90,769 canonical instructional words. Each track arithmetic/structure check passed, as did Power Grids Waves 1–4 and final audit, Priority 1 initial/final, Priority 2, Power Desk, Commodity Desk and Edition 1.4 checks. Stable metadata and all lesson IDs, related IDs, roles, order, paths and descriptors checked against the pinned baseline. Native SwiftUI device and the user's local web instance are not accessible for runtime testing. The quality register records evidence-bound gate states rather than certifying all lessons independently.

Publication: verified on remote main at [8ff2d91](https://github.com/builtlocalmedia/projectdavinci/commit/8ff2d915b6374b610fb84bbd82b07f8d70d831ce). Remote Git tree `e7e3adf316dac0544c9c9fa9fc6873b31b048165` matches the locally validated content snapshot exactly; all 268 PNG blob hashes and catalog hash matched.
