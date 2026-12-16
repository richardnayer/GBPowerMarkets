# DSO details for UK Power Networks (MEC-0110..0111)
**Backlog item:** R-073
**Status:** pending review
**Date:** 2026-12-15

## Summary
Cited and extended the two live UKPN family rows (MEC-0110 SAOU, MEC-0111 SU) and their three sub-markets (SUB-000063 SAOU long-term, SUB-000064 SU day ahead, SUB-000065 LTSU; MEC-0112 is deprecated and untouched). The base source is the March 2026 Procurement Statement (SRC-0016, 25 PDF pages, read in full from the Ofgem ZIP, with Appendix C and the timetable checked as page images). Two new UKPN primary sources add the rules the statement lacks: the Participation Guidance v1.2, May 2025, Tender Round 12 (SRC-0800) and the day-ahead launch webinar slides of 27 March 2024 (SRC-0801). All three read as full text. `CSV/` is untouched. Drafts: `research/drafts/R-073/` (builder `build_r073.py`; options in `optional/<option>/`, each applied on top of the main drafts). Page numbers are PDF pages (statement: document page + 2).

Dry run: `python scripts/apply_research.py --item R-073 --tag r073 --proposal research/proposals/2026-12-15-R-073-ukpn-dso-details.md --drafts research/drafts/R-073 --dry-run` gives **validator 0 errors, 12 warnings (all existing, none new)**. Options `mec0110_direction_up` and `example_service_window` dry-run on top of the main drafts with 0 errors and no new warnings; `tr_round_milestones` gives 0 errors and 6 new X25 "planned date has passed" warnings.

| New or changed | Count |
|---|---|
| SOURCES | 2 (SRC-0800, SRC-0801) |
| CITATIONS | 106 (CIT-007000..007105; optional CIT-007450..007459) |
| SUB_MARKET edits | 18 on 3 existing rows (no new rows) |
| MARKET_INFO edits | 13 (2 rows) |
| TECHNICAL edits | 10 (2 rows) |
| MECHANISM edits | 2 (`status_as_of`) |
| ELIGIBILITY | 6 (ELG-000600..605) |
| PARAMETER_VALUES | 5 (PAR-000800..804) |
| MILESTONE | 2 (MIL-000270..271) |
| MECHANISM_RELATIONSHIP | 1 (REL-0260) |
| New lookup codes | LK_MARKET_OBJECTIVE `minimise_procurement_cost`; LK_PARAMETER `fixed_price` |
| Organisations, roles | none (existing role rows MOR-000240..243 re-cited as confirmed) |

## What the sources say (and what changed)
- **Products (statement p.6).** Three: long-term Scheduled Utilisation (LTSU), Scheduled Availability and Operational Utilisation with day-ahead utilisation (SAOU, long-term tender) and day-ahead Scheduled Utilisation (SU). No new products for 2026/27. They map to SUB-000065, SUB-000063 and SUB-000064; the sub-markets get `external_code` LTSU, SAOU, SU. Appendix C confirms the FMR-PD parameters (utilisation only for SU, availability fixed at trade for SAOU, no response time), so the stored `not_applicable` response times are confirmed.
- **Two tenders a year, daily day-ahead auctions.** Long-term tenders launch in April and October (TR14 April 2026, TR15 October 2026), so SUB-000063 and 000065 get `procurement_frequency` `seasonal`; the day-ahead auction is daily with a one-day lead time (SUB-000064: `daily`, P1D, band `le_day`, max P1D, medium).
- **Directions.** The long-term tenders cover demand reduction and generation turn-up; from 2026/27 the day-ahead SU auctions also cover demand turn-up and generation turn-down (p.3). Sub-markets: SAOU and LTSU `up`, day-ahead SU `both`; both families stay `both` (cited). Option `mec0110_direction_up` makes MEC-0110 `up` (the guidance also allows generation-constrained zones, so I recommend against).
- **Day-ahead timings and pricing.** Requirements by 10:00, offers per portfolio per half-hourly period until 12:00 gate closure, awards by 13:30 the day before (guidance p.13-14; webinar slide 12; statement p.13 confirms 10:00 and 13:30 only). Stored on MEC-0111: `gate_closure_offset_days` -1, `gate_closure_time` 12:00 (medium), trading period 30 minutes (medium), `pricing_rule` `pay_as_bid` (medium: the day-ahead competitions are labelled "pay-as-bid"; LV long-term contracts are fixed price, see below). Long-term offers: no pricing rule is stated, so MEC-0110's `pricing_rule` stays blank.
- **Clearing.** The statement and guidance say both auctions minimise the cost of meeting the required capacity and reject offers above the maximum price; the day-ahead market is co-optimised with the long-term availability contracts. Filled `market_structure` `single_buyer`, `co_optimised` `yes`, new `market_objective` `minimise_procurement_cost`, and a `co_optimised_with` relationship MEC-0110 to MEC-0111 (REL-0260). No clearing algorithm is named (published "Market Clearing Logic" not read, R-169).
- **Prices.** LV constraints: UKPN sets a fixed price, currently around GBP 70/kW/year (p.14), stored as `fixed_price` on SUB-000065 (medium, approximate). Site-specific ceiling prices are not stored. Grace factor 5 percent and a multiplier of 3 apply to SAOU availability payments (monthly performance factor, guidance p.18) and LTSU utilisation payments (p.19); the guidance writes "3% Penalisation Multiplier" and its curves fall to zero near 62 percent delivered, which matches 3 (medium). Day-ahead SU has no performance factor.
- **Technical.** Minimum 10 kW per portfolio per zone (`min_capacity_mw` 0.01, as for Northern Powergrid) and 30 minutes run time (`delivery_duration_minutes` 30, a minimum). Dispatched by UKPN DSO Operations by email or API instruction (`dispatcher` operator, `dispatch_method` operator_instruction, medium). Baselines and Appendix C parameters in notes.
- **Eligibility.** Generation, demand and storage providers `yes` on each family (guidance p.6: a DER can be a generator, storage or demand asset). Conditions: pre-qualification, connection voltage, 10 kW and 30 minutes, planned or speculative capacity capped at the higher of 1 MW per provider per tender or three times operational capacity (since TR12; day-ahead takes operational assets only).
- **Milestones.** Day-ahead auctions began April 2024 (month, medium); LTSU introduced October 2024 (Tender Round 11) to replace Peak Reduction (guidance p.3).
- **Discrepancy flagged.** The existing availability unit on MEC-0110 is GBP/MW/h (FMR-PD; guidance Table 1 agrees). Appendix C of the statement shows GBP/MWh. I kept GBP/MW/h, with a low-confidence contradicting citation and a note.
- **Platform roles.** EPEX SPOT Localflex (market platform) and UKPN (operator) confirmed by citations on MOR-000240..243, no change. Localflex also computes settlement from metered data, but payment flows from UKPN directly, so no settlement-agent role is drafted.

