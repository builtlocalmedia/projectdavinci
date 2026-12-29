# Priority 1 — Critical Materials source and figure register

The 13 formerly legacy primary lessons have two original locally rendered teaching figures each. Copper and uranium primary lessons are outside this revision. The diagram is conceptual; the quantitative chart uses a dated public source, except for the explicitly calculated quartz impurity example.

Run `python examples/priority1-materials/render.py` using Python, Matplotlib and NumPy. Output is 26 PNGs at 1430 × 832 pixels. All 26 were reviewed in a contact sheet; the quartz diagram was revised and reviewed at original size. The figures intentionally use the same restrained graphical language as the Power Grids audit, with distinct input/process/product labels, literal units, contrasts, and explanatory footnotes.

## Quantitative source audit

The USGS **Mineral Commodity Summaries 2026** (published February 2026, containing 2025 estimated data) commodity chapters or overview tables were retrieved and examined through the source's indexed PDF text, not inferred from unsourced search previews. These figures are approximate and rounded; they are not live statistics. USGS published revisions of some estimates: where report narrative percentages and rounded table ratios differ, the lessons use explicitly approximate ratios calculated from the cited rounded table. A reliable direct measure of current supplier-by-grade inventories is unavailable in these sources.

| Lesson | Verified measurement and source record |
| --- | --- |
| Lithium | [USGS Lithium, production table](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf), 2025: Australia 92,000 t Li, China 62,000, Chile 56,000, world 290,000 excluding withheld US. |
| Cobalt | [USGS full report, Cobalt](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=75), 2025: DRC 230,000 t, Indonesia 44,000 t (35,000 in 2024), world rounded 310,000 t. |
| Nickel | [USGS report 1.2, Nickel](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=136), 2025: Indonesia 2.6m t, world 3.9m t contained Ni; USGS reports INSG's 2024 primary market surplus of 182,000 t. |
| Rare earths | [USGS Rare Earths, production and footnotes](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths.pdf), China 270,000 t and world 390,000 t REO-equivalent in 2025, excludes most scandium. |
| Gallium | [USGS report 1.2, Gallium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=87), 2025 primary low-purity China production 900,000 kg and capacity 1,600,000 kg; rounded world output 900,000 kg. Other countries reported nonzero production. |
| Germanium | [USGS, Germanium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=93), Argus European quotes for minimum 99.999% purity; January and October 2025 metal $3,150 and $5,380/kg, dioxide $2,200 and $2,850/kg. |
| Helium | [USGS Helium and Rare Gases](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=101), US helium import shares 2021–24: Canada 47%, Qatar 28%, Algeria 10%, China 5%, others 10%. Six new US operations in 2025 recorded. |
| Graphite | [USGS Graphite](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=97), 2025 natural graphite mine production China 1.4m t; world 1.8m t. |
| Potash | [USGS Potash](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=150), estimated 2025 Canada 15m t, world 49m t K₂O equivalent. |
| Phosphate rock | [USGS overview comparative table](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=34), 2025: China 110m t; world 250m t phosphate rock. |
| Neon | [USGS Helium and Rare Gases](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=101), 2025: 110m liters US, 800m liters world rounded (non-US 700m), no semiconductor-grade breakout. [USITC April 2022 neon briefing](https://www.usitc.gov/publications/332/executive_briefings/ebot_disruptions_to_global_supply_chains_due_to_the_war_in_ukraine.pdf#page=2) supplies historical Ukraine context only. |
| Titanium | [USGS overview comparative table](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=34), 2025: titanium metal sponge output China 260,000 t and world 370,000 t. |
| High-purity quartz | [USGS MCS 2026 Quartz](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=154), purity definitions less than 100 ppm / less than 10 ppm, two producers near Spruce Pine in 2025. [USGS MCS 2025 Quartz](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025.pdf#page=147), operations temporarily closed September 26, 2024 with shipments and full capacity restored in October. |

The [IEA 2025 critical minerals outlook](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary), DOE battery and magnet materials, university extension fertilizer guidance, federal labor-risk reports, USGS titanium technical history, and the Computer History Museum support the mechanisms and contextual examples. Lesson resource lines identify relevant sources. Additional technical references were located via search, some only indexed excerpts; claims about numerical production, purity, prices and historical disruption are linked to retrieved primary records. Illustrative mass balances and financial quotations are explicitly separated from commercial measurements and do not imply operating designs or current contract terms.

No independent live browser verification of every linked URL or customer-specific material specification was undertaken. Market shares must not be transferred to a different product stage or denominator. Resource counts and local-image validation are part of the main repository release audit; this directory does not change the PDV runtime or manifests.
