# R-076 Cite and verify the NESO constraint, voltage, stability, restoration, BM, trading and DFS rows, MEC-0019..0028
**Backlog item:** R-076
**Status:** pending review
**Date:** 2026-12-14

## Summary
Cited the values of MEC-0019..0028 (Local Constraint Market, Demand for Constraints, short-term reactive power market, Y-1 and Y-4 stability markets, restoration, Distributed ReStart, Balancing Mechanism, Trading, Demand Flexibility Service) on the pattern of R-074 and R-075. None of these ten rows had a MARKET_INFO, TECHNICAL or ELIGIBILITY row, so most of the work is new rows where a primary source states a value. Drafts are in `research/drafts/R-076/` (builder `build_r076.py`; human-decision options in `optional/`). The dry-run passes (`python scripts/apply_research.py --item R-076 --tag r076 --proposal <this file> --drafts research/drafts/R-076 --dry-run`: validator 0 errors, 11 warnings, all existing, none new). The optional files were dry-run separately: 0 errors. `CSV/` is untouched and no CHANGE_LOG rows were written.

| Count | Value |
|---|---|
| Non-blank `mechanism` values in scope before | 73 (20 with a `supports` citation) |
| Non-blank values in scope after the drafts (mechanism after edits, plus the new MARKET_INFO, TECHNICAL and ELIGIBILITY rows; `participant_type` and `conditions` not counted) | 163 |
| Cited (`supports`) after | 163 of 163 |
| Corrections to existing values (old value recorded) | 6 cells: MEC-0020 name and acronym, MEC-0024 name and acronym, MEC-0026 name and acronym; plus 6 blank cells filled (direction x5, MEC-0024 `status_as_of`) and 1 REL note |
| New rows | MARKET_INFO 8 (MEC-0019, 0020, 0022, 0023, 0024, 0026, 0027, 0028), TECHNICAL 5 (MEC-0019, 0020, 0024, 0026, 0028), ELIGIBILITY 16, PARAMETER_VALUES 2, MILESTONE 3, MECHANISM_ORG_ROLE 2 |
| New lookup codes (data) | LK_UNIT `gbp_per_settlement_period`; LK_AGGREGATION_LEVEL `dfs_zone`; LK_PARAMETER `max_interconnector_reversal_total` and `max_interconnector_reversal_per_link` |
| New sources | SRC-0302..SRC-0313 (12; 11 NESO, 1 Elexon; all primary) |
| New citations | CIT-002051..CIT-002214 (164: 163 supports, 1 contradicts; 96 high, 67 medium, 1 low) |
| Other IDs | ELG-000086..000101, PAR-000100..000101, MIL-000048..000050, MOR-000302..000303 |
| Optional (not in the main drafts) | `optional/` has 4 files: LCM closed (2 cells), Y-1 summary refresh (1 DESCRIPTION cell + CIT-002215), duplicate Distributed ReStart milestone (1 cell) |

Every value in scope has a `supports` citation, so the "unsupported" list below is values I chose not to fill, not stored values without a source. Edited and new rows become `proposed` on apply.

## Corrections (old value recorded)
| File | Key | Column | Current | Proposed | Source |
|---|---|---|---|---|---|
| MECHANISM | MEC-0020 | name | Demand for Constraint | Demand for Constraints | NESO's webinar slides (SRC-0309 p.1, p.7) and page title use "Demand for Constraints" |
| MECHANISM | MEC-0020 | acronym | DFC | DfC | Same source; NESO writes DfC |
| MECHANISM | MEC-0024 | name | Electricity System Restoration Events | Restoration Services | NESO's Restoration Services page (SRC-0172, "formerly known as Black Start"); no NESO page uses "Electricity System Restoration Events" (lead a; checked the restoration and ESR Standard pages) |
| MECHANISM | MEC-0024 | acronym | ESRE | (blank) | The acronym has no source; NESO uses "ESR" only inside tender titles, so none is stored |
| MECHANISM | MEC-0026 | name | Bids & Offers | Balancing Mechanism | NESO "What is the Balancing Mechanism?" (SRC-0037) and Elexon; "Bids & Offers" is the name of the bids in the BM, not of the mechanism. The mechanism_class is already `balancing_mechanism`, the settles_via links point at it, and the summary already describes the BM |
| MECHANISM | MEC-0026 | acronym | BOA | BM | Same source (BOA is the Bid-Offer Acceptance) |
| MECHANISM_RELATIONSHIP | REL-0043 | notes | "NESO page: from 7 October 2026 DFS replaces the Local Constraint Market for constraint management actions. Same date caveat as the MEC-0019 closed milestone." | adds that NESO will begin with selected Scottish constraint actions and roll out in phases | Q3 2026 review (SRC-0308 p.5) |

