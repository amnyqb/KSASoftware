# GitHub developer activity and population-normalized penetration

Preliminary snapshot, 13 December 2026. Not a harmonized ranking.

| Economy | Accounts | 2026 population estimate | Accounts per 1,000 residents | Ref. |
|---|---:|---:|---:|---|
| Saudi Arabia | 1,101,603 | 35,165,787 | 31.3 | [1](#references) |
| Germany | 6,300,000 | 83,644,258 | 75.3 | [2](#references) |
| Japan | 7,150,000 | 122,427,731 | 58.4 | [2](#references) |
| Russia | 5,070,000 | 143,394,458 | 35.4 | [2](#references) |
| India | 32,000,000 | 1,476,625,576 | 21.7 | [2](#references) |
| Indonesia | 6,340,000 | 287,886,782 | 22.0 | [2](#references) |
| China | 12,400,000 | 1,412,914,089 | 8.8 | [2](#references) |

Saudi Arabia's Innovation Graph series ranges from 166,866 to 1,101,603 accounts (6.60 times from minimum to maximum); these extrema are not yet verified as first and last observations. Other Saudi series maxima: 1,336,643 repositories, 35,759 organizations and 1,507,710 quarterly pushes. Do not treat these as simultaneous observations.

Density = accounts / mid-year population × 1,000. The Saudi value uses a quarterly-series maximum, whereas peers use September Octoverse counts: the table preserves the exploratory discussion, not a like-for-like benchmark. Accounts are not unique working professionals or citizens; platform coverage, IP geolocation and inactive accounts affect comparability. China remains a separate case because domestic platforms alter coverage. Next: download the same quarterly Innovation Graph CSV for all GCC, G7 and Asian peers; verify exact observations and use harmonized populations.

## References

1. [GitHub Innovation Graph — Saudi Arabia](https://innovationgraph.github.com/economies/sa): series maximum, Q1 2020–Q2 2026. [Methodology](https://innovationgraph.github.com/methodology) and [official dataset](https://github.com/github/innovationgraph).
2. September 2026 Octoverse figures, [report mirror](https://fandai.donguapan.workers.dev/https/github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/); direct publisher confirmation pending.
3. [2026 population estimates](https://www.worldometers.info/world-population/population-by-country/) (UN estimates via Worldometer), applicable to all rows.

Sources accessed 13 December 2026.

[Input CSV](../data/preliminary/github_accounts.csv) · [Reproduction script](../analysis/github_density.py) (Python standard library; not executed in this commit).
