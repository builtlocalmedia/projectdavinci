# Priority 2 — Semiconductors and Artificial Intelligence

Catalog 1.12.0 · 29 December 2026 · [PDV lesson standard 1.1.0](PDV_LESSON_STANDARD.md) · baseline [9230ef2](https://github.com/builtlocalmedia/projectdavinci/commit/9230ef2ea77085b689aa4659d0d05b43f3e7a470).

## Scope

| Discipline | Packages | Lesson entries | New canonical originals |
| --- | ---: | ---: | ---: |
| Semiconductors | 18 | 72 | 11 |
| Artificial Intelligence | 46 | 184 | 44 |
| Additional external canonical origins | — | — | 15 |
| Total Priority 2 | 64 | 256 | 70 |

Nine previously modernized core originals and 36 additional previously modernized scope entries are retained intact (45 reading entries total). All 211 legacy scope entries are replaced. This release synchronizes all 303 affected reading entries (70 primary and 233 connection copies) across 117 packages. The user explicitly approved 15 external canonical origins, including the older China and Taiwan geopolitics topics, so that the 19 previously legacy external connections are no longer deferred. No Atlas content, Power Grids or Priority 1 lesson body is changed. Stable course and lesson IDs, existing order, paths, schemas, discipline taxonomy and quiz arrays remain unchanged.

The canonical bodies contain 66,924 instructional words before Resources, with 140 original figures (two per rewritten lesson). There are 203 canonical source mentions and 135 distinct resource URLs, 675 superseded attribution records archived, and 21 obsolete package-level asset references removed without deleting the underlying artwork.

## Teaching progression

1. **Semiconductor industry:** transistor history, EUV, process naming, packaging, chiplets, HBM manufacturing, foundry structures, fabless design, Broadcom, China's semiconductor industry and Moore's law. Seven existing canonical physics, materials, fabrication, yield, equipment and export-controls lessons remain intact.
2. **AI foundations:** history, learning paradigms, weights, gradient descent, backpropagation, embeddings, probability, transformers, attention, tokenization, context, training, reinforcement learning, post-training, reasoning, mixtures of experts, multimodality, agents, world models and robotics.
3. **Infrastructure:** GPU structure, tensor cores, high-bandwidth memory, local interconnects, distributed computing and training, networking, collectives, scale-up and scale-out, inference optimization and specialized accelerators. Existing AI data centers and liquid cooling originals remain intact.
4. **Economics and implications:** frontier training costs, inference economics, open weights, sovereign AI, employment, national security, AGI, alignment, theories of intelligence, scaling limits. Clearly separate observations, dated corporate/product specifications, conceptual models, hypothetical arithmetic and predictions.
5. **External connections:** Bayesian reasoning, AI ethics, butterfly effect, labor shortages, complex systems, data sovereignty, productivity, creative destruction, drone warfare history (broad technological and humanitarian context), epistemology, quantum physics, lasers, Taiwan, China and economic sanctions.

The lessons develop from fundamental mechanisms into practical design, industrial and economic trade-offs. Engineering examples are educational, not design specifications, device purchasing guidance, or forecasts.

## Audit evidence

- [Semiconductors review](examples/priority2-chips/REVIEW.md), [renderer](examples/priority2-chips/render.py), [checker](examples/priority2-chips/check.py).
- [AI foundations evidence](examples/priority2-foundations/), including original figures, reproducible renderer and worked-example tests.
- [AI infrastructure/strategy evidence](examples/priority2-infra/), including original figures, renderers and worked-example tests.
- [External origin review](examples/priority2-external/REVIEW.md), [renderer](examples/priority2-external/render.py).
- [Baseline scope plan](examples/priority2-integration/scope-plan.json), [full lesson ledger](examples/priority2-integration/lesson-ledger.json), [package changes](examples/priority2-integration/package-changes.json), [scope reconciliation](examples/priority2-integration/scope-ledger.json), [retired sources](examples/priority2-integration/retired-sources.json), [pruned package asset references](examples/priority2-integration/pruned-package-assets.json).
- [Quality register](CURRICULUM_QUALITY_REGISTER.md) retains affected-subset and whole-package review distinctions.

All 140 original diagrams and charts were produced for PDV and visually inspected by the relevant track author. Numerical illustrations identify assumptions, boundaries and units. Dated company disclosures and published specifications are not current market shares or guarantees. Authors checked material technical/historical claims with institutional sources, primary literature and technical documents; some source content was available only in indexed excerpts or abstracts, not complete documents. This is internal editorial review and targeted corroboration, not exhaustive independent specialist certification or a comprehensive live link audit. Actual native SwiftUI and local web rendering/cache behavior have not been tested.

## Verification and publication

Passed locally: full content validator (26 disciplines, 443 subjects, 446 packages, 2,096 lessons, 701 shared assets); all 2,096 reading layouts; Priority 2 reconciliation, body/resource parity, stable IDs and manifest order; four track calculations and visual-reference checks; Power Grids Waves 1–4 and final audit; both Priority 1 audits; commodity desk, original Power Desk settlement and Edition 1.4 examples. No changes to Atlas packages, paths, disciplines or schema.

**Publication verified:** GitHub main resolved to [3ed8108](https://github.com/builtlocalmedia/projectdavinci/commit/3ed8108eef227394a8bfa4d2d0ff4efb1e61574e). The remote tree `625d8f5a681ae1e4aa032cbc4a4abe91778747fa` exactly matched the locally validated staged release. All 140 binary blob hashes matched local files. Verified using the authorized GitHub data API; native client and local web cache behavior remain untested.
