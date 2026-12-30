# Priority 3 credit and rates editorial evidence

## Scope

36 existing lesson bodies across four finance courses, with H1 titles, canonical chapter paths and the native-compatible relative PNG references retained. Each lesson ends with a single Resources section. The revision uses a single cash-flow or economic mechanism as an entry point, explains the relevant contract or balance sheet, introduces limitations and counterexamples, and illustrates with two custom teaching graphics. Body lengths are not forced to a minimum when additional prose would be repetitive.

## Evidence and sourcing

External reference links in each lesson's Resources are the links consulted for the factual claims underlying its content. Main evidence anchors include:

- **Home borrowing:** CFPB explanations of home loans, amortization, fixed/adjustable rates, discount points, refinancing, debt-to-income, LTV; Federal Reserve and FHFA explanations of mortgage markets. Arithmetic uses explicit model interest rates and payments rather than contemporary quotations.
- **Real estate credit:** OCC Commercial Real Estate Lending handbook and FDIC lending manual for collateral, NOI, DSCR, disbursements, completion and exit risks; CFPB HELOC guidance; SEC/FINRA collateral lending risk; Federal Reserve History account of Great Recession and housing price decline.
- **Capital allocation:** SEC Investor.gov on diversification, compound interest, allocation; FRED ex ante real-rate note and Federal Reserve TIPS research; IRS Publications 17 and 550 for 2025 on compensation and investment tax treatment. Illustrative tax percentages are invented, and account eligibility, tax status, vesting or plan rules are not asserted universally.
- **Rates and global cycle:** Federal Reserve FOMC, IORB, open market operations history, Volcker history; New York Fed yield curve model and FRED spread data; FINRA duration and FDIC SVB background; Federal Reserve TIPS research; Bank of England transmission article; BIS financial cycle and August 2024 carry unwind publications; NBER chronology and Great Recession history; IMF sovereign debt, Argentina case, Asian financial crisis and April 2026 emerging-markets analysis.

Source pages are direct agency links; dates and historical observations are explicit in the text where relevant. Observed values in the graphics are labeled historical rather than illustrative (FOMC selected 2022–23 target observations; selected 2007–09 unemployment observations). Most graphics show constructed hypotheses and do not represent observed series, market estimates or forecasts. The category-axis line charts use labeled selected points, not a date-proportional axis.

All charts and process figures are original vector-drawn/raster-rendered illustrations, with textual alt descriptions, and can be reproduced from the accompanying JSON specifications. No external images or prices are embedded. The files are static PNG rather than platform-specific interactive widgets.

## Reproduce and validate

From the repository root, using Python, Matplotlib and Pillow:

    python examples/priority3-credit/render.py
    python examples/priority3-credit/check.py

Optionally render only missing PNGs:

    python examples/priority3-credit/render.py --missing

The integrity check validates chapter count, independent chapter paths, image associations, single terminal Resources heading, at least two HTTPS source links, PNG dimensions, image decoding, figure series shapes and a representative set of independently computed numeric examples. Contact sheets of all 72 figures were visually reviewed at thumbnail scale for layout and clipping. This audit is local and does not confirm rendering inside the native iOS client or remote deployments. It is not a legal/tax/individualized investment review.
