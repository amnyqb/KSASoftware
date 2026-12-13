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
- Population-normalized figures in the earlier report remain preliminary and are not used in growth calculations. A missing density is separate from a missing developer count.

`data/github-growth-2023-2026.csv` covers all reported Q2 2026 economies. The selected-economy and top-20 CSVs preserve their existing 2026 columns and add historical comparisons. The Arab CSV contains all 22 members. Earlier mixed-period exploratory inputs and charts remain historical and are not used in these calculations.
