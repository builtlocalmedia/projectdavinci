# Priority 1 modernization — Energy, Critical Materials, Commodity Markets & Trading

Catalog 1.10.0 · 29 December 2026 · Editorial standard [1.1.0](PDV_LESSON_STANDARD.md) · Starting revision [28554e4](https://github.com/builtlocalmedia/projectdavinci/commit/28554e401d973770b7c9bf0488ead72911f615ad).

**Subsequent release:** the [1.11.0 final connection audit](PRIORITY1_FINAL_AUDIT.md) resolves the 48 legacy connections and the previously excluded Cuba Oil markets copy. The remainder of this document records the historical 1.10.0 release.

## Scope and delivery

| Discipline | Packages | Canonical lessons | Rewritten in this release | Preserved from Power Grids |
| --- | ---: | ---: | ---: | ---: |
| Energy | 17 | 17 | 13 | 4 |
| Critical Materials | 15 | 15 | 13 | 2 |
| Commodity Markets & Trading | 4 | 34 | 34 | 0 |
| **Total** | **36** | **66** | **60** | **6** |

All 60 legacy canonical readings are reauthored. The six earlier modernizations (European energy security, nuclear fuel cycle, solar and wind economics, battery storage, copper and uranium) retain their existing canonical text. No new quizzes or progress requirements; no schema or client changes. All 34 chapters of the four long commodity courses were rewritten. There are 51,978 unique instructional words before Resources, 120 original explanatory figures, 165 canonical resource mentions and 127 distinct URLs across the rewritten readings.

The 60 originals plus 55 existing connection copies are synchronized in 55 packages (32 Priority 1 packages changed, 23 other packages updated only for shared connections). In Priority 1 itself, **90 of 162 entries were rewritten, 24 are previously modernized (including the six original lessons and nine external Power Grids/AI connections), and 48 are legacy connection entries originating in 33 other canonical subjects**. Those 48 retain their previously published text; their canonical subjects belong to other disciplines and should be addressed with their respective modernization or a separately scoped connection audit. This is full core-curriculum coverage, not certification of every connection reading. The earlier Cuba package exclusion remains in force; its one copied Oil markets entry remains at the previous version. Atlas country profiles and country primary readings were not changed. Four Priority 1 packages had no new bodies requiring changes because their originals were already modernized; their register scope was reviewed without bumping content version.

## Teaching progression

- **Energy:** petroleum balance and geology → extraction, refining and benchmarks → OPEC+ and inventory buffers → shale, gas production and LNG → network constraints → coal and hydrogen economics → freshwater systems. The instructional connections to the earlier grid, nuclear and renewables work remain in place.
- **Critical Materials:** product-stage and grade constraints; dated 2025 production estimates and import composition; by-product economics, battery chemistry, permanent magnets, chip materials, industrial gases, fertilizers and the geological-to-qualified-material chain. Charts specify year, jurisdiction, material stage and denomination rather than equating different product markets.
- **The physical commodity desk:** a linked fictional 100,000-bushel parcel demonstrates landed cost, futures, basis, storage, margin and residual exposures.
- **Crude, gas and the price of distance:** oil benchmarks; the 2020 WTI dislocation; crack spreads, gas and LNG; maritime freight, freight derivatives and chartering. Physical versus contractual boundaries are distinct.
- **Trading metals and minerals:** LME delivery, ore grade and recovery, gold and silver, uranium contract portfolios, aluminium power consumption, and iron ore grade/freight comparisons.
- **Grain, storage and the merchant house:** Chicago grain exchange, physical storage and quantity reconciliation, grain balances and trade, Cargill/Glencore/Trafigura/Vitol company histories and economics, and the 2000s commodity supercycle. Corporate disclosures are identified by fiscal year; legal resolutions are documented from government records. No fictional business examples are presented as actual company transactions.

## Source and graphic evidence

- [Energy review](examples/priority1-energy/REVIEW.md) — dated official historical records and worked arithmetic; [reproduction](examples/priority1-energy/render.py).
- [Critical Materials register](examples/priority1-materials/README.md) — individual USGS MCS commodity tables, product boundaries, source caveats; [reproduction](examples/priority1-materials/render.py).
- [Commodity desk and distance review](examples/priority1-desk/EVIDENCE.md), [reproduction](examples/priority1-desk/render.py), [calculation verification](examples/priority1-desk/verify.py).
- [Metals and merchant-house review](examples/priority1-metals-grain/REVIEW.md), [reproduction](examples/priority1-metals-grain/render.py).
- [Lesson ledger](examples/priority1-integration/lesson-ledger.json) — affected IDs, body hashes, scope, source and figure counts. [Package ledger](examples/priority1-integration/package-changes.json) — old package lineage via baseline, current versions, changed entries, unused asset references removed. [Preserved readings](examples/priority1-integration/preserved-scope-entries.json) and [Cuba exception](examples/priority1-integration/excluded-copy.json) identify unresolved legacy connections explicitly. [Retired sources](examples/priority1-integration/retired-sources.json) preserves 248 inactive source records including old permanent Wikipedia revisions; existing public assets remain registered. Eighteen unreferenced per-package shared asset-download references were pruned without deleting the underlying assets.

All 120 figures were generated for PDV, placed next to explanatory prose and inspected in contact sheets by the corresponding author; corrections to labels and layout were rendered again. Original, conceptual drawings and synthetic numbers are marked as such; observed figures include their sources. No existing commercial diagrams or photos were copied. At least two distinct figures are present per new canonical reading. Actual native-client rendering has not been tested.

## Verification and limitations

The authors checked material source anchors using retrieved institutional sources and reproducible arithmetic; some supplementary technical references were available as indexed excerpts rather than full documents. Readings are designed for durable understanding rather than providing current trade recommendations, live benchmarks, individual investment advice or comprehensive engineering manuals. The team performed source/claim review and technical spot checks, not an independent line-by-line external subject-matter audit or comprehensive live link test. The register retains W for research, writing, graphic, factual and editorial gates on affected packages, rather than overstating completion of those gates across unchanged connections.

Passed locally:
- `python scripts/validate.py` — 26 disciplines, 443 subjects, 446 packages, 2,096 lesson IDs, 495 assets, hashes and package inventories.
- `python scripts/check_reading_layout.py` — all 2,096 layouts.
- `python examples/priority1-integration/check.py` — numerical anchors, 60 canonical readings, 115 new/copy entries, source/figure integrity, scope and preservation.
- `python examples/priority1-desk/verify.py` — 38 illustrative arithmetic checks and 38 figure references.
- Power Grids Wave 1–4 and final audit regression checks, original Power Desk settlement and Edition 1.4 companion calculations. The final-audit checker accepts subsequent semantic catalog versions; its prior immutable pilot evidence is otherwise unchanged.
- Native SwiftUI and local web cache behavior remain outside verified scope.

**Publication verified:** GitHub main resolved to [05d70ab](https://github.com/builtlocalmedia/projectdavinci/commit/05d70ab2004831aa9772b27b2ce42cff01a911f1) after publication. The Git data API returned tree `4cda5cd84036c79b0dd7353803f16f841225cb44`, exactly matching the locally validated staged release tree; all 120 binary blob SHAs matched their local Git hashes before tree creation. Direct local Git fetch was unavailable due to a certificate-chain error; verification used the authorized GitHub API. The current reading experience in Mike’s client still needs review.
