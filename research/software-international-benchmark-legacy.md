> Archived first edition, superseded by the [newer, narrower comparison](software-international-benchmark.md). Retained for the evidence trail; do not treat 2020 as the current benchmark.

# Saudi software-related exports and economic contribution: international comparison

**Evidence checked: 13 December 2026.** This comparison uses the same measure, calendar year and currency within each panel. It answers two different questions: how much an economy exports in software-related services, and how much domestic value its IT-services sector produces. A current, harmonized **software-only** export or GDP series covering Saudi Arabia and every peer was not established in this review.

The closest common evidence is **2024 ICT service exports** (broader than software) and **2020 IT-services value added** (historical, software-related production). Neither is a measure of Saudi-owned software intellectual property. Do not combine these two years into an export/value-added ratio or read the historical production estimate as Saudi Arabia’s current software GDP.

## Definitions and coverage

| Comparison | Common period and boundary | What the number means | Limit |
|---|---|---|---|
| [ICT service exports — WDI / IMF](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD) | Calendar 2024; same indicator BX.GSR.CCIS.CD for eight economies | Balance-of-payments cross-border export receipts in current USD; computer, communications and information services | Includes telecom; WDI metadata also lists postal/courier and information agency services. Not pure software, hardware exports or overseas-affiliate sales |
| [IT-services value added — World Bank ICTD](https://www.worldbank.org/en/data/interactive/2024/03/04/digital-progress-and-trends-report-interactive-charts-digital-sector-development) | Calendar 2020; same published IT-services chart for seven economies | Domestic production less intermediate purchases; original chart unit is million current USD | Historical compiled sector estimates; broader than software products. UAE is absent from this chart, not zero |
| [GDP denominator — WDI](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD) | Same calendar year as each numerator; current USD | Exports/GDP is export intensity; value added/GDP is an indicative sector contribution ratio | 2026 WDI vintage differs from the 2024 publication vintage of historical IT value added; derived ratios are not an official software GDP release |
| [Population denominator — WDI](https://data.worldbank.org/indicator/SP.POP.TOTL) | Same calendar year as each numerator | USD per resident, including all residents | Not per developer, worker or citizen; nominal USD, not purchasing-power-adjusted |

The [World Bank report](https://documents1.worldbank.org/curated/en/099031924192524293/pdf/P180107173682d0431bf651fded74199f10.pdf) separates IT services from telecommunications and publishing/broadcasting/audiovisual activity (figure 2.1). Its IT-services boundary encompasses software and related activities such as consulting, outsourcing and data/cloud services. The appendix (printed page 107) explains that ICTD combines national sources, with data availability and classification limits. Treat this as a harmonized research benchmark, not perfectly identical national survey instruments.

Peers are deliberately selected examples: US for scale; India for services exports; Ireland for a multinational export hub; Israel and Estonia for smaller technology-intensive economies; UK for a large diversified services economy; UAE as a regional comparator. Saudi Arabia is the subject economy. This is **not a global ranking**, an exhaustive list of leaders or evidence that any one development model will transfer to Saudi Arabia. China remains outside this selected comparison, consistent with the repository’s separate-study convention.

## Exports: one common 2024 measure

![ICT services exports: total and export intensity](../images/software-international-ict-exports-2024-legacy.svg)

Saudi Arabia records **$2.166 billion**, equal to **0.173% of GDP** and **$61 per resident**. Among these selected peers, UAE records $8.316 billion / 1.506% / $757 per resident; India records $177.745 billion / 4.726% / $123 per resident. The US has a large $89.876 billion total but a much lower 0.307% export/GDP ratio than smaller export-intensive economies. Scale and specialization answer different questions. [Underlying WDI series](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD), [precise data and denominators](../data/software-international-exports-2024.csv).

Ireland’s 50.017% ratio does **not** mean ICT exports contribute 50.017% to GDP. Export receipts include intermediate inputs; GDP measures value added. Nor do resident-economy exports establish domestic ownership, Saudi-style addressable demand or benefits retained by citizens. Ireland’s [CSO national accounts](https://www.cso.ie/en/releasesandpublications/ep/p-ana/annualnationalaccounts2024/gdpbyincomes/grossvalueaddedbyactivity/) separately identify multinational-dominated activity, including information and communication. Its scale is a comparator to interpret, not a direct Saudi target.

### Detailed export lookup and normalization

The table retains exact comparisons and the per-resident normalization that the paired chart does not show. All rows use 2024. Original precision and denominators are in the CSV. Tables can be sorted in the [downloadable offline viewer](../docs/tables.html); GitHub Markdown remains static.

| Economy | ICT service exports 2024 (USD bn) | Exports / GDP 2024 (%) | Exports per resident 2024 (USD) |
|---|---:|---:|---:|
| Ireland | 304.682 | 50.017 | 56,466.59 |
| India | 177.745 | 4.726 | 122.50 |
| United States | 89.876 | 0.307 | 264.34 |
| United Kingdom | 59.890 | 1.621 | 864.45 |
| Israel | 51.808 | 9.554 | 5,179.67 |
| United Arab Emirates | 8.316 | 1.506 | 756.90 |
| Estonia | 3.561 | 8.256 | 2,594.78 |
| Saudi Arabia | 2.166 | 0.173 | 61.37 |

Source for every row: [WDI ICT service exports](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD), [GDP](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD) and [population](https://data.worldbank.org/indicator/SP.POP.TOTL); pinned extraction retrieved 13 December 2026. All eight observations are 2024; later country observations are not substituted selectively. This is a common-year benchmark, not a claim that 2024 is the latest published observation for every economy.

## Economic contribution: historical 2020 IT-services value added

![Historical IT services value added: total and GDP share](../images/software-international-value-added-2020-legacy.svg)

For **2020**, the World Bank’s published IT-services chart reports Saudi value added of **$1.731 billion**. Dividing by WDI’s same-year GDP gives an indicative **0.225%**; population normalization gives **$55 per resident**. By the same calculation, India is 4.390%, Estonia 4.704%, Israel 6.484% and Ireland 7.130%. These show a historical gap in measured sector production, subject to national-source comparability and later revisions. They do not establish Saudi Arabia’s current software share or the size of an achievable gain. [World Bank official interactive charts](https://www.worldbank.org/en/data/interactive/2024/03/04/digital-progress-and-trends-report-interactive-charts-digital-sector-development), [selected original observations](../data/source/software-international/wb-it-value-added-2020.json), [derived data](../data/software-international-value-added-2020.csv).

The original interactive scatter chart includes a separate input-intensity field. **Input intensity is not value added or GDP share** and is not used here. Its GDP bubble-size column has ambiguous displayed units; it is also not used. GDP ratios are recomputed from the separately documented WDI USD series.

### Detailed historical production lookup and normalization

| Economy | IT-services value added 2020 (USD bn) | Indicative value added / GDP 2020 (%) | Value added per resident 2020 (USD) |
|---|---:|---:|---:|
| United States | 674.549 | 3.156 | 2,034.36 |
| India | 117.436 | 4.390 | 83.73 |
| United Kingdom | 80.542 | 2.957 | 1,206.80 |
| Ireland | 31.086 | 7.130 | 6,168.17 |
| Israel | 26.642 | 6.484 | 2,891.12 |
| Saudi Arabia | 1.731 | 0.225 | 54.86 |
| Estonia | 1.497 | 4.704 | 1,125.97 |

Source for every row: World Bank *Digital Progress and Trends Report 2023*, ICTD [official embedded chart data](https://public.flourish.studio/visualisation/16466800/visualisation.json), published 16 January 2024; [WDI GDP](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD) and [population](https://data.worldbank.org/indicator/SP.POP.TOTL) for 2020, retrieved 13 December 2026. Value added is rounded to million USD in the original. UAE is unavailable in this historical source; no value is imputed. GDP shares use current WDI historical revisions and should be read approximately, despite additional digits for reproducibility.

## Implications for Saudi Arabia

**Measured finding:** Saudi Arabia has lower 2024 broad ICT export intensity than every selected peer, and lower historical 2020 IT-services value added/GDP than the seven-economy group. These are selected-peer comparisons, not world ranks. A large domestic technology market or high digital adoption is not, by itself, evidence of high software exports or domestic software value capture.

**Research interpretation:** India illustrates why a large export total should be tested against population and GDP; Ireland illustrates why an export hub must be examined for multinational structures and local value retention; Israel and Estonia provide smaller-economy specialization comparators; the US and UK show that absolute scale and export intensity can differ. The data alone do not identify the policies that caused these outcomes.

**Saudi opportunity hypothesis, not forecast:** test exportable Arabic/regulated-workflow software, industrial software and productized public-sector solutions against repeat foreign customer revenue. Track resident-sector value added and Saudi-owned IP separately, rather than setting targets by copying another economy’s export/GDP ratio. See [software export hypotheses](software-exports.md) and [cluster proposals](software-clusters.md).

The next evidence priority is a Saudi annual series for **computer services separately from telecom and information**, with matching imports, and national-accounts value added for programming/consultancy and information services with a stable activity concordance. A product/SaaS breakdown, resident versus overseas-affiliate sales and ownership/IP indicators would support a narrower software benchmark. Until then, leave software-only fields unknown. The [2024 Saudi programming revenue](software-economy.md) and [Q3 2025 broad services trade](software-exports.md) remain separately dated evidence; neither is inserted into these matched panels. India’s RBI fiscal-year software-plus-ITES survey is also kept separate.

## Reproduction and source audit

- Inputs and their original units: [pinned source directory](../data/source/software-international/README.md), [checksums and retrieval URLs](../data/source/software-international/manifest.json).
- Build both CSVs and charts offline: `python analysis/plot_software_international_legacy.py` (Python 3 standard library).
- Independently check source hashes, periods, coverage, arithmetic, table/chart values and regeneration: `python analysis/verify_software_international_legacy.py`.
- Rebuild sortable tables: `python analysis/build_sortable_tables.py`; check with `python analysis/verify_sortable_tables.py`. Verify all chart generators with `python analysis/verify_charts.py`.

All monetary figures are nominal current USD for their stated year. No inflation-adjusted growth, causal impact, net domestic export value or forecast is inferred. WDI is reused under CC BY 4.0; selected World Bank report-chart observations under CC BY 3.0 IGO. Source credit is separate from chart attribution.
