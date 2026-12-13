# GitHub Innovation Graph source snapshot

Source: GitHub Innovation Graph, [`data/developers.csv` at commit c8b595d](https://github.com/github/innovationgraph/blob/c8b595d6901196db5e155c48f65b346615737ceb/data/developers.csv), retrieved 13 December 2026. The committed snapshot contains only Q2 rows for 2023, 2024, 2025 and 2026, with the original columns and values, including the EU aggregate. The upstream dataset is published under [CC0 1.0](https://github.com/github/innovationgraph/blob/c8b595d6901196db5e155c48f65b346615737ceb/LICENSE.md). The JSON provenance file records the exact source URL, filter and snapshot SHA-256.

GitHub reports developer counts under its [public-activity methodology](https://innovationgraph.github.com/methodology), with reporting thresholds. These are not all registered users, professional workforce counts or nationality statistics. Geographic attribution and platform coverage can change. Growth in this metric does not establish a causal explanation or growth in professional employment.

## Reproduction and definitions

Run `python analysis/reproduce_global_rank.py` from the repository root. This reads the pinned local snapshot; no network access is needed. Then run `python analysis/plot_github_growth.py`, `python analysis/plot_rank_history.py`, `python analysis/verify_github_growth.py` and `python analysis/verify_charts.py`.

- Global rank: descending reported developer count for the same year and Q2; exclude `EU` to avoid double counting, retain individually reported economies and territories. Equal counts share a rank (competition ranking).
- Absolute growth: Q2 2026 count minus Q2 2023 count.
- Cumulative growth (%): `(Q2 2026 / Q2 2023 - 1) * 100`.
- Annualized growth / CAGR (%): `((Q2 2026 / Q2 2023) ** (1/3) - 1) * 100`.
- CSV growth rates retain six decimal places; displayed percentages use one decimal place. Compute before rounding.
- All 55 selected economies, the global top 20 plus Saudi Arabia and all 22 Arab League members have reported baselines. The complete comparison has 231 Q2 2026 economies and 227 reported Q2 2023 baselines. AQ (Antarctica), FK (Falkland Islands), MS (Montserrat) and NR (Nauru) have no reported 2023 baseline: leave their historical counts and growth blank, with `baseline_status=not_reported`. Absence is never zero.
- The Arab chart shows Saudi Arabia plus the five largest other Arab League members by Q2 2026 count: Egypt, Morocco, UAE, Algeria and Iraq. It sorts this fixed peer group by cumulative growth. This is a size-selected comparison, not a ranking of the fastest-growing Arab countries.
- Earlier exploratory population-normalized figures remain historical and are not used in growth calculations. The current tables use the harmonized population snapshot documented below. A missing density is separate from a missing developer count.

`data/github-growth-2023-2026.csv` covers all reported Q2 2026 economies. The selected-economy and top-20 CSVs preserve their existing 2026 columns and add historical comparisons. The Arab CSV contains all 22 members. Earlier mixed-period exploratory inputs and charts remain historical and are not used in these calculations.

## Population normalization

Population source: United Nations, Department of Economic and Social Affairs, Population Division (2024). *World Population Prospects 2024, Online Edition*, medium scenario, population at 1 July 2026. [Official download catalogue](https://population.un.org/wpp/downloads). Reused under [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/). `un-population-provenance.json` records the download URLs, checksums and reference date; `un-wpp2024-population-2026.csv` retains the original unit (thousands of persons) and selected original fields. The 19 January 2026 interim correction for Togo is applied; all other populations are unchanged under that correction.

Re-extract from the two official downloads with `python analysis/extract_population.py MEDIUM.csv.gz UPDATE.zip`. Ordinary reproduction is offline: `python analysis/reproduce_global_rank.py` also runs `analysis/normalize_github.py`.

Developers per 1,000 residents = Q2 2026 GitHub count / (UN `TPopulation1July` × 1,000) × 1,000. Exported population is in persons; exported density retains six decimals; display rounds to one decimal. This is a level, not population-adjusted growth. All residents, including expatriates, form the denominator. Projections and platform geographic attribution carry uncertainty. Do not interpret this as citizen workforce participation. Of the 231 GitHub economies, 229 have matched UN denominators; AX (Åland Islands) and AQ (Antarctica) have no separate denominator in this snapshot. All 55 selected economies, top-20 entries and 22 Arab League members are covered. Missing UN denominators remain blank with `population_status=not_available`; no population is borrowed from another year or geography.

Normalization applies to all four comparison CSVs, the global/MENA tables, the 55-economy table and the all-Arab table. The modern 55-economy table's previously unfilled historical cells are also corrected. Earlier mixed-period exploratory tables and charts remain historical.

## Global and Arab rankings

The comparison exports include `global_absolute_rank_2026` (231 economies), `global_density_rank_2026` (229 with matched UN population), `arab_absolute_rank_2026` and `arab_density_rank_2026` (all 22 Arab League members). Absolute totals remain in `developers_2026` / `developers` / `accounts`, according to the existing export schema. Global scope includes countries and territories; the EU aggregate is excluded. AX and AQ have no density rank; non-Arab economies have no Arab rank. Compute density ranks from exact count/population fractions before display rounding. Equal values share a competition rank. Excluding China does not change Saudi Arabia’s density rank.

For Q2 2026, Saudi Arabia has 1,101,603 developers: global absolute rank 36, global density rank 96, Arab absolute rank 2 and Arab density rank 5, with 31.3 developers per 1,000 residents. Reproduce all rank fields with `python analysis/reproduce_global_rank.py`, ranking charts with `python analysis/plot_github_rankings.py`, and the offline sortable companion with `python analysis/build_sortable_tables.py`. All Markdown tables remain readable on GitHub; interactive sorting is available in the downloaded companion.
