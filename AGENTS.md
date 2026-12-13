# Research maintenance protocol

Maintain KSA Software as an independent public research observatory. Use public sources only; do not disclose personal, employer or confidential information. Do not publish private conversation transcripts. 

Weekly: check official statistics, company announcements and credible reporting for material developments in Saudi software developers, talent, firms/unicorns, economic output and source-code sovereignty. Record event date, publication date, URL, retrieval date, definitions and uncertainty. Prefer primary sources; separate plans from implemented measures. Do not invent missing values or classify absence of evidence as absence of policy. 

Brand every chart and chart generator, including legacy `charts/` and `images/` assets, with exactly `KSA Software` as a standalone attribution. Credit the original data source separately; put dates and metadata outside the attribution. Use charts with visible values, concise interpretation, source citations, CSV links and reproduction code. Remove tables that duplicate chart data; retain tables only for detailed lookup or precise comparisons. Run `python analysis/verify_charts.py` and `python analysis/verify_github_growth.py` after regenerating charts and again after committing. Historical growth comparisons must use matched quarters, preserve missing baselines as unknown, document peer selection and reproduce from the pinned source snapshot.

For each chart preserve reproducible code, data with redistribution rights or fetch instructions, dependencies and assumptions. Use dated comparable series and clearly label estimates. Keep China separate in primary GitHub-density comparisons and test sensitivity. Distinguish software products from IT services and government-only repositories from public-facing services.

Append dated updates under research/updates/; avoid overwriting baseline evidence. Correct errors transparently, avoid duplicates, and commit only verified public findings. Never commit credentials or copyrighted full reports. Report commit links and failures truthfully. Do not change repository visibility, licenses or settings automatically.
