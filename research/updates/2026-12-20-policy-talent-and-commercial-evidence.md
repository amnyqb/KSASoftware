# 20 December 2026 — draft open-source controls, technical talent and commercial activity

**Reviewed 20 December 2026.** This append-only evidence update distinguishes developments announced since the 13–14 December baseline from older publications newly captured during this review. All public sources below were retrieved on 20 December 2026. No historical benchmark series is replaced.

## New this week: government open-source controls under consultation

On 17 December 2026, the official [Istitlaa announcement](https://istitlaa.scbc.gov.sa/ar/MediaCenter/NEWS/Pages/50-Projects-Opened-for-Feedback-news-99.aspx) identified a Digital Government Authority draft on free and open-source software adoption. Consultation closes **13 January 2027**. The [draft text](https://istitlaa.scbc.gov.sa/ar/Transportation/DGA/controlsfreeandpensourcesoftware/Pages/default.aspx), section 5, covers government bodies (with specified security/military exceptions) and private operators or developers serving digital-government activities. Section 7 proposes internal software-asset repositories, metadata and licensing documentation, and rules for deposits into the national government repository (including controls 5-101-01, 5-101-03 and 5-101-31 through 33).

**Status and boundary:** draft, not verified as enacted or implemented. The private-sector scope concerns digital-government work; it does not establish a general-purpose Saudi Git service for citizens, independent developers or private proprietary projects. Public consultation access is not code-hosting eligibility. Hosting location, backups, operator terms, private-repository support and general business access remain separately unresolved. Monitor the final adopted text and service documentation after consultation. This supplements, not replaces, the [sovereignty benchmark](../source-code-sovereignty.md).

## New this week: Saudi-developed edge AI product with international activity

IMPACT46 announced a Series A investment in Hazen.ai on **14 December 2026**, in an [investor press release reproduced by Wamda](https://www.wamda.com/index.php/en/2026/12/saudi-deeptech-hazenai-raises-series-a-funding-led-impact46). The amount and equity valuation are not disclosed in the reviewed release. The investor reports UK police deployments; the [company's own profile](https://hazen.ai/company) confirms Saudi headquarters, a 2025 VistaPRO launch and overseas projects, testing and partnerships. Its platform integrates physical sensing, edge AI and operational software.

**Classification:** software-intensive hardware/product business, not pure SaaS. Overseas activity is company/investor-reported evidence of international commercialization potential, not independently verified software export receipts, revenue split, IP ownership or a unicorn valuation. No aggregate funding or unicorn count is changed.

## Previously published, newly incorporated: technical graduates

The [11 November 2026 official SPA announcement of SDAIA's State of AI study](https://spa.gov.sa/ar/N2724109?type=news&uuid=N2724109) reports **more than 69,300 technical degree graduates during 2021–2025**, including computer science and IT. The reported population is broader than AI specialists, and the five-year period overlaps the earlier 2019–2023 AI-related graduate series. The announcement does not provide annual counts or a harmonized field breakdown. Do not subtract the older 38,363 total, infer annual growth, add overlapping cohorts or substitute this figure into the annual chart. Request the original study's definition and annual series before comparing. See [existing talent evidence](../talent-and-education.md).

## Previously published, newly incorporated: registered commercial activity

The [Ministry of Commerce release of 24 November 2026](https://mc.gov.sa/en/mediacenter/News/Pages/24-11-26-01.aspx) reports active commercial registrations at the end of Q3 2025 and Q3 2026, respectively:

- AI technologies: 18,846 → 24,693 (calculated +31.0%; ministry rounded +31%).
- Cloud computing services: 5,466 → 7,362 (calculated +34.7%; ministry rounded +35%).
- Cybersecurity: 9,238 → 11,274 (calculated +22.0%; ministry rounded +22%).
- Electronic games industry: 784 → 981 (calculated +25.1%; ministry rounded +25%).

Reproduce each rate as 100 × (Q3 2026 registrations − Q3 2025 registrations) / Q3 2025 registrations; raw inputs and rounded source rates are given above. These are stocks of commercial registrations in named activities, not deduplicated enterprises, new startups, SaaS companies, employees or measured sales. Categories must not be summed into a count of software companies without information about overlap and statistical units. Registration growth is a potential entrepreneurial-activity indicator, not proof of economic output growth.

## Previously published, newly incorporated: economic and export measurement

- On **8 December 2026**, [GASTAT announced through SPA](https://www.spa.gov.sa/en/N2746095) a more detailed quarterly GDP classification, expanding from 16 to 24 economic activities starting with Q3 2026. This is a material improvement in potential measurement granularity; the announcement alone does not establish a software-only GVA series. Obtain the actual activity-level tables and concordance before changing GDP benchmarks.
- The [official DataSaudi dashboard](https://datasaudi.sa/en) reports approximately **SAR 2.6 billion of telecommunications, computer and information services exports in Q2 2026** (underlying GASTAT data; dashboard publication date not specified). This broad, rounded quarterly category is not software-only exports or value added. The dashboard's aggregate totals differ between its overall and category displays, so no export share, trade balance, growth rate or annual total is derived here. Reconcile with the original GASTAT spreadsheet and full-year WTO computer-services series before replacing the pinned export comparison.

## Developer counts and outstanding checks

The [upstream developers.csv commit history](https://api.github.com/repos/github/innovationgraph/commits?path=data/developers.csv&per_page=3) was checked directly. The latest file-changing commit returned was [c8b595d, 28 October 2026](https://github.com/github/innovationgraph/commit/c8b595d6901196db5e155c48f65b346615737ceb), Q2 2026, matching the existing pinned dataset. No Q3 release was verified, so no developer-count, growth or population-density ranking has been recalculated.

No new primary-source billion-dollar equity valuation for a Saudi software-product company was verified in this scan. This is not a claim that none exists. The next checks are the DGA final controls, original GASTAT tables, harmonized computing-graduate series, company financial disclosures and upstream GitHub revisions.

## Reproduction and maintenance

Source IDs and periods are appended in [research-sources.csv](../../data/research-sources.csv). Registration growth uses only the directly transcribed source integers; no new chart, Markdown table, model, population denominator or sortable comparison is introduced. Existing datasets, charts, licenses and settings are unchanged. Arithmetic and source-register entry structure were checked before publication; full repository Python verification could not be run in the available environment (direct GitHub clone blocked by DNS). No claim of full regression-test success is made.
