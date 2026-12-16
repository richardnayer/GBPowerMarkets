# R-052: dated rates for the charges, levies and taxes (MEC-0123..0137)
**Backlog item:** R-052
**Status:** pending review
**Date:** 2026-12-16

## Summary
Drafts 77 `proposed` PARAMETER_VALUES rows (PAR-001050..001126) with 83 citations (CIT-009500..009582), 17 new SOURCES rows (SRC-1050..1066, all primary), 5 new LK_PARAMETER codes, 2 new LK_UNIT codes and 2 edits to SOURCES notes (SRC-0103, SRC-0116, whose figures are now read). `CSV/` is not changed. Drafts: `research/drafts/R-052/` (generator `build_r052.py`; `approved/` is an identical copy for the apply step; one optional folder).

Selective by design: headline rates and totals per period, not zonal tables. All values were read directly from the primary document (Ofgem XLSX files downloaded and parsed, EMRS PDFs and pages, NESO PDFs, Elexon page data, GOV.UK pages). Nothing comes from a search snippet or summary.

| Mechanism | Rows | What |
|---|---|---|
| MEC-0132 FiT levelisation | 21 | For 7 quarters (Jan-Mar 2025 to Jul-Sep 2026): levelisation fund (GBP), electricity supplied (MWh), EII-exempt supply (MWh), from the Ofgem report XLSX files |
| MEC-0127 CfD supplier obligation | 22 | Interim levy rate and total reserve amount per quarter for 2024/25 (4+4), 2025/26 (5+4, including the 23 May 2025 in-period adjustment 9.257 to 11.959), Q2 2026 (10.260; 188.8m), Q3 2026 (10.599 then 2.068 from 17 Aug; reserve 178.3m) |
| MEC-0128 / 0130 | 2 | CfD operational costs levy 2024/25 (0.1089 GBP/MWh); CM settlement costs levy budget 2024/25 (7.734m) |
| MEC-0133 Nuclear RAB | 5 | Interim levy rate and reserve amount Q2 2026 (4.683; 19.09m) and Q3 2026 (4.488; 14.54m); reserve Q1 2026 (17.97m) |
| MEC-0129 CM supplier charge | 4 | Total annual capacity payments and gross demand in periods of high demand for delivery years 2024/25 and 2025/26 (latest EMRS update) |
| MEC-0126 BSC cost recovery | 10 | Main and SVA Specified Charges 2026/27 (base monthly 250, CVA metering system 50, CVA BM unit 0, notified volume 0.0005/MWh, additional BM unit 60, VLP 125, secondary BM unit 60, SVA metering system 0.00868, MHHS 0.04141, RTS 0.00) |
| MEC-0123 TNUoS | 7 | 2025/26 final: total, generation and demand revenue; average generation 12.726944 GBP/kW, NHH 0.38 p/kWh, embedded export 3.08 GBP/kW; domestic residual 0.135043 GBP/site/day |
| MEC-0134 AAHEDC | 3 | 2025/26: 0.040984 p/kWh (Shetland 0.012247; excluding Shetland 0.028737) |
| MEC-0131 RO | 3 | 2025/26 GB obligation level 0.493; EII exemption up to 85% (2018/19 to 2023/24) and up to 100% (from 2024/25) |

Status convention (as batch 9): confirmed historic or in-force rates `final`; the 2025/26 capacity payment total and high-demand gross demand are `draft` because EMRS says they are revised again at the January reconciliation. No forecasts and no future government-response rates in this batch.

New codes: LK_PARAMETER `levelisation_fund`, `electricity_supplied`, `eii_exempt_supply`, `total_capacity_payments`, `high_demand_gross_demand`; LK_UNIT `gbp_per_month`, `gbp_per_item_month` (qualifier names the item charged).

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| PARAMETER_VALUES | PAR-001050..001126 | new rows | none | see table above; `PARAMETER_VALUES.csv` | SRC-0103, 0116, 1050..1066 |
| SOURCES | SRC-1050..1066 | new rows | none | Ofgem levelisation reports (6 new), EMRS key figures 2024/25, EMRS CfD and Nuclear RAB notices (5), Elexon Specified Charges schedule, NESO TNUoS 2025/26 webinar and statement, NESO AAHEDC statement, DESNZ RO level 2025/26 | as listed |
| SOURCES (edit) | SRC-0103, SRC-0116 | notes | "columns did not extract"; "XLSX not opened" | now read; wording updated | the sources |
| LK_PARAMETER | 5 codes | new | none | see above | SRC-1054, SRC-1056 |
| LK_UNIT | 2 codes | new | none | see above | SRC-1062 |
| CITATIONS | CIT-009500..009582 | new | none | one `value` citation per row (a second for the domestic TDR), 5 for the LK_PARAMETER codes | as listed |

