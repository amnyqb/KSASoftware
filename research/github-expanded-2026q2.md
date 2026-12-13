# Expanded GitHub developer benchmark — Q2 2026

**Data period:** Q2 2026 (quarter ending 30 June 2026) for the same-quarter comparison. **Source:** GitHub Innovation Graph. **Last reviewed:** 13 December 2026.

**Update and coverage notes:** Innovation Graph publishes quarterly, generally with a reporting lag. The observatory checks for new releases weekly and updates figures when new source data is available. Developer counts describe accounts contributing public activity under GitHub’s methodology, not all registered accounts, all private development, or a census of professional developers. Geographic attribution is not nationality. Historical or exploratory figures with different periods are explicitly identified below.

Official [GitHub Innovation Graph CSV](https://raw.githubusercontent.com/github/innovationgraph/main/data/developers.csv), retrieved 13 December 2026. The [selected-economy CSV](../data/github-developers-2026q2.csv) includes 55 economies, including all 22 Arab League members, G7 and additional European and Asian peers. Counts are platform accounts, not professional workforce counts. The EU aggregate is excluded to avoid double counting.

## Saudi growth compared with leading Arab countries

![Saudi Arabia and leading Arab peers: Q2 2023–2026 growth](../charts/github-arab-growth.svg)

The five largest Arab League economies by Q2 2026 count are Egypt, Saudi Arabia, Morocco, the UAE and Algeria. Saudi Arabia grew **143.6%** over the three years, compared with **143.5%** for Egypt, **136.7%** for Morocco, **155.1%** for the UAE and **154.2%** for Algeria. Saudi Arabia ranks third by percentage growth within these five, and second by accounts added (**649,337**), behind Egypt (**1,058,844**). The Saudi–Egypt percentage-growth difference is only about **0.1 percentage point**.

For a comparison with the five largest *other* Arab economies, the chart also includes Iraq, which grew **161.3%**. Saudi Arabia ranks fourth by percentage growth among these six. The peer group is selected by 2026 size, not by growth; it is not a ranking of the fastest-growing Arab countries. Growth measures the change in GitHub’s reported developer count and does not establish a cause or professional workforce growth.

[All Arab comparison inputs](../data/github-arab-growth-2023-2026.csv) · [Chart generator](../analysis/plot_github_growth.py). Growth = (2026 / 2023 − 1) × 100; annualized growth (CAGR) = ((2026 / 2023)^(1/3) − 1) × 100. Saudi CAGR is **34.5%**.

## Arab League comparison by absolute accounts

All 22 Arab League members have reported Q2 2023 and Q2 2026 values. The table supports detailed lookup; cumulative growth is rounded to one decimal place.

| Rank by 2026 count | Economy | Q2 2023 | Q2 2026 | Added accounts | Growth | Developers per 1,000 residents (2026) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Egypt | 737,955 | 1,796,799 | 1,058,844 | +143.5% | 15.0 |
| 2 | Saudi Arabia | 452,266 | 1,101,603 | 649,337 | +143.6% | 31.3 |
| 3 | Morocco | 421,084 | 996,646 | 575,562 | +136.7% | 25.7 |
| 4 | United Arab Emirates | 287,270 | 732,839 | 445,569 | +155.1% | 63.3 |
| 5 | Algeria | 256,873 | 652,936 | 396,063 | +154.2% | 13.6 |
| 6 | Iraq | 193,560 | 505,765 | 312,205 | +161.3% | 10.5 |
| 7 | Tunisia | 220,399 | 455,987 | 235,588 | +106.9% | 36.7 |
| 8 | Jordan | 107,162 | 271,015 | 163,853 | +152.9% | 23.4 |
| 9 | Lebanon | 85,077 | 179,345 | 94,268 | +110.8% | 30.4 |
| 10 | Yemen | 48,468 | 164,027 | 115,559 | +238.4% | 3.8 |
| 11 | Kuwait | 56,922 | 125,001 | 68,079 | +119.6% | 24.5 |
| 12 | Palestine | 65,493 | 122,905 | 57,412 | +87.7% | 21.6 |
| 13 | Qatar | 49,462 | 121,584 | 72,122 | +145.8% | 38.3 |
| 14 | Oman | 40,126 | 107,815 | 67,689 | +168.7% | 19.0 |
| 15 | Libya | 28,208 | 83,763 | 55,555 | +196.9% | 11.1 |
| 16 | Somalia | 21,904 | 81,655 | 59,751 | +272.8% | 4.0 |
| 17 | Syria | 36,906 | 77,767 | 40,861 | +110.7% | 2.9 |
| 18 | Bahrain | 29,282 | 68,372 | 39,090 | +133.5% | 40.8 |
| 19 | Sudan | 31,327 | 55,190 | 23,863 | +76.2% | 1.0 |
| 20 | Mauritania | 5,399 | 18,594 | 13,195 | +244.4% | 3.4 |
| 21 | Djibouti | 2,027 | 6,520 | 4,493 | +221.7% | 5.4 |
| 22 | Comoros | 432 | 1,363 | 931 | +215.5% | 1.5 |

Saudi Arabia is second among Arab League members by reported accounts, after Egypt, and first among GCC members. These are absolute counts, not population-adjusted ranks.

## Population normalization

Normalization = Q2 2026 GitHub developers ÷ projected population at 1 July 2026 × 1,000. All denominators use United Nations, Department of Economic and Social Affairs, Population Division (2024), World Population Prospects 2024, Online Edition, medium scenario (including the January 2026 Togo correction). These are population projections, not census counts. [UN population inputs](../data/source/un-wpp2024-population-2026.csv) · [Source and reproduction notes](../data/source/README.md).

Saudi Arabia has **31.3 developers per 1,000 residents**, behind the UAE (**63.3**) and ahead of Morocco (**25.7**), Egypt (**15.0**) and Algeria (**13.6**) within the five largest Arab economies by absolute count. Iraq has **10.5**. These are levels of GitHub activity relative to population, separate from percentage growth. All-resident denominators include expatriates; geography is not nationality. [GitHub methodology](https://innovationgraph.github.com/methodology).

This release supersedes the mixed-period exploratory account counts for the selected economies; the earlier comparison remains historical. The new density column uses one population source and vintage across all listed economies; it does not measure the professional developer workforce.