Blank cells filled by edit (old value blank): `direction` for MEC-0019 `down` (Generation Turn Down and Demand Turn Up both reduce net export; SRC-0302 p.4), MEC-0020 `down` (increased consumption during constraints; SRC-0309 p.7), MEC-0026 `both` (bids and offers; SRC-0037), MEC-0027 `both` (trades to increase or decrease output; SRC-0173), MEC-0028 `both` (Positive Margin is demand turn down, Negative Margin demand turn up; SRC-0307 p.7). MEC-0024 `status_as_of` 2026-12-14 (date the page was read).

No contradicts citation is kept for the three renames (old values are here and in the edits files). One `contradicts` citation is new: Q3 review p.5 against MEC-0019 status `live` (question 1); the older CIT-000072 stays with it while `live` stays.

## What was drafted, per mechanism
- **MEC-0019 LCM.** New MARKET_INFO: single buyer; declaration deadline 17:00 day-ahead as gate closure (Service Window 2 is 09:00 on the day, in the note); Instructed Service Period at least 30 minutes; Service Window 1 07:00 to 07:00 next day (the glossary says 07:00 to 06:59, stored with the R-110 offset); pay-as-bid (guidance p.6); no availability payment, utilisation payment in GBP/MWh. TECHNICAL: 1 kW minimum (0.001 MW), aggregation within a GSP (stored as `gsp_group`, as the narrower single-GSP rule fits inside the code definition), dispatch by NESO instruction. ELIGIBILITY: BM Units no, non-BM yes, generation yes (curtailment), demand yes (turn up). Role: Piclo `market_platform` (piclo_flex).
- **MEC-0020 DfC.** MARKET_INFO (single buyer; availability and utilisation payments), TECHNICAL (dispatch by BOA, all units BM registered), ELIGIBILITY (BM units yes, final demand yes). Status `planned` is now cited: "expected to go live from 2028" (SRC-0308 p.7); tender from 2026 for delivery 2028 to 2037 (SRC-0309 p.7).
- **MEC-0021 short-term reactive.** Only the mechanism cells are cited. The market is shelved, so no operating values exist.
- **MEC-0022 Y-1.** MARKET_INFO (pay-as-bid from the Round 3 ITT p.9; availability fee in GBP per settlement period for all, utilisation payment for GBGF-S units only); ELIGIBILITY generation and storage yes. Milestones: Round 3 results published 27 November 2026 (MIL-000048), Round 4 EOI deadline 29 January 2027, planned (MIL-000049).
- **MEC-0023 Y-4.** MARKET_INFO: availability fee per settlement period, no utilisation payment (ITT p.9); milestone EOI deadline 28 April 2025 (MIL-000050). Status stays `planned`: first delivery 1 April 2029, award still planned on the page.
- **MEC-0024 restoration.** Rename (question 3), MARKET_INFO (tenders; availability payment in GBP per settlement period), TECHNICAL (instructed by the control room), ELIGIBILITY generation yes.
- **MEC-0025 Distributed ReStart.** Mechanism cells cited; nothing to add. The funding and dates in the summary were re-read and agree: 11.7 million GBP budget, 10.3 million GBP from Ofgem, January 2019 to October 2023 (lead e; both NESO page URLs carry the same text). Existing milestones MIL-000017/18 now cite the page too.
- **MEC-0026 BM.** Rename (question 3), MARKET_INFO (single buyer; 30-minute trading and settlement period), TECHNICAL (BOA dispatch), ELIGIBILITY BM Units yes. Gate closure is one hour before each Settlement Period (Elexon glossary, BSC definition); the columns hold a clock time, so it is in the note and raised as a structure item (question 9).
- **MEC-0027 Trading.** MARKET_INFO (half-hour minimum period, GTMA note), ELIGIBILITY BM Units yes (Schedule 7A, needs a GTMA). Lead (b), the 14 May 2026 interconnector notice, read from the PDF (SRC-0313): from 20 May 2026 within-day trading opposite to the day-ahead schedule is capped at 1,500 MW per hour across the continental interconnectors and 300 MW on any one, "until the end of 2026". Stored as PAR-000100/101 with `valid_to` 2026-12-31 (the stated intention, so say so in the note).
- **MEC-0028 DFS.** MARKET_INFO (pay-as-bid from the DFS Bid price; utilisation only, GBP/MWh; no fixed gate closure because each Service Requirement carries its own submission time, procured up to 24 hours ahead), TECHNICAL (0.1 to 100 MW per DFS Unit, aggregation within a DFS zone, dispatch by DFS Acceptance), ELIGIBILITY (generation, demand, supplier and non-BM units yes; BM no, except Supplier Base BM Units). Role: `neso_smp` market platform.

