# R-077 Cite and verify the wholesale auction and continuous rows, MEC-0057..0066
**Backlog item:** R-077
**Status:** pending review
**Date:** 2026-12-15

## Summary
Cited and checked the values of the ten wholesale exchange rows (EPEX GB day-ahead and intraday auctions and continuous market, Nord Pool N2EX/GB Auction, Half Hour Auction, SEM-GB IDA1 and IDA2, Nord Pool GB continuous) on the pattern of R-074..R-076, using the local copies the human saved (EPEX block parameters and market results, SEMOpx intraday page and Operating Procedures v9.0) plus Nord Pool's GB Product Specifications (18 April 2023), GB Day-ahead Regulations (13 May 2024), Intraday Market Regulations (September 2025) and two support articles. Drafts are in `research/drafts/R-077/` (builder `build_r077.py`; alternatives in `optional/`). Dry run: `python scripts/apply_research.py --item R-077 --tag r077 --proposal research/proposals/2026-12-15-R-077-cite-wholesale-auctions-continuous.md --drafts research/drafts/R-077 --dry-run` gives **validator 0 errors, 10 warnings** (the 11 existing warnings minus the SRC-0223 blank-publisher warning, which the new SEMOpx organisation clears; none new). The optional folder also dry-runs clean (0 errors). `CSV/` is untouched.

| Count | Value |
|---|---|
| Non-blank values in scope (mechanism, market_info, technical for MEC-0057..0066) | 204 before, 228 after the drafts |
| With a `supports` citation | 29 before, 186 after (the 42 left are listed below) |
| New rows | SOURCES 6 (SRC-0400..0405), ORGANISATIONS 1 (ORG-0045 SEMOpx), MARKET_INFO 1 (MEC-0066), ORDER_TYPES 8, PARAMETER_VALUES 35 (PAR-000200..000234), MECHANISM_ORG_ROLE 2 (MOR-000400..401), LK_PARAMETER 4 |
| Edits | MECHANISM 5 cells, MARKET_INFO 32 cells (8 rows), TECHNICAL 5 cells, DESCRIPTION 2 cells, PARAMETER_VALUES 49 cells (16 rows), SOURCES 1 cell |
| New citations | CIT-003000..CIT-003289 (290: 283 supports, 1 contradicts, 6 context; 183 high, 104 medium, 3 low) |
| Not used | ELG, MIL, REL, SUB ranges: nothing sourced to put there (see "Not drafted") |
| CHANGE_LOG | +472 rows on apply |

IDs outside my allotted ranges: **ORG-0045** (SEMOpx) and **ORD-000018..025** (new order-type rows) are the next free numbers in tables the brief did not allocate. Check them for a collision with the R-068 run when applying (the apply script refuses key clashes).

Edited and new rows become `proposed` on apply.

## Corrections (old value recorded)
| File | Key | Column | Current | Proposed | Source |
|---|---|---|---|---|---|
| MARKET_INFO | MEC-0060 | gate_closure_time | 09:20 | 15:30 | EPEX 2024 brochure (SRC-0194, as read in R-004 batch 4 and cited by CIT-000951): the 30-minute auction runs at 15:30 GMT; 09:20 is the 60-minute auction (lead a) |
| MECHANISM | MEC-0060 | acronym | GB DAA 1 (30') | GB DAA 2 (30') | EPEX's annual results label the 30-minute auction DAA2 (CIT-001018) and its market-results page labels the 60-minute one DAA 1 (SRC-0401) |
| MARKET_INFO | MEC-0062, MEC-0063, MEC-0064 | delivery_window_start / end | 00:00 / 24:00 | 23:00 / 23:00, end offset 1 | Nord Pool spec p.12, 16, 20 and Day-ahead Regs 2.2.6 (delivery starts 23:00 UK time); SEMOpx A.2.4.4 |
| MARKET_INFO | MEC-0065 | delivery_window_start / end | 12:00 / 24:00 | 11:00 / 23:00 | SEMOpx A.2.4.4 (IDA-2 covers 11:00 to 23:00); the stored times were Nord Pool's CET text |
| MARKET_INFO | MEC-0064, MEC-0065 | max_trading_period_minutes, max_settlement_period_minutes | 60 | 30 | SEMOpx Schedule A.3 and intraday page: trading periods are 30 minutes; Nord Pool spec p.20: half-hour delivery periods (R-104) |
| MARKET_INFO | MEC-0062..0065 | gate_closure_time_zone | GMT | Europe/London | Nord Pool spec: times are "UK time" (p.3), gate closures labelled GMT/BST |
| MARKET_INFO | MEC-0057..0060 | notes | URL of the block-parameter PDF | short factual note | The URL is now SRC-0400 (clears the R-040 EPEX note) |
| PARAMETER_VALUES | PAR-000001..016 | source_id, notes, as_of_date | SRC-0061 (original dataset), note "to be added as a source", blank | SRC-0400, "matches the EPEX sheet", 2026-12-14 | EPEX block-parameter sheet; every one of the 16 stored limits agrees |
| PARAMETER_VALUES | PAR-000012 | qualifier, notes | blank | "big block" | The 60-minute auction's 1500 MW is the big-block limit; classic blocks are 500 MW (new PAR-000200) |
| DESCRIPTION | MEC-0062, MEC-0063 | summary_paragraph | near-verbatim copy of the Nord Pool support article | own-words rewrite with UK-time gate closure, 23:00 delivery start, North Sea Link | SRC-0403, SRC-0405, SRC-0404, SRC-0220 |

