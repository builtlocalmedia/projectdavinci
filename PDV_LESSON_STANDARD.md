# PDV lesson and curriculum editorial standard

Version 1.1.0 · Adopted 29 December 2026; visual teaching preference refined after Wave 1

This is the general instructional-quality standard for Project Da Vinci (PDV). Apply it to new lessons, courses, substantive revisions and editorial modernization. It supplements [CONTENT_AUTHORING.md](CONTENT_AUTHORING.md), [IOS_INTEGRATION.md](IOS_INTEGRATION.md), [CONTENT_CREDITS.md](CONTENT_CREDITS.md) and the repository schemas; it does not change the content contract. Specialized standards add requirements for their own content types. Track work in the [Curriculum Quality Register](CURRICULUM_QUALITY_REGISTER.md).

## 1. Mission and audience

PDV is a multidisciplinary teaching library, not an encyclopedia, news feed or assessment platform. Its purpose is durable understanding: a reader should be able to follow a mechanism, recognize its limits, place it in historical context and apply it to an unfamiliar situation.

Write for an intelligent adult with strong general engineering and networking intuition, curiosity across disciplines, and no assumed formal preparation in the subject at hand. Neither condescend nor hide complexity. Precision and depth matter more than brevity. Introduce the tools needed to understand a difficult idea before asking the reader to use them.

No quizzes, tests, knowledge checks, mandatory exercises, retrieval prompts, gamification or inferred mastery. A fully worked example teaches by showing the reasoning and result; it is not an assignment. Optional paths and references support exploration without blocking the reader.

## 2. What constitutes a lesson

A lesson answers a specific, worthwhile question, in a coherent explanatory narrative. A bare definition, disconnected list of facts, glossary entry, or short original introduction followed by a long reference-text selection is not a modernized lesson. Source material is evidence to interpret and synthesize, not a substitute for teaching. Respect permissions, attribution and license requirements when adapting existing material.

Use the following as an editorial sequence, not mandatory headings or a rigid formula:

1. **Orientation.** Open with a concrete puzzle, decision, surprising observation or documented historical situation. Establish why the reader should care. Distinguish real events from illustrative scenes immediately.
2. **Foundations.** Establish the physical, mathematical, institutional or historical background required to understand what follows. Define unfamiliar terminology at first meaningful use, including acronyms and notation.
3. **Mechanism.** Explain the sequence from cause to effect, including intermediate steps and feedback. Show what actually happens, where, to whom or what, and under which conditions.
4. **Application.** Use realistic examples, visual explanations and worked calculations where they help the reader follow the mechanism. Explain each input, assumption, unit and result.
5. **Limits.** Explain constraints, failure modes, trade-offs, exceptions and competing explanations where relevant. State what a model or example leaves out.
6. **Historical and real-world context.** Use documented cases to show how evidence, incentives, constraints and outcomes interact. Explain why events happened, not merely their dates. Use more than one case if one example would misrepresent the subject.
7. **Synthesis.** Close by returning to the original problem, drawing together the causal chain, or showing what this understanding now makes possible. Avoid a generic summary that merely repeats headings.
8. **Resources.** Finish with one level-two Resources section. Include descriptive source labels, permanent public links, and revision/license notices when required. Do not interrupt teaching with inline attribution boilerplate, URLs or related-reading filler.

Not every lesson needs every device. A theoretical proof, historical narrative or philosophical argument can use a different shape; its progression must still be understandable and appropriate to its question.

### Prose and readability

- Write fluent, purposeful paragraphs, a natural professor-to-reader voice and descriptive headings. Vary openings and sentence rhythms; avoid formulaic hooks, repetitive restatements and robotic transitions.
- Introduce one major conceptual step at a time; explicitly bridge it to the previous one. Teach unfamiliar concepts in place rather than telling readers to look them up.
- Never introduce a technical term without explaining it, a consequence without its cause, or a numerical result without explaining how it was obtained. Do not assume industry familiarity.
- Use clear notation and plain language alongside precise technical terms. Expand acronyms; distinguish related but non-equivalent concepts. Define symbols before using equations. For a quantitative claim state units, denominator, reference period and scope.
- Use short paragraphs and section breaks at logical transitions. Use lists and tables only where they organize genuine comparisons, sequences or data; prose should carry the argument.
- Use analogies to build intuition, then state where they stop working. Include counterexamples and credible alternative interpretations when useful.
- Preserve existing meaningful technical depth. Do not simplify by removing important qualifications or turn every lesson into generic popular science.
- Do not equate length with quality. Typical briefings: 400–800 meaningful words; standard lessons: 800–1,500; deep dives: 1,500–2,500; substantial features: 2,500–4,000. Length is a guide, not a quota or gate. Keep catalog estimates consistent with the repository's 200-word/minute calculation.

