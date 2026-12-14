# Startup and software-ecosystem benchmarks across eight countries

**Evidence checked 14 December 2026.** Comparable data are available for Saudi Arabia, UAE, Estonia, Ireland, Israel, India, the UK and the US. This page combines **absolute counts and funding with population-normalized figures**, alongside four raw indicators from WIPO’s Global Innovation Index database. Definitions and periods remain separate. It complements the existing [computer-service exports and IT-related value-added comparison](software-international-benchmark.md).

The WIPO venture and unicorn measures cover **all sectors**; Dealroom funding uses its **tech** definition. Neither is a software-only series. Purchased software spending measures demand, not startup output or GDP contribution. These four series retain separate periods; no combined score or causal relationship is inferred.

## Definitions, period and comparability

| Indicator | Common reference period | Comparable meaning | Important boundary |
|---|---|---|---|
| GII 4.2.2: VC deals / billion PPP$ GDP | Annual average, 2023–2025; database label 2025 | Deals received by firms headquartered in each economy, normalized by purchasing-power-parity economic size | Funding events, not unique startups or births; equity/mixed equity-debt included; pure debt excluded; accelerator-only participation excluded unless follow-on financing |
| GII 4.2.3: late-stage VC deals / worldwide VC (%) | Annual average, 2023–2025; database label 2025 | Each economy’s late-stage deal count relative to **all-stage VC deals worldwide** | Not its domestic late-stage percentage or funding value; provider classifies late-stage/growth rounds using stage, age and related information |
| GII 6.2.2: private-unicorn valuation / GDP (%) | January 2026 company snapshot; database label 2026 | Valuation of private companies above USD1bn relative to GDP, using WIPO’s published denominator | Financial valuation stock, not domestic production or a current December valuation; not historical/exit-inclusive unicorns, program membership or founder nationality |
| GII 6.2.3: software spending / GDP (%) | 2025 for all eight economies | Estimated purchases/leases of packaged software, including systems, databases, tools, utilities and applications | Excludes internal software development; may include foreign suppliers; source uses sales and macro/trade estimates, not an audited domestic-output series |

