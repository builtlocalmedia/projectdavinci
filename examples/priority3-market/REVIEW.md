# Priority 3: market courses editorial evidence

Scope: 41 canonical readings across five courses; 82 original PNG illustrations rendered from the adjacent JSON specifications. The content is educational, not a forecast, individualized recommendation, trading signal or assessment. All five courses preserve original H1 titles and retain their existing IDs and paths. Markdown illustrations use relative shared-asset paths with alt text.

## Evidence and editorial boundaries

- **How a Stock Changes Hands:** SEC 2020 algorithmic trading report, SEC investor guidance on orders and routing, FINRA liquidity, SEC/CFTC May 6, 2010 market-event report and SEC's dated May 2024 settlement change. Worked order-book and execution-cost examples use hypothetical orders and prices.
- **Who Owns the Market:** SEC Form 13F instructions (scope, $100m and reporting delay), Regulation SHO, SEC 2021 market-event study, SEC IPO guide and Rule 10b-18, SEC investor explanations of index funds, APs, ETPs and dividends, Federal Reserve 1999 LTCM testimony. Illustrations are not estimates of specific fund positions or live trading behavior.
- **Derivatives and Portfolio Risk:** OCC equity contract specifications and risk disclosures, CFTC education about cleared futures and margin, Cboe VIX methodology explanations, CME option sensitivities, SEC margin guidance, Federal Reserve's 2007 history of 1987. Expiration payoffs are explicitly distinguished from interim valuation, costs and assignment.
- **Event-driven Investing:** MacKinlay (1997) event-study method, Fama (1970) hypothesis, IMF demand/supply and 2024 inflation retrospective, Federal Reserve History 1973–74 oil ($2.90 and $11.65), Commerce/Defense July 2022 CHIP letter (survey respondents: 40 days to less than five, not entire sector), UNCTAD Port Said case, 2023 USITC tariff evidence and ITA trade finance guide. Actual dates and measurements are separated from illustrative calculations.
- **From World Events to Earnings:** World Bank MIGA political-risk study, US Treasury OFAC program scope, 2024 IMF trade-fragmentation paper, April 2024 World Bank Jamaica cat bond issuance ($150m), FINRA duration, IEA 2025 Energy and AI (estimated 415 TWh in 2024), UN WPP 2024, 1998 IMF Thailand Article IV and NY Fed GSCPI methodology. No live sanctions legality or individualized investment claims.

All resources are linked in the relevant lessons. Primary, institutional or regulator evidence is favored; hypothetical numbers are explicitly labeled. No real-time market values or trading recommendations have been introduced.

## Reproduction and verification

Run `python examples/priority3-market/render.py` from the repository root to regenerate the graphics. The specs include original lines, diagrams and charts. Each illustration bears its conceptual, historical or hypothetical scope. Run `python examples/priority3-market/check.py` for asset integrity, image-reference consistency, resource format, figure-data shape and representative independent calculations. Visual contact-sheet review identified crowded flow labels; the renderer's wrapping and label sizing were adjusted. This is a structural and arithmetic check, not a comprehensive automated fact checker.