## 3. Course architecture and progression

Before writing a course, inventory existing courses, lesson bodies, sources, related IDs and paths. Record overlap and determine which existing material should be preserved, improved or linked rather than copied.

A course must have a defensible scope and a learning sequence. Each lesson has a distinct purpose and builds on prerequisites or a clearly established foundation. An outline should identify the specific questions, mechanisms, applications and gaps it addresses. A course must not claim comprehensive treatment when it covers only an introduction or isolated example.

Distinguish three editorial levels:
- **Foundational:** establish terms, mental models, history and system boundaries; assume no subject-specific formal knowledge.
- **Intermediate:** explain mechanisms, technical relationships, quantitative reasoning, interactions and constraints.
- **Advanced:** apply mechanisms to realistic cases, data, competing explanations, uncertainty and operational decisions.

These are content descriptions, not learner grades. Do not change schema enums or populate client difficulty fields until their allowed values and integration are verified. Use existing metadata, or record editorial level in review notes; keep navigation optional. No mandatory course order.

A related reading is valuable when it adds a new perspective, but identical connection readings must not masquerade as new instructional depth. Audit originalCourseId and body hashes; consolidate or link to canonical readings only through compatible architecture. Stable IDs, bookmarks, paths and progress must remain valid. Never delete or renumber IDs just to make an outline tidy. Where changes would alter completion semantics or require client changes, obtain an explicit migration decision first.

## 4. Research and factual assurance

Use actual source material; a source listed in a footer is not proof that nearby claims were verified. Research before drafting and verify independently against the best available evidence.

### Sources and claim types

- Prefer primary records: research papers, data tables with methodology, official historical documents, standards, regulatory texts, engineering manuals, company filings and original reports. Use high-quality secondary scholarship or reporting for synthesis and independent corroboration. General reference texts may orient research but should not be the default authority for material disputed or precise claims.
- Check the source supports the specific claim and is the correct edition, date, jurisdiction and scope. Link directly to the relevant document, table, section or page where possible. Do not invent references or cite a search snippet as if it were a checked document.
- Corroborate contentious, consequential, surprising or contradictory claims with genuinely independent sources where feasible. If evidence is limited or disputed, describe the uncertainty rather than force consensus.
- Distinguish observed data, estimates, established explanations, theoretical models, allegations, predictions and hypothetical illustrations. Never imply a constructed example is a historical event or a projection is a measured outcome.
- Separate contemporary knowledge from hindsight. Explain competing interpretations fairly; chronology or correlation alone does not establish causation.
- Attach observation dates and data vintages to changing statistics, not just retrieval dates. Regulatory or legal assertions need jurisdiction, effective date and a verified enacted/current text; distinguish proposals, announcements and enforcement. Assess time-sensitive technical, market and policy claims before release.
- Avoid unsupported superlatives or ordinal rankings. Define the comparison population and metric; a subset is not the whole universe.
- Store source records and lesson IDs in sources.json as required by the existing contract; synchronize reader-facing Resources with those records (deduplicate by URL). Retain all legally required attribution and use descriptive source labels rather than a bare domain.

### Numerical and technical checks

Recompute all material calculations, including percentages, signs, conversions, totals, baselines, rounding, units and dimensional consistency. Independently derive or reproduce important quantitative examples, using a script or inspectable table where useful. Label illustrative inputs, excluded costs and sensitivity assumptions.

Check formulas, causal explanations, technical scope, boundary conditions and exceptions against authoritative references. For example, do not imply that a correct gradient guarantees a global optimum, that a historical ratio remains current without a date, or that an estimated statistical effect establishes causation.

A reviewer must verify figures and mechanisms separately from prose quality. For consequential claims, record claim, source (including page/table where available), observation date, check result and unresolved caveats in the review evidence. The evidence can be a linked repository review or a compact note; do not clutter the reader-facing body with audit bookkeeping.

## 5. Visual teaching standard

Use graphics when seeing a relationship communicates it more effectively than prose. For technical and quantitative lessons, normally aim for at least two distinct explanatory graphics placed at the relevant points in the narrative, as requested after Wave 1. Add further visuals when they communicate a different step, mechanism or comparison. This is a preference, not a universal image quota; do not add redundant images just to meet a number. A technical system may require several distinct diagrams; an argument in philosophy may require none. Record the rationale when a reviewer finds no visual necessary.

