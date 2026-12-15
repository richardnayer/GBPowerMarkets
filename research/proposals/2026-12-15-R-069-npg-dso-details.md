# DSO details for Northern Powergrid (MEC-0075..0082)
**Backlog item:** R-069
**Status:** pending review
**Date:** 2026-12-15

## Summary
Cited and extended the four live Northern Powergrid (NPg) rows (SU, SA OU-WA, FlexAdvance, SA OU-15) from NPg's own documents: the April 2026 Procurement Statement (SRC-0012, read in full from the PDF, Update B), the June 2026 planned-outage invitation to tender NPg26308 (new SRC-0550) and the 2025/26 statement (new SRC-0551). FMR-PD v4.2 (local copy, SRC-0026) needed no change: the FMR-PD payment and response values are already in from R-015. Drafts are in `research/drafts/R-069/` (builder `build_r069.py`; options in `optional/<option>/`). `CSV/` is untouched.

Dry run: `python scripts/apply_research.py --item R-069 --tag r069 --proposal research/proposals/2026-12-15-R-069-npg-dso-details.md --drafts research/drafts/R-069 --dry-run` gives **validator 0 errors, 12 warnings (10 existing, 2 new: X25 "planned date has passed" on MIL-000160 and MIL-000161, see Q9)**. Each option was merged into the main drafts and dry-run: 0 errors, no new warnings. Option edit files use the current `CSV/` value as `old_value` (so `record_status` `draft`), which works when the option is merged into the main folder before applying.

| New or changed | Count |
|---|---|
| SOURCES | 2 (SRC-0550, SRC-0551) |
| CITATIONS | 136 (CIT-004500..004635; optional CIT-004900, 004901, 004910..004915) |
| SUB_MARKET edits | 43 edits on 14 rows (no new rows) |
| MARKET_INFO | 6 edits on 3 rows, +1 row (MEC-0080) |
| TECHNICAL | 10 edits on 3 rows, +1 row (MEC-0080) |
| MECHANISM edits | 7 (4 `direction`, 3 `status_as_of`) |
| ELIGIBILITY | 12 (ELG-000350..361) |
| PARAMETER_VALUES | 15 (PAR-000350..364) |
| MILESTONE | 2 (MIL-000160, 161) |
| MECHANISM_RELATIONSHIP | 2 (REL-0160, REL-0161) |
| MECHANISM_ORG_ROLE | none new (confirming citations on 9 existing role rows) |
| New lookup codes | LK_PARAMETER `upfront_payment_share`, `fixed_availability_price`, `anticipated_dispatch_rate` |

