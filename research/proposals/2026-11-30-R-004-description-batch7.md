# R-004 batch 7: DESCRIPTION summaries for the DSO flexibility families
**Backlog item:** R-004 (batch 7)
**Status:** pending review
**Date:** 2026-11-30

## Summary
Drafts 11 `proposed` DESCRIPTION rows, one per non-deprecated DSO family in MEC-0067..0090: MEC-0067, 0069, 0071 (NGED legacy Dynamic, Restore, Secure), MEC-0068 (NGED OU-15), MEC-0070 (NGED SA OU-DA), MEC-0072 (NGED SU), MEC-0075 (NPg SU), MEC-0077 (NPg SA OU-WA), MEC-0080 (NPg FlexAdvance), MEC-0082 (NPg SA OU-15) and MEC-0089 (SPEN OU-15). Skipped: the 13 deprecated rows (0073, 0074, 0076, 0078, 0079, 0081, 0083, 0084, 0085, 0086, 0087, 0088, 0090). None of the 11 had a DESCRIPTION row. Also 24 CITATIONS rows. No new SOURCES or MILESTONE rows: every source was already in SOURCES, and `LK_MILESTONE_TYPE` has no type for a rule change or a product change. `CSV/` is not changed; no status or value edits.

Each summary is one paragraph in my own words, tied to its FMR-PD product (SRC-0026 Table 3, read from https://rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions, v4.2) and to the DNO's own April 2026 procurement statement. The legacy NGED families and FlexAdvance are described only from NGED's, NPg's and the ENA's documents. No summary says a family is live; plans in the statements are in the future tense ("plans to tender") and dated.

Drafts: `research/drafts/R-004/batch7/` (`DESCRIPTION.csv`, `CITATIONS.csv`, generator `build_batch7.py`).

IDs used: CIT-001350..CIT-001373. Unused of the reserved ranges: SRC-0257..0279, CIT-001374..001429, MIL-000046..000053. No new R-numbers (R-106 and R-107 unused).

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0067 | summary_paragraph | no row | ENA Dynamic definition; NGED 2025/26 report shows 93.47 MW prior-year, 0.02 MW in year; not in 2026/27 list | SRC-0029, SRC-0043, SRC-0011 |
| DESCRIPTION | MEC-0069 | summary_paragraph | no row | ENA Restore definition; no volume in NGED report; not in 2026/27 list | SRC-0029, SRC-0043, SRC-0011 |
| DESCRIPTION | MEC-0071 | summary_paragraph | no row | ENA Secure definition; no volume in Table 1; not in 2026/27 list | SRC-0029, SRC-0043, SRC-0011 |
| DESCRIPTION | MEC-0068 | summary_paragraph | no row | OU_15: utilisation only, restoration after rare faults, fixed price, 10% grace, multiplier 2 | SRC-0011, SRC-0026 |
| DESCRIPTION | MEC-0070 | summary_paragraph | no row | SAOU_DA: availability and utilisation, annual long-term procurement, day-ahead instruction, 5% grace, multiplier 3, JUC | SRC-0011, SRC-0026 |
| DESCRIPTION | MEC-0072 | summary_paragraph | no row | SU: fixed delivery periods, utilisation only, day-ahead short-term tender, pay-as-clear | SRC-0011, SRC-0026 |
| DESCRIPTION | MEC-0075 | summary_paragraph | no row | SU for LV reinforcement optimisation, Sub-markets 1 and 2, 13 substations, Piclo Flex | SRC-0012, SRC-0026 |
| DESCRIPTION | MEC-0077 | summary_paragraph | no row | SAOU_WA for HV primary-network reinforcement, Sub-markets 3 to 5, FlexAdvance alongside (6 and 7), FLX CP003 | SRC-0012, SRC-0026 |
| DESCRIPTION | MEC-0080 | summary_paragraph | no row | FlexAdvance: 80% up front and 20% at utilisation, clawback, Empower Flex origin, monthly tenders July 2026 to March 2027, derogation | SRC-0012 |
| DESCRIPTION | MEC-0082 | summary_paragraph | no row | SAOU_15 for planned outages, Sub-market 8, April 2026 tender up to 27 MW at six locations, telephone dispatch | SRC-0012, SRC-0026 |
| DESCRIPTION | MEC-0089 | summary_paragraph | no row | SPEN OU as described; only SU and OU + SA listed for 2026/27; ElectronConnect; response time not stated by SPEN | SRC-0013, SRC-0026 |
| CITATIONS | CIT-001350..001373 | new | none | 24 `description` rows | as above |

Reused (not duplicated): SRC-0011 (NGED statement), SRC-0012 (NPg statement), SRC-0013 (SPEN statement), SRC-0026 (FMR-PD), SRC-0029 (ENA products review), SRC-0043 (NGED procurement report 2025/26).

## Sample summaries
- **MEC-0080 (NPg FlexAdvance):** "FlexAdvance is Northern Powergrid's own variant of the standard Scheduled Utilisation product, designed to bring forward new flexible capacity: requirements are set at the point of the trade award and payment is for utilisation only, but NPg pays 80% of the forecast flexibility value up front, when the assets are built, and the remaining 20% at utilisation, with a reconciliation that claws back payment for under-delivery. ... Its April 2026 statement plans monthly tenders from July 2026 to March 2027 ... The statement makes procurement subject to approval of a derogation from the Flexibility Market Rules on standard products."
- **MEC-0070 (NGED SA OU-DA):** "NGED's Scheduled Availability + Operational Utilisation, day ahead product (SAOU_DA) pays for availability (GBP/MW/h) and for utilisation (GBP/MWh) ... NGED buys the availability in its annual long-term procurement, which it plans to open in September 2026 ... Utilisation is decided closer to real time and instructed through the API the day before, and under-delivery below a 5% grace factor is clawed back with a multiplier of 3 ..."

## Contradictions and gaps in existing data (not changed; for R-068..R-070)
1. **NGED legacy families (MEC-0067, 0069, 0071) are `live` but the 2026/27 statement does not list them.** SRC-0011 (PDF p.6) lists SU, SAOU_DA and OU_15 only. The 2025/26 report (SRC-0043, Table 1, PDF p.6) shows Dynamic with 93.47 MW contracted in prior years and 0.02 MW in the year, and Restore and Secure with no volume; its zone table (Table 3) still names Secure and Dynamic in some HV zones with 0.00 MW contracted. Status is for R-068.
2. **NGED SU sub-markets.** SRC-0011 (PDF p.15) says the short-term market "has transitioned from Week-ahead tender to Day-ahead tender" under SU. SUB-000026 is `SU_HV (Week Ahead)` and `live`; the statement does not name a week-ahead SU tender for 2026/27. SUB-000027 (`SU_LV`) is not named either; the statement's zone tables show HV zones and the report lists its zones by voltage. Check in R-068.
3. **NPg direction.** SRC-0012 Figure 2 (PDF p.16) shows DTD/GTU for all eight sub-markets, and the Tables 4, 6 and 7 give DTD/GTU as the response type (two outage sites are generation turn-up only). MECHANISM `direction` is `both` for MEC-0075, 0077, 0080 and 0082. R-069 should check.
4. **NPg sub-market numbering (SRC-0012 Figure 2, PDF p.16, an image read directly).** Eight sub-markets: 1 LV SU winter ahead; 2 LV SU month ahead; 3 HV SAOU WA winter+1 ahead; 4 HV SAOU WA winter ahead; 5 HV SAOU WA month ahead; 6 HV FlexAdvance winter+1 ahead; 7 HV FlexAdvance winter ahead; 8 HV SAOU 15 min, about 8 weeks ahead. Against SUB rows: SUB-000032 is labelled `2) ... HV SAOU-WA winter+1 ahead` under MEC-0077, but Sub-market 2 is LV SU month ahead (the R-008 hold note was right; it belongs under MEC-0075, with contract length Week < x <= Month, not blank). SUB-000040 and SUB-000041 (`9)` and `10)`) have no counterpart: NPg defines no Sub-markets 9 or 10 in 2026/27 (R-008 said the same). SUB-000029 (`All CMZs - SU Winter Ahead`), SUB-000030 (`HV - SU Winter Ahead +1`) and SUB-000036 (`HV - SAOU Month Ahead`) are older-document names and overlap Sub-markets 1, 3 and 5; NPg now uses SU only on LV zones. Contract-length bands match the figure for Sub-markets 1, 3, 4, 5, 6, 7 and 8 (SUB-000028, 033, 034, 035, 037, 038, 039).
5. **NPg MEC-0082 has no `dispatch_platform` role.** SRC-0012 (PDF p.10) says Piclo Flex runs dispatch and settlement except for outage-support services, whose dispatch is within the day by telephone. MOR rows for MEC-0075, 0077 and 0080 give Piclo as dispatch platform; MEC-0082 has only operator and market platform. This looks right, but the telephone dispatch is not recorded anywhere (a note or a `dispatch_method` check in R-069).
6. **FlexAdvance (MEC-0080) status.** The statement (April 2026) says procurement is "subject to approval of the requested derogation" and plans monthly tenders from July 2026. I read no source reporting the derogation approved or any tender held. `status` is `live`; R-069 or R-095 should check NPg's flexibility page for a tender notice. The `standard_variant` row (`npg_flexadvance`) is consistent with the statement.
7. **FLX CP003 date.** LK_DSO_PRODUCT_VARIANT defines `sa_ou_2`, `sa_ou_15` and `sa_ou_wa` as "added in June 2026 by FLX CP003". FMR-PD v4.2's amendment record (SRC-0026) shows the CP003 revision (v3.2) published 12 May 2026; NPg's statement expected the decision "by June 2026". The lookup definition (and R-015 notes) should say May 2026 unless a June decision report exists. The v4.2 page also shows an effective date of 31 March 2027, so the variants may not bind before then; I did not state an effective date in any summary.
8. **SPEN MEC-0089 (OU-15).** SRC-0013 (PDF p.7-8) lists only SU and "Operational Utilisation + Scheduled Availability" for 2026/27 (SPD 149 MW SU; SPM 223 MW SU and 100 MW in six locations under OU and SA) and gives no response time for OU. The family's `standard_variant` `ou_15` and the `week_to_month` and `day_to_week` bands on SUB-000042 and SUB-000043 come from older tender names (R-008) that I could not confirm in the 2026/27 statement. The summary says so. Status is doubtful (R-006 flagged the same); R-070.
9. **SRC-0029 not re-read.** The ENA products review (SRC-0029) returned HTTP 403 in this run (WebFetch and curl). The legacy definitions in the MEC-0067, 0069 and 0071 summaries rest on the quotations in the R-008 proposal (section 1c, which read SRC-0029 p.9) and on the LK_DSO_PRODUCT_VARIANT definitions, so those three citations are `medium`. NGED's own report confirms only that the products are legacy ENA products.
10. **SRC-0026 URL.** SOURCES holds the old `bscdocs.elexon.co.uk` URL; R-015 found it redirects to `rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions`, which is where I read v4.2. A URL update is a data edit for R-019 or the source-tidy item. Its `reuse_terms` remain "not checked".
11. **Existing payment and response values hold.** The MARKET_INFO and TECHNICAL rows from R-015 (payment structure and units, 15-minute and not-applicable response) match the DNO statements for MEC-0068, 0070, 0072, 0075, 0077, 0082 and 0089; the NGED statement's utilisation-only or availability and utilisation descriptions agree. FlexAdvance (MEC-0080) has no MARKET_INFO row by design (R-095); NPg states its payment is utilisation only with an upfront advance, which fits `availability_payment = no`.

## Confidence and caveats
- All DNO statements were read directly from the PDFs with `pdftotext` (NGED and NPg from their own sites; SPEN from the Ofgem ZIP, because the SPEN URL returns 403 to automated clients, as SRC-0013 already notes). NPg Figure 2 is an image and was read by viewing the page. FMR-PD was read from the HTML page, not the PDF.
- Page numbers are PDF page numbers.
- The summaries state two derived facts: that the three legacy NGED products are "not listed" in the 2026/27 statement (an absence from the product list on PDF p.6, not a statement of closure), and that SPEN does not state an OU response time. Neither is a status claim.
- Reuse terms: NGED, NPg and SPEN statements are marked "not checked" (R-019). Summaries are in my own words.

## Follow-up
- R-068 (NGED: 1, 2), R-069 (NPg: 3, 4, 5, 6, 7), R-070 (SPEN: 8). The NPg sub-market corrections (4) are the largest.
- R-095 (FlexAdvance and non-standard products): contradiction 6.
- R-019: SRC-0026 URL and reuse terms (10).

## Test
`python scripts/apply_research.py --item R-004 --tag r004-b7 --proposal research/proposals/2026-11-30-R-004-description-batch7.md --drafts research/drafts/R-004/batch7 --dry-run`
Result: all PASS; validator 0 errors, 12 warnings (none new); changes DESCRIPTION +11, CITATIONS +24, CHANGE_LOG +35.

## Applied

Approved 2026-12-14 as drafted; the contradictions with existing DSO rows go to the per-DNO runs (NGED R-068, NPg R-069, SPEN R-070). Applied with `scripts/apply_research.py` (backup `research/backups/2026-12-14-pre-r004-b7/`, CHANGE_LOG +35).
