# Software's contribution to the Saudi economy

**Reviewed:** 13 December 2026. Published baselines below refer to 2024. Market size, revenue, exports and GDP value added are different measures. [Source register](../data/research-sources.csv) · [Sortable evidence table](../docs/tables.html).

## What can be measured now

| Measure | Period | Reported value | What it establishes / limitation | Primary source |
|---|---|---:|---|---|
| Digital economy share of GDP | 2024 | 16.0% | Broad digital-economy definition; not software's GDP share | [GASTAT](https://www.stats.gov.sa/documents/20117/2435267/Digital%2BEconomy%2BStatistics%2B2024%2B-%2BEN.pdf/a2c616bb-fddc-905a-f021-e5218c1d27d0?t=1767157845607) |
| Core digital economy share of GDP | 2024 | 2.7% | ICT-producing activities, broader than software | [GASTAT](https://www.stats.gov.sa/documents/20117/2435267/Digital%2BEconomy%2BStatistics%2B2024%2B-%2BEN.pdf/a2c616bb-fddc-905a-f021-e5218c1d27d0?t=1767157845607) |
| Computer programming operating revenue | 2024 | SAR 31.1 billion | Activity revenue reported in the digital-economy bulletin; not GVA or product-only sales | [GASTAT](https://www.stats.gov.sa/documents/20117/2435267/Digital%2BEconomy%2BStatistics%2B2024%2B-%2BEN.pdf/a2c616bb-fddc-905a-f021-e5218c1d27d0?t=1767157845607) |
| Programming, consultancy and related activities revenue | 2024 | SAR 53.4 billion | Broader activity group in the structural-business publication; not interchangeable with SAR 31.1bn | [GASTAT](https://www.stats.gov.sa/documents/20117/2435267/Structural%2BBusiness%2BStatistics%2Bfor%2BInformation%2Band%2BCommunication%2BActivities%2B2024_EN%2B%281%29.pdf/e50bd5fb-a8fc-51b6-9239-19711be9662d?t=1767072164752) |
| Compensation in programming, consultancy and related activities | 2024 | SAR 6.8 billion | Employee compensation; not the sector's total value added | [GASTAT](https://www.stats.gov.sa/documents/20117/2435267/Structural%2BBusiness%2BStatistics%2Bfor%2BInformation%2Band%2BCommunication%2BActivities%2B2024_EN%2B%281%29.pdf/e50bd5fb-a8fc-51b6-9239-19711be9662d?t=1767072164752) |
| Communications and technology market size | 2024 | SAR 180 billion | CST market-size concept; not software output or GDP | [CST](https://www.cst.gov.sa/media-center/news/CST-180B-SAR-is-the-Size-of-the-Communications-and-Technology-Market-in-2024) |
| Saudi nominal GDP, revised annual accounts | 2024 | SAR 4,703 billion | Denominator used only for the illustrative scale calculation below | [GASTAT](https://www.stats.gov.sa/documents/20117/2435267/Annual%2BNational%2BAccounts%2BPublication%2B2024%2BEN.pdf/770f9e7b-444a-5d5e-5b75-f6825f2668d0?t=1761806939052) |

**A software-only GDP share is not established by these sources.** The two revenue figures have different activity boundaries; do not add them, treat the difference as growth, or divide either by GDP and call the result a GDP contribution. Likewise, do not combine ICT market size, software revenue and digital-economy GDP as an additive total. The revised annual GDP baseline is used instead of mixing an earlier national-accounts vintage with later ratios.

## How large could a contribution be?

![Illustrative additional software value added at fixed 2024 GDP](../charts/software-gdp-scale.svg)

This is a **scale calculator, not a forecast, policy target or attainable market estimate**. Holding the published 2024 nominal GDP denominator fixed, an additional 0.1, 0.5 or 1.0 percentage point of GDP would require SAR 4.703bn, SAR 23.515bn or SAR 47.030bn of **additional domestic software value added**, respectively. These are assumed scale points, not estimated probabilities. They are not revenue targets; no value-added/revenue ratio has been assumed. Future GDP growth would change the denominator.

Formula: additional GVA = SAR 4,703bn × assumed GDP percentage points / 100. [Scenario CSV](../data/software-gdp-scenarios.csv) · [Reproduction code](../analysis/plot_software_economy.py). The inputs are the [revised GASTAT GDP figure](https://www.stats.gov.sa/documents/20117/2435267/Annual%2BNational%2BAccounts%2BPublication%2B2024%2BEN.pdf/770f9e7b-444a-5d5e-5b75-f6825f2668d0?t=1761806939052) and explicitly labeled assumptions.

## Channels through which software could contribute

**Analysis:** domestic product firms and engineering services can generate wages, operating surplus and taxes less subsidies on production; foreign-customer sales can expand demand; better software can raise productivity in other industries. These channels need separate measurement. Avoid adding a vendor's revenue to all customers' claimed savings, or adding software exports on top of software value added as though they were unrelated output.

A Saudi software subsidiary, imported software resale, domestically developed IP, foreign-owned local development team and overseas affiliate are different production/ownership cases. Domestic GDP follows production residency; national income and domestic IP capture require additional ownership and income-flow evidence.

## Practical Saudi opportunity and validation

Prioritize repeatable products around demonstrated customer needs rather than assuming every domestic IT contract creates exportable IP. Candidate areas include Arabic enterprise workflows, regulated-sector software, industrial analytics and developer/security tools; see the source-backed [cluster analysis](software-clusters.md). This is an opportunity hypothesis, not a measured addressable market.

To estimate an achievable contribution, obtain software-relevant activity-level GVA and intermediate consumption; separate software publishing from programming/consulting; distinguish products, services and resale; match business-employment data; and collect foreign-customer revenue and IP ownership. Track domestic GVA, export receipts, recurring revenue, R&D, employee compensation and repeat overseas customers. No employment multiplier, 2030 software-GDP forecast or implied causal effect of GitHub growth is claimed.

See [software and services exports](software-exports.md), [public code infrastructure](source-code-sovereignty.md), and [source definitions](../data/research-sources.csv).

## Matched international comparison

See the [Saudi and selected leading examples benchmark](software-international-benchmark.md) for same-year 2025 computer-service exports and separately scoped 2023 OECD analytical programming/information-services value added, with absolute totals, GDP and population normalization. The headline export series excludes telecom and information services. The production series uses projected 2023 ICIO tables and is not an official software-only GDP estimate.
