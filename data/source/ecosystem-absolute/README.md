# Absolute ecosystem evidence, retrieved 14 December 2026

Selected public numeric extracts for eight economies. See [manifest.json](manifest.json) for exact URLs, local SHA-256 hashes and original-download hashes where recorded. This supplements the previous WIPO raw-indicator extract; it does not replace historical evidence.

## WIPO private-unicorn roster

Download https://www.wipo.int/gii-ranking/data/raw_UnicornVal_2026.csv (UTF-8 BOM, semicolon delimiter, decimal commas). Select ISO3 SAU, USA, GBR, IND, IRL, EST, ISR and ARE; retain all January 2026 provider-listed entries. Numeric records retain GIIYR, ISO3, VALUE (US$bn), RANK (country rank), WORLD_RANK. Count rows and sum numeric VALUE per economy. Preserve four US source values infinitesimally below US$1bn (within US$18); do not drop provider-listed records on a strict floating-point threshold. The selected 1,230 entries have country ranks 1 through N. The ten Saudi/UAE rows additionally retain company names to make Tabby's country-attribution sensitivity reviewable. This is a limited numeric/audit extract, not redistribution of the full global company roster or commercial database. No independent valuation audit is claimed.

## Dealroom funded-company stock

Country URLs and downloaded HTML checksums appear in dealroom-funded-company-bands.json. On each public profile read the three funding bands in the company stages panel with geography basis founded **or** headquartered (either). Retain startups US$100K–15M, breakouts US$15–100M, scaleups US$100M+ and their substages. Sum these three only. The adjacent valuation-or-revenue bucket overlaps and is excluded. Panels elsewhere on the profiles can use different coverage; do not substitute their counts. The snapshot is retrieval-dated, not historical annual births or a census of all/active startups. Country populations may overlap.

## Dealroom calendar-year funding

The eight pinned funding JSONs come from public country funding-chart queries in the manifest: region=Global, start_year=end_year=2025, min_amount=0, group_by=year, stack_by=roundSize, round_type=all, vc_definition=tech and country location ID. Metadata confirms verifiedOnly=true and aggregateCapped=false. The profile's chart definition excludes mature and outside-tech firms and uses company headquarters geography. Amounts and totalRaised are **USD million**, rounded by the provider; syntheticCount/totalCount are round counts. Synthetic rows are size-band aggregates, not individual rounds. Sum amount and syntheticCount separately and check against metadata. This is provider coverage, not a national funding census or software-only investment. Country source page links are recorded with the funded-company extract.

## Population and GDP

un-population-2026-jan-july.json contains eight WPP2024 medium-projection observations, units **thousands**. Multiply by 1,000. Use January 1 for January unicorn counts and July 1 as annual population proxy for December funded-company stock. The full upstream gzip checksum is recorded in the manifest and existing UN provenance file. Funding per resident uses 2025 WDI population from ../software-refresh/wdi-pop-2023-2025.json; funding/GDP uses same-year ../software-refresh/wdi-gdp-2023-2025.json. UAE GDP is unavailable in that vintage and remains missing. Do not infer Saudi population growth from differently sourced denominators.

## Reproduction

Run `python analysis/plot_ecosystem_absolute.py`, `python analysis/verify_ecosystem_absolute.py` and `python analysis/verify_charts.py` from the repository root. All run offline from the pinned numeric extracts with Python 3 standard library. Rerun verification after committing. See the [research page](../../../research/software-ecosystem-benchmarks.md) for sources beside claims, charts, lookup table and interpretation boundaries.
