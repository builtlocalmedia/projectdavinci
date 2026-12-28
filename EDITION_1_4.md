# Edition 1.4.0 • Four reading paths

The five new courses can be read on their own. The four [reading paths](paths.json) bring earlier material into the sequence by identifier. None of the existing course packages changed.

## Start reading

- [Strategic Foresight & Forecasting](courses/strategic-foresight-and-forecasting/lessons/001.md) has seven chapters. The [five-year port decision](courses/strategic-foresight-and-forecasting/lessons/007.md) compares three different ways to choose a strategy.
- [Human Decision-Making & Behavioral Economics](courses/human-decision-making-and-behavioral-economics/lessons/001.md) has six chapters. Follow a hotel negotiation, a retirement plan, a stalled development and a changing incentive system.
- The History of Civilization pairs [The History of Commerce and Credit](courses/history-of-commerce-and-credit/lessons/001.md) with [The History of Knowledge and Technology](courses/history-of-knowledge-and-technology/lessons/001.md). Each course contains five thematic histories. These are selected episodes across societies, with substantial coverage of Europe. They are an introduction to institutional history.
- [The Geography of Opportunity](courses/geography-of-opportunity/lessons/001.md) has six chapters. Begin in Georgia, follow the numbers to Hawaiʻi and evaluate a fictional downtown hotel conversion.

## Overlap review

A search of titles and teaching text across the previous 2,067 readings identified material to retain. The paths reuse selected readings on foresight, Delphi, Bayesian updating, probability and backtesting. The existing scenario-planning and strategic foresight articles share material, so the path selects the latter. New work concentrates on forecasting decisions under dated information and comparing quantified consequences.

The behavior path retains earlier bias and confirmation-bias readings and extends them with research and numerical cases. History reuses the introduction to early civilizations, money, the Renaissance, industrialization and AI. Geography retains agglomeration, central place theory, the Hawaiʻi economy and land value capture. New work tests location choices at county, service territory and individual property scales.

## Evidence and reproduction

The 29 new lessons have 77 source records pointing to 57 distinct URLs. Links sit in the final Resources section. Some publishers restrict automated access or full text. Selected claims were checked using public abstracts, collection descriptions and institutional summaries as well as full publications where accessible. Calculations in constructed cases illustrate the stated assumptions. Editorial estimates of reading time use the existing catalog convention.

[Georgia extract](examples/edition-1-4/georgia.csv) preserves selected columns and five rows from the [US Census Vintage 2024 county file](https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/counties/totals/co-est2024-alldata.csv). Keep county codes as strings. The comparison uses July 2023 to July 2024 within this vintage. The [Hawaiʻi report](https://files.hawaii.gov/dbedt/visitor/visitor-research/2024-annual-visitor.pdf) separates supplemental spending from personal spending on pages 22–23. The AI chapter cites the November 2023 working paper estimates.

Run the following from the repository root. The final command also accepts an optional path to the original national CSV.

```sh
python scripts/validate.py
python scripts/check_reading_layout.py
python examples/edition-1-4/reproduce.py
```
