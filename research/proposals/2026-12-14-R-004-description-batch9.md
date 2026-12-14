# R-004 batch 9: DESCRIPTION summaries for the charges, levies and taxes MEC-0123..0137
**Backlog item:** R-004 (batch 9)
**Status:** pending review
**Date:** 2026-12-14

## Summary
Drafts 15 `proposed` DESCRIPTION rows, one per active charge, levy and tax row MEC-0123..0137 (none is deprecated and none had a DESCRIPTION row): TNUoS (0123), DUoS (0124), BSUoS (0125), BSC cost recovery (0126), CfD supplier obligation (0127), CfD operational costs levy (0128), Capacity Market supplier charge (0129), Capacity Market settlement costs levy (0130), Renewables Obligation (0131), FiT levelisation (0132), Nuclear RAB levy (0133), AAHEDC (0134), Climate Change Levy (0135), Carbon Price Support (0136), UK ETS (0137). Also:
- 47 CITATIONS rows (CIT-002500..002546): 46 for `description` / `summary_paragraph` and 1 for the new milestone.
- 5 new SOURCES rows (SRC-0330..0334, all primary).
- 16 PARAMETER_VALUES rows (PAR-000130..000145), none duplicating an existing row.
- 1 MILESTONE row (MIL-000060, planned removal of Carbon Price Support).
`CSV/` is not changed. No CHANGE_LOG rows written.

Each summary is 2 to 4 sentences in my own words. Plans are in the future tense; nothing is called live. The sources were read directly (NESO PDFs with `pdftotext`; GOV.UK, HMRC, Ofgem, legislation.gov.uk, EMR Settlement and Elexon pages; the Treasury statement from `research/manual_sources/` as a local copy). Drafts: `research/drafts/R-004/batch9/` (`DESCRIPTION.csv`, `CITATIONS.csv`, `SOURCES.csv`, `PARAMETER_VALUES.csv`, `MILESTONE.csv`, generator `build_batch9.py`).

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0123 | summary_paragraph | no row | TNUoS: recovers transmission costs; E10 and CUSC 14.29; 2026/27 revenue 7.61bn (generation 1.23bn, demand 6.38bn); EET for embedded under 100 MW | SRC-0098 |
| DESCRIPTION | MEC-0124 | summary_paragraph | no row | DUoS: DCUSA Schedules 16, 17, 18; Ofgem SCR reform not prioritised (April 2025) | SRC-0113, SRC-0114 |
| DESCRIPTION | MEC-0125 | summary_paragraph | no row | BSUoS: balancing cost recovery, final demand only (CMP308), fixed six-month tariffs, CMP408 3-month notice; 13.74 and 12.49 GBP/MWh | SRC-0099 |
| DESCRIPTION | MEC-0126 | summary_paragraph | no row | BSC costs: Section D, Funding Shares, Main and SVA Specified Charges, monthly invoicing | SRC-0115 |
| DESCRIPTION | MEC-0127 | summary_paragraph | no row | CfD supplier obligation: interim levy rate, reserve, reconciliation, mutualisation, collateral; Q1 2027 rate and reserve | SRC-0105, SRC-0112, SRC-0334 |
| DESCRIPTION | MEC-0128 | summary_paragraph | no row | CfD operational costs levy: reg 23; 0.1463, 0.1714, 0.1900 GBP/MWh for 2026/27 to 2028/29 | SRC-0105, SRC-0112 |
| DESCRIPTION | MEC-0129 | summary_paragraph | no row | CM supplier charge: reg 6; 4pm to 7pm working days Nov to Feb; forecast by 1 June; EII exemption | SRC-0106, SRC-0230, SRC-0119 |
| DESCRIPTION | MEC-0130 | summary_paragraph | no row | CM settlement costs levy: reg 9; ESC budget 9.112m, 10.346m, 11.474m | SRC-0106, SRC-0112 |
| DESCRIPTION | MEC-0131 | summary_paragraph | no row | RO: ROCs per MWh, buy-out 69.34, mutualisation, 0.472 level, 75% domestic funding plan | SRC-0074, SRC-0075, SRC-0111 |
| DESCRIPTION | MEC-0132 | summary_paragraph | no row | FiT levelisation: share of cost across suppliers by market share; Ofgem runs it; closed 1 April 2019 | SRC-0330, SRC-0116 |
| DESCRIPTION | MEC-0133 | summary_paragraph | no row | Nuclear RAB levy: mirrors CfD supplier regime; Q4 2026 rate raised to 5.151; Q1 2027 3.676 | SRC-0331..0333, SRC-0112 |
| DESCRIPTION | MEC-0134 | summary_paragraph | no row | AAHEDC: Energy Act 2004; North of Scotland; 0.044269 p/kWh for 2026/27 | SRC-0101, SRC-0118 |
| DESCRIPTION | MEC-0135 | summary_paragraph | no row | CCL: electricity 0.801 p/kWh (2026) and 0.827 (2027); domestic exempt; 92% CCA discount | SRC-0109 |
| DESCRIPTION | MEC-0136 | summary_paragraph | no row | CPS: fixed 2016 to 2028; Treasury will remove it from April 2028 | SRC-0109, SRC-0117 |
| DESCRIPTION | MEC-0137 | summary_paragraph | no row | UK ETS: cap and trade, UKA surrender, falling cap, EU linking agreement targeted for 1 January 2028 | SRC-0108, SRC-0107 |
| SOURCES | SRC-0330..0334 | new | none | Ofgem FIT page; EMRS Nuclear RAB scheme page; EMRS news on Nuclear RAB (Q4 2026 adjustment, Q1 2027) and CfD (Q1 2027) | as listed |
| PARAMETER_VALUES | PAR-000130..000145 | new | none | see below | as listed |
| MILESTONE | MIL-000060 | new | none | MEC-0136 `closed`, 2028-04-01 (month), planned | SRC-0117 |

