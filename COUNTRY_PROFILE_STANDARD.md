# Country profile authoring standard

**Version 1.0 · 29 December 2026**

This standard governs upgrades to the country profiles in Project Da Vinci's World Geography & Country Intelligence discipline. It supplements [CONTENT_AUTHORING.md](CONTENT_AUTHORING.md) and the [SwiftUI integration contract](IOS_INTEGRATION.md).

## Purpose and reference profiles

Teach a reader how a country works. By the end, the reader should be able to explain how its geography, history, population, institutions, productive industries, infrastructure, trading relationships, security arrangements and constraints interact. Every chapter should reward curiosity and build transferable understanding.

Use these two approved profiles as editorial and visual references. Read the actual lessons and open their graphics before authoring the next country.

| Reference | Package | Particular strengths |
| --- | --- | --- |
| [Canada](courses/atlas-canada/course.json) | 1.4.0 in [commit 9b555c8](https://github.com/builtlocalmedia/projectdavinci/commit/9b555c8daea75364611a7b4ae8bea1534eb56cca) | Five original graphics; regional population and freight networks; differences between aggregate and per-person growth; CN, Hydro-Québec and Shopify histories; multidimensional vulnerabilities. |
| [Japan](courses/atlas-japan/course.json) | 1.4.0 in [commit f3ed6c4](https://github.com/builtlocalmedia/projectdavinci/commit/f3ed6c4ee55fc5d436ad75820fb065e2eb38c77a) | Seven original graphics; demographic aging and energy self-sufficiency; a connected industrial and passenger corridor; Toyota, Sony and Tokyo Electron histories; full editorial revision with dated evidence. |

Canada defines the common visual and narrative approach. Japan demonstrates how to adapt it to a country's circumstances and replace outdated or contradictory inherited text. Both are references for approach and depth. Facts, chart scales and company choices must be researched independently for the next country.

## 1. Required lesson structure

Preserve the six existing lesson IDs and order. Keep familiar section names at level two for consistent navigation, while using descriptive level-three headings that suit the country. Keep the existing introductory map and add the custom graphics in the lessons where they teach the most.

| Lesson | Required sections | Teaching objectives |
| --- | --- | --- |
| 001 — Geographic orientation | Geography | Open with a country-specific question, situation or historical puzzle. Explain location, terrain, climate, natural hazards, settlement constraints and routes. Relate physical geography to economic and strategic behaviour. |
| 002 — History | History | Develop a coherent timeline from relevant foundations to modern institutions. Explain turning points and the causal connections between them. Cover major periods and competing interpretations where consequential. |
| 003 — People, culture and government | People and culture; Government | Explain population distribution, demographic change, language and cultural diversity, migration where relevant, government institutions and practical implications of regional or local governance. Include a custom population map. |
| 004 — Economy and industry | Economy; Industry | Explain how the economy earns income, produces output, employs people and finances investment. Cover major sectors, economic trends, monetary and fiscal institutions where relevant, and a minimum of three substantive domestic corporate histories when adequate evidence is available. Include original GDP and price graphics. |
| 005 — Natural resources, energy and trade | Natural resources; Energy and transport; Trade | Distinguish resource availability from accessible production. Explain energy systems, logistics and major infrastructure, trade partners, principal goods or services and interdependencies. Include original infrastructure and trade graphics. |
| 006 — Geopolitics, defense, recent developments and outlook | Geopolitics; Military and national security; Vulnerabilities; Recent developments; Future outlook | Explain historical and commercial roots of foreign policy, documented security institutions and relationships, major structural weaknesses, verified recent events, and uncertainties shaping plausible future trajectories. |

Each reading ends with exactly one level-two **Resources** section. Preserve established lesson and source IDs, attribution, licences and related-content metadata. No quizzes, checkpoints, scores, mandatory exercises or gamification.

## 2. Narrative and intellectual depth

- Treat every section as a lesson. Begin with a problem worth understanding, establish the background, explain the mechanisms, and connect observations to implications.
- Assume an intellectually curious adult with strong analytical skills. Define unfamiliar technical terms on first use, including units, institutions, industrial processes and financial concepts. Explain how systems work, why they matter and what happens when they fail.
- For significant consequences, trace the intermediate steps and identify who experiences them, over what time horizon and under what assumptions. Include second-order effects where they change the interpretation.
- Use multiple relevant mechanisms and examples. One anecdote is insufficient coverage of a national economy, history, industry or vulnerability.
- Prefer coherent new prose where inherited text is repetitive, inconsistent, obsolete or superficial. Retain useful existing explanations and documented facts. Recheck the inherited material with the same care as new additions.
- Separate established facts, interpretations, plausible scenarios and numerical illustrations. Acknowledge uncertainty and alternative explanations. Avoid sweeping cultural claims and unsupported rankings.
- Use dated worked examples to explain meaningful concepts. A hypothetical example must be unmistakable as such and use sensible arithmetic.
- Aim for the reading depth of Canada and Japan. Their package word counts at approval were about 9,650 and 7,525 respectively, including resource footers. Typically aim for 800–1,500 meaningful words per lesson where the subject warrants it. Depth, readability, accuracy and breadth are the acceptance criteria; lengths are planning guides.
- Make the narrative specific to the country. A global template provides structure, never interchangeable prose, identical vulnerability examples or generic descriptions of businesses.

## 3. Original graphics

Every upgraded profile should contain the following five original visuals in addition to its existing overview map. Add further visuals when the country has a significant additional story that benefits from one. Japan's age and energy charts are useful precedents. A replacement visual is acceptable when it fulfills the same educational purpose with better available evidence; explain the exception in the release review.

| Required visual | Minimum specification | Reference |
| --- | --- | --- |
| Real economic output | Compare inflation-adjusted total GDP and GDP per resident over a consistent multi-year interval, typically around five to ten years. Index both to a stated base year. Explain why total and per-person output can diverge and why neither is household income or labour productivity. | [Canada](courses/atlas-canada/assets/output.png), [Japan](courses/atlas-japan/assets/output.png) |
| Consumer prices | Show a consistent annual CPI inflation series and, in the prose, distinguish lower inflation from falling prices. Include a worked compounding example when meaningful. If reliable CPI data do not exist, explain the gap and choose a documented price measure. | [Canada](courses/atlas-canada/assets/prices.png), [Japan](courses/atlas-japan/assets/prices.png) |
| Population distribution map | Map actual measured population quantities for relevant cities, metro areas, prefectures, provinces or other defined units. Use proportional symbol area, meaningful density shading or another accurate encoding. Explain the population geography and limitations. | [Canada](courses/atlas-canada/assets/metros.png), [Japan](courses/atlas-japan/assets/population.png) |
| Infrastructure map | Map the important networks, corridors and hubs that explain the country's economic and geographic logic. Choose the pertinent infrastructure, such as rail, ports, roads, pipelines, rivers, power transmission or trade gateways. Distinguish real alignments from schematic links, passenger from freight and planned from operational assets. | [Canada](courses/atlas-canada/assets/corridors.png), [Japan](courses/atlas-japan/assets/corridors.png) |
| Trading relationships | Compare leading import origins and export destinations from a consistent source, year and definition. Label goods versus services, selected partners versus all partners, percentages and denominators. Explain what is traded and why the relationships differ. | [Canada](courses/atlas-canada/assets/partners.png), [Japan](courses/atlas-japan/assets/partners.png) |

Add country-specific graphics when they teach an important mechanism: age structure, energy mix or self-sufficiency, commodity concentration, water constraints, transport capacity, debt or another relevant variable. Choose time-series charts, comparisons, maps or timelines based on the question.

### Visual style and accessibility

- Match the approved dark navy canvas (approximately #102638), pale warm text (#F7F2E7), amber (#FFBF65) and teal (#5FDFC8) data accents, and muted blue-grey context (#BBD0DC). Maintain contrast; use labels, line patterns and shapes as needed so colour alone never carries essential information.
- Use a clear title stating the question or finding, concise subtitle with units, definitions and reference date, visible data labels or appropriate axes, and a compact source note. A reader should be able to understand the visual without hunting through the prose.
- Produce accurate programmatic charts and maps drawn from data, not fabricated or image-generated statistics or geography. Use licensed or public-domain geographic boundaries. Document provenance. Follow neutral labeling for disputed boundaries, acknowledging relevant claims and administration.
- Use a high-resolution local PNG compatible with the existing web and SwiftUI readers. The pilots use approximately 1,400-pixel-wide images. Set dimensions according to content, with readable text and clean margins. Do not copy the exact scale, shape, palette assignment or labels when a better representation is needed.
- Use descriptive filenames under the country's package assets directory, register the files in the manifest and use relative Markdown image links. Write useful alt text describing the key result and relevant data.
- Inspect the exported image at actual size and at a narrow mobile reading width. Check for truncated axes or labels, overlapping markers or legend, missing islands and borders, clipped source notes and misleading sizing or baselines.
- Keep graphics adjacent to an explanation of their significance. Every chart should tell the reader something consequential about the country and what changes in that data would mean.

## 4. Domestic corporate histories

Choose at least three important companies or institutions where reliable sources allow, normally drawn from distinct sectors. Select firms for their importance to understanding the country's economic model, technological capability, everyday services, infrastructure or external dependencies. The biggest companies by market capitalization are not necessarily the best teaching cases. State-owned enterprises and cooperatives may be appropriate.

For each case, explain:

1. Founding and relevant time and place. What problem or opportunity gave rise to the institution?
2. A short dated chronology of important milestones, changes in ownership, technologies, markets or business models.
3. How the business operates. Explain its products or services, customers, value chain, economics and key technical concepts from first principles.
4. Why it matters to the country. Connect it to jobs, industrial knowledge, trade, infrastructure, government or regional development where relevant.
5. One substantive mechanism, historical incident or worked example showing both capability and exposure. Explain what happens when demand falls, supply is interrupted, technology changes or the company can no longer operate as it did before.

Canada's examples explain CN's network expansion and freight handoffs, Hydro-Québec's long-distance electricity transmission and Shopify's subscription and payment economics. Japan's cases explain Toyota's defect prevention and inventory discipline, Sony's product and platform economics, and Tokyo Electron's semiconductor equipment and process qualification. A timeline alone cannot meet this standard.

## 5. Trade, infrastructure and vulnerability analysis

Trade coverage should identify major buyers and suppliers, principal products, services where significant, and the reason each relationship exists. Explain how materials, components, finished products and money move. Show how trade dependence can reach workers, suppliers, households and public finances. A buyer concentration example should hold other assumptions fixed and distinguish gross trade receipts from domestic value added and GDP.

An infrastructure map is a starting point for explanation. Trace a representative journey from resource, factory or population centre through the network to a customer. Explain the important bottlenecks or constraints, such as capacity, transfer delays, costs, distances, seasonal access or alternative routes.

Vulnerabilities must address multiple meaningful national risks, with country-specific causes and mechanisms. Screen the following domains, emphasizing those genuinely material to the country:

- Concentration of trading partners, exports, commodity prices, foreign investment or critical imported inputs.
- Demographics, labour, productivity, skills, migration and public services.
- Fiscal and financial conditions, household debt, currency exposures, housing and inequality.
- Geography, transport, energy, water, food supply, climate and natural hazards.
- Domestic political and institutional constraints, regional disparities, security relationships and external geopolitical shocks.

For each material issue, explain the source of exposure, how a disruption spreads, who bears the loss, short- and long-term consequences, relevant historical or contemporary evidence, and existing buffers or limitations. Include a dated exposure measure or clearly labelled calculation when reliable data permits. Different countries may share a category of risk while exhibiting very different mechanisms. Do not manufacture risks merely to fill every category.

The outlook is conditional, with measurable indicators that would strengthen or weaken an interpretation. Distinguish forecasts, plausible pathways and observed development.

## 6. Research and fact-checking process

1. Fetch current GitHub main and inspect the entire target package, both approved reference profiles, authoring rules and any reused readings. Identify contradictions, irrelevant passages, missing depth and stale data before drafting.
2. For each substantive factual claim, find direct support. Prefer national statistical offices and central banks, customs and trade agencies, World Bank/IMF data, official legal and treaty texts, infrastructure operators, energy agencies, corporate filings and historical archives. Use reputable secondary sources for context and corroboration. Treat self-reported company histories as evidence of dates and milestones, not impartial evaluations of performance.
3. Open and read actual sources or tables. Search-result snippets alone are insufficient for a precise claim. Cross-check disputed, surprising, time-sensitive and consequential facts where feasible. Verify historical dates, current leaders and policies, jurisdiction, spelled names, currency, units and scope. Where evidence is weak, qualify or remove the claim. Do not invent a value, date, ranking or event.
4. Record source URL, reference period, data series, definition and units for each graphic and calculation. Reproduce arithmetic from underlying observations. Use consistent denominators and distinguish fiscal years, calendar years, survey dates, estimates, preliminary data and revisions. When no current reliable data exist, use a dated benchmark or explain the gap. Do not imply that an archived benchmark describes current flows.
5. Integrate updated facts into the entire reading, removing contradictions in inherited prose. Maintain source IDs and licensing as required. Source records and final Resources footers should support each substantial factual topic. Include descriptive chart source notes and alt text.
6. Check each narrative for factual accuracy, conceptual precision and teaching quality, including examples, map geometry and technical explanations. Review the visuals themselves, independently of whether the metadata validates.
7. Retain underlying data and reproducible graphic-generation instructions within an appropriate repository examples or research location where practical and licensing permits. Keep private working materials out of the public repository. Never rely on the continued existence of a local scratch directory.

Recent developments require a clearly stated cutoff and verified event dates. Use established facts in the historical discussion. Avoid adding unverified reports as if developments are settled.

## 7. Delivery checklist

### Editorial and visual acceptance

- [ ] All six lessons and required sections covered with country-specific explanations.
- [ ] Inherited and new facts reviewed, including calculations and dated quantitative claims.
- [ ] Five baseline custom graphics or documented evidence-based alternatives, plus useful country-specific visuals.
- [ ] Each graphic is accurate, readable, accessible, licensed and explained in context.
- [ ] Normally three or more significant domestic corporate histories with dates and business mechanisms.
- [ ] Multiple material vulnerabilities explained with causes, consequences, incidence, evidence and possible mitigations.
- [ ] Recent developments dated and future outlook conditional.
- [ ] No quizzes, mandatory assessments, boilerplate or generic repeated prose.

### Technical and publication acceptance

- [ ] Stable course, chapter, lesson, source and related-content IDs preserved. Only intended packages changed.
- [ ] Local assets registered, Markdown relative links resolve and all Resources footers and source records agree.
- [ ] Word counts and reading estimates at 200 words per minute recomputed; changed package and catalog semantic versions, UTC timestamp, byte counts, hashes and inventory rebuilt according to the integration contract. Use existing schema.
- [ ] Run `python scripts/validate.py` and `python scripts/check_reading_layout.py` from the repository root. Check the diff and actual scope.
- [ ] Verify remote main has not changed unexpectedly. Preserve concurrent work. Publish only when authorized and use one consistent commit.
- [ ] Verify the remote commit and fetch the live catalog, file inventory, lesson Markdown and all changed graphics from GitHub raw URLs. Compare bytes or cryptographic hashes with the validated local content.
- [ ] Report actual version, commit, countries changed, completed checks and any unresolved limitations. Client synchronization and rendering are separate from GitHub verification; do not claim to have tested a web or SwiftUI client unless that test occurred.

## 8. Rolling the format out to other countries

Apply this standard per country. Begin by inspecting its current lessons and identifying its distinctive question, drivers of the economy and strongest teaching cases. Finish research, authoring, custom graphics and the editorial review for each before counting it complete. Shared scripts may streamline charts, metadata and validation, but each country's narrative, evidence, maps and analysis require individual attention. Do not reduce quality, geographic accuracy or factual verification to achieve a throughput target.

A profile is ready when it consistently meets the criteria above and is intellectually useful on its own. This standard may evolve as additional profile designs are explicitly approved.
