# Eight-country ecosystem benchmark source

Retrieved 13 December 2026 from the official WIPO GII 2026 data download. The manifest links the source publication and spreadsheet, records SHA-256 hashes for the original workbook and selected extract, and documents the worksheet/selection. Only small factual observations are redistributed, not the full report or proprietary company rosters. Source material remains subject to WIPO and underlying-provider terms.

## Re-extraction

Read the source workbook `Data` worksheet. Select ISO3 SAU, USA, GBR, IND, IRL, EST, ISR, ARE and `NUM` values IN.4.2.2, IN.4.2.3, OUT.6.2.2, OUT.6.2.3. Preserve original column names and numeric strings: ISO3, ECONOMY_NAME, NUM, NAME, DATAYR, VALUE_SCREEN, SCORE, RANK, OUTDATED. There must be exactly one observation per country/indicator, 32 total. `VALUE_SCREEN` contains the published raw rate, not an independently reconstructed numerator. SCORE is a transformed index measure; do not chart it as the raw rate. Published ranks may tie after index processing; they are not recomputed from selected-country raw values here.

## Definitions to preserve

Official method: https://www.wipo.int/web-publications/global-innovation-index-2026/en/appendix-iii-sources-and-definitions.html

- IN.4.2.2 uses the 2023–2025 annual average of venture deals received by headquartered firms per billion PPP$ GDP. Investor nationality is unrestricted. Equity and mixed deals qualify; pure debt and accelerator-only participation do not. This is not a count of startup births. The source labels DATAYR as 2025 for all selected economies; the label does not turn an average into a single-year measure.
- IN.4.2.3 uses the same three-year window. Its denominator is all-stage VC deal count **worldwide**, not the country’s total deals. Late-stage includes provider-defined late/growth rounds; age and funding round classification can both matter. It is not a share of capital invested.
- OUT.6.2.2 is the combined valuation of private companies above USD1bn relative to GDP, based on a January 2026 snapshot. WIPO combines CB Insights with complementary sources and its IMF denominator. This is a financial stock relative to an annual flow; it is not a GDP contribution. Valuations may be stale, and no company count or absolute total is inferred from the normalized field. January is retained without inventing a day.
- OUT.6.2.3 estimates 2025 packaged software purchases/leases relative to GDP, including systems, databases, tools and applications, and excluding internal development. Underlying S&P estimates use sales and macro/trade data where needed. Demand may be met by foreign vendors; this is not domestic software value added.

All eight economies share the same reference period within each selected indicator. No rates are joined across periods or normalized again using a different GDP series. CSV export preserves original precision. Report/chart rounding is display-only.

## Source reconciliation

WIPO/PitchBook reports 213 Saudi 2025 venture deals in its tracker; MAGNiTT/SVC reports 257 in its FY2025 report. Keep their coverage/vintages separate. Dealroom country profiles and unicorn catalogue mix historical outcomes, revenue thresholds and geographic attribution across panels; these were not accepted as a single roster of current private unicorns. Hurun’s full country table could not be retrieved in this review. No omitted or unavailable observation is encoded as zero.

Checksums establish the pinned file identity. The verifier checks source-cell parity, coverage, periods, report and SVG values/scales and regeneration. It does not independently validate proprietary company-level source coverage or reconstruct WIPO denominators. Refresh all dates, hashes, source register, charts, tables and interpretations together.
