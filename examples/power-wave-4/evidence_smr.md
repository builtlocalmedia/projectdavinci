# Wave 4 — Small modular reactors: evidence and review

Reviewed 29 December 2026. Canonical lesson: `courses/small-modular-reactors/lessons/001.md`. This is a complete original teaching rewrite (rather than a derivative of the prior Wikipedia selection); earlier source records should be archived by the release integrator. All graphics are original Matplotlib drawings or charts based on this lesson's explicitly fictional arithmetic or independently checked public milestone dates. No real facility layout, reactor operating procedure, detailed nuclear design or material-management instructions are included.

## Research map

Sources were opened and relevant passages inspected, not just inferred from titles. The dates of historical achievements are reported as milestones, not a live status inventory or current capacity ranking. The following are the primary references and what they support.

| Claim cluster | Opened source and pinpoint | Review and caveat |
| --- | --- | --- |
| SMR definition; 300 MWe generally per unit, multi-unit installation, factory fabrication and cooling technologies | [IAEA, Advances in Small Modular Reactor Technology Developments, 2022](https://aris.iaea.org/Publications/SMR_booklet_2022.pdf?web=1#page=10), introduction, web extracted lines 226–230; [UK ONR Rolls-Royce generic design assessment](https://www.onr.org.uk/generic-design-assessment/assessment-of-reactors/rolls-royce-smr), lines 276–289 | Typical IAEA boundary is not universal commercial nomenclature: ONR records a 470 MWe Rolls-Royce design. No universal engineering or cost advantage asserted. |
| Fission produces heat; turbine and generator convert some heat into electricity; radioactive waste management | [IAEA Nuclear Fuel Cycle Information System](https://infcis.iaea.org/NFCFDB/NFCFDB/), Electricity and HLW/Spent Fuel Disposal, lines 45–55 | Concept-level energy conversion only. Numerical energy balance is invented. Existing Wave 2 nuclear chapter establishes PWR/BWR terminology; no reuse of its prose. |
| Continuing decay heat and need for heat removal after shutdown | [IAEA Nuclear Energy Series PUB1811](https://www-pub.iaea.org/MTCD/Publications/PDF/PUB1811_Web.pdf#page=32), section 5.1.3, lines 1141–1148 | Supports residual heat and need to remove it; amount/time varies with design and prior operation. No site-specific procedures or safety guarantee claimed. |
| Passive physical effects vs powered equipment | [NRC press release 25-033](https://www.nrc.gov/cdn/doc-collection-news/2025/25-033.pdf#page=1), lines 14–17; IAEA PUB1811 above | NRC identifies gravity and convection as natural mechanisms in the approved design. Lesson generalizes concept but does not assert all SMRs employ the same safety systems. |
| Economies of repeated design, factory manufacture, learning and cost uncertainty | [OECD Nuclear Energy Agency, SMR Dashboard, third edition (2025)](https://tdb.oecd-nea.org/upload/docs/application/pdf/2025-09/web_-_smr_dashboard_-_third_edition.pdf#page=26), report p. 24, From economies of scale to economies of multiples, lines 1004–1034 | Evidence supports conditional opportunity rather than demonstrated values of hypothetical costs. Distinguish spreading fixed costs from a learning curve; chart does not estimate either an actual reactor price or market break-even. |
| Akademik Lomonosov grid connection and commercial operation | [IAEA 2022 technology booklet](https://aris.iaea.org/Publications/SMR_booklet_2022.pdf?web=1#page=10), introduction, lines 239–240, lines 5187–5188 | May 2020 commercial operation; do not conflate earlier grid connection with commercial operation. Floating model cannot establish economics of land-based fleets. |
| HTR-PM demonstration plant commercial operation | [IAEA Nuclear Technology Review 2024, GC(68)/INF/4](https://www.iaea.org/sites/default/files/gc/gc68-inf-4.pdf#page=23), p. 21, lines 858–865 | 6 December 2023, gas-cooled demonstration plant. No assumption about subsequent fleet-scale delivery. |
| GE Vernova Hitachi BWRX-300 at Darlington | [CNSC Darlington project](https://www.cnsc-ccsn.gc.ca/eng/reactors/new-reactor-power-plant-projects/new-reactor-power-plant-facilities/darlington-new-nuclear-project/?pedisable=true), lines 27–38; [OPG licence page](https://www.opg.com/power-generation/our-power/nuclear/operating-licences/), lines 353–370 | April 2025 construction licence for one 300 MWe unit; March 2026 operating licence application (not approval). OPG reports construction initiated. Up to four planned, not four authorized to operate. Avoid forecast delivery dates. |
| NuScale US460 standard design approval and aggregate power | [NRC release 25-033, May 29, 2025](https://www.nrc.gov/cdn/doc-collection-news/2025/25-033.pdf#page=1), lines 14–17; [May 29 approval letter, ML25129A004](https://adamswebsearch2.nrc.gov/webSearch2/main.jsp?AccessionNumber=ML25129A004#page=1), lines 17–21 | 6 × 77 MWe = 462 MWe (~460 MWe rounded). Approved design may be referenced in Part 50/52 applications, not automatic construction or operating permission. No claim about future approvals. |
| UK Rolls-Royce selection and contract | [Great British Energy–Nuclear, April 13, 2026](https://www.gov.uk/government/news/great-british-energy-nuclear-and-rolls-royce-smr-sign-contract), lines 61–68; [ONR design assessment](https://www.onr.org.uk/generic-design-assessment/assessment-of-reactors/rolls-royce-smr), lines 276–289 | June 2025 preferred technology partner; April 2026 signed contract starts design activities before future final investment decision. Regulatory assessment distinct from commercial contract. No guaranteed construction or operation. |
| UAMPS/ NuScale Carbon Free Power Project terminated | [Joint press release Nov 8, 2023](https://www.uamps.com/documents/cfpp/learn-more-press-release-november-8-2023.pdf#page=1), lines 10–13 | Parties gave insufficient likely subscription as reason; lesson interprets it as commercial off-take risk, not proof about all SMRs. |

The NRC's HTML press release and generic licensing HTML page could not be opened through the research tool, so the lesson uses the successfully opened primary PDF release and formal approval letter instead. The IAEA publication index is client-rendered; the successfully opened 2022 PDF provides the actual definition and milestones. The 2024 IAEA review, CNSC records, ONR design assessment and GBE-N release provide additional distinct independent regulatory/event records. No unresolved source conflict used in the text.

## Independent arithmetic anchors

All illustrative quantities are explicitly fictional (constant USD for the capital comparison, no claim of actual construction schedule or observed prices).

- Whole-plant idealized balance: 900 MWth / 3 = 300 MWe; 900 – 300 = 600 MW heat and other non-net-electric energy.
- Equal 1,000 MW capacity from four 250 MW modules; 3 × 250 = 750 MW when one module unavailable and remaining modules operate at full rating, without making a probabilistic reliability claim.
- 250 MW × 8,760 h × 0.90 = 1,971,000 MWh = 1.971 TWh per full year; staggered full-year production in the fictional schedule 3 + 2 + 1 = 6 module-years before completion = 11.826 TWh. Mature output 1,000 × 8,760 × 0.90 = 7,884,000 MWh = 7.884 TWh.
- Large unit: $6.6bn / 1,000,000 kW = $6,600/kW. Module cost basis: ($1.6bn + $600m / N) / 250,000 kW. For N = 3 / 6 / 12 / 30 the result is $7,200 / $6,800 / $6,600 / $6,480 per kW. This holds direct costs constant and allocates tooling costs equally; ignores financing, fuel, operating expenses, decommissioning and other distinct cashflows.
- Simple financing illustration: $1bn × 0.08 = $80m for one year; $1bn × (1.08² − 1) = $166.4m for two years, assuming no repayments. Drawdowns and equity funding in real projects differ. General economics only.
- NRC public nameplate: 6 × 77 = 462 MWe, accurately summarized as approximately 460 by the agency.

The renderer recomputes the energy, phased energy, cost and interest anchors with assertions. In the integration review, independent recomputation and canonical source parity remain the responsibility of the release reviewer.

## Graphics

`python examples/power-wave-4/render_smr.py` generates four original PNGs with NumPy and Matplotlib; uses the established Wave 2 shared styling helper. No external imagery or copied schematics.

| Figure | Role | Inspection |
| --- | --- | --- |
| wave4-smr-energy-balance.png | Abstract whole-plant power balance; no real mechanical schematic | Verified conservation and branch labels |
| wave4-smr-staging.png | Step chart demonstrating early production before project completion | Verified axis units, step alignment and area concept; moved annotation to avoid crossing labels and curve |
| wave4-smr-series-cost.png | Zero-baseline comparison of average module cost and fixed large-unit benchmark | Verified quantities, legend and labeled values; relocated legend above bars |
| wave4-smr-milestones.png | Dated event rows, labeled by type; does not portray rank or completion probability | Verified labels and dates against primary documents |

Rendered and inspected 390 px-wide montage for legibility, contrast, clipping and overlaps, including correction and reinspection of the staging annotation and capital comparison legend. Device-client native rendering has not been tested. Lesson opening, definitions, mechanism, cases, cost assumptions and limits separately reread; no mandatory assessment or quiz content added.
