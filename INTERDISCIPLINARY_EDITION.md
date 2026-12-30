# Edition 1.17.0 — Interdisciplinary casebooks

30 December 2026 · Standard [PDV lesson standard v1.1.0](PDV_LESSON_STANDARD.md).

## Scope and architecture

Approved following the six modernization priorities. This is additive to catalog 1.16.0, verified remote main at [5d70356](https://github.com/builtlocalmedia/projectdavinci/commit/5d7035658c315c78b8aaf355147b427e75ff1683), tree `fb39e4618fdb3dc8f8de3c0a2b1cf0d89ba7188d`. Six new five-chapter courses are grouped into Interdisciplinary studies, not inserted into the prior priority scopes. The six subjects, suggested reading path, course-level related links and chapter-level references point to existing canonical material without copying or modifying its text. No new quizzes, client features, schema changes or third-party assets.

| Course | Principal connection |
|---|---|
| [How Nations Become Wealthy](courses/how-nations-become-wealthy/course.json) | Institutions, energy, trade, capabilities and capital formation |
| [Why Great Civilizations Decline](courses/why-great-civilizations-decline/course.json) | Public revenue, resilience, environment, state capacity and productivity |
| [The Hidden Systems Behind Civilization](courses/the-hidden-systems-behind-civilization/course.json) | Water, materials, energy, freight, urban economics and finance |
| [Anatomy of a Global Economic Crisis](courses/anatomy-of-a-global-economic-crisis/course.json) | Household credit, bank funding, trade, currencies and policy |
| [From Geopolitical Event to Corporate Earnings](courses/from-geopolitical-event-to-corporate-earnings/course.json) | Historical corporate disclosures connect event, operational mechanism and financial result |
| [The Economics of Strategic Technologies](courses/the-economics-of-strategic-technologies/course.json) | Chips, compute economics, electricity contracts, productivity and public investment |

Release totals: 452 packages, 2,126 lesson entries, 27 disciplines, 449 subjects, 1,229 registered shared assets and 34 optional paths. The new edition adds 34,573 indexed words (including headings, alternative text and resources), 60 original figures, 83 source references and 85 chapter-level connections to existing canonical courses.

## Overlap and editorial method

The existing *From World Events to Earnings* is a methodological course; the new corporate earnings casebook applies the method to dated company disclosures rather than duplicating those readings. Wealth and decline casebooks compare distinct historical institutions and avoid one-factor theories; the hidden systems casebook uses a recurring fictional town as the bridge between public-health engineering, materials, logistics and municipal finance. Crisis and technology casebooks turn the physical, balance-sheet and institutional relationships into quantitative illustrations. All observed figures are distinguished from fictional models and projections; case evidence does not imply universal causality.

New chapters use locally stored original figures with descriptive alternate text and explanatory prose. Resources are collected in the normal footer with matching source metadata. The new catalog entries retain versioned manifests, relative Markdown, local PNGs, stable IDs and SHA-256 inventories; all are platform neutral. No native or local web-instance runtime test was performed.

## Track evidence and reproduction

- [Wealth and decline](examples/interdisciplinary-history/EVIDENCE.md) — lesson evidence and reproducible graphics.
- [Crisis and corporate earnings](examples/interdisciplinary-finance/EVIDENCE.md) — case evidence and reproducible graphics.
- [Hidden systems](examples/interdisciplinary-hidden/REVIEW.md) — lesson-level research and calculations, [renderer](examples/interdisciplinary-hidden/render.py), [verifier](examples/interdisciplinary-hidden/verify.py).
- [Strategic technologies](examples/interdisciplinary-tech/EVIDENCE.md) — source and calculation ledger, [renderer](examples/interdisciplinary-tech/render.py).
- [Baseline ledger](examples/interdisciplinary-integration/baseline.json) and [lesson ledger](examples/interdisciplinary-integration/lesson-ledger.json) pin identities, body hashes and figure references. [Edition-specific verifier](examples/interdisciplinary-integration/check.py) checks preservation, explicit cross-links, resource parity, no duplicated new bodies, and numerical anchors. The builder is retained for audit and requires the pinned Git tree.

Prior priority verifiers retain their exact original scoped counts, IDs, hashes and synchronized-body checks; their global lower-bound checks permit additional courses. The new verifier separately proves that all 446 original catalog entries and 2,096 lesson identities are unchanged. Standard schema and inventory validation verifies the preserved manifest and original file hashes.

## Editorial gate boundaries

The scope and technical release verification gates record concrete pass evidence. Source-based factual review, writing and visual inspection were performed by the producing tracks and integration editor; there has not been a separate exhaustive domain-expert audit of every historical interpretation or claim. As in previous releases, the register keeps those gates evidence-bound rather than certifying independent expert review that has not occurred. See the per-track notes for the limitations and source vintage.

## Verified release

- Content commit: [e1d3d4a](https://github.com/builtlocalmedia/projectdavinci/commit/e1d3d4ac001aa0e775126df850b42971ced76c29), confirmed as main after update; GitHub tree `7a3c806fcfc3c03910a7ac537ab88e9c730be987` exactly matched local validated tree, all 60 new PNG hashes matched.
- PASS: complete schema/metadata/file/digest validator (27 disciplines, 449 subjects, 452 packages, 2,126 lessons, 1,229 assets); all 2,126 reading layouts; edition-specific baseline and source/figure/related checks.
- PASS: interdisciplinary history, finance, hidden systems verifiers and strategic-tech arithmetic in integration check; Power Grids waves 1–4 and final audit, Priorities 1 initial/final and 2–6, power and commodity desk examples and Edition 1.4 geographic calculations. All scope ledgers unchanged.
- Visual review: track authors and integration editor inspected contact sheets; corrected the clipped Western Rome chart label and rechecked full-size output. Source observations versus hypothetical models distinguished. No native or local web runtime test, no blanket independent expert fact certification.