Blank cells filled by edit: MECHANISM MEC-0062 `notes` (lead c: "GB Auction"); MARKET_INFO gate closure (offset, time, zone) for MEC-0057 (D-1 17:30) and MEC-0058 (D 08:00); TECHNICAL `min_capacity_mw` 0.1 for MEC-0062..0066 (Nord Pool "trade lot"); `status_as_of` 2026-12-14 for MEC-0059, 0064, 0065 (pages re-read). Contradicts citation: CIT for MEC-0062 `price_cap` (see question 5).

## What was drafted, per mechanism
- **MEC-0057 / 0058 (EPEX GB IDA1, IDA2).** 30-minute trading period (block sheet title), gate closure 17:30 D-1 and 08:00 D (brochure, as already cited for the summaries, plus the same times in SEMOpx and Nord Pool for the coupled auctions), block limits confirmed. Delivery window left blank: no EPEX source read states it.
- **MEC-0059 / 0060 (EPEX GB day-ahead 60 and 30 min).** Status of MEC-0059 now cited to EPEX's own results page (GB DAA 1 (60'), delivery 15 December 2026, updated 14 December 10:39 CET). Gate closures cited to the brochure; their `GMT` label is left (R-061: EPEX literally says GMT, and the other markets' UK-time labels are corrected). MEC-0060 corrections above. New block-parameter rows: classic block 500 MW, 80 blocks per portfolio, 10 exclusive groups, 24 blocks per group.
- **MEC-0061 (EPEX continuous).** No source in this run; nothing drafted (R-137).
- **MEC-0062 (N2EX / GB Auction).** Gate closure 09:50 UK time D-1, hourly orders, delivery 23:00 to 23:00, pay-as-clear (one price per period, Regs 4.1.3), social-welfare objective (4.3(a)), 900 MW block limit, 100 blocks, 5 exclusive groups of up to 24 blocks, price limits GBP -500 to 4000, linked block orders. Lead (c): `notes` says Nord Pool's rulebook calls it the GB Auction (contract code N2EX_DA_2); no rename. Also recorded: the auction has cleared flows with Norway's NO2 area over the North Sea Link since September 2021.
- **MEC-0063 (Half Hour Auction).** Gate closure 14:30 UK time (15:30 CET per the support article), half-hourly delivery from 23:00, 900 MW blocks, limits GBP -500 to 4000, no linked blocks listed (`parent_child` no).
- **MEC-0064 / 0065 (SEM-GB IDA1, IDA2).** Gate closure 17:30 D-1 and 08:00 D confirmed in three sources; delivery 23:00 to 23:00 and 11:00 to 23:00; pay-as-clear (in-merit orders accepted at the one auction price); limits GBP -500 to 3000; linked blocks; SEMOpx added as a second `operator` (SEM side; Nord Pool stays as the GB-side operator). Lead (b): the 17:30/08:00 order-book close is correct in every source read (SEMOpx page and Operating Procedures, Nord Pool spec, Nord Pool article at 18:30/09:00 CET); the 17:55/08:25 from R-004 batch 4 appears in none of them and is not stored. Results are published from 18:00 (IDA1) and 08:30 (IDA2), final from 18:10 and 08:40 (Schedule A.3), consistent with the EPEX summaries. Clearing algorithm left blank: the Operating Procedures say only "the Algorithm"; the EUPHEMIA note on both rows stays a note with its low context citation.
- **MEC-0066 (Nord Pool GB continuous).** New MARKET_INFO row: multilateral, shortest product 30 minutes, longest (day base) 1440 minutes, delivery 23:00 to 23:00, rolling gate closure in the note (trading ends 15 minutes before a half hour, 16 before an hour, 17 before two hours, 19 before four hours and day products; R-131), order types limit, IOC, FOK. Pricing rule left blank: the specification does not say how a trade is priced.

## Values left uncited (42) and observations
- **EPEX `market_structure`, `auction_type`, `pricing_rule`** for MEC-0057..0060 (pricing and structure for 0057/58, auction type for 0059/60 too), and **`direction`** for 0057, 0058, 0060: no source in hand states them; the brochure (SRC-0194) probably does (R-137). Left as stored.
- **MEC-0061:** name, class, category, jurisdiction, commodity, direction have no source read here.
- **MEC-0058 acronym** "GB-IDA2": EPEX labels the auctions IDA1 and IDA2 but the IDA2 label was not seen in a source read.
- **`pre_fault` / `post_fault` on all ten TECHNICAL rows:** the values (yes, no) were carried over from the original dataset and no source supports them; they do not describe exchange trading (question 4).
- **MEC-0064/0065 `notes`:** the existing EUPHEMIA note (low context citation) stays.
- **MEC-0061 `pricing_rule` pay_as_bid** is cited to SRC-0055, the SIDC matching algorithm. GB is not part of SIDC, so that citation may not apply to EPEX GB continuous trading (R-137). Not changed.
- **Nord Pool price limits.** The April 2023 specification gives GBP 4000 as the upper limit of the GB Auction and half-hourly auction; the May 2024 rulebook (s4.4) says "currently GBP 3000" for the GB Auction (question 5).
- **Support articles are dated 2022**, the specification 2023, the day-ahead regulations May 2024 and the intraday regulations September 2025. Statuses of MEC-0063 and MEC-0066 are cited at `low` (rulebook in force, no 2026 evidence; R-099) and `status_as_of` stays blank for both.
- **EPEX block sheet:** "New" in the IDA column (against "Current" for day-ahead) is read as values not yet marked current in December 2023; the local copy printed 14 December 2026 still shows the same sheet, so the values are stored as at 2026-12-14. Other limits on the sheet (linked families 5, 7 blocks per family, loop families 8 and loop volume limits, big-block counts) are not stored: no parameter codes yet.
- **SUB_MARKET:** nothing drafted. The IDA1/IDA2 pairs (MEC-0057/58 and MEC-0064/65) could become families with two sub-markets each (R-138(b), structure change).
- **Not drafted:** ELIGIBILITY (no source read lists participant types; R-136), MILESTONE (no dated event with a primary source: the 60-minute auction's move from 11:00 to 09:20 has no date in the sources; North Sea Link coupling date is a delivery date in a support article and the milestone types do not fit), MECHANISM_RELATIONSHIP (the EPEX/Nord Pool IDAs are probably one coupled auction but no source says so, R-138(a)).

## Questions for the human (recommendation for each)
1. **Time-zone labels.** Change `GMT` to `Europe/London` for MEC-0062..0065, where Nord Pool's specification says "GMT/BST" and "UK time", and set `Europe/London` on the new EPEX IDA gate closures (brochure "GMT/BST"); leave `GMT` on MEC-0059/0060 where EPEX says only GMT (R-061). Recommendation: apply. Alternative: keep `GMT` everywhere until R-061.
2. **MEC-0060 corrections (gate closure 09:20 to 15:30; acronym GB DAA 1 (30') to GB DAA 2 (30')).** Recommendation: apply both; the gate closure is a lead the human already raised and the acronym follows EPEX's own labels. Re-check the acronym against EPEX's live 30-minute results page (R-137).
3. **Delivery windows for MEC-0062..0065** (23:00 to 23:00 next day, and 11:00 to 23:00 for IDA2). Recommendation: apply; the stored values came from Nord Pool's CET article text, which the specification contradicts.
4. **`pre_fault` / `post_fault` on exchange rows.** Recommendation: apply `optional/TECHNICAL_edits.csv` (blank all 20 cells): no source, the fields do not describe exchange trading, and a blank means not researched. Alternative: keep the carried-over values as they are.
5. **MEC-0062 `price_cap` 4000 against the rulebook's 3000.** Recommendation: keep 4000 (the specification sets price ranges, rulebook 2.3.1) with the stored contradicts citation, and resolve in R-139.
6. **New codes (data).** LK_PARAMETER `max_blocks_per_portfolio`, `max_exclusive_groups_per_portfolio`, `max_blocks_per_exclusive_group`, `price_floor` (the cap reuses `price_cap`). Recommendation: apply.
7. **New organisation SEMOpx (ORG-0045) and a second `operator` role on MEC-0064/0065**, which also fills SRC-0223's publisher. Recommendation: apply. Alternative: leave the publisher blank and add no role.
8. **MEC-0066 `max_trading_period_minutes` 1440** (day base). Recommendation: apply and note the day-product convention; alternative is blank until a convention is set (R-139).
9. **Existing uncited EPEX values** (market_structure, auction_type, pricing_rule, direction on MEC-0057..0061). Recommendation: leave as stored, flagged `proposed`, until the brochure local copy is read (R-137). Alternative: blank them now.
10. **IDs outside the brief's ranges** (ORG-0045, ORD-000018..025): confirm no collision with R-068 at apply time.

## New backlog items
- R-136 participant eligibility for MEC-0057..0066 (admission rules of EPEX, Nord Pool, SEMOpx).
- R-137 EPEX brochure and market pages as local copies; re-verify MEC-0057..0061 (a manual-sources row is added).
- R-138 coupled SEM-GB IDA links (`coupled_with`), family/sub-market structure question, SEMOpx IDA-3 and change-log leads.
- R-139 newer Nord Pool GB specification, GBP 3000/4000 conflict, day-product convention, MEC-0066 status.

## Sources consulted
Local copies (`research/manual_sources/`, read with `pdftotext`, docx text extraction): EPEX SPOT Auctions Block Parameters (SRC-0400); EPEX Market Results page, GB DAA 1 (60'), 15 December 2026 (SRC-0401); SEMOpx Intraday Auctions Market page (SRC-0223) and SEMOpx Operating Procedures v9.0 (SRC-0402). Web: https://www.nordpoolgroup.com/497dea/globalassets/download-center/rules-and-regulations/product-specifications-gb-18.04.23.pdf (SRC-0403); https://nordpoolgroup.com/49b336/globalassets/download-center/rules-and-regulations/day-ahead-market-regulations---gb-market.pdf (SRC-0220); https://www.nordpoolgroup.com/49f00c/globalassets/download-center/rules-and-regulations/intraday-market-regulations-september-2025.pdf (SRC-0224); https://support.nordpoolgroup.com/support/solutions/articles/8000086528-about-the-sem-gb-intraday-auction (SRC-0060), .../8000077433-about-the-gb-half-hour-auction (SRC-0404), .../8000088463-about-the-n2ex-day-ahead-auction (SRC-0405); Nord Pool Definitions and Interpretation (read, not cited). Not readable in this run: the EPEX July 2024 trading brochure (SRC-0194; connection reset), nordpoolgroup.com trading pages (connection reset); a search result suggests EPEX's pages give the 30-minute auction at 15:30 GMT, consistent with the stored brochure reading but not used as a source.

## Applied
Applied 2026-12-15 (tag `r077`; backup `research/backups/2026-12-15-pre-r077/`) from `research/drafts/R-077/approved/` (main drafts plus `optional/TECHNICAL_edits.csv`). All questions decided by the main session per the recommendations above (autonomous build mode); listed in `research/review_queue.md`. No ID clash for ORG-0045 or ORD-000018..025. Validator 0 errors, 10 warnings (SRC-0223 publisher warning cleared).

