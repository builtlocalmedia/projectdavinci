# Power Grids & Electricity — Wave 1: Foundations and transmission

29 December 2026 · Catalog 1.5.0 · Standard [PDV_LESSON_STANDARD.md](PDV_LESSON_STANDARD.md), version 1.0.0

This is the first production tranche of the [modernization plan](POWER_GRIDS_MODERNIZATION_PLAN.md), not a certification of the entire Power Grids discipline. Baseline: [main e549007](https://github.com/builtlocalmedia/projectdavinci/commit/e549007f24ebe4c8daa88848c7534bfe8928549d), catalog 1.4.6.

## Instructional scope

The eight canonical short-course primary readings are rewritten as original lessons, not edited encyclopedia extracts. The nine existing Circuit theory chapters retain their order and identifiers. Impedance introduces phasors and the roles of electric/magnetic field storage before the later lessons derive each reactive component; the final two chapters distinguish real, reactive and apparent power and the effects of non-sinusoidal current.

| Canonical reading | Teaching progression | Visuals |
| --- | --- | --- |
| [Electricity basics](courses/electricity-basics/lessons/001.md) | Charge and field → voltage/current → resistive power → cumulative energy → capacity limits | Closed circuit; duty cycle |
| [Generators](courses/generators/lessons/001.md) | Faraday experiment → changing flux → electromagnetic torque → mechanical energy, speed, frequency and response | Flux and induced voltage |
| [AC and DC](courses/ac-and-dc/lessons/001.md) | Waveforms and RMS → voltage conversion → power electronics → conductor constraints | DC vs AC |
| [Three phase power](courses/three-phase-power/lessons/001.md) | Phase offsets → cancellation → line and phase ratings → power factor and harmonics | Three phase waveforms; wye/delta |
| [Transformers and substations](courses/transformers-and-substations/lessons/001.md) | Induction → turn/current ratio → real limits → busbars, protection and capacity | Transformer; substation path |
| [High voltage transmission](courses/high-voltage-transmission/lessons/001.md) | I²R → voltage economics → insulation, reactance and contingencies → network flow | Loss comparison; parallel paths |
| [HVDC](courses/hvdc/lessons/001.md) | Cable capacitance → converters and asynchronous systems → hypothetical cost crossover → fault/transfer consequences | Converter chain; illustrative crossover |
| [US electric grid](courses/us-electric-grid/lessons/001.md) | Physical delivery chain → location/time constraints → interconnections → ownership versus markets → failure diagnosis | Delivery path; selected connections |
| [Circuit theory for the trading desk](courses/study-circuit-theory-for-the-trading-desk/course.json) | Electric potential, electric current, Ohm's law, Kirchhoff's laws, impedance, inductance, capacitance, power factor and AC power | One dedicated teaching diagram per chapter |

The lessons use independently invented scenarios, not price forecasts, engineering ratings for actual equipment or installation instructions. They retain topical connections, and readers may enter anywhere. No quizzes, new learner state, migrations, or required course order.

## Research and technical review

Authoritative public references appear at the end of each reading; matching active sources are recorded by lesson ID. Core sources: OpenStax University Physics vol. 2, US Department of Energy (DOE), US Energy Information Administration (EIA), Federal Energy Regulatory Commission (FERC), Royal Institution, university engineering teaching notes, ERCOT and technical documentation. The diagrams are original; no stock artwork or outside diagrams copied. Review focused on independent arithmetic, conditions of ideal models, the source support for dated historical and institutional examples, and readability. In particular:

| Claim or calculation | Evidence / scope | Review finding |
| --- | --- | --- |
| Faraday ring experiment, 1831; induced voltage proportional to rate of flux change | Royal Institution apparatus; OpenStax §13.6 and §14.2 | Dates and direction consistent; flux versus voltage plot uses normalized quadrature |
| Niagara Falls to Buffalo, 1896 | DOE War of the Currents | Historical example, not a claim that AC always wins |
| RMS conversion; DC power; resistive loss | OpenStax §9.5, §15.2, §15.6; worked numbers | Explicit steady or sinusoidal conditions; 120 V RMS yields ~170 V peak |
| Balanced three-phase ratios, real power and neutral cancellation | DOE Electrical Science vol. 3; OpenStax §15.4; Schneider neutral harmonics | Only balanced sinusoidal conditions; harmonic and unbalanced exceptions included |
| Ideal transformer ratio and losses | OpenStax §15.6; DOE TRAC | 2,400 V × 2 A = 240 V × 20 A; apparent power not additive in general |
| DC transfer current and heating | Direct conservation check and Ohm's law | 100 MW delivered at 100/500 kV gives 1,000/200 A; 4/0.16 MW resistive losses on same hypothetical 4 Ω loop |
| Capacitive charging and HVDC | OpenStax §8.1, §15.2; DOE 2023 HVDC and transmission report | 37.7 A illustrative single lumped capacitance; no universal crossover assertion; 1970 Pacific DC Intertie historical case |
| Synchronous region boundaries versus market footprints | DOE 2023 HVDC; FERC market overview; ERCOT May 2025 Electricity Connection and Transfer | Contiguous US only; regional examples qualified and diagram limited to selected links |
| Circuit conservation, passive sign convention, phase and energy storage | OpenStax volume 2 §§7–15; university power engineering harmonics notes | Examples use explicit ideal assumptions; distinguish stored energy versus consumed energy and apparent loading versus real power |

Run the independent companion check: `python examples/power-wave-1/check.py`. Reproduce original visual assets with `python examples/power-wave-1/render.py` (Matplotlib and NumPy). The charts should be viewed at reader width; they are conceptual, not wiring or operational diagrams. A native SwiftUI device/simulator was unavailable: source Markdown, asset rendering and package validation do not constitute device-level testing.

## Compatibility and reuse

All original course/lesson IDs, route/relationship metadata, order and quiz arrays are preserved. All exact reused readings with a Wave 1 origin are synchronized by originalCourseId. The former source records for the replaced extracts remain in [retired-sources.json](examples/power-wave-1/retired-sources.json) with their old IDs, URLs and lesson IDs for historical traceability. Current source IDs match the new Resources footers; retired IDs must never be recycled. Legacy licensed excerpts in lessons not rewritten retain their original attribution. Shared old assets remain available for existing consumers.

The following table counts replaced entries, not unique lessons. Unchanged connection readings within the eight short courses are explicitly outside this wave and still require their own canonical-origin review in later waves or other disciplines.

| Package | Version | Rewritten entries / total |
| --- | --- | ---: |
| [course-copper](courses/copper/course.json) | 1.4.0 | 1 / 4 |
| [course-electricity-basics](courses/electricity-basics/course.json) | 1.4.0 | 3 / 4 |
| [course-generators](courses/generators/course.json) | 1.4.0 | 2 / 4 |
| [course-ac-and-dc](courses/ac-and-dc/course.json) | 1.4.0 | 4 / 4 |
| [course-three-phase-power](courses/three-phase-power/course.json) | 1.4.0 | 3 / 4 |
| [course-transformers-and-substations](courses/transformers-and-substations/course.json) | 1.4.0 | 3 / 4 |
| [course-high-voltage-transmission](courses/high-voltage-transmission/course.json) | 1.4.0 | 3 / 4 |
| [course-hvdc](courses/hvdc/course.json) | 1.4.0 | 2 / 4 |
| [course-us-electric-grid](courses/us-electric-grid/course.json) | 1.4.0 | 2 / 4 |
| [course-eastern-western-and-texas-interconnections](courses/eastern-western-and-texas-interconnections/course.json) | 1.4.0 | 2 / 4 |
| [course-frequency-synchronization](courses/frequency-synchronization/course.json) | 1.4.0 | 1 / 4 |
| [course-power-markets](courses/power-markets/course.json) | 1.4.0 | 1 / 4 |
| [course-black-start](courses/black-start/course.json) | 1.4.0 | 1 / 4 |
| [course-transformer-shortages](courses/transformer-shortages/course.json) | 1.4.0 | 1 / 4 |
| [course-electromagnetism](courses/electromagnetism/course.json) | 1.4.0 | 2 / 4 |
| [course-nile-water-politics](courses/nile-water-politics/course.json) | 1.4.0 | 1 / 4 |
| [course-study-circuit-theory-for-the-trading-desk](courses/study-circuit-theory-for-the-trading-desk/course.json) | 1.1.0 | 9 / 9 |

No country profile is changed. Schema version and native app contract stay at 1.0.0.

## Release verification

Published to main at [942b5da](https://github.com/builtlocalmedia/projectdavinci/commit/942b5da249e104e419c0d5ac7764d48e6994faec). Fetched remote catalog confirms 1.5.0; remote tree SHA `95e9afcf1f6bf61fd94387944b6343be01cd27c6` equals the exact validated local tree. The publication-evidence follow-up is documentation only.

- PASS: `python scripts/validate.py`: 26 disciplines, 443 subjects, 446 packages, 2,096 lessons, 182 shared assets.
- PASS: `python scripts/check_reading_layout.py`: 2,096 reading layouts.
- PASS: `python examples/power-wave-1/check.py`: representative numerical anchors, canonical byte-for-byte parity across 41 updated entries in 17 packages, active-source parity and unique archived IDs.
- PASS: prior companion regressions, `python examples/power-desk/settle.py` and `python examples/edition-1-4/reproduce.py`.
- 23 original teaching graphics inspected at narrow reader widths, verified by Pillow; corrections made to line label placement and the depiction of selected Texas ties. Native iOS rendering not tested.

The register records progress on changed subsets. A complete package or discipline is not certified merely because this release validates. Keep the next-wave sequence and the remaining connection readings visible; obtain feedback on the narrative and layout in the actual reader before scaling.