## Questions for the human (each with a recommendation)
1. **Accept the drafts as a whole?** Recommend yes; all new values are `proposed`.
2. **Day-ahead gate closure 12:00 and pay-as-bid on MEC-0111.** Sourced from UKPN's May 2025 guidance and March 2024 webinar, not re-stated in the March 2026 statement (the statement says day-ahead timings were aligned with NESO and NGED). Recommend accept at medium and recheck in R-169. Alternative: delete the `gate_closure_*`, `pricing_rule` rows from `MARKET_INFO_edits.csv` before applying.
3. **MEC-0111 pricing mixes pay-as-bid (day ahead) with a fixed LV price (long term).** The family row has one `pricing_rule`. Recommend keep `pay_as_bid` with the note; a sub-market level pricing rule would be a structure change (not proposed).
4. **New lookup codes** `minimise_procurement_cost` (LK_MARKET_OBJECTIVE) and `fixed_price` (LK_PARAMETER), both citing SRC-0016. Recommend accept. `fixed_price` is also a LK_PRICING_RULE code; the two lookups are separate.
5. **Sub-market directions.** SUB-000063 and 000065 `up`, SUB-000064 `both`, as the 2026/27 scope. Recommend accept; MEC-0110 stays `both` (option `mec0110_direction_up` otherwise).
6. **`le_day` band and max P1D on SUB-000064 (medium).** Offers are per half-hourly period for next-day delivery. Recommend accept. Long-term contract lengths stay blank: the statement says only "multi-year" while TR14 runs to Winter 2027/28 and the worked example shows one-winter rows.
7. **TR14 and TR15 planned milestones** (8 rows, `date_status` planned) are in `optional/tr_round_milestones/` because most planned dates have passed and add 6 X25 warnings. Recommend leave out and let R-168 add `actual` rows.
8. **Appendix B example service window (07:00-20:30)** is in `optional/example_service_window/` (DWN-000100), because it belongs to one worked example, not a standard window. Recommend do not apply.
9. **`min_capacity_mw` 0.01 and `delivery_duration_minutes` 30** are minimum bid values (10 kW, 30 minutes), not asset limits. Recommend accept (same treatment as NPg).
10. **Grace factor 5 percent and multiplier 3** on SAOU availability and LTSU utilisation. Recommend accept; the settlement agreement itself was not read (R-169).

## Gaps and leads (not stored)
- The ad hoc planned-outage tenders, the voltage-management SU trial, UKPN MW Dispatch and the replaced Peak Reduction product have no row: R-170.
- Current Participation Guidance, standard agreement and Market Clearing Logic (day-ahead timings now, long-term pricing rule, named algorithm): R-169.
- TR13 zones (19 sites, Appendix A) and TR14/TR15 actual dates and results; no LK_ZONE rows exist: R-168.
- UKPN-wide dispatch volumes, 500 MW available, 11 GWh via day ahead: not tied to one mechanism key: R-171.
- The statement's heading `Detailed information on these products is available through the Market Facilitator's market catalogue` points to the Elexon catalogue (R-014, Power BI only).
- A UKPN news page on the day-ahead launch returned 403, so the launch month rests on the statement's "since April 2024" and the webinar timeline.
- The guidance is about 38 MB; the fetch needed retries, and the file is not stored in the repository.

## Confidence and caveats
Statement and guidance text read from the PDFs; Appendix C, Table 2 (timetable) and guidance Figure 5 were checked as images. Reuse terms of UKPN documents are not checked (R-019 wording). The SRC-0016 URL is the Ofgem ZIP; the UKPN statement is the member "Flexibility Services Procurement Statement 2026 v1.0.pdf" (no direct UKPN URL found).

## Applied
Applied 2026-12-16 (tag `r073`; backup `research/backups/2026-12-16-pre-r073/`) from the main drafts; no optional folder used. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`.
