# KSA Software

**An independent, living research observatory on Saudi Arabia’s software economy and international competitiveness.**

[![GitHub stars](https://img.shields.io/github/stars/amnyqb/KSASoftware?style=flat&logo=github)](https://github.com/amnyqb/KSASoftware/stargazers) [![Contributors](https://img.shields.io/github/contributors/amnyqb/KSASoftware?style=flat&logo=github)](https://github.com/amnyqb/KSASoftware/graphs/contributors) [![Research active](https://img.shields.io/badge/research-active-287d55?style=flat)](#research--trackers) [![Funding independent](https://img.shields.io/badge/funding-independent-64748b?style=flat)](#funding) [![Sponsorship inquiries welcome](https://img.shields.io/badge/sponsorship-inquiries_welcome-0366d6?style=flat)](#sponsorship) [![Update schedule weekly](https://img.shields.io/badge/update_schedule-weekly-0366d6?style=flat)](#latest-findings)

[Research baseline](research/baseline.md) · [Research roadmap](research/roadmap.md) · [Contribute](https://github.com/amnyqb/KSASoftware/issues) · [Research protocol](AGENTS.md)

## Project objective

To develop an evidence-based understanding of Saudi Arabia’s software industry, its evolving capabilities and international competitiveness, and its potential contribution to economic diversification.

## Research & trackers

| Research area | Scope | Status |
|---|---|---|
| [Developer activity and talent](research/baseline.md) | Developer density, computing and AI graduates | ![Preliminary evidence](https://img.shields.io/badge/Preliminary_evidence-d97706?style=flat) |
| [Software companies and unicorns](research/software-startups-and-unicorns.md) | Dated company evidence, software scaleups and venture activity | ![Preliminary evidence](https://img.shields.io/badge/Preliminary_evidence-d97706?style=flat) |
| [Software economics](research/software-economy.md) | Domestic output, value added, exports and GDP contribution | ![Preliminary evidence](https://img.shields.io/badge/Preliminary_evidence-d97706?style=flat) |
| [Software sovereignty](research/source-code-sovereignty.md) | Public/private eligibility, local hosting, ownership and documented government support | ![In progress](https://img.shields.io/badge/In_progress-0366d6?style=flat) |
| [International competitiveness](research/software-international-benchmark.md) | Computer-service exports and newer analytical IT-production comparisons; China studied separately | ![Preliminary evidence](https://img.shields.io/badge/Preliminary_evidence-d97706?style=flat) |

Status guide: ![Planned](https://img.shields.io/badge/Planned-64748b?style=flat) not started · ![In progress](https://img.shields.io/badge/In_progress-0366d6?style=flat) research underway · ![Preliminary evidence](https://img.shields.io/badge/Preliminary_evidence-d97706?style=flat) findings require further validation · ![Published](https://img.shields.io/badge/Published-287d55?style=flat) documented and reviewed findings available.

## Research roadmap

Our research follows the progression from **technical talent → software creation → domestic enterprises and IP → economic contribution**. International benchmarking and software sovereignty are cross-cutting themes, not assumed causes of competitiveness.

| Indicator | What we measure |
|---|---|
| Technical talent | Annual computing and AI-related graduates, growth and graduates per capita |
| Developer activity | GitHub accounts, code activity, growth and accounts per 1,000 residents |
| Software companies | Saudi product companies, startups, disclosed unicorn valuations and international expansion |
| Economic contribution | Software value added, exports and GDP contribution, where comparable |
| Sovereignty | Publicly accessible domestic code hosting, ownership and documented government support |

See the [detailed research roadmap](research/roadmap.md) for definitions, proposed sources, country coverage and the publishing sequence.

## Sortable tables

[Download the sortable table viewer](docs/tables.html) and open the downloaded HTML file in a browser. Every repository table is included, along with the full 231-economy GitHub comparison. Click column headings to sort ascending/descending; filter rows without changing the published ranks. The viewer works offline. GitHub’s Markdown views remain static. Rebuild it with `python analysis/build_sortable_tables.py`.

## Latest findings

- [Eight-country startup and ecosystem benchmarks](research/software-ecosystem-benchmarks.md) — absolute unicorn/funded-company counts and total venture funding alongside population normalization, plus WIPO intensity and software demand; six charts with explicit definitions and periods.

- [Unicorns and startup activity](research/software-startups-and-unicorns.md) — dated valuation evidence, software scaleups, 2021–2025 VC trends and sector distinctions.
- [Software ecosystems](research/software-ecosystems.md) — talent, customers, capital, exports and exits; source-backed anchors, international measurement examples and explicit evidence gaps.

- [Saudi software-related international comparison](research/software-international-benchmark.md) — 2025 computer-services exports excluding telecom and 2023 OECD analytical programming/information-services value added; absolute totals, GDP ratios and USD per resident, with separately scoped charts and sources.

- [Software contribution to the economy](research/software-economy.md) — measured revenue/sector scope, missing software-only GDP share, and a reproducible illustrative value-added scale calculator.
- [Software and services exports](research/software-exports.md) — verified quarterly trade, product/service/hardware distinctions, an international benchmark and Saudi export hypotheses.
- [Software clusters and Saudi potential](research/software-clusters.md) — sourced existing anchors in Riyadh, the Eastern Province, KAUST/Thuwal and the nationwide cloud network; proposed specializations and validation criteria.


- [Technical talent and education](research/talent-and-education.md) — annual AI-related graduates and GCC ICT graduate shares, with charts, CSVs and reproduction code.

- [Global top 20, Saudi rank history and regional peers](research/github-global-ranking.md) — complete Q2 2023–2026 counts and growth comparisons.

- [Saudi global and Arab rankings](research/github-global-ranking.md) — 1,101,603 developers; global #36 by total and #96 by density; Arab #2 by total and #5 by density.

- [Saudi growth versus leading Arab countries](research/github-expanded-2026q2.md) — all 22 Arab League members, with a chart comparing the largest peers.

- [GitHub developer activity and population-normalized benchmark](research/github-developer-benchmark.md) — 55-economy comparison with complete 2023 baselines, growth and GitHub developers per 1,000 residents using matched UN 2026 population projections; earlier exploratory evidence remains separately labeled.
- [Source-code sovereignty for the wider economy](research/source-code-sovereignty.md) — primary-source links on every platform row, explicit public/business access and hosting limits, and a Saudi public-facing service proposal.
- [Initial research baseline](research/baseline.md) — evidence, limitations and open questions. The original baseline is preserved; subsequent pages report scoped GitHub rankings without inferring professional workforce, nationality or causality.

## Update policy

The observatory is designed for continuous research. Weekly checks look for material new evidence; statistics are updated according to their original publication cycles. Each research release will retain source dates, definitions and revision history. The first scheduled automated check has not yet run.

## Data and methodology

Use public primary sources wherever possible; record definitions, reporting periods and retrieval dates. Separate facts, estimates and hypotheses. Preserve permitted datasets in `data/`, chart-generation scripts in `analysis/`, and rendered SVG images in `images/` for new quantitative charts. Every chart, including legacy assets in `charts/` and new assets in `images/`, must display exactly **KSA Software** as its standalone attribution. Keep the original data source separately credited inside each image; keep dates and other metadata separate from the attribution. Apply this rule to all chart generators. Use charts with visible values and concise interpretation; omit tables that repeat the same data, retaining tables only for detailed lookup or precise comparisons. Reproduce the original five charts with `python analysis/plot_github_benchmark.py`, `python analysis/plot_talent.py`, and `python analysis/plot_rank_history.py`; run `python analysis/reproduce_global_rank.py` to rebuild the historical comparisons, `python analysis/plot_github_growth.py` to render the global and Arab growth comparisons, and `python analysis/verify_charts.py` plus `python analysis/verify_github_growth.py` to verify branding, calculations and reproducibility. Generate the global/Arab ranking charts with `python analysis/plot_github_rankings.py`, then rebuild and check the sortable viewer with `python analysis/build_sortable_tables.py` and `python analysis/verify_sortable_tables.py`. For economic charts run `python analysis/plot_software_economy.py`; source claims and assumptions are recorded in `data/research-sources.csv` and checked by `python analysis/verify_research_evidence.py`. Where redistribution is restricted, provide source links and retrieval instructions. Publish corrections and contradictory evidence transparently.

For international comparisons run `python analysis/plot_software_international.py` and `python analysis/verify_software_international.py`; retain the model-based 2023 caveat and preserve WTO computer/telecom/information boundaries.

## Funding

**Current status: no external funding.** The project is independently initiated and maintained. No external research grants or funding have been received.

## Sponsorship

**Current sponsors: none.** Expressions of interest in supporting data collection, benchmarking and research publication are welcome. Any future arrangements must preserve editorial independence, disclose support and comply with applicable requirements. Sponsors will not control findings or conclusions. No donation or payment mechanism is currently established.

## Community

KSA Software welcomes researchers, developers, economists, students and anyone interested in understanding the Saudi software economy. Participate by suggesting public datasets, checking findings, reproducing analysis or contributing research through [GitHub Issues](https://github.com/amnyqb/KSASoftware/issues) and [pull requests](https://github.com/amnyqb/KSASoftware/pulls).

### Contributors

[![GitHub contributor avatars](https://contrib.rocks/image?repo=amnyqb/KSASoftware)](https://github.com/amnyqb/KSASoftware/graphs/contributors)

The avatar panel reflects GitHub-recorded contributions. Research, data and review contributions outside GitHub may also be acknowledged with the contributor's consent. Organizations may be acknowledged by name or logo with permission; inclusion does not imply endorsement or sponsorship.

### Contact

Research suggestions and corrections are welcome through GitHub Issues. Sponsorship inquiries may be directed to the maintainer through GitHub; avoid posting sensitive information publicly.

## Disclaimer

This is independent research conducted in a personal capacity. It does not represent the views or official positions of any employer, government entity or institution. Only publicly available information is used; no confidential, proprietary non-public or internal institutional information is used or published. Findings are informational and may be revised as new evidence becomes available.

## Citation and licensing

Please cite KSA Software, the relevant report title, its date and a stable GitHub commit or release URL. A formal research license is pending; third-party material remains subject to its original terms.

[Research maintenance protocol](AGENTS.md)

**Last updated:** 13 December 2026.

Generate startup charts with `python analysis/plot_startup_activity.py` and validate with `python analysis/verify_startup_evidence.py`. Ecosystem interpretations distinguish programs, financing inputs and measured commercial outcomes.

Reproduce the eight-country ecosystem charts with `python analysis/plot_ecosystem_benchmarks.py` and check source fidelity, periods and scales with `python analysis/verify_ecosystem_benchmarks.py`.

Reproduce absolute ecosystem counts and funding with `python analysis/plot_ecosystem_absolute.py` and verify with `python analysis/verify_ecosystem_absolute.py`. The [comparison](research/software-ecosystem-benchmarks.md#absolute-counts-and-funding-alongside-normalization) preserves provider country attribution, periods, population vintages, overlapping founded/HQ coverage and unknown values.
