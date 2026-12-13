# International software-related benchmark: pinned sources

Retrieved 13 December 2026. The manifest records exact retrieval URLs, SHA-256 checksums and licenses. All reproduction is offline; no credentials or full copyrighted reports are stored.

The three WDI JSON files preserve the original API payloads, observation years, country identifiers, source metadata and 2026-11-11 dataset update date. Export observations use only 2024; GDP and population files cover 2020–2024 and are joined by ISO3 and exact year. Current USD is used consistently; population is persons.

The IT value-added JSON is an explicit seven-observation extract from the [World Bank’s embedded chart](https://public.flourish.studio/visualisation/16466800/visualisation.json), linked from its [official report interactive page](https://www.worldbank.org/en/data/interactive/2024/03/04/digital-progress-and-trends-report-interactive-charts-digital-sector-development). It preserves all original column names and the selected 2020 rows, publication timestamp and source title. Country names are mapped explicitly to ISO3. Multiply the `IT services value added (mn USD)` field by 1,000,000. Do not use input intensity as GDP share or the bubble-size GDP field as a USD denominator. UAE is absent and is not imputed.

To refresh, fetch each manifest URL and preserve the complete WDI responses; for the Flourish JSON select `data.data` rows where column 4 is `2020` and column 2 matches the seven named economies. Preserve the header, title and `published_at`; update hashes, retrieval date, source register and any changed definitions. Recheck the World Bank landing-page embed association and report methodology before replacing the historical extract. Do not silently roll only some countries forward to a newer year.

Formulas: total USD / same-year GDP USD × 100; total USD / same-year population. Derived CSV ratios retain six decimals; report tables display three decimals for billions and GDP percentages and two for USD per resident. Historical GDP ratios combine 2024 report-chart value-added estimates with WDI’s 2026 vintage of 2020 GDP and are indicative, not an official sector GDP release. The 2020 and 2024 panels measure different things and cannot establish growth.

Source rights: [WDI CC BY 4.0](https://data.worldbank.org/indicator/BX.GSR.CCIS.CD); World Bank (2024), *Digital Progress and Trends Report 2023*, Washington DC: World Bank, doi:10.1596/978-1-4648-2049-6, CC BY 3.0 IGO. Extracted observations only; report text is paraphrased and linked.
