# Newer software-related comparison: provenance

Retrieved 13 December 2026. `manifest.json` records retrieval URLs, local extract SHA-256 and, where applicable, original download SHA-256. Full reports and large upstream datasets are not redistributed here. Small factual extracts preserve original rows and column labels. Reuse is subject to [OECD terms](https://www.oecd.org/en/about/terms-conditions.html), [WTO data conditions](https://data.wto.org/dataset/bulkdownload) and WDI CC BY 4.0.

## Extraction and refresh

- WTO: download `services_annual_dataset.zip` from the linked official bulk-download catalogue. Stream its `services_annual_dataset.csv` using Windows-1252 encoding. Select `IndicatorCode=ITS_CS_AX6`, `ProductClassificationCode=BOP6`, `PartnerCode=000` (World), years 2023/2024/2025, eight ISO3 peers SAU/IND/IRL/ISR/GBR/USA/EST/ARE and product codes SI, SI1, SI2, SI3. Preserve every selected row and `ValueFlag`; 89 observations in this snapshot. `UnitCode=USM` means million USD. Do not replace absent component rows with zeros. The current computer-only comparison selects SI2, which is present for all eight in 2024 and 2025. The Saudi split uses all four codes for each of 2023–2025.
- OECD AMNE 2026: download the CSV in the manifest; select `year=2023`, `isic=J62T63` and the eight peers, preserving both `own=D` and `own=F` (16 rows) and every estimation flag. Sum **only those two ownership rows** for total GVA. Values are million current USD. `oecd-methods.json` is a paraphrased method/flag record from the linked official readme, whose full download hash is retained. The 2023 base ICIO table is projected; ownership estimates may also carry `e` or `a` flags. These are two separate layers of uncertainty. The source describes GVA as including taxes minus subsidies on products; do not relabel it as a narrower software-product measure.
- OECD TiVA: download the pinned VALU CSV archive, select `TIME_PERIOD=2022`, `ACTIVITY=J62_63`, eight peers, `MEASURE=VALU`, `COUNTERPART_AREA=W`, `UNIT_MEASURE=USD`, `UNIT_MULT=6`. These eight rows are the earlier reference; do not treat a cross-release difference as a revised-consistent growth estimate.
- WDI: preserve full API responses for GDP and population in 2023–2025. Both snapshot metadata dates are 2026-11-11. Join by ISO3 and exact year. UAE 2025 GDP is null and remains blank; its population is available. Never borrow the 2024 GDP to fill 2025.

## Calculations

Million USD × 1,000,000 → total USD; total USD / same-year GDP USD × 100 → GDP ratio; total USD / same-year resident population → USD per resident. Foreign-owned share = F GVA / (D GVA + F GVA) × 100. Exports/GDP measures gross export intensity, not domestic contribution. Derived ratios retain six decimals; chart/report rounding is explicit in the code. All bars start at zero; chart stars preserve WTO estimate flags.

The old WDI aggregate and new WTO detail differ in coverage, estimation and vintage, particularly for India and Israel. Use the WTO SI1/SI2/SI3 observations together for this release, not broad WDI totals minus another provider’s telecom values. Telecom and information are excluded directly by selecting SI2.

Run the generators and verifiers after any refresh. Update extraction dates, upstream and local checksums, report interpretation, source register and sortable tables together. A successful checksum only verifies the pinned snapshot, not its economic methodology or future freshness.