## Questions for the human (each with a recommendation)
1. **New LK_PARAMETER codes and units (5 + 2).** They name the quantities as the market side does (Ofgem "levelisation fund", EMRS "Total Annual Capacity Payments", Elexon charge per item per month). Recommend accept. Alternative: reuse `total_revenue`/`budget` for the fund and capacity payments; I judged these different quantities (a payment total, not a recovery target), so not recommended.
2. **BSC specified charges validity dates (10 rows, confidence medium).** The Elexon schedule v24.0 (effective 12 May 2026) gives the column "2026/27 Charge" but its intro still says "2025/26 BSC Year". I set 1 April 2026 to 31 March 2027 (the BSC year). Recommend accept; check BSC Section A/D definition of BSC Year when reading the code.
3. **Q3 2026 CfD original interim rate (10.599).** EMRS quotes 10.599 in two places; a search snippet of LCCC's own page showed 10.559 (the LCCC site returns 403 to automated fetches, so it was not opened). Recommend accept the EMRS figure as `medium` confidence and add the LCCC page to `manual_sources` (R-188).
4. **Optional folder `optional/tnuos_hh_average_2025_26`:** the 2025/26 average half-hourly demand tariff of 8.49 GBP/kW (rounded, from the webinar) is not in the main drafts because the 2026/27 row PAR-000052 reports 2.79 GBP/kW for the same label, so the two may not be comparable (different treatment of the residual?). Recommend leave out until the methodology is checked (R-189).
5. **Zonal and banded tariffs (TNUoS generation zones, demand zones, residual bands; DUoS).** Not stored. Recommend a structure item (new table `TARIFF_ZONE_VALUE`, or reuse PARAMETER_VALUES with `zone` plus a `band` qualifier) only if the website needs zonal look-ups; PARAMETER_VALUES with `zone` (LK_ZONE, currently empty) is enough for generation and demand zones (about 27 zones x elements x years), but residual bands (21 bands x years) fit better as a small table keyed by mechanism, year and band. Awaiting a decision on whether zonal data is in scope at all.

## Confidence and caveats
- FiT levelisation XLSX files were parsed directly. The fund in Oct-Dec 2025 and Jan-Mar 2026 has fractions of a penny; rounded to 2 decimals. The Apr-Jun 2025 file was published in September 2025; later revisions, if any, were not checked.
- EMRS key-figures PDFs: the layout mode scrambled the CfD and Nuclear tables, so the raw extraction and page images were used. The Nuclear RAB Q4 2025 interim rate sequence (0.000, 3.455, 3.540, 3.494 with differing effective dates) is internally inconsistent on the page and is not stored; Q1 2026 (3.663) is already in CSV. The Q4 2026 CfD original rate 8.176 (replaced before the period) is not stored.
- The Nuclear RAB operational levy for 2025/26 shows as 0.0028 in the PDF (superscript footnote) and PAR-000079 has 0.00286 from the same source: unchanged.
- TNUoS 2025/26 values come from the final-tariffs webinar and the charging statement, not the full "Final TNUoS Tariffs" report (not found). NHH and embedded export are rounded in the slides.
- The EMRS reuse terms are still unchecked (R-019); Elexon's IPR notice permits use for participation and non-commercial purposes, so re-use in an open dataset should be confirmed.

## Gaps and follow-ups (new backlog items R-188..R-191)
- R-188: LCCC site pages (CfD ILR/TRA determinations, 403) via manual sources; confirm Q3 2026 original rate; add Q4 2025 to Q4 2026 nuclear and CfD adjustments.
- R-189: TNUoS 2024/25 and earlier (final tariffs documents), the 2025/26 HH/NHH definitions, and the zonal storage decision.
- R-190: BSUoS Fixed Tariffs 1 to 4 (2023/24 and 2024/25 rates: not given in the documents read), DUoS, CCL rates before April 2024, CPS history, RO 2024/25 obligation level (0.487 as published, 0.491 if the 100% EII legislation was in place; the final level was not confirmed) and EII relief in CCL.
- R-191: UK ETS allowance prices and cap (R-050 overlap), BSC Base BM Unit charge (blank in the schedule) and original (NETA go-live) charges with dates.

## Applied
Applied 2026-12-16 (tag `r052`; backup `research/backups/2026-12-16-pre-r052/`) from `research/drafts/R-052/approved/`; the optional half-hourly tariff row not used. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`.