## Leads (a) to (f)
- **(a) MEC-0024 name:** proposed rename to Restoration Services (question 3).
- **(b) Trading restriction notice:** read and stored (above).
- **(c) LCM to DFS:** the Q3 2026 review (SRC-0308, written 28 September 2026) and both NESO pages still describe 7 October 2026 in the future tense on the day read (14 December 2026). MIL-000007 stays `planned` and MEC-0019 `live` (question 1). NESO says the first phase is selected Scottish constraint actions, with more constraints added through October 2026 and later, so REL-0043 `replaces` is a phased handover.
- **(d) done in R-075.**
- **(e) Summariser figures re-checked against primary text:** DFS dates (Ofgem approval 4 November 2022, year-round 27 November 2024, bi-directional from 9 April 2026, 0.1 MW threshold) agree with the DFS Participation Guidance v19, Procurement Rules v5 and Service Terms v4 (read from the PDFs). Distributed ReStart funding agrees with the project page.
- **(f) BM gate-closure and acceptance rules (BSC Section Q):** the Elexon BSC document page renders its text with JavaScript, so only the contents list could be read. Gate closure comes from Elexon's glossary instead. Acceptance rules, `pricing_rule` (the BM is understood to be pay-as-bid, but no source read says so) and gate-opening wording stay open (R-133; a row is added to `research/manual_sources/README.md`). NESO's page also says the "auction gate opens 60 to 90 minutes before real time", which does not match the BSC definition of Gate Closure; not stored.

## Values left blank (no primary support) and observations
- **MEC-0019 status live.** No source read states the LCM is still running after 7 October 2026 (question 1).
- **MEC-0025 `mechanism_class`.** `so_ancillary_service` is cited at `low`: Distributed ReStart was an innovation project, not a service; a `trial` status or a project class might fit better (question 6).
- **MEC-0022 and MEC-0023 technical values:** no TECHNICAL rows. The tenders state a 90 percent availability requirement (80 percent for restoration) and a 5 GVA.s maximum per solution, which have no column. Not stored.
- **MEC-0020 technical table:** the slide-15 table (notice, time to full delivery, recovery, minimum size) lost its column layout in text extraction; not used (R-134).
- **MEC-0019 `max_initiation_time_s`:** the terms give 60 minutes to acknowledge and a day-ahead instruction, not an initiation time. Blank.
- **LCM utilisation unit conflict inside the source.** The Service Terms para 5.2 and the guidance p.6 say GBP/MW/h; the payment formula (para 7.1) defines the fee in GBP/MWh and multiplies by energy. Stored `gbp_per_mwh` (formula) with a note (question 4).
- **Y-1 summary is stale.** The Y-1 page now reports Round 3 awarded (15 contracts, nine providers, 18.1 GVA.s, delivery from 1 October 2027) and Round 4 at EOI, while the stored summary says Round 3 "is in its tender stage". Optional DESCRIPTION edit with a citation (question 5).
- **Duplicate milestones:** MIL-000017 and MIL-000026 both record the Distributed ReStart start (January 2019) from two URLs of the same page (SRC-0171, SRC-0191). Optional deprecation of MIL-000026 (question 7). SRC-0171 and SRC-0191 (and SRC-0172 and SRC-0190) are duplicate source rows of one URL each; not merged here.
- **DFS "Upwards/Downwards Flexibility"** are named by the change in demand (Downwards = demand reduction), the opposite sense to the database up/down; DFS is stored as `both`.