## What the sources say (and what changed)
- **The eight sub-markets.** Figure 2 (PDF p.16) lists Sub-markets 1 to 8 for 2026/27: 1 LV SU winter ahead; 2 LV SU month ahead; 3 HV SAOU_WA winter+1 ahead; 4 HV SAOU_WA winter ahead; 5 HV SAOU_WA month ahead; 6 FlexAdvance winter+1 ahead; 7 FlexAdvance winter ahead; 8 HV SAOU_15 for planned outages about 8 weeks ahead. All are DTD/GTU. Mapping to rows: 1 = SUB-000028, 2 = SUB-000032, 3 = SUB-000033, 4 = SUB-000034, 5 = SUB-000035, 6 = SUB-000037, 7 = SUB-000038, 8 = SUB-000039.
- **Sub-market 2 was in the wrong family.** SUB-000032 sat under MEC-0077 (labelled as a copy of Sub-market 3). Figure 2 and Table 6 show Sub-market 2 is LV SU month ahead, so the draft moves it to MEC-0075, renames it and sets its band. The validator (X20) requires `legacy_mechanism_id` to point at a row merged into the family (MEC-0076 was merged into MEC-0077), so the draft clears `legacy_mechanism_id`; the lineage is in the notes and the change log (Q3).
- **Contract-length bands.** Figure 2 gives NPg's own "auction contract length" for each sub-market: Month to Year for 1, 3, 4, 6, 7; Week to Month for 2, 5, 8. These match the bands already stored for 3, 4, 5, 6, 7, 8 and 1; the draft adds only Sub-market 2 and cites all eight. Actual min and max lengths are not stated and stay blank.
- **Direction.** Every requirement table (4, 5, 6, 7) and Figure 2 say DTD/GTU (two outage sites generation turn-up only), so the four family rows go from `both` to `up` and each sub-market is `up` (Q2). The `both` values were never sourced (R-004 batch 7 lead).
- **Timetable (Table 9, Table 10, p.21).** One July long-term tender (Sub-markets 1, 3, 4); monthly month-ahead tenders October to February for delivery November to March (Sub-markets 2, 5); FlexAdvance tenders each month July 2026 to March 2027 (Sub-markets 6, 7); outage tenders ad hoc (April 2026 plus at least one more). Stored as `procurement_frequency` annual, monthly, monthly, ad_hoc, and lead time P1M (Sub-markets 2, 5: NPg's "procuring month ahead" label) and P56D (Sub-market 8: "approx. 8 weeks ahead"; the validator rejects `P8W`). Indicative cycle (ITT on the 1st, bids close the 12th, awards the 19th) is in the SU note.
- **FlexAdvance (MEC-0080).** An SU variant: utilisation-only payment, 80 percent of forecast value paid up front when assets are built, 20 percent at utilisation, clawback on under-delivery (p.9). New MARKET_INFO row (no availability payment, GBP/MWh) and TECHNICAL row; new parameter `upfront_payment_share` = 80 percent; `variant_of` MEC-0075 (REL-0160); `coupled_with` SAOU_WA (REL-0161, because each HV zone is tendered through both in parallel with SAOU_WA bids accepted first, p.29). Procurement depends on a derogation from the Flexibility Market Rules (p.3); no source says it was approved (Q5).
- **Pricing and payment mechanics (p.18, p.31).** SU and FlexAdvance have a published guide price (the maximum utilisation price, budget over forecast MWh). SAOU has free availability and utilisation bids, a maximum effective price ceiling, and bids ranked on effective price (a blend with the anticipated dispatch rate). The statement does not say whether awards are paid as bid or at a clearing price, so `pricing_rule` is left blank. These are in the MARKET_INFO notes.
- **Planned outages (MEC-0082).** Dispatch is within day by telephone (p.10), so no dispatch platform role (none added; context citation on MOR-000160). The ITT NPg26308 (June 2026, SRC-0550) gives a second outage tender: one 11 kV zone (Tanfield-Spennymoor), 29 June to 24 July 2026, up to 3 MW, fixed availability price GBP 38/MWh, maximum utilisation price GBP 2,000/MWh, anticipated dispatch rate 5.26 percent, a "probability based spend" of GBP 10,223.98, windows 11:00-13:30 (2 MW) and 16:30-19:30 (3 MW). Stored as parameter values scoped to SUB-000039 (Q8).
- **Eligibility.** Generation, demand and storage providers `yes` for all four families (the statement lists generation turn up, demand turn down or battery discharge). Conditions record Piclo DPS qualification, the rule that short-term tenders take only operational assets with a valid MPAN (p.29), and, for outages, no intermittent generation unless paired with a battery (ITT p.3) and generation-only at two sites (Table 7).
- **Technical.** `min_capacity_mw` 0.01 (the 10 kW minimum bid, p.19; per zone in the ITT) on all four; dispatcher `operator` and method `operator_instruction` for SAOU_WA (week-ahead instruction) and SAOU_15 (telephone). SU and FlexAdvance dispatch is fixed at contract, so those fields stay blank, as for NGED SU.
- **Volumes.** Anticipated 2026/27 requirements as `target_capacity` (`forecast`): LV 0.765 MW (13 substations); HV 11.006 MW (2026/27) and 17.378 MW (2027/28), stored on both SAOU_WA and FlexAdvance with a note that the two are the same requirement; signposted HV 38.810 MW (2028/29) and 53.790 MW (2029/30) on SAOU_WA only; outages 27.0 MW (2026/27) and 11.0 MW (2027/28).
- **Milestones.** Planned April 2026 outage tender (Sub-market 8) and planned July 2026 first FlexAdvance tender, both from the April statement; neither outcome was read (Q9).
- **Roles.** Operator and Piclo Flex market and dispatch roles confirmed by 9 citations; no change. The 2025/26 statement says dispatch and settlement then ran on a "Flexible Power platform" while NPg tendered for a new system, so the Piclo Flex dispatch role holds for 2026/27 only (context citation; role rows have no dates, lead R-150).
- **Descriptions.** The batch 7 paragraphs remain accurate; no change.

## Questions for the human (each with a recommendation)
1. **Accept the drafts as a whole?** Recommend yes; all new rows are `proposed`.
2. **Family `direction` both to `up`.** NPg's rows are NPg-specific and every NPg source shows DTD/GTU only. Recommend accept (high confidence on the 2026/27 scope). Alternative `optional/keep_direction_both/` restores `both` (sub-market `up` stays valid).
3. **Move SUB-000032 to MEC-0075 and clear `legacy_mechanism_id`.** Recommend accept. Without clearing, validator X20 fails. A structure alternative (a `legacy_mechanism_id` that can point at a row merged into any family) is not proposed because it affects one row.
4. **Overlapping catalogue-name rows (SUB-000029, 030, 031, 036) and the "9" and "10" rows (SUB-000040, 041).** Figure 2 lists eight sub-markets only. The main draft adds notes and leaves them `live`. Recommend that for now. `optional/deprecate_legacy_submarkets/` sets all six `deprecated` (low confidence: the match is by name only; the Elexon catalogue, R-014, would settle it). If you want to deprecate, apply it for SUB-000031 (almost the same name as Sub-market 2) and 040, 041 (no counterpart) at least.
5. **FlexAdvance status.** Left `live` with `status_as_of` blank because no source shows the derogation approved or a tender held. Recommend leave. Alternative `optional/flexadvance_planned/` sets `planned` (low confidence).
6. **`min_capacity_mw` 0.01** from the 10 kW minimum bid. Recommend accept. NGED used 0 for "no minimum"; here a minimum bid size is stated. Alternative: drop the four TECHNICAL min_capacity edits.
7. **New LK_PARAMETER codes** `upfront_payment_share` (cites SRC-0012), `fixed_availability_price` and `anticipated_dispatch_rate` (cite SRC-0550). Recommend accept.
8. **June 2026 tender values (SAOU_15, SUB-000039).** `price_cap` carries the maximum utilisation price and `budget` carries the table's "Probability Based Spend" (medium: the column is undefined). The availability price is GBP 38/MWh as printed, not GBP/MW/h. Recommend accept; drop PAR-000363 (`budget`) if you want only defined terms.
9. **Planned milestones in the past.** Two new X25 warnings (April and July 2026 are past; no outcome read). Recommend accept and let R-149 confirm them; alternatively drop MIL-000160 and MIL-000161.
10. **Frequencies and lead times** (Sub-markets 2 and 5 P1M, 8 P56D, frequency values). Recommend accept; they follow NPg's own labels and Table 9, with medium confidence on the lead times.
11. **`coupled_with` for the parallel SAOU_WA and FlexAdvance competitions** (same loose fit as R-068 Q8). Recommend accept; a `procured_with` type is a structure item if wanted.
12. **Delivery windows** (service windows per zone, and the June 2026 windows) are not stored; they need R-140.

## Gaps and leads (not stored)
- Outcomes workbook (`Distribution Flexibility Services Procurement Outcomes Report v11.xlsx` on NPg's flexibility page) lists every award since 2022 with product, capacity, MWh and prices; aggregation not done (R-148).
- Whether the FlexAdvance derogation was approved, whether FLX CP003 was decided, and what the July 2026 tenders were (R-149).
- NPg's Flexibility Services Agreement service terms (clause 5 payment, Annex 1 operations) and Guide for Flexibility Service Providers (R-150).
- 2025/26 statement tables, the Table 3 "expressions of interest" zones and the DNO per-zone volumes are not stored.
- The statement's Table 8 still lists VAOU as "not planned" unless FLX CP003 is rejected; no VAOU row exists for NPg.
- Figure 2 sub-market 1 appears under 2027/28 in Table 9 for LV SU; Table 6 and the text say LV tenders are for 2026/27 only, so only 2026/27 is stored.

## Confidence and caveats
The statement was read from the PDF text; Figure 2 and Table 9 were read as images and Table 5 (p.12) text was garbled, so its totals (38.810, 53.790) were taken from the printed total row and match the executive summary (39 and 54 MW). The June 2026 ITT table was checked as an image. Page numbers are PDF pages. Reuse terms of NPg documents are not checked (R-019 wording used). Statuses rest on April 2026 plans except Sub-market 8, which the June ITT shows running.

## Applied
Applied 2026-12-15 (tag `r069`; backup `research/backups/2026-12-15-pre-r069/`) from the main drafts; no optional folder used. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`. Validator 0 errors, 12 warnings (2 new X25 on MIL-000160/161, accepted).
