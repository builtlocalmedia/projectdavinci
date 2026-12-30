# Priority 5 — Industrial Systems & Manufacturing

Catalog 1.15.0 • 30 December 2026 • [PDV lesson standard](PDV_LESSON_STANDARD.md)

## Scope

The baseline is catalog 1.14.0, main commit `26995053e6192afd770988e106c57daee0a37616`. Five courses cover production inputs, manufacturing equipment and industrial geography:

| Course | Chapters | Revision |
| --- | ---: | --- |
| The Industrial Foundations of Civilization | 9 | Original lessons and 18 new figures |
| Who Makes the Machines? | 8 | Original lessons and 16 new figures |
| How a City Earns Its Location | 8 | Original lessons and 16 new figures |
| Location Decisions and Regional Wealth | 9 | Original lessons and 18 new figures |
| Geography of Opportunity | 6 | Existing original text and figures retained; six supplemental figures |

All 40 are canonical chapters. Thirty-four legacy bodies were rewritten; the six previously original case-study bodies were retained verbatim except for embedded supplemental artwork. There are 74 new original instructional figures. No new courses, Atlas profiles, reading paths or course/lesson IDs were introduced or removed. No synchronized external copies were identified. This is a modernization of existing scope, not a certification that the industrial curriculum contains every possible subject.

## Review and reproducibility

- [Industrial inputs evidence](examples/priority5-materials/EVIDENCE.md) and [renderer](examples/priority5-materials/render.py).
- [Machinery evidence](examples/priority5-machines/EVIDENCE.md) and [renderer](examples/priority5-machines/render.py).
- [City and opportunity evidence](examples/priority5-city/EVIDENCE.md) and [renderer](examples/priority5-city/render.py).
- [Regional wealth evidence](examples/priority5-regional/README.md) and [renderer](examples/priority5-regional/render.py).
- [Scope plan](examples/priority5-integration/scope-plan.json), [lesson ledger](examples/priority5-integration/lesson-ledger.json), [scope ledger](examples/priority5-integration/scope-ledger.json), [package changes](examples/priority5-integration/package-changes.json), [superseded source archive](examples/priority5-integration/retired-sources.json) and [pruned package references](examples/priority5-integration/pruned-package-assets.json).
- [Integration verifier](examples/priority5-integration/check.py).

The prose explains mechanisms, historical and real-world context, economics, constraints and failure modes. Numerical models are distinguished from dated observations, and original local PNG graphics use explicit units and source labels where appropriate. Figures are reproducible from the linked scripts. Superseded source IDs/URLs are retained; global underlying artwork is not deleted. Existing native-compatible Markdown/PNG and JSON package structure is unchanged.

Research, authoring and figure reviews are recorded in track notes. These editorial and technical checks are evidence-bound, not blanket independent external specialist certification; native SwiftUI and local web instance visual testing are not represented as performed. The quality register retains the evidence-bound editorial gates used for earlier priorities.

## Validation results

- Full repository validator: PASS (26 disciplines, 443 subjects, 446 packages, 2,096 lesson entries, 1,127 shared assets).
- All 2,096 reading layouts: PASS.
- Priority 5 track verification and integration check: PASS, all 40 chapters, 74 new figures, 100 distinct source URLs; 33,261 rewritten instructional words and 5,400 retained case-study words (ledger count includes graphic alt text); 107 source mentions and 40 superseded source records.
- Prior Power Grids Waves 1–4 and final audit; Priorities 1 initial/final, 2, 3 and 4; commodity and power desks and Edition 1.4 calculations: PASS.
- Content commit [96ef4c1](https://github.com/builtlocalmedia/projectdavinci/commit/96ef4c1bcd9700a5746935b65e3f33e2f738e056) confirmed on main; remote created tree `ee0c91c26d199064c6a9c493fe950c45cbfd0bb7` matches the validated local tree exactly. All 74 new PNG blob hashes match. All 446 package identities and stable lesson descriptors match the baseline; only five scoped packages changed.
