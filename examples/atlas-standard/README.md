# Atlas country profiles: 1.4.6 graphic provenance

This release applies the common five-graphic format to the 58 profiles not already upgraded (Canada and Japan remain unchanged). Figures are PNGs generated from data rather than illustrations synthesized by a generative image model.

## Frozen inputs and calculations

The compressed `atlas-data.json.gz` snapshot is ordinary UTF-8 JSON. Each country key contains the real growth and population series, derived indices, consumer-price observations when available, city estimates and positions, and the listed bilateral trade shares. Country-level data source URLs are retained in the snapshot and lesson Resources.

| Graphic | Data and method |
| --- | --- |
| Output | World Bank World Development Indicators, real GDP growth (NY.GDP.MKTP.KD.ZG) and population (SP.POP.TOTL), December 2026 snapshot; compound real growth after the base year, then divide by relative population. Taiwan uses IMF WEO; North Korea uses Bank of Korea output estimates and WDI population, not direct national accounts. |
| Prices | World Bank WDI FP.CPI.TOTL.ZG; DRC and Taiwan use IMF WEO estimates. Cuba uses the UN Cuba 2025 results report's ONEI price series, not directly comparable to an annual-average CPI series. North Korea has an explicitly labelled alternative comparing reported merchandise imports and exports rather than invented CPI data. |
| Population | [UN DESA World Urbanization Prospects 2025, File 21](https://population.un.org/wup/downloads), cities of at least 50,000 residents in 2025, geographic city definition. Derived snapshot attributed to United Nations, DESA, Population Division (2025), World Urbanization Prospects 2025, [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/). Population symbol area is proportional within each chart except for a minimum readable size. The world outline and geographic point representation are generalized. |
| Transport | [Natural Earth](https://www.naturalearthdata.com/), public-domain 1:50m country boundaries and 1:10m railway, airport and seaport layers; 1:10m boundaries for Singapore, Qatar and UAE. The source revision is [ca96624](https://github.com/nvkelso/natural-earth-vector/tree/ca96624a56bd078437bca8184e78163e5039ad19). Marks represent selected generalized mapped features, not current service, traffic, capacity, navigational data or all transport systems. Four principal gateway markers (Matadi, Umm Qasr, Aktau and Nampo) use rounded city-region positions and are identified in their lesson notes. |
| Trade | Rounded 2023 merchandise shares from the existing archived World Factbook reference (commit 144d6977b2b01ac1cbd220de754c0a005616760b); some benchmark dates may differ as labelled. No services or partner forecast is implied. |

The map uses longitude relative to a central meridian scaled by the cosine of the central latitude, and latitude relative to a central parallel. This simple local display projection is generalized and not suitable for distance or area measurement. The contiguous US, metropolitan France, mainland Norway and mainland Russia to 180°E are explicitly labelled geographic frames rather than full depictions of all territories. Geographic boundaries and names do not express a position on political or legal status.

## Verification

Run `python examples/atlas-standard/check.py` from the repository root to recompute indexed output and per-resident output, check the population and trade input structure, and confirm the expected five referenced graphics for all 58 upgraded packages. The two approved examples retain their existing custom illustrations and source records.

To render the original graphic format into an independent output directory, install the optional dependencies (`python -m pip install numpy matplotlib pyshp "shapely>=2"`), then run:

```sh
python examples/atlas-standard/reproduce.py --out /tmp/pdv-atlas-graphics --natural-earth /tmp/pdv-natural-earth
```

Use `--country nigeria` (or another country slug) to reproduce a single set. On first run, the script downloads the named public Natural Earth vector layers from the pinned revision. PNG byte equality can depend on font and plotting-library versions; the numeric snapshot and chart calculations remain explicit.

Historical and corporate source links are listed under each lesson's **Resources**. New claims and major inherited inconsistencies were researched; a comprehensive sentence-by-sentence independent re-audit of all inherited articles and recent-news items is still outstanding. The package validators check structural and cryptographic integrity rather than historical truth. Review military, political and economic developments with fresh sources before treating them as current.
