# 13 December 2026: global/Arab ranks and sortable tables

Added global absolute/density ranks and Arab absolute/density ranks to all comparison exports and modern tables, alongside the absolute totals. Saudi Arabia: 1,101,603 developers; global #36 by total (231 economies) and #96 by density (229 matched economies); Arab #2 by total and #5 by density (all 22 Arab League members). Rankings use unrounded ratios, exclude the EU aggregate and retain individually reported territories. AX/AQ have no matched density; non-Arab entries have no Arab ranks.

Added a Saudi ranking summary chart and a chart of all 22 Arab countries with aligned side-by-side bars for density and absolute counts, plus global density rank labels. Each panel has a separate zero-based scale and exact value labels. Original GitHub counts, UN population inputs and growth rates are preserved.

Added a self-contained, offline sortable companion covering every repository Markdown table and the full 231-economy comparison. Numeric/text sorting supports both directions, missing values stay last, filters preserve the published ranks, column buttons support keyboard activation, and wide tables scroll within the viewer. Historical and qualitative tables retain source-document links and context labels. GitHub’s Markdown rendering itself remains static. No hosting settings were changed.

[Sortable companion: download and open](../../docs/tables.html) · [Definitions and sources](../../data/source/README.md) · [Global report](../github-global-ranking.md) · [All-Arab report](../github-expanded-2026q2.md).

Verification: independent global/Arab rank and bar-width calculations; all nine charts regenerate exactly; all eight Markdown tables match the companion cell for cell; offline viewer tested in Chromium at 1440×1000 and 390×844, including 132 ascending/descending sorts, every table’s filters, missing-value placement, Saudi totals/ranks, keyboard activation and no-JavaScript readability. No browser console errors were observed.
