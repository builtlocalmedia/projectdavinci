# Priority 3: corporate accounting, earnings quality and valuation — author review

## Scope and approach

The 33 canonical readings across the four courses below replace older excerpt-led lessons with continuous original explanations, a concrete opening, causal mechanisms, integrated numerical or conceptual examples, practical limitations, two original graphics per reading, and a final Resources section. The titles are retained. Accounting examples are scoped to generally applicable U.S. public-company reporting unless stated otherwise; valuation examples use fictitious firms and specified assumptions. No valuation refers to a currently traded security. No advice, quizzes or assessments are included.

All illustrative financial amounts, allocation diagrams, forecasts, hypothetical market multiples and scenario probabilities are constructed educational inputs, not reported market data. Named companies and historical regulatory events are explicitly identified and dated. The graphics are original programmatic figures rendered from `render.py`, using standard Matplotlib, NumPy and system font DejaVu Sans. No third-party imagery or proprietary graphics are incorporated. All 66 outputs were inspected in contact sheets; one causal diagram was revised to avoid confusing parallel mechanisms with a serial path. Graphic numeric labels are rounded for legibility; accompanying lesson text includes greater precision where useful.

## Source checks and claim mapping

The following source evidence was retrieved from official filings, regulator or institutional publications and indexed extracts. Where a source was available as a long filing/PDF, the relevant section or indexed passage was checked rather than claiming a comprehensive audit of that document. The final Resources sections link directly to the original materials. These are date-specific educational observations, not a claim of contemporary filings, prices, or financial terms.

### Reading a company from its accounts (8)

- 001–002: SEC Beginners' Guide to Financial Statements (recognition/statement structure and relationship), Apple fiscal 2024 annual filing (statements and notes; product and service disclosures and $391.035bn 2024 net sales).
- 003: SEC Beginner's Guide (asset/claim structure and carrying values); SVB Financial Group 2022 annual report, investment securities notes (held-to-maturity securities having different carrying and disclosed fair amounts; no sole-cause claim about subsequent failure).
- 004–006: SEC guide (cash flow and distinctions between accrual income and cash), Apple fiscal 2024 annual filing (operating cash reconciliation; receivables, inventory, payables; property plant and equipment plus depreciation disclosure).
- 007: FASB Accounting Standards Update 2017-04 (removal of former second step; excess reporting-unit carrying value over fair value capped at goodwill, under appropriate scope). Example expressly simplified; alternative accounting frameworks not conflated.
- 008: SEC litigation release 17588 of June 2002 and WorldCom 2003 special investigative committee report filed with SEC (allegations and investigated improper capitalization of line costs distinguished). Example independent of historical dollar amounts.

### Earnings quality and the annual report (9)

- 001–002: SEC Non-GAAP Financial Measures interpretations (definition/presentation of EBITDA and reconciliation to net income; FCF has no uniform definition and is not necessarily discretionary cash); SEC statements guide; NYU valuation lecture on matching recipients of cash flows.
- 003–004: SEC statements guide; NYU discounted cash flow lecture (operating versus financing measures); Apple fiscal 2024 annual report (products/services gross-margin disclosures). ROIC, WACC and margin cases are constructed and use matched numerators/denominators.
- 005: Apple 2024 financial statements and notes (weighted-average EPS, share-based compensation, equity transactions).
- 006: SEC WorldCom enforcement release and investigation report (actual accounting incident); Enron 2000 10-K Note 16 (related party transactions and hedge arrangements, without treating the presence of related parties as proof of fraud).
- 007: SEC How to Read a 10-K (item structure and audit distinctions), Apple 2024 10-K (geographic reportable segments versus product/service net sales).
- 008: NVIDIA Form 10-Q ended April 28, 2024 (risks including supply lead times, forecasting demand, and mismatch between supply/demand; explicitly quarterly report); SEC annual/interim filing guide.
- 009: SEC consolidated compliance/disclosure interpretations (Regulation FD and conference call advance notice/public access), SEC non-GAAP interpretations. Forecast ranges entirely illustrative.

### What a business is worth (9)

- 001–004: NYU Stern's Aswath Damodaran: approaches to valuation (distinction between equity and firm claims, relative valuation and cash flow economics); SEC financial statement guide and non-GAAP interpretations. 002 also uses Apple 2024 EPS, share compensation and repurchase disclosures. Formula stories are constructed, not historical prices.
- 005–009: Damodaran's valuation approaches and valuation lecture (cash-flow appropriateness for firm/equity discount rate, discounted cash flow, terminal-stage modeling and relative valuation principles). Each example uses explicit invented amounts, rates, time periods and reinvestment assumptions. SEC non-GAAP source used for comparative measure definitions.

### Valuation across industries (7)

- 001: NYU Stern valuation lectures (growth versus cash reinvestment and capital returns); compounding and incremental investment cases constructed.
- 002: NVIDIA Form 10-Q ended April 28, 2024 (third-party supply, forecasting, lead times, commitments and demand-supply mismatch). Fabless/foundry descriptions and yield case are general industry teaching examples; not an asserted operational figure for NVIDIA.
- 003: Salesforce fiscal 2025 annual report, p.55 selected data table as of January 31, 2025: unearned revenue $20,743 million, RPO $63.4 billion, includes unearned revenue and future invoicing/recognition. ARR and retention example fully illustrative, no industry standard assumed.
- 004: Administrative Office of the U.S. Courts Chapter 11 and Bankruptcy Process guides (debtor in possession, plan, claim voting and confirmation). Simplified priority and recovery diagrams assume distributable proceeds after other costs and superior claims; no advice on a real case.
- 005: SEC Investor.gov 2016 Publicly Traded REITs bulletin (at least 90% taxable-income distribution; REIT structure); SEC 2011 REIT bulletin (1960 establishment); Nareit FFO definition and 2018 white paper (1991 creation and specific real-estate adjustments). Calculations not property appraisals.
- 006: SEC How to Read a 10-K and NYU valuation approaches. Pump manufacturing example connects units, prices, variable and fixed costs; all hypothetical.
- 007: Berkshire Hathaway 2024 fiscal annual filing, business segment data note (diversified activities, segment aggregation); NYU valuation approaches (matched claims). Group overhead, EBITDA and multiples entirely constructed.

## Reproduction and validation

From any working directory: `python path/to/examples/priority3-corp/render.py` (requires Matplotlib and NumPy). The environment variable `P3_CORP_SKIP_EXISTING=1` preserves previously rendered PNGs while creating missing ones.

`python path/to/examples/priority3-corp/verify.py` (requires Pillow) independently recalculates example results, checks exact titles, final linked resource sections, accessible alternative text, unique existing local PNGs, format, and dimensions. The check ran successfully: 33 lessons, 66 PNGs, 22,485 whitespace-delimited instructional words, structural and arithmetic checks passed. This check supplements, not substitutes for, repository-wide manifest, reuse and reader validation. Native iOS rendering is outside this author review; architecture and CommonMark relative assets are preserved. The general authoring standard favors longer lessons where warranted, but each focused accounting or valuation reading was kept self-contained and avoids redundant filler; canonical body lengths are not an independent editorial quality test.
