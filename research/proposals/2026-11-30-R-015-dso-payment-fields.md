# R-015: DSO payment and response fields from FMR-PD
**Backlog item:** R-015
**Status:** pending review
**Date:** 2026-11-30

## Summary
For the 21 non-deprecated DSO family rows with a standard FMR-PD variant, draft one MARKET_INFO row and one TECHNICAL row each (all `proposed`), using only Elexon FMR-PD v4.2 Table 3 (SRC-0026, https://rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions; the old bscdocs URL redirects here). The class `dso_flexibility` has `has_market_info` and `has_technical` = yes. No new SOURCES or SUB_MARKET rows. Drafts: `research/drafts/R-015/` (MARKET_INFO.csv +21, TECHNICAL.csv +21, CITATIONS.csv +114, CIT-001100..001213). Dry-run passes (validator 0 errors, 12 warnings, none new).

Not drafted, as instructed: legacy NGED MEC-0067, 0069, 0071 (R-068/R-069) and non-standard NPg FlexAdvance MEC-0080 (R-095). Deprecated rows untouched. Instruction timing is not stored: it comes from LK_DSO_PRODUCT_VARIANT (R-089 D11).

## Values per variant (Table 3)
| Variant | Families (MEC-) | availability_payment | availability_payment_unit | utilisation_payment | utilisation_payment_unit | max_time_to_full_delivery_s | delivery_duration_minutes |
|---|---|---|---|---|---|---|---|
| SU | 0072, 0075, 0092, 0100, 0107, 0111 | no | blank | yes | gbp_per_mwh | not_applicable | 30 |
| PR | 0098 | no | blank | yes | gbp_per_mwh | not_applicable | 30 |
| OU-2 | 0096, 0104 | no | blank | yes | gbp_per_mwh | 120 | 30 |
| OU-15 | 0068, 0089, 0094 | no | blank | yes | gbp_per_mwh | 900 | 30 |
| SA OU-15 | 0082 | yes | gbp_per_mw_h | yes | gbp_per_mwh | 900 | 30 |
| SA OU-DA | 0070, 0091, 0105, 0110 | yes | gbp_per_mw_h | yes | gbp_per_mwh | not_applicable | 30 |
| SA OU-WA | 0077 | yes | gbp_per_mw_h | yes | gbp_per_mwh | not_applicable | 30 |
| VA OU-2 | 0103 | yes | gbp_per_mw_h | yes | gbp_per_mwh | 120 | 30 |
| VA OU-15 | 0102 | yes | gbp_per_mw_h | yes | gbp_per_mwh | 900 | 30 |
| VA OU-WA | 0109 | yes | gbp_per_mw_h | yes | gbp_per_mwh | not_applicable | 30 |

Other fields left blank. No SA OU-2 or VA OU-DA family exists in the database.

## Caveats and questions for the human
1. **Initiation vs full delivery.** The backlog said `max_initiation_time_s`, but Table 3 defines maximum response time as the time from utilisation instruction to full output. I used `max_time_to_full_delivery_s` (120 or 900 s) and left `max_initiation_time_s` blank. Agree?
2. **`not_applicable` for "N/A".** Where Table 3 says N/A for response time (SU, PR, and the DA/WA variants, whose instruction is operational and in advance) I stored the code `not_applicable`, which the source states. Or leave blank?
3. **`delivery_duration_minutes` = 30.** Table 3 gives a minimum utilisation time (the shortest instruction a unit can be given), 30 minutes for every variant. That is a minimum, not a required sustained duration; the column definition is "duration for which delivery must be sustained". Keep, or hold until a column such as `min_utilisation_time_minutes` is agreed (structure change)?
4. **DNO derogations.** Rows assume each DNO's product follows the FMR-PD standard parameters (the `standard_variant` mapping, R-008). A DNO-specific source could differ (e.g. a different unit or minimum time); R-068/R-069/R-095 cover the DNO documents. The 30-minute minimum is the Table 3 value, not a DNO value.
5. **Utilisation-only variants.** `availability_payment` = no is derived from the payment structure (the LK_PAYMENT_STRUCTURE definition says there is no availability payment); cited to the same Table 3 payment-structure column.
6. Source reuse terms for SRC-0026 are still "not checked" (R-019).

## Applied

Human decisions 2026-11-30, taken one by one, all as recommended: (1) response time in `max_time_to_full_delivery_s`; (2) `not_applicable` where FMR-PD says N/A; (3) the 30 minutes not stored in `delivery_duration_minutes` (blanked, its 21 citations not applied); to be stored as a PARAMETER_VALUES minimum utilisation time (R-101); (4) `availability_payment` `no` for utilisation-only variants accepted; (5) apply the FMR-PD values now, DNO departures to R-068..R-073. Applied with `scripts/apply_research.py` from `research/drafts/R-015/approved/` (backup `research/backups/2026-11-30-pre-r015/`, CHANGE_LOG +135).
