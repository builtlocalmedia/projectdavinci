# Priority 6 — Geopolitics & International Relations

Catalog 1.16.0 • 30 December 2026 • [PDV lesson standard](PDV_LESSON_STANDARD.md)

## Scope and approach

Baseline catalog 1.15.0, [main b362ffc](https://github.com/builtlocalmedia/projectdavinci/commit/b362ffcb00d43b42c4e19a665aff17b0ca22cfe5). The catalog has a Geopolitics discipline; its 16 packages and 68 reading entries form the scope. The separate Atlas country profiles are outside this modernization and remain unchanged. No new course or path is added. The Strategy discipline is not wholesale modernized: those canonical readings needed by the scoped courses and their reused copies are reconciled.

- The Geography of Power: eight legacy chapters replaced with original instructional prose.
- Eight remaining legacy country or regional primaries: United States, North Korea, South America, Middle East, India, Africa, Arctic, Greenland.
- Five other-discipline canonical connections: China demographics, grain exporters, NATO collective defense, Africa population, US overseas bases.
- Geography of power short, China, Russia, Cuba, Mexico, Europe and Taiwan primaries previously modernized are preserved along with the other prior-modernized scoped readings.

There are 21 distinct rewritten canonical readings, 23 rewritten entries in the scope, one additional already-modernized Black Start connection in Cuba synchronized, 44 preserved scoped entries, and 38 updated reading entries altogether across 24 affected packages (12 scoped packages and 12 other packages). Four scoped packages do not require content changes. The Black Start parity exception documented in Wave 2 and the Power Grids final audit was resolved within this newly authorized geopolitics scope; its canonical body is unchanged, as is the Cuba Atlas package. Forty-two purpose-built PNG graphics support the 21 original lessons. Sources are dated and the material distinguishes observed figures, estimates, institutional documents, and hypothetical examples. Historical and geographic mechanisms do not imply inevitability, endorsement of coercion, predicted political outcomes or operational advice.

## Evidence and reproducibility

- Foundations track: [evidence and review](examples/priority6-foundations/EVIDENCE.md), [renderer](examples/priority6-foundations/render.py).
- Country and regional track: [evidence and review](examples/priority6-regions/README.md), [renderer](examples/priority6-regions/render.py).
- Connections track: [evidence and review](examples/priority6-connections/EVIDENCE.md), [renderer](examples/priority6-connections/render.py).
- Trade, chips, Arctic and Greenland track: [evidence and review](examples/priority6-systems/EVIDENCE.md), [renderer](examples/priority6-systems/render.py).
- [Scope plan](examples/priority6-integration/scope-plan.json), [scope ledger](examples/priority6-integration/scope-ledger.json), [lesson ledger](examples/priority6-integration/lesson-ledger.json), [package changes](examples/priority6-integration/package-changes.json), [superseded sources](examples/priority6-integration/retired-sources.json), [pruned package-level references](examples/priority6-integration/pruned-package-assets.json), [integration verification](examples/priority6-integration/check.py).

Authored graphics use local Markdown/PNG and existing manifests. Superseded resource records retain prior IDs and revision URLs. Global artwork remains intact. Editorial and source evidence is bounded to the specific checks recorded, not blanket independent geopolitical or external specialist certification. The register distinguishes scope/release/publication from earlier work or unresolved external specialist review; no new app requirements or assessments are introduced. Native SwiftUI and the locally hosted web instance have not been runtime-tested.

## Validation results

- Full repository validator: PASS — 26 disciplines, 443 subjects, 446 packages, 2,096 lesson entries, 1,169 shared assets.
- All 2,096 reading layouts; all four track verifiers: PASS.
- Priority 6 integration: PASS — 68/68 scoped entries; 23 rewritten, one synchronized existing, 44 byte-preserved; 38 updated entries; 21 original readings and 42 teaching figures. 23,005 canonical instructional words by ledger count (including image alt text); 80 canonical source mentions; 82 distinct URLs across updated entries including the Black Start synchronization; 95 superseded source records; 19 pruned unused package-level references.
- Prior power waves and final audit, priorities 1 initial/final, 2, 3, 4, 5, commodity and power desk examples and Edition 1.4 calculations: PASS.
- Stable 446 course identities, lesson IDs, metadata, scope boundaries and schema verified against the pinned baseline.
- Content commit [02379ee](https://github.com/builtlocalmedia/projectdavinci/commit/02379ee9dfe911184f54f71a954e14aaf30ebfca) confirmed on main; uploaded Git tree `cfc15ffd000a9d05fac098a58cb78e9daab5f3f6` matches the validated local tree exactly. All 42 new PNG blob hashes match. All stable package and lesson descriptors match the baseline.