### Parameter values (16)
| ID | Mechanism | Parameter | Value | Dates | Status | Source |
|----|-----------|-----------|-------|-------|--------|--------|
| 130 | MEC-0123 | total_revenue, generation | 1.23 gbp_billion | 2026/27 | final | SRC-0098 |
| 131 | MEC-0123 | total_revenue, demand | 6.38 gbp_billion | 2026/27 | final | SRC-0098 |
| 132, 133 | MEC-0128 | rate | 0.1714 and 0.1900 gbp_per_mwh | 2027/28, 2028/29 | draft | SRC-0112 |
| 134, 135 | MEC-0130 | budget | 10.346 and 11.474 gbp_million | 2027/28, 2028/29 | draft | SRC-0112 |
| 136, 137 | MEC-0133 | operational_cost_levy_rate | 0.0068 and 0.0073 gbp_per_mwh | 2027/28, 2028/29 | draft | SRC-0112 |
| 138 | MEC-0133 | interim_levy_rate | 3.754 | to 2026-12-05 (Q4 2026) | final | SRC-0332 |
| 139 | MEC-0133 | interim_levy_rate | 5.151 | from 2026-12-06 (Q4 2026) | final | SRC-0332 |
| 140 | MEC-0133 | total_reserve_amount | 13,034,986.98 gbp | Q4 2026, dates not stated | final | SRC-0332 |
| 141, 142 | MEC-0133 | interim_levy_rate, total_reserve_amount | 3.676; 12,538,630.10 | 2027-01-01 to 2027-03-31 | final | SRC-0333 |
| 143, 144 | MEC-0134 | rate (components) | 0.012766 Shetland; 0.031503 rest, p/kWh | 2026/27 | final | SRC-0101 |
| 145 | MEC-0135 | rate, CCA discount electricity | 92 percent | from 2024-04-01 | final | SRC-0109 |

Checked against `CSV/PARAMETER_VALUES.csv` (PAR-000050..000090): the CfD operational levy for 2026/27 and the ESC budgets for 2025/26 and 2026/27 already exist; the CPS rates, CCL main rates, RO values, BSUoS rates, AAHEDC total and the CfD interim levy values (PAR-000063..000066) are already in and are not repeated.

## Contradictions and gaps (not changed; leads)
1. **SRC-0104 URL.** `https://www.emrsettlement.co.uk/lccc-confirms-cfd-ilr-and-tra-for-q4-2026-2/` (cited by PAR-000063..000066) returned EMR Settlement's news index on 14 December 2026, not the Q4 2026 notice. The index does list both the 5 November 2026 adjustment (5.529 to 0.000) and the Q1 2027 values, so the numbers are supported, but the URL should be replaced by item pages (the Q1 2027 page is now SRC-0334; the in-period adjustment page `adjustment-to-cfd-interim-levy-rate-for-q4-2026` returned 404). Lead for R-052 or R-047.
2. **MEC-0136 CPS closure.** CHARGE_INFO notes for MEC-0136 say the reported April 2028 removal "was not read, so no closure is recorded". The Treasury statement (SRC-0117, HCWS1519) has now been read from the local copy in `research/manual_sources/`. I drafted a planned `closed` milestone only (MIL-000060) and left MECHANISM `status`, CHARGE_INFO and the "frozen at the 2016 level to 31 March 2028" note unchanged. The CCL rates page (SRC-0109) still lists CPS rates to 31 March 2028 and says nothing about removal. SRC-0117 still has no publisher (X7 warning); the statement was published by HM Treasury (ORG-0039) in the House of Commons.
3. **FiT legal basis.** Ofgem's FIT page (SRC-0330) names the Feed-in Tariffs Order 2012 (as amended) and the supply licence standard conditions, which supports the CHARGE_INFO `legal_basis` for MEC-0132 now noted as "search results only, low". Suggest an edit to cite SRC-0330 for `legal_basis` (not drafted here: no CHARGE_INFO edits in this batch).
4. **BSUoS notice period.** SRC-0099 says CMP408 shortens notice from 9 to 3 months and CMP415 changes the Fixed Price Period definition "from 6 months to 12 months" (PDF p.5), while the 2026/27 tariffs are still set in two six-month tariffs. The summary does not state a fixed-period length beyond "six months".
5. **CfD operational and ESC levy figures for 2027/28 to 2028/29.** The government response says the rates "will be included in regulations" (para 13-16) and that DESNZ "intends to implement" its proposals; I read the regulations as not yet amended. Stored as `draft` pending a source showing them in force. LCCC's own bulletins may give them when applied.
6. **UK-EU link.** The UK ETS page (SRC-0108) gives a target date of 1 January 2028 for operationalising the link. LK_MILESTONE_TYPE has no suitable code (`launched` would overstate it), so I drafted no milestone; the date appears only in the summary, in the future tense.
7. **Extraction notes.** TNUoS and BSUoS page numbers cited are the printed page numbers read from the PDF text. The AAHEDC web page (SRC-0118) and Elexon page (SRC-0115) read as plain text (the Elexon terms page did not load, as noted on SRC-0115). Not read in this run: the BSC Section D text itself, the Renewables Obligation Order 2015, the Feed-in Tariffs Order 2012, the Nuclear RAB Regulations 2023 and the full legislation texts for regs 6, 9 and 23 (only contents lists, as cited at "Contents" locators).

