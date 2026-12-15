# DSO details for SP Energy Networks (MEC-0089..0092)
**Backlog item:** R-070
**Status:** pending review
**Date:** 2026-12-15

## Summary
Cited and extended the three live SPEN family rows (MEC-0089 OU-15, MEC-0091 SA OU-DA, MEC-0092 SU; MEC-0090 is deprecated and untouched) from SPEN's April 2026 Procurement Statement (SRC-0013). The SPEN site returns 403, so the statement was re-read in full (21 PDF pages, text plus page images for the tender table, service-window table and the process diagram) from the Ofgem ZIP named in the SRC-0013 note. No new source rows, lookup codes, organisations or relationships were needed. The statement is thin on product detail (no response times, no performance or grace rules, no gate-closure time), so most new content is pricing, market structure, process timing, requirements, eligibility and honest flags on existing values the statement does not support. `CSV/` is untouched. Drafts: `research/drafts/R-070/` (builder `build_r070.py`; options in `optional/<option>/`, each applied on top of the main drafts). Page numbers are PDF pages (two document pages per PDF page).

Dry run: `python scripts/apply_research.py --item R-070 --tag r070 --proposal research/proposals/2026-12-15-R-070-spen-dso-details.md --drafts research/drafts/R-070 --dry-run` gives **validator 0 errors, 10 warnings (all existing, none new)**. Each option folder was dry-run on top of the main drafts: 0 errors (`blank_unsupported_bands` adds one warning).

| New or changed | Count |
|---|---|
| CITATIONS | 58 (CIT-005000..005057; optional CIT-005450..005457) |
| MARKET_INFO edits | 9 (3 rows: market_structure, pricing_rule, notes) |
| TECHNICAL edits | 10 (3 rows) |
| SUB_MARKET edits | 9 on 5 existing rows (no new rows in the main drafts) |
| MECHANISM edits | 2 (`status_as_of`) |
| ELIGIBILITY | 6 (ELG-000400..405) |
| PARAMETER_VALUES | 3 (PAR-000400..402) |
| MILESTONE | 1 (MIL-000180) |
| SOURCES, relationships, organisations, roles, lookups | none (existing role rows MOR-000177..179, 183..188 re-cited as confirmed) |

## What the statement says (and what changed)
- **Products.** Only two product types for 2026/27: Scheduled Utilisation (utilisation payment only, "procured month ahead and day ahead") and Operational Utilisation + Scheduled Availability ("procured day ahead, weekly and month ahead"), PDF p.7-8. The 2026/27 requirement (p.7): SU 149 MW at 42 locations in SP Distribution and 223 MW at 40 in SP Manweb; OU + Scheduled Availability 100 MW at 6 locations in SP Manweb only. Stored as three `target_capacity` values (forecast, 2026/27). MEC-0091 and MEC-0092 get `status_as_of`.
- **Operational Utilisation alone (MEC-0089) is not in the 2026/27 list.** The statement defines OU (p.8: agreed nearer real time, used where funding allows no availability payment, e.g. customer interruptions) and says operational flexibility for outages is bought bilaterally (p.11), but names no OU product, volume or response time. `status` stays `live` (unchanged) with no `status_as_of` and a low-confidence context citation; Q2.
- **Pricing and structure.** SPEN is the single buyer; "best price, pay as bid", no fixed prices for any service, ceiling price per location (p.8, p.12). Filled `market_structure` `single_buyer` and `pricing_rule` `pay_as_bid` on all three rows (MEC-0089 at medium: the sentence is general).
- **Month-ahead cycle** (diagram, p.10, checked as an image): requirements on the 1st, trade window opens on the 15th, trades accepted or rejected on the 22nd, award letter 30th-31st, dispatch from the 1st of the next month, settlement within 30 days. The close of the trade window is not given, so no gate closure is stored (R-131). Service windows are one calendar month (p.8 table, 12 windows April 2026 to April 2027); bids must cover whole windows but a tender can span several (p.12). Recorded in notes, and SUB-000045 (SU month ahead) gets `procurement_frequency` `monthly` and `min_contract_length` P1M (band `week_to_month` is consistent: one month is the band's upper limit). It is renamed "Scheduled Utilisation (SU), month ahead". Launch of the month-ahead model, June 2024 (p.4, p.10), is a milestone on SUB-000045 (medium: the first round's products are not stated).
- **Technical.** The month-ahead design cut the minimum threshold from 0.5 MW to 0 MW (p.4), stored as `min_capacity_mw` 0 (as for NGED). OU and OU + Scheduled Availability are dispatched by the operator against measured network conditions (p.8), so `dispatcher` `operator`, `dispatch_method` `operator_instruction` (medium); SU has a pre-agreed delivery time so both stay blank, as for NGED SU.
- **Eligibility.** Generation and demand providers `yes` on each family (medium: from the 0 MW threshold for generators and aggregators, I&C and local-authority targeting, StormFlex and DTU trials), with the conditions that assets be operational, DPS-prequalified and under the Flexibility Services Agreement (p.10-11).
- **Platforms.** ElectronConnect from April 2026, Piclo contract ended end of Q1 2026 (p.10): existing role rows confirmed by nine citations, no change. The operator on the roles is SPEN (ORG-0017).
- **Existing sub-market bands the statement does not support.** SUB-000042/043 (OU-15, bands week_to_month and day_to_week), SUB-000044 (SA OU-DA, `le_day`, name "Day Ahead") and SUB-000046 (SU `month_to_year`) come from older tender names. The statement describes only one-month service windows and says SPEN replaced 18-month to 5-year windows (p.8); day-ahead and weekly procurement are named but not described, and SPEN says it is still reviewing whether day ahead would help (p.10). Main drafts add explanatory notes and low-confidence contradicting or context citations, and leave the values; Q5 has the options. SUB-000045's SU "day ahead" and SA OU-DA "weekly" are likewise not added as sub-markets.

