# DSO details for NGED (MEC-0067..0072)
**Backlog item:** R-068
**Status:** pending review
**Date:** 2026-12-15

## Summary
Cited and extended the six NGED rows (Dynamic, OU_15, Restore, SAOU_DA, Secure, SU) from NGED's own documents: the April 2026 Procurement Statement (SRC-0011, read in full as PDF), the May 2026 Procurement Report for 2025/26 (SRC-0043), and two new sources, the October 2025 NGED deep-dive slides (SRC-0450) and the April 2025 statement (SRC-0451). FMR-PD v4.2 was read from the local copy (research/manual_sources/); it needed no change here (the FMR-PD payment and response values are already in from R-015). Drafts are in `research/drafts/R-068/` (builder `build_r068.py`; options in `optional/<option>/`, each applied on top of the main drafts). `CSV/` is untouched.

Dry run: `python scripts/apply_research.py --item R-068 --tag r068 --proposal research/proposals/2026-12-15-R-068-nged-dso-details.md --drafts research/drafts/R-068 --dry-run` gives **validator 0 errors, 11 warnings (all existing, none new)**. Each option folder was dry-run on top of the main drafts: 0 errors (the OU_15 `up` option adds one warning, see Q2).

| New or changed | Count |
|---|---|
| SOURCES | 2 (SRC-0450, SRC-0451) |
| CITATIONS | 107 (CIT-003500..003606; optional CIT-003900..003903) |
| SUB_MARKET | +2 rows (SUB-000150, SUB-000151), 18 edits on 5 existing rows |
| MARKET_INFO edits | 13 (on MEC-0068, 0070, 0072) |
| TECHNICAL edits | 10 |
| MECHANISM edits | 5 (`status_as_of`) |
| ELIGIBILITY | 6 (ELG-000250..255) |
| PARAMETER_VALUES | 15 (PAR-000250..264) |
| MILESTONE | 6 (MIL-000120..125) |
| MECHANISM_RELATIONSHIP | 2 (REL-0120, REL-0121) |
| New lookup codes | LK_PRICING_RULE `fixed_price`; LK_UNIT `multiplier`; LK_PARAMETER `utilisation_grace_factor`, `performance_multiplier` |

## What the sources say (and what changed)
- **Direction.** The statement splits Scheduled Utilisation into DTD/GTU (686.75 MW, 48 zones) and DTU/GTD (173.29 MW, 28 zones), PDF p.14. Market Gateway product codes are `SU_HV`, `SU_HV_DTUGTD`, `SAOU_DA`, `SAOU_DA_DTUGTD`, `OU_15` (deck p.20). DTD/GTU = `up` and DTU/GTD = `down` in this database's terms (LK_DIRECTION). So the family rows stay `both` (now cited), and the sub-markets get directions: SUB-000025 SU_HV day ahead `up`, new SUB-000150 SU_HV_DTUGTD `down`; SUB-000023 SAOU_DA `up`, new SUB-000151 SAOU_DA_DTUGTD `down` (X26 holds because the families are `both`). `external_code` holds the Market Gateway code.
- **Short-term market.** The day-ahead market launched in March 2026 and week-ahead procurement was fully retired from April 2026 (statement p.17; report p.22). So SUB-000026 (SU_HV Week Ahead) becomes `closed` with a month-precision closure milestone (MIL-000121) and SUB-000025 gets a launch milestone (MIL-000120), lead time P1D and frequency `daily`; gate closure on MEC-0072 is 12:00 the day before (Friday 12:00 for Saturday to Monday delivery, in the note; Piclo timings may differ).
- **Long-term market.** One annual round: tender in September, declarations October and November, acceptances by end December, awards January (statement p.22; the 2025/26 awards were on 26 January 2026, MIL-000122). SAOU_DA, OU_15 and SU_LV get `procurement_frequency` `annual`. OU_15 is never tendered alone: it is attached to the main product in each zone (report p.38), recorded as two `coupled_with` links.
- **Pricing.** SU and SAOU_DA default to pay-as-clear (can be fixed per trade); OU_15 is a fixed price (statement p.21; deck p.13 "fixed premium price"). New code `fixed_price`.
- **Settlement.** Grace factor 5% and performance multiplier 3 for SU and SAOU_DA; 10% and 2 for OU_15 (statement p.6), as PARAMETER_VALUES for 2026/27 (new codes). The monthly performance percentage on SAOU_DA availability payments has no stated value and is not stored (R-143).
- **Eligibility and technical.** No contractual minimum capacity, so LV assets can take part (p.7): `min_capacity_mw` 0 on the three standard rows, generation and demand providers `yes`. Dispatch by API instruction (OU_15 real time, SAOU_DA day ahead).
- **Delivery windows.** OU_15 has three 8-hour windows covering 00:00 to 24:00 (stored as one window). SU has four 4-hour windows (night 00-04, morning 08-12, afternoon 12-16, evening 16-20), which one window cannot hold, so they are recorded in the MARKET_INFO note only; see Q10 and R-140.
- **Legacy products (MEC-0067, 0069, 0071).** Dynamic had 93.47 MW contracted in prior years and 0.02 MW in 2025/26 (report Table 1); several zone rows still name Secure with prior-year MW; Restore has only dashes. None is in the 2026/27 product list. The report says non-standard long-term legacy products "will cease in 2029" (p.37): a planned `closed` milestone on each (year precision).
- **Platform roles.** Market Gateway, Piclo and the Flexible Power Portal are confirmed by the statement (p.6); no change, 12 confirming citations on the existing role rows. Operator is National Grid DSO (NGED).
- **Volumes.** 2025/26 contracted MW per product (Dynamic, SAOU_DA, OU_15, SU) as `capacity_procured`; 2026/27 anticipated SU peak requirements as `target_capacity` (`forecast`).