## Confidence and caveats
- Citations are `high` where the primary page or document states the point. `medium`: the Elexon BSC page (terms page did not load), the ROC 75% funding plan (an Ofgem price-cap note describing a government plan "subject to" implementation) and the Capacity Market funding statement from SRC-0230.
- Regulation citations (SRC-0105, 0106, 0107) rest on the legislation.gov.uk contents lists (section headings), not the section text; they support what each regulation is about, not its detail.
- Reuse terms: EMR Settlement pages `not checked` (R-019); Ofgem SRC-0330 Open Government Licence; summaries are in my own words.

## Test
`python scripts/apply_research.py --item R-004 --tag r004-b9 --proposal research/proposals/2026-12-14-R-004-description-batch9.md --drafts research/drafts/R-004/batch9 --dry-run`
Result: all PASS; validator 0 errors, 11 warnings (none new; an earlier run showed two X15 duplicate-locator warnings, fixed); SOURCES +5, CITATIONS +47, DESCRIPTION +15, MILESTONE +1, PARAMETER_VALUES +16, CHANGE_LOG +84 (the apply step writes these).

## Questions for the human
1. **Accept the 15 summaries as drafted?** Recommend yes.
2. **Accept the 16 parameter values, in particular `draft` status for the 2027/28 and 2028/29 levy rates and budgets** (government says they will be in regulations; LK_VALUE_STATUS has no "confirmed, not yet in force" code)? Recommend yes; revisit when the regulations are made.
3. **Accept the 92% CCA discount stored as `rate` with a qualifier (unit percent) rather than a new `discount` parameter code?** Recommend yes (keeps LK_PARAMETER unchanged); add a `discount` code later if more discounts appear.
4. **Accept the planned CPS closure milestone (MIL-000060, month precision)?** Recommend yes, and decide separately whether MECHANISM `status` or CHARGE_INFO notes for MEC-0136 should change (recommend wait for the Finance Bill).
5. **Add a milestone type for linking (UK-EU ETS link target 1 January 2028)?** Recommend no for now: a single planned date is better held in the summary until a link is made.
6. **Where do the SRC-0104 URL problem and the FiT `legal_basis` edit go?** Recommend a new backlog item R-130 (below) for the two small source fixes.

## Applied
Applied 2026-12-14 (tag `r004-b9`; backup `research/backups/2026-12-14-pre-r004-b9/`) from `research/drafts/R-004/batch9/approved/`, built by `build_approved.py`. Decisions:
1. All 15 summaries accepted. PAR-000130/131 (TNUoS revenue 2026/27) set to `forecast`, as SRC-0098 calls them forecast revenue.
2. PAR-000132..137 (2027/28 and 2028/29 levy rates and budgets) kept as `draft`.
3. New LK_PARAMETER code `rate_discount` (SRC-0109); PAR-000145 (92% CCA discount, electricity) stored under it rather than `rate`.
4. MIL-000060 (CPS closure, April 2028, planned) accepted; MEC-0136 stays `live`.
5. No milestone type for the UK-EU ETS link: a new announcement with little detail, kept as a note in the MEC-0137 summary.
6. Source fixes go to R-130; item (c) reworded to citing the Finance Bill on MIL-000060 once enacted.

Result: SOURCES +5, LK_PARAMETER +1, CITATIONS +47, DESCRIPTION +15, MILESTONE +1, PARAMETER_VALUES +16, CHANGE_LOG +85. Validator 0 errors, 11 warnings (unchanged). SQLite built.