Select a graphic for its specific explanatory job: system cutaway, flow diagram, balance-sheet movement, geographic map, timeline, comparison chart, labeled equation, historical artifact or scenario visualization. Place it adjacent to the text it explains, and refer to the mechanism rather than adding decoration.

- Prefer original diagrams and charts based on verified content, or properly licensed artifacts/images with documented provenance. Do not reproduce proprietary source artwork without permission.
- Label elements, directions, quantities, axes, units, date, geography, scale and assumptions where applicable. A map must say when simplified, approximate or not to scale; charts must not distort relative quantities or hide a meaningful baseline.
- Ensure distinct stages are shown distinctly. Verify the image against its caption, source data, physical mechanism and lesson body; generated art is not automatically factual.
- Ensure meaningful alternative text and readable contrast and labels at a typical narrow phone width. Do not rely only on color or on microscopic labels. Use a sequence of smaller graphics instead of an unreadably dense poster when helpful.
- Use local relative Markdown image paths and supported asset formats. No embedded HTML, arbitrary scripts or remote media. Maintain source/rights notices, asset manifests and file inventories as specified by repository policy.
- Inspect the rendered graphic and surrounding prose, including dark appearance where supported. Note client rendering not tested when no client is available; never claim simulator validation without running it.

## 6. Editorial review and release gates

Use the [Curriculum Quality Register](CURRICULUM_QUALITY_REGISTER.md) and pin review evidence to an immutable content revision. A historical published label means availability, not compliance with this standard.

| Gate | Acceptance evidence |
| --- | --- |
| Scope and overlap | Outline and lesson-body inventory checked; prerequisites, duplication and ID compatibility addressed. |
| Research | Primary/authoritative materials actually read; consequential/time-sensitive claims mapped to evidence, uncertainty dated. |
| Instructional writing | Narrative teaches the complete causal mechanism at its stated scope; terms, examples, implications and limits addressed. |
| Visuals | Required teaching visuals present, accurate, licensed, readable and locally packaged; or justified not applicable. |
| Factual and technical verification | Dates, names, claims, calculations, diagrams, qualifiers and sources independently reviewed. |
| Editorial and readability review | Read from beginning to end as an intelligent newcomer; fix abrupt jumps, filler, unintroduced terms, repetition and mobile layout problems. |
| Release validation | Existing required validation scripts pass on final content; IDs, versions, references, counts, assets, hashes and all affected consumers reconciled. |
| Published verification | Authorized consistent snapshot merged; remote main commit confirmed; client testing reported honestly. |

Separate authoring from verification: use a second reviewer or a fresh, independent verification pass against original evidence, not simply the author's assertion. Resolve substantive issues before passing a gate. An unresolved factual conflict, misleading model, broken asset/reference, unlicensed material, inconsistent package inventory or destructive ID change blocks approval. Mark inaccessible evidence as blocked when necessary; never mark a gate passed by inference or because the lesson is published.

For content releases follow CONTENT_AUTHORING.md and IOS_INTEGRATION.md. Run the repository's required scripts: python scripts/validate.py and python scripts/check_reading_layout.py (install requirements first). Run relevant reproducible companion examples. Review content-level accuracy and client rendering independently of schema validation. Update affected reused readings and package versions; rebuild file inventories and catalog metadata consistently. Inspect remote changes before merging and preserve concurrent edits. Do not imply a GitHub commit has deployed to an app or website.

Policy/register-only changes are not content releases: do not alter catalog or package versions, manifests, learning records or schemas solely to publish editorial documentation.

## 7. Reference implementations

These are starting exemplars of the intended style, not blanket certifications of every statement or gate:

- [Black Start](courses/black-start/lessons/001.md): real engineering puzzle, causal chain, introduced terminology, worked numbers and visual.
- [History of Accounting](courses/history-of-commerce-and-credit/lessons/002.md): documented historical context and a transparent illustrative merchant case.
- [Six Hours on a Power Desk](courses/power-desk-six-hours/course.json): cumulative, reproducible operational scenario and linked calculations.
- [Which Georgia county is growing fastest?](courses/geography-of-opportunity/lessons/001.md): dated evidence, denominator effects and practical consequences.

## 8. Modernization sequence

Establish the policy and quality register first. Pilot Power Grids & Electricity next, beginning with a complete course/lesson overlap and quality audit. Preserve strong existing content; rewrite reference-style assembled sections; add genuine progression and purposeful visuals. Obtain feedback on the resulting reading experience before scaling the process across disciplines.

Treat the register as a living record, not a checklist for its own sake. Update this standard as lessons from the pilot are explicitly adopted, with a version and date. Do not silently lower requirements to meet a production target.