## Questions for the human (each with a recommendation)
1. **Accept the drafts as a whole?** Recommend yes; all new rows are `proposed`.
2. **OU_15 direction.** The October 2025 deck lists OU as Demand Turn Down / Generation Turn Up (up) only; the April 2026 statement (p.18) adds the Responder service (customers raise demand before storms), procured through OU_15 (down). Recommend keep `both` (medium). Alternative: `optional/ou15_up/` (adds one warning).
3. **Restore, Secure and Dynamic status.** Dynamic and Secure stay `live` ("running under existing contracts") with status_as_of set; Restore stays `live` but status_as_of is left blank because no source shows a contract. Recommend leave as drafted and decide in R-141 after the Connected Data trades dataset. Alternative: `optional/restore_closed/` (`closed`, low confidence).
4. **Legacy 2029 cessation milestones** on MEC-0067, 0069, 0071 (medium: the report does not name the products). Recommend accept; drop MIL-000123..125 if you want only named products.
5. **SU week-ahead closed and DTU/GTD sub-markets added.** Recommend accept. FlexUp (23 DTU zones, 52 GWh) is described in SUB-000151's note, not a separate row, because no FMR-PD code is given (R-141).
6. **SU dispatch fields.** Default SU is utilised on acceptance with no instruction (optional API instruction 15 minutes ahead), so `dispatcher` and `dispatch_method` are blank for MEC-0072. Recommend leave blank.
7. **New lookup codes** `fixed_price`, `multiplier`, `utilisation_grace_factor`, `performance_multiplier`, all citing SRC-0011. Recommend accept. The grace factor wording follows the statement; the Flexibility Market Rule on verification and settlement was not read (R-143), so the definitions may be refined.
8. **`coupled_with` for the OU_15 attachment.** Its definition is "cleared jointly across a border or between platforms", so it is a loose fit. Recommend accept for now; if you want a precise type, add `procured_with` (structure, via the main session).
9. **`min_capacity_mw` = 0** for "no contractual minimum". Recommend accept (0 with a note); alternative is to leave blank and keep the note only.
10. **Delivery windows (structure).** Recommend a new `delivery_window` table (R-140) rather than overloading MARKET_INFO. Until then the SU windows are in notes. Optional `optional/su_trading_period/` sets SU trading period 240 minutes (low confidence: the source does not say a trade is one block). Optional `optional/su_da_contract_length/` sets SUB-000025 band `le_day` and max P1D (low). Recommend neither.
11. **Contract lengths** of the DSO sub-markets stay blank: neither NGED nor FMR-PD (read in full) states a band, and the Elexon catalogue is Power BI only (R-014). Recommend leave blank; the lead time and frequency carry what is sourced.

## Gaps and leads (not stored)
- SU_SPP, SU_SEP and Sustain: listed with volumes in the report, defined in no document read (R-141). Sustain is an ENA product (SRC-0029; the Nov 2022 NGED document describes it as a scheduled "drop to" service with two fixed four-hour windows on weekdays in target seasons; not used).
- Directions of Dynamic, Secure, Restore remain `both` without a source; the ENA product report (SRC-0028/0029) returned 403 earlier; added to manual_sources README (Dec 2024 rationalisation report).
- SU_LV: the 2026/27 statement lists only HV zones and the Flexibility Map is HV only, so 2026/27 LV SU is unconfirmed (status kept `live`, low-confidence citation).
- The statement's pre-fault/post-fault table (Table 2) and per-zone volumes are not stored (R-142).
- NGED website and Guidance Document were not found; FMR-SMD band per sub-market needs the Elexon catalogue (R-014).

## Confidence and caveats
Statement and report text were read from the PDFs; Table 3 (p.14) and the deck tables (p.11-14) were checked as images where the text extraction was garbled. The April 2025 statement is cited through a National Grid download link (`reciteme/697312`) whose canonical URL is unknown. Reuse terms for NGED documents are not checked (R-019 wording used). Page numbers are PDF pages.

## Applied
Applied 2026-12-15 (tag `r068`; backup `research/backups/2026-12-15-pre-r068/`) from the main drafts in `research/drafts/R-068/`; no optional folder used. All questions decided by the main session per the recommendations above (autonomous build mode); listed in `research/review_queue.md`. Validator 0 errors, 11 warnings.