## Questions for the human (each with a recommendation)
1. **Accept the drafts as a whole?** Recommend yes; all new values are `proposed`.
2. **MEC-0089 (OU-15) status.** Not in the 2026/27 product list; no source says it ended and operational flexibility may still use OU. Recommend leave `live`, no `status_as_of`, revisit in R-153 (the bilateral operational flexibility and StormFlex rows). The family name still says "15 min" though SPEN gives no response time; recommend keep (the FMR-PD OU-15 mapping is documented in the description).
3. **B6 boundary day-ahead DTU product (missing row).** SPEN is developing a day-ahead Demand Turn-Up service around B6 (p.4, p.19): a February 2026 trial succeeded and rollout is planned in 2026/27, with the exact date and FMR-PD variant not stated. I have no MEC ID range, so no mechanism row is drafted. Recommend: create a new family row in a follow-up (R-152) once the variant is known. Stop-gap if you want the fact in the database now: `optional/b6_dtu_sub_market/` adds SUB-000300 under MEC-0092 (SU) as a `planned` down-direction sub-market (the variant is unconfirmed, so I do not recommend it).
4. **`min_capacity_mw` 0 and operator dispatch fields.** Recommend accept (same treatment as NGED). Alternative: leave blank.
5. **Unsupported legacy bands (SUB-000042, 043, 044, 046).** Recommend leave the values with the new notes (their origin is the old tender-name mapping and may reflect an FMR-SMD band I could not check). Alternatives: `optional/blank_unsupported_bands/` blanks all four (standing preference; adds one warning), and `optional/su_longterm_closed/` sets SUB-000046 `closed` (medium: long-term tenders replaced by month-ahead in 2024, legacy contracts still run).
6. **Requirement MW as `forecast`.** The 2026/27 requirement table is a plan that SPEN says is updated on its Open Data Portal, so `forecast` follows R-068. Recommend accept.
7. **`pay_as_bid` on MEC-0089.** The statement says it for all services (medium). Recommend accept.
8. **No `launched` milestone for MEC-0091.** The month-ahead launch (June 2024) is recorded only on SU, since the first-round products are not stated. Recommend accept.

## Gaps and leads (not stored)
- No response times, performance or grace factors, baseline method, payment penalties, delivery durations or gate-closure time are in the statement. They sit in SPEN's ITT letter and Participation Guidance (SPEN site returns 403; added to `research/manual_sources/README.md`) and in ElectronConnect guidance: R-154.
- StormFlex and bilateral operational flexibility (53 MW for planned maintenance; 144.4 MW reserve for Storm Amy, 201 MW over the 2025 festive period) are products with no row: R-153.
- Legacy long-term contracts: accepted bids 55, 109, 147, 199 and 221 MW against contracted 22, 52, 92, 160 and 172 MW for 2023/24 to 2027/28 (p.7), and month-ahead 185 MW (3.15 GWh) contracted in 2025/26 with 100 percent dispatched. These cover all products and both licence areas, so no mechanism is a clean key; not stored (R-155 with the Open Data Portal data).
- SPEN also defines "Operational Utilisation + Variable Availability" (p.8) but does not procure it in 2026/27; no row is added (a separate SSEN family exists).
- The Ofgem ZIP copy's file name ("...v8.pdf") differs slightly from the SPEN URL in SRC-0013 ("...v8_003.pdf"); the content read matches the earlier R-004 readings. A web search snippet quotes a trade window opening on the "22nd" in an SP Electricity North West document; SPEN's own statement says the 15th and the 22nd for acceptance, which is what is used.
- The two SPEN licensees (SP Distribution, SP Manweb) are not modelled as separate roles; requirements are split by licence area only in the PARAMETER_VALUES qualifiers.

## Confidence and caveats
Statement text was read from the extracted PDF and the page images for p.7, p.8 and p.10. Reuse terms of SPEN documents are not checked (R-019 wording on SRC-0013).

## Applied
Applied 2026-12-15 (tag `r070`; backup `research/backups/2026-12-15-pre-r070/`) from the main drafts; no optional folder used. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`. Validator 0 errors, 10 warnings.
