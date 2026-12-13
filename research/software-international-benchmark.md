# Saudi software-related international comparison: newer production and computer-service exports

**Updated 13 December 2026.** The headline export chart now uses **computer services alone in calendar 2025**, excluding telecom and information services. The contribution chart now uses **2023 programming and information-services value added**, replacing the old 2020 headline. Definitions are consistent within each panel, but exports and value added measure different things.

The newer production numbers are **OECD analytical estimates based on projected 2023 input-output tables**, published in the July 2026 AMNE release. They are not a newly observed Saudi software-only national-accounts figure. The dataset also permits a domestic/foreign ownership split. Eight peers are covered in both panels. The [first edition](software-international-benchmark-legacy.md), its 2020 inputs and broad 2024 ICT chart remain an explicitly historical evidence trail; the revisions are not a measured 2020–2023 growth series.

## Scope and source choices

| Measure | Definition and source | Common year | Interpretation and limits |
|---|---|---:|---|
| Computer-service exports | [WTO annual commercial services dataset](https://data.wto.org/dataset/bulkdownload), ITS_CS_AX6, EBOPS 2010 **SI2**, world partner, million USD | 2025 | Software and related computer services; excludes SI1 telecom and SI3 information. Includes consulting/implementation and other IT services, not just SaaS. Preserve WTO estimate flags |
| Export components and matched ratios | Same WTO source, SI / SI1 / SI2 / SI3; [WDI GDP](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD) and [population](https://data.worldbank.org/indicator/SP.POP.TOTL) | 2024–2025 | Same-year normalization only. UAE 2025 GDP unavailable in the pinned WDI response; its ratio stays blank. All eight have population |
| Programming/information-services value added | [OECD Analytical AMNE 2026](https://www.oecd.org/en/data/datasets/global-value-chain-data-across-trade-multinationals-and-services.html), **ISIC J62T63**, sum resident domestic-owned and foreign-owned GVA | 2023 | Computer programming/consultancy plus information services; excludes J61 telecom and J58 publishing. Analytical, harmonized, projected-year estimates, not pure software-product GDP |
| Earlier harmonized reference | [OECD TiVA 2025 edition](https://www.oecd.org/en/topics/sub-issues/trade-in-value-added.html), VALU / J62_63 | 2022 | Eight matched observations retained in CSV as a reference. Do not splice with the old World Bank 2020 extract to infer growth |

[IMF BPM6](https://data.imf.org/-/media/iData/External-Storage/Documents/73FBCD5B6CDE4D289C60B9B0CAA40622/en/2-bpm6.pdf), paragraphs 10.143–10.145, describes the computer-services boundary. It includes software and related services such as hardware/software consultancy, implementation and data processing. It excludes goods and some intellectual-property transactions classified elsewhere. Neither software-product exports nor Saudi-owned IP can be inferred directly from SI2.

Peer selection is unchanged: US and UK for scale/diversified services; India for IT services; Ireland for an export hub with multinational production; Israel and Estonia for smaller technology-intensive economies; UAE for a regional comparator. This is a selected-peer comparison, **not a global ranking**. China remains a separate research track. All monetary figures are nominal current USD, not purchasing-power- or inflation-adjusted.

## Computer services exported: 2025

![Computer service exports, excluding telecom and information](../images/software-international-exports.svg)

Saudi Arabia exported **$730 million** of computer services in 2025: **$19.74 per resident** and **0.057% of GDP**. The same category was $652 million in 2024, so nominal growth is **12.0%**. These are cross-border service receipts, not domestic value added, gross merchandise value or foreign-affiliate sales. [Pinned WTO observations](../data/source/software-refresh/wto-services-selected-2023-2025.json), [derived comparison](../data/software-computer-exports-2024-2025.csv).

### Detailed export lookup: absolute, GDP and population normalization

| Economy | Computer exports 2025 (USD bn) | Exports / GDP 2025 (%) | Exports per resident 2025 (USD) | WTO 2025 status | Computer exports 2024 (USD bn) | Exports / GDP 2024 (%) |
|---|---:|---:|---:|---|---:|---:|
| Ireland | 342.503 | 47.458 | 62,450.78 | Estimate | 297.293 | 48.804 |
| India | 133.084 | 3.364 | 90.91 | Estimate | 118.238 | 3.144 |
| United States | 81.252 | 0.264 | 237.73 | No estimate flag | 71.339 | 0.243 |
| United Kingdom | 41.190 | 1.029 | 592.77 | No estimate flag | 37.026 | 1.002 |
| Israel | 37.670 | 6.168 | 3,721.30 | Estimate | 33.739 | 6.222 |
| United Arab Emirates | 6.350 | — | 551.54 | Estimate | 6.267 | 1.135 |
| Estonia | 3.179 | 6.759 | 2,326.42 | Estimate | 2.863 | 6.638 |
| Saudi Arabia | 0.730 | 0.057 | 19.74 | No estimate flag | 0.652 | 0.052 |

Source for every row: [WTO annual services data](https://stats.wto.org/assets/UserGuide/services_annual_dataset.zip), retrieved 13 December 2026; WDI GDP/population snapshot updated 11 November 2026. “No estimate flag” means the source flag is blank, not that the figure is audited or unrevisable. Blank GDP ratio means unavailable, not zero. Exports/GDP is **export intensity**, not GDP contribution. The archived WDI broad ICT series and WTO series differ in vintage, detail and estimation; no old WDI total is used to back-solve the new computer-services figures.

## Saudi computer services versus telecom

![Saudi service-export categories separated](../images/saudi-computer-telecom-exports.svg)

In 2025, the broad $2.509bn total consists of **$1.290bn telecom + $0.730bn computer + $0.489bn information services**. Computer services are **29.1%** of that total. Subtracting telecom alone would give $1.219bn, which still includes information services; it would overstate computer-service exports by $489m. The [2023–2025 component CSV](../data/saudi-services-export-components.csv) reproduces each category and aggregate from WTO, without deriving Saudi computer services from a quarterly telecom percentage.

## Economic contribution: 2023 analytical estimates

![Programming and information services value added in 2023](../images/software-international-value-added.svg)

The OECD release estimates Saudi J62T63 value added at **$6.404bn in 2023**, approximately **0.525% of same-year GDP** and **$190 per resident**. Its 2022 TiVA reference is $6.360bn. The estimates put Saudi value-added intensity below every selected peer, including UAE (1.143%), and below India (4.843%), Estonia (4.947%) and Israel (7.885%). This is a comparison of the specified IT-related activities, not an estimate of all software made inside banks, industrial firms or other industries. [OECD dataset and release notes](https://www.oecd.org/en/data/datasets/global-value-chain-data-across-trade-multinationals-and-services.html), [derived data with source flags](../data/software-it-value-added-2023.csv).

### Detailed production lookup and ownership context

| Economy | J62T63 value added 2023 (USD bn; model-based) | Indicative value added / GDP 2023 (%) | Value added per resident 2023 (USD) | Foreign-owned share of sector value added 2023 (%) | TiVA 2022 reference (USD bn) |
|---|---:|---:|---:|---:|---:|
| United States | 951.719 | 3.422 | 2,826.15 | 5.04 | 842.778 |
| India | 169.553 | 4.843 | 117.90 | 12.20 | 164.589 |
| United Kingdom | 97.453 | 2.849 | 1,422.13 | 50.70 | 90.899 |
| Ireland | 49.141 | 8.661 | 9,251.72 | 95.24 | 39.806 |
| Israel | 40.481 | 7.885 | 4,110.21 | 27.15 | 40.548 |
| Saudi Arabia | 6.404 | 0.525 | 190.00 | 27.89 | 6.360 |
| United Arab Emirates | 5.974 | 1.143 | 569.86 | 35.44 | 5.615 |
| Estonia | 2.052 | 4.947 | 1,497.25 | 51.56 | 1.749 |

Source for every row: OECD AMNE 2026, [GVA extract](../data/source/software-refresh/oecd-amne-it-2023.json), [method notes](../data/source/software-refresh/oecd-methods.json), [TiVA reference](../data/source/software-refresh/oecd-tiva-it-2022.json), same-year WDI GDP/population. All 2023 observations inherit the projected-ICIO caveat even when an ownership-row flag is blank. Saudi, India, Israel and UAE rows carry `e` flags; UK rows carry `e,a`; US, Ireland and Estonia rows are unflagged. `e` denotes estimated ownership data and `a` adjustment from official/mirror statistics. The source readme describes this GVA field as including taxes minus subsidies on products; the ratio is an indicative OECD-derived contribution measure, not a Saudi official software GDP release.

The ownership split helps interpret ecosystem models: OECD estimates foreign-owned firms account for **95.24%** of Ireland’s J62T63 value added, against **27.89%** in Saudi Arabia. This concerns corporate control of resident firms, not the nationality of developers, domestic source-code ownership, locally retained profits or a causal effect of FDI. Do not add the D and F rows to another sector-total row or infer citizen/expatriate employment from them.

## Why this does not claim a 2024–2025 software GDP figure

The reviewed [Saudi 2024 structural business release](https://www.stats.gov.sa/documents/20117/2435267/Structural%2BBusiness%2BStatistics%2Bfor%2BInformation%2Band%2BCommunication%2BActivities%2B2024_EN%2B%281%29.pdf/e50bd5fb-a8fc-51b6-9239-19711be9662d?t=1767072164752) reports programming/consultancy revenue and expenditure, not a harmonized software GVA figure. Revenue minus a headline expense subtotal is not substituted for national-accounts value added. OECD’s 2026 PYP-ICIO release reaches 2024, but explicitly uses projected 2023–2024 tables; its matrix download returned an HTTP 403 browser challenge in this review, so the 2024 extraction was not validated. Thus **2023 is the newest validated common production year here**, with 2022 retained as a reference. A later publication date does not make an observation a 2026 measurement.

The remaining priority is a directly observed, activity-level Saudi GVA series and a software/SaaS breakdown. Current evidence supports an export and IT-production gap relative to these peers, not an achievable Saudi forecast or an explanation of which policy caused it. See [unicorns and startup activity](software-startups-and-unicorns.md), [ecosystem mechanisms and measurements](software-ecosystems.md), and [cluster hypotheses](software-clusters.md).

## Reproduce and inspect

- [New-source manifest and checksums](../data/source/software-refresh/manifest.json), [extraction notes](../data/source/software-refresh/README.md); original units and source flags are preserved.
- `python analysis/plot_software_international.py` rebuilds the three current charts and three CSVs offline; `python analysis/verify_software_international.py` independently checks sources, calculations, missingness, visible values and bar scales.
- The [archived edition](software-international-benchmark-legacy.md) is rebuilt/checked with `plot_software_international_legacy.py` and `verify_software_international_legacy.py`.
- Run `python analysis/verify_charts.py` for every chart generator; rebuild/check `docs/tables.html` with `build_sortable_tables.py` / `verify_sortable_tables.py`. [Download the sortable companion](../docs/tables.html); GitHub Markdown tables remain static.

## Common-country ecosystem data

See the [eight-country ecosystem benchmark](software-ecosystem-benchmarks.md) for WIPO’s common-edition venture-deal intensity, late-stage activity, private-unicorn valuation/GDP and purchased-software demand. Each indicator retains its own period and definition; broad startup measures are not relabeled as software-only.