## Questions for the human
1. **LCM status (MEC-0019).** `live` is contradicted only by a plan: NESO said it would stop procuring constraint actions through the LCM from 7 October 2026, but every page and slide read is in the future tense and none states the change happened. Recommendation: keep `live` and the `planned` closed milestone (MIL-000007), and re-check when NESO updates the LCM page (R-132). Alternative (`optional/MECHANISM_lcm_closed_edits.csv`): set `closed` with `status_as_of` 2026-12-14; this is the likely real-world state but no source states it.
2. **Directions (5 blank cells filled).** Recommendation: apply; each cites the source. DFS is `both`.
3. **Renames:** MEC-0024 to Restoration Services (acronym blank), MEC-0026 to Balancing Mechanism (acronym BM), MEC-0020 to Demand for Constraints (DfC). Recommendation: apply all three. Alternative for MEC-0024: merge into a different row; no other restoration row exists (MEC-0025 is a closed project).
4. **LCM utilisation unit.** Recommendation: keep `gbp_per_mwh` (the payment formula); the "GBP/MW/h" wording is the same document's looser phrasing. Alternative: leave the unit blank.
5. **Refresh the MEC-0022 summary** (Round 3 awarded, Round 4 EOI; `optional/DESCRIPTION_edits.csv` and CIT-002215). Recommendation: apply, then re-read in R-135 once Round 4 moves.
6. **MEC-0025 class and status.** `so_ancillary_service` with status `closed` is the nearest fit for a finished innovation project. Recommendation: keep; ask if you want a project class added (LK_MECHANISM_CLASS) in a later structure item.
7. **Duplicate MIL-000026.** Recommendation: deprecate it (`optional/MILESTONE_edits.csv`); MIL-000017 keeps the milestone and the extra source stays cited on it.
8. **DFS `category` `energy`.** The Procurement Rules frame DFS around NESO's margin requirement; from 7 October 2026 DFS also buys constraint actions, which would be `thermal_constraint`. Recommendation: keep `energy` until the constraint product is live and documented (R-132); the existing low citation CIT-000073 stays.
9. **New lookup codes and structure.**
   (a) `gbp_per_settlement_period` (restoration availability payment, stated that way by NESO; Y-1 and Y-4 availability fee), `dfs_zone` (DFS Unit within one of 12 zones), and two LK_PARAMETER codes for the interconnector reversal limits: recommendation apply (all are data under R-089 D14, with a source).
   (b) Relative gate closure ("one hour before each Settlement Period") has no home because `gate_closure_*` are clock times. Recommendation: propose a column `gate_closure_lead_minutes` (R-131, structure change, needs your confirmation); until then it sits in the BM note.
10. **DFS `bmu` `no` with a condition.** The Procurement Rules bar Unit Meter Points from BM Units "except a Supplier Base BM Unit". Recommendation: keep `no` with the condition text, supplier `yes`.

## New backlog items suggested
- R-131: structure proposal, relative gate closure (`gate_closure_lead_minutes`), affecting BM, EPEX continuous and intraday rows.
- R-132: re-check the LCM close and the DFS constraint rollout (MEC-0019 status, MIL-000007, REL-0043, DFS category) once NESO publishes a post-7-October source; also the Q4 2026 routes-to-market review.
- R-133: Balancing Mechanism details from BSC Sections Q and T (local PDF needed, see manual sources): acceptance rules, pricing rule, gate closure, BM minimum sizes.
- R-134: SUB_MARKET rows and contract lengths for the Y-1 rounds (one-year; round 4 one and two years), Y-4 (1 April 2029 to 31 March 2039, extended to 2040 by ITT V5), DfC (2028 to 2037) and the restoration tenders; DfC technical table from the 20 October 2026 slide pack (p.15; needs the slide image or a manual reading).
- R-135: restoration row follow-up (per-tender details, ESR Standard compliance date 31 December 2026), Y-4 award, Y-1 Round 4 outcome.

## Sources consulted
NESO (https://www.neso.energy): Local Constraint Market page; documents 277791 (LCM Service Terms v2.0), 352126 (LCM Guidance v1.0), 277801 (LCM Glossary), 273341 (LCM design, December 2022; context only), 356636; Demand Flexibility Service page; documents 379391 (Procurement Rules v5.0), 379396 (Service Terms v4.0), 346011 (Participation Guidance V.19); Q3 2026 demand-side flexibility routes-to-market review; Constraints Collaboration Project page and document 388931 (DfC slides, 20 October 2026), 383771, 389431 (read, not used); Mid-term (Y-1) and Long-term 2029 stability pages, documents 390696, 390686, 390681, 365156, 365171; Reactive power short-term (D-1) page; Restoration Services and ESR Standard pages; Distributed ReStart project pages; Trading page and the 14 May 2026 market notice; What is the Balancing Mechanism? page. Elexon: Gate Closure glossary page; BSC Section Q document page (contents only). All documents under https://www.neso.energy/document/<id>/download. Documents read from the PDF with `pdftotext -layout`.

## Applied
Applied 2026-12-15 (tag `r076`; backup `research/backups/2026-12-15-pre-r076/`) from `research/drafts/R-076/approved/`, built by `build_approved.py`. Q1 was decided by the human: LCM stays `live`, MIL-000007 stays `planned`, re-check under R-132. Q2-Q10 were decided by the main session under autonomous build mode, following the recommendations above, and are listed in `research/review_queue.md`. Optional DESCRIPTION and MILESTONE edits and CIT-002215 were applied; the optional LCM `closed` edit was not.

Result: SOURCES +12, CITATIONS +165, ELIGIBILITY +16, MARKET_INFO +8, TECHNICAL +5, MILESTONE +3, PARAMETER_VALUES +2, MECHANISM_ORG_ROLE +2, lookups +4, 15 edits; CHANGE_LOG +234. Validator 0 errors, 11 warnings (unchanged).