Source for all definitions and values: [WIPO GII 2026 database](https://www.wipo.int/edocs/pubdocs/en/wipo-pub-2000-2026-tech1.xlsx) and [official definitions, sections 4.2 and 6.2](https://www.wipo.int/web-publications/global-innovation-index-2026/en/appendix-iii-sources-and-definitions.html). Underlying providers are PitchBook/IMF for venture activity, CB Insights with complementary sources/IMF for unicorns, and S&P Global Market Intelligence for software demand. These are publication-level standardized indicators, not a new independently collected company census.

## Absolute counts and funding alongside normalization

The table below answers three different questions: how many private-unicorn entries WIPO lists in **January 2026**, how many funded companies Dealroom tracks in a **14 December 2026** profile snapshot, and how much verified tech venture investment Dealroom records during **calendar 2025**. These are broader ecosystem measures, not software-only counts. Every country uses the same source and definition within each column.

| Economy | WIPO-listed private unicorns (Jan 2026) | Unicorns / million residents (Jan 2026) | Tracked funded companies (14 Dec 2026) | Funded companies / million residents (mid-2026) | VC funding (2025, US$bn) | VC funding / resident (2025, US$) |
|---|---:|---:|---:|---:|---:|---:|
| Saudi Arabia | 3 | 0.086 | 586 | 16.664 | 1.497 | 40.49 |
| United States | 1,021 | 2.932 | 91,760 | 262.896 | 283.518 | 829.52 |
| United Kingdom | 73 | 1.047 | 17,513 | 250.431 | 26.079 | 375.31 |
| India | 86 | 0.058 | 8,772 | 5.941 | 13.222 | 9.03 |
| Ireland | 10 | 1.875 | 1,523 | 284.304 | 1.027 | 187.26 |
| Estonia | 2 | 1.499 | 649 | 487.581 | 0.222 | 162.46 |
| Israel | 28 | 2.922 | 4,200 | 435.337 | 6.776 | 669.38 |
| United Arab Emirates | 7 | 0.610 | 1,108 | 95.726 | 3.062 | 265.96 |

Detailed lookup: [absolute and normalized CSV](../data/ecosystem-absolute-and-normalized.csv), including all three funded-company bands, total private-unicorn valuations, original WIPO valuation/GDP ratios, source round counts, population denominators and funding/GDP where same-year GDP is available. UAE's 2025 GDP is missing in the pinned WDI vintage, so its funding/GDP field remains blank.

### Private-unicorn counts

![Unicorn counts and counts per million residents](../images/ecosystem-unicorn-counts.svg)

Counts are tallied directly from [WIPO's underlying January 2026 company roster](https://www.wipo.int/gii-ranking/data/raw_UnicornVal_2026.csv), not inferred from published valuation/GDP ratios. We retain all provider-listed private-unicorn entries at its billion-dollar threshold, including entries recorded at exactly US$1bn and four US entries infinitesimally below it in the numeric source (within US$18, treated as source precision). We count provider-listed records without imposing a new strict numeric threshold. These are dated provider classifications, not independently re-audited valuations or counts of every historical billion-dollar outcome. The numeric extract covers 1,230 entries across these eight countries. [Pinned numeric records](../data/source/ecosystem-absolute/wipo-unicorn-numeric-records.json), [WIPO definitions](https://www.wipo.int/web-publications/global-innovation-index-2026/en/appendix-iii-sources-and-definitions.html).

**Saudi/UAE attribution matters:** WIPO's Saudi roster contains Ninja, Tamara and GI WaaS (3 entries); it assigns Tabby to UAE (7 entries). Tabby's [own announcement identifies Saudi headquarters](https://tabby.ai/en-AE/newsroom/series-f). We preserve WIPO's country baseline for comparability and flag that attribution may lag company announcements. Moving **only Tabby** would change Saudi Arabia from **3 to 4**, and UAE from **7 to 6**. That is a sensitivity check, not a complete updated census or an adjustment to WIPO's published valuation/GDP series. [Ten-entry attribution audit](../data/source/ecosystem-absolute/wipo-saudi-uae-attribution-audit.json).

### Tracked funded-company counts

![Funded company counts and counts per million residents](../images/ecosystem-startup-counts.svg)

Here “startup count” means **Dealroom-tracked funded company stock**, including later-stage breakouts and scaleups. It sums the same three funding bands for each country: **US$100K–15M**, **US$15–100M**, and **US$100M+** raised. It is not a count of all startups, active-only companies or annual births; unfunded and sub-US$100K firms are outside these bands. The separate **“Unicorns and/or US$100M+ revenue”** bucket overlaps the funded population and is excluded from the sum and from the private-unicorn count above.

Profiles count companies **founded OR headquartered** in a country. Cross-country attribution can overlap, so do not sum these columns into a world total or divide them into headquarters-only funding to infer a cohort conversion rate. Source links for every row: [Saudi Arabia](https://dealroom.co/countries/saudi-arabia/), [US](https://dealroom.co/countries/united-states/), [UK](https://dealroom.co/countries/united-kingdom/), [India](https://dealroom.co/countries/india/), [Ireland](https://dealroom.co/countries/ireland/), [Estonia](https://dealroom.co/countries/estonia/), [Israel](https://dealroom.co/countries/israel/), [UAE](https://dealroom.co/countries/uae/). [Pinned bands and geography](../data/source/ecosystem-absolute/dealroom-funded-company-bands.json).

### Total venture funding

![Total venture funding and funding per resident](../images/ecosystem-vc-funding-totals.svg)

All eight totals use Dealroom's public funding-chart data with **2025 start/end year, headquarters geography, verified tech VC, all round types and a zero minimum amount**. The provider's tech definition excludes mature and outside-tech firms. These are the provider's covered investments into companies, not VC-fund manager fundraising, sales or GDP contribution. Source totals are rounded to US$ million. The returned rows aggregate funding-size buckets; their number is **not** the number of funding rounds. We retain the separately supplied round count for auditing. [Saudi source query](https://dealroom.co/api/dealroom-funding-summary?region=Global&start_year=2025&end_year=2025&min_amount=0&group_by=year&stack_by=roundSize&round_type=all&vc_definition=tech&location=3293), [all eight source queries, pinned payloads and hashes](../data/source/ecosystem-absolute/manifest.json).

Saudi funding is **US$1.497bn**, or **US$40.49 per resident**, in this common-provider series. It differs from the existing SVC/MAGNiTT **US$1.720bn** Saudi figure because coverage and definitions differ; neither value is spliced into the other provider's deal count or growth series. Keep both series explicitly labeled.

**Normalization:** unicorn counts use UN WPP2024 medium-projection population on **1 January 2026**; December funded-company stocks use the annual **1 July 2026** projection, not an exact December population estimate. Funding uses the pinned **2025 WDI population**; funding/GDP uses **2025 current-dollar GDP** where available. UN projections and WDI estimates are different vintages and can differ, particularly for Saudi Arabia; compare within each metric rather than interpreting cross-column denominators as population growth. [UN source/provenance](../data/source/un-population-provenance.json), [selected January/July observations](../data/source/ecosystem-absolute/un-population-2026-jan-july.json), [WDI population](https://data.worldbank.org/indicator/SP.POP.TOTL), [WDI GDP](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD).

## Venture activity: scale versus intensity

![Eight-country venture activity benchmarks](../images/ecosystem-vc-benchmarks.svg)

Saudi venture-deal intensity is **0.0612 deals per billion PPP$ GDP**, compared with **0.2808 UAE**, **0.4747 Ireland**, **0.7075 UK**, **0.9798 Israel** and **1.5194 Estonia**. India is 0.1086 and the US 0.5318. Saudi Arabia has the lowest raw intensity among these selected eight; this is not a newly calculated global rank. The source’s three-year window should not be read as the Saudi 2025 standalone count.

For scale, the US contributes 11.6311% to the late-stage/worldwide-all-stage deal ratio, whereas Saudi Arabia is 0.0760%, close to UAE’s 0.0788% and above Estonia’s 0.0578%. That metric uses a worldwide denominator: it does **not** say that 0.0760% of Saudi funding deals are late-stage. A country can have a large absolute-scale proxy and a different intensity position. [Source observations](../data/source/ecosystem-benchmarks/wipo-gii-2026-selected.json), [comparison CSV](../data/software-ecosystem-benchmarks-2026.csv).

## Unicorn outcomes under one snapshot definition

![Private unicorn valuation relative to GDP](../images/ecosystem-unicorn-benchmarks.svg)

Saudi Arabia’s published ratio is **0.266%**, compared with **1.946% UAE**, **1.966% Ireland**, **5.056% India**, **6.335% UK**, **7.686% Israel**, **13.354% US** and **19.398% Estonia**. These compare a dated stock of private-company valuations against economic size. They are not shares of GDP produced by startups or software, nor estimates of locally retained wealth.

Keep this January snapshot separate from the [dated company announcements](software-startups-and-unicorns.md), including Tabby’s later September 2026 round. Private valuations can be stale even within a fixed provider snapshot, company domicile can differ from founder origin, and a few firms can dominate a small economy’s ratio. This does not establish that Estonia’s startups contribute 19.398% to GDP.

## Software demand: a different ecosystem dimension

![Purchased software spending in 2025](../images/ecosystem-software-demand.svg)

Saudi purchased-software spending is estimated at **0.308% of GDP**, below UAE (0.347%), India (0.324%), UK (0.559%), Ireland (0.605%) and US (1.289%), but above Israel (0.217%) and Estonia (0.112%). This is a different ordering from software-related exports and value added. Its meaning is domestic purchasing intensity; imports and foreign vendor sales may satisfy that demand.

**Research interpretation:** software consumption, venture formation and exportable production should be tracked separately. In this selected comparison Saudi Arabia has a stronger relative position in purchased-software demand than in venture-deal intensity or private-unicorn valuation/GDP. That is a reason to investigate how customer demand translates into resident product firms and foreign revenue; it is not proof of a causal bottleneck, policy effectiveness or an achievable growth forecast.

## Detailed country lookup

All rows use the same source edition and reference windows shown in the headings. Values are raw published measures, **not GII 0–100 index scores**. Additional digits in the CSV preserve the source; displayed values are rounded.

| Economy | VC deals / bn PPP$ GDP (2023–2025 average) | Late-stage deals / global all-stage VC (2023–2025 average, %) | Private-unicorn valuation / GDP (Jan 2026, %) | Purchased software / GDP (2025, %) |
|---|---:|---:|---:|---:|
| Saudi Arabia | 0.0612 | 0.0760 | 0.266 | 0.308 |
| United States | 0.5318 | 11.6311 | 13.354 | 1.289 |
| United Kingdom | 0.7075 | 2.7115 | 6.335 | 0.559 |
| India | 0.1086 | 1.5162 | 5.056 | 0.324 |
| Ireland | 0.4747 | 0.2960 | 1.966 | 0.605 |
| Estonia | 1.5194 | 0.0578 | 19.398 | 0.112 |
| Israel | 0.9798 | 0.4222 | 7.686 | 0.217 |
| United Arab Emirates | 0.2808 | 0.0788 | 1.946 | 0.347 |

Source for every row: WIPO GII 2026, `Data` worksheet, `VALUE_SCREEN` field, indicator codes 4.2.2, 4.2.3, 6.2.2 and 6.2.3. All 32 selected country/indicator cells are available; none is imputed. The downloaded spreadsheet contains normalized scores and published ranks as separate fields, including tied ranks. We preserve those fields in the evidence extract but do not substitute them for raw values or recompute global ranks from eight selected peers.

## Connecting this to the software benchmark

The [2025 computer-service export comparison](software-international-benchmark.md) already provides absolute receipts, per-resident values and GDP ratios, with telecom excluded. The [2023 OECD analytical comparison](software-international-benchmark.md#economic-contribution-2023-analytical-estimates) provides IT-related value added and ownership context. The [GitHub benchmark](github-global-ranking.md) provides absolute developer counts and population-normalized platform activity. Together, these cover talent/platform activity, customer demand, venture activity, private-company outcomes and software-related production/trade. Their boundaries and years remain explicit; they cannot be added into a total or used to calculate a funding-to-export conversion rate.

For Saudi Arabia and UAE, the existing [2025 SVC/MAGNiTT comparison](software-startups-and-unicorns.md) remains the regional funding/deal series. Its company coverage differs from PitchBook/WIPO. The WIPO tracker reports 213 Saudi 2025 deals, while SVC/MAGNiTT reports 257; these are provider-specific universes/vintages, not two interchangeable numerators. Do not divide MAGNiTT’s count by WIPO’s inferred denominator or attach its growth rate to this three-year series. [WIPO tracker](https://www.wipo.int/web-publications/global-innovation-index-2026/en/global-innovation-tracker.html), [SVC full-year report](https://svc.com.sa/wp-content/uploads/FY_2025_Saudi_Arabia_Venture_Capital_Report_EN.pdf).

## What remains unavailable on a harmonized basis here

This release does not establish **software-only VC dollars, a census of all startups, software startup births/survival, current December active-private unicorn counts, software-specific exits or founder recycling** across all eight countries. Those fields remain unknown. The new absolute counts use the separately available WIPO January roster and Dealroom funded-company bands; they do not reverse-engineer company counts from GDP ratios or treat historical unicorn/revenue categories as current private unicorns. The earlier Saudi watchlist remains a selected set of dated events.

## Sources and reproduction

- [Absolute-data source extracts and definitions](../data/source/ecosystem-absolute/README.md), [manifest](../data/source/ecosystem-absolute/manifest.json) and [14 December update](updates/2026-12-14-absolute-ecosystem-benchmarks.md).
- `python analysis/plot_ecosystem_absolute.py` rebuilds the absolute/normalized CSV and three paired charts; `python analysis/verify_ecosystem_absolute.py` checks counts, source filters, population joins, missingness, values and reproducibility.

- [Pinned 32-cell extract](../data/source/ecosystem-benchmarks/wipo-gii-2026-selected.json), [download/extract hashes and selection](../data/source/ecosystem-benchmarks/manifest.json), [extraction instructions and method notes](../data/source/ecosystem-benchmarks/README.md).
- `python analysis/plot_ecosystem_benchmarks.py` regenerates the eight-country CSV and three charts offline using Python 3 standard library.
- `python analysis/verify_ecosystem_benchmarks.py` checks all source cells, periods, coverage, report values, chart geometry and deterministic regeneration. It verifies faithful use of WIPO’s published ratios; it cannot independently re-estimate proprietary PitchBook/S&P inputs or unpublished denominators.
- All tables are included in the [downloadable sortable viewer](../docs/tables.html). GitHub Markdown itself remains static. Run `python analysis/build_sortable_tables.py` then `python analysis/verify_sortable_tables.py` after updates, and `python analysis/verify_charts.py` for every chart generator.
