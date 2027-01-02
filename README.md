# Project Da Vinci content

A portable reading library based on published site version 3. Put the contents of this directory at the repository root. Start with [catalog.json](catalog.json), [the export report](EXPORT_REPORT.md) and [the SwiftUI integration notes](IOS_INTEGRATION.md). No website, account, analytics, progress or secrets are required to read these files.

The catalog contains 444 courses and two standalone briefings in 26 disciplines. A published entry describes availability only. The introductory readings include worked examples and attributed background texts. See [credits and licensing](CONTENT_CREDITS.md). Preserve the kind and completeness labels in client interfaces.

Use Python 3.10+ in a clean virtual environment.

```sh
python -m pip install -r requirements.txt
python scripts/validate.py
```

See [authoring](CONTENT_AUTHORING.md) before editing. For country profiles, follow the [country profile authoring standard](COUNTRY_PROFILE_STANDARD.md), based on the approved Canada and Japan profiles. Git should preserve LF and binary bytes. Preserve the license notices and revision links in all distributed copies.

## Curriculum modernization

The [PDV lesson standard](PDV_LESSON_STANDARD.md) defines the instructional, research, visual and verification requirements for future content and revisions. The [curriculum quality register](CURRICULUM_QUALITY_REGISTER.md) tracks compliance independently of publication status. Power Grids & Electricity is the completed modernization production pilot. The [final editorial and integration audit](POWER_GRIDS_FINAL_AUDIT.md) records the 160-entry reconciliation, canonical-copy parity, optional reading path, and remaining verification limitations.

The [Priority 1 modernization](PRIORITY1_MODERNIZATION.md) covers all 66 canonical readings in Energy, Critical Materials and Commodity Markets & Trading (60 newly rewritten and six preserved), including 120 new original explanatory graphics. The [final connection audit](PRIORITY1_FINAL_AUDIT.md) completes the 48 remaining external-origin readings, bringing all 162 Priority 1 entries onto modernized bodies, and records the 66 additional original graphics and source checks.

The [Priority 2 modernization](PRIORITY2_MODERNIZATION.md) reconciles all 256 AI and Semiconductor readings, completing 70 outstanding canonical originals including 15 interdisciplinary connections, with 140 original teaching figures.

## Edition 1.4.0

[Four reading paths and five new courses](EDITION_1_4.md) add 29 original readings, 24 teaching graphics and reproducible examples.

## Edition 1.3.0

The 105 new course packages contain 725 readings. Topics are grouped into chapters within courses. Nine additional paths in [paths.json](paths.json) link courses into longer sequences. The 60 country studies each have six chapters and a locator map. The maps show regional context and may omit outlying territory.

- [How much of a stock move came from the news?](courses/study-event-driven-investing/lessons/001.md)
- [The physical commodity desk](courses/study-the-physical-commodity-desk/lessons/001.md)
- [APT29 and the Russian foreign intelligence mission](courses/cyber-russia-and-the-business-of-espionage/lessons/001.md)
- [What does a country earn from a port?](courses/atlas-singapore/lessons/001.md)
- [Airflow around a Hyperloop capsule](courses/study-hyperloop/lessons/004.md)
- [Six hours on a power desk](courses/power-desk-six-hours/lessons/001.md) and the [reproducible Python case](examples/power-desk/README.md)

The catalog remains introductory. Some lessons combine a new worked explanation with substantial background selections. These are attributed at the end of each article. The publication date of an edition does not make historical figures or threat reports current. Consult the source dates and distinguish documented incidents from allegations and forecasts.

For editorial and settlement checks, run the following from the repository root in addition to the standard validator.

```sh
python scripts/check_reading_layout.py
python examples/power-desk/settle.py
```

- [Priority 3 Global Finance modernization](PRIORITY3_MODERNIZATION.md) — release scope, original figures, source history and validation.

- [Priority 4 Trade, Logistics & Connectivity modernization](PRIORITY4_MODERNIZATION.md) — scope, teaching figures, source history and validation.

- [Priority 5 Industrial Systems & Manufacturing modernization](PRIORITY5_MODERNIZATION.md) — industrial inputs, production machinery, location economics and enhanced regional case-study graphics.

- [Priority 6 Geopolitics & International Relations modernization](PRIORITY6_MODERNIZATION.md) — geography, regional political economy, international institutions and synchronized interdisciplinary readings.

- [Edition 1.17 interdisciplinary casebooks](INTERDISCIPLINARY_EDITION.md) — six new courses spanning wealth, civilizational decline, infrastructure, financial crises, corporate earnings and strategic technology.

- [Edition 1.18 China Studies](CHINA_STUDIES_EDITION.md) — 19 interdisciplinary casebooks in three optional sequences.
- [Edition 1.19 Automotive Engineering & Performance](AUTOMOTIVE_EDITION.md) — 40 courses in five optional sequences.
- [Edition 1.20 Frontier Engineering](FRONTIER_ENGINEERING_EDITION.md) — 22 advanced technology courses in two optional sequences.
- [Edition 1.21 Geopolitical Intelligence](GEOPOLITICAL_INTELLIGENCE_ROADMAP.md) — 12 international relations courses, a professional-oriented analyst casebook and a roadmap into regional expertise, intelligence tradecraft, risk and forecasting.
