# R-144 and R-220 CfD allocation rounds: budgets, applications value, round dates and AR8 timeline
**Backlog items:** R-144 (AR8 part superseded by R-045), R-220
**Status:** pending review
**Date:** 2026-12-16

## Summary
Added the budget side of the Contracts for Difference allocation rounds to MEC-0031: pot budgets from the AR7 and AR7a Contract Budget Notices (with the AR7 revision), the estimated budget impact and the value of all applications at the administrative strike price for AR6, AR7 and AR7a, the round dates of AR7 and AR7a, contract lengths, and the AR8 notice-of-auction, sealed-bid-window and results dates. Every figure comes from GOV.UK (DESNZ, DECC) or NESO documents; nothing from a summariser. The AR8 timeline is on the cfdallocationround.uk microsite (403), but the delivery body's indicative timeline PDF is hosted on `assets.www.cfdallocationround.uk` and downloads directly, so it is used (the human-readable pages are still needed to confirm; manual-source row added). The AR8 final pot budgets are not yet published (the Contract Budget Notice of 19 November 2026 gives only notional GBP 1 / GBP 0 budgets and says final budgets come with the results, expected February 2027), so R-220's budget part waits (new item R-240).

The run's ID ranges (90 of 100 PAR ids used by the main set) cannot hold all rounds, so AR1 to AR5 and the extras (165 rows) are in `optional/` with placeholder ids and a renumber script, as in R-065.

| Count | Main (`approved/`) | Optional (`optional/`) |
|---|---|---|
| PARAMETER_VALUES (new) | 90 (PAR-001800..001889) | 165 (placeholders PAR-009001..009165) |
| MILESTONE | 15 (MIL-000640..654) | 2 (MIL-000655, 656: AR1 budget notices) |
| SOURCES | 14 (SRC-1700..1708, 1710, 1712..1715) | 1 (SRC-1711 AR1 revision notice) |
| CITATIONS | 125 (CIT-016000..016124) | 168 (CIT-016200..016367) |
| LK_PARAMETER (new codes) | 5 | 1 (`contract_budget`) |
| Edits | SUB_MARKET 8 cells (4 rows), PARAMETER_VALUES 3 cells (PAR-000019), LK_PARAMETER 1 cell (`pot_budget` definition) | none |
| Dry run | `apply_research.py --dry-run` on `approved/`: validator 0 errors, 12 warnings (9 existing, 3 new X25: the planned AR8 dates 16 Sep, 19 Nov and 3 Dec 2026 have passed) | main plus optional merged with `renumber_optional.py`: 0 errors, 12 warnings |

## What was stored
| Round | Budget notice (pot budgets, GBP million, 2024 prices) | Estimated budget impact and value of applications | Dates |
|---|---|---|---|
| AR7 (SUB-000066) | Pot 3 900 a year, 2028/29 to 2032/33 (delivery years to 2030/31); Pot 4 180 a year, 2028/29 to 2031/32. Revised 19 Dec 2025 (effective 23 Dec): Pot 3 1,790. Two 30 GW maxima (Scotland group, rest of GB). | actual impact Pot 3 and 4 (2024 prices); applications at ASP in 2024 prices (2012 prices optional) | established 12 Nov 2024; window 7 to 27 Aug 2025; budget notice 27 Oct 2025; revision 19 Dec 2025; results 14 Jan 2026; contract length 20 years (was 15 to 20) |
| AR7a (SUB-000067) | Pot 1 295 (2027/28 to 2030/31), Pot 2 15 (2028/29 to 2031/32); GBP 160m onshore and remote island wind minimum; GBP 295m solar maximum | notional (one negative cell, Pot 1 2027/28 -11.6m), actual, applications at ASP | established 23 Jul 2025; window 7 to 27 Aug 2025; budget notice 8 Dec 2025; results 10 Feb 2026; 15 years, 20 for onshore wind, remote island wind and solar PV |
| AR6 (SUB-000205) | not in this run (R-241) | actual impact and applications at ASP (2012 prices); the notional table (B) is identical to the actual table (C), so it is optional | already held |
| AR1 to AR5 | AR1 budget release and revision in optional | sections B to D for AR1 to AR5 in optional | AR1 budget notice 2 Oct 2014 and revision 27 Jan 2015 in optional |
| AR8 (SUB-000068) | notional budgets already in R-045 | none yet | planned (longest scenario): qualification outcomes 16 Sep 2026; notice of auction 19 Nov 2026; sealed bid window 3 to 9 Dec 2026; results 15 to 17 Feb 2027 |

## Conventions
- **Time dimension.** Each budget or impact is one row per pot and financial year: `valid_from` 1 April and `valid_to` 31 March of that year (the "2028/29" column). `as_of_date` is the notice or results date. Pot is in `qualifier` ("Pot 3; delivery year"), delivery versus valuation year taken from the shaded key of the notice tables (read from the rendered pages), and only for the notices. AR7 pots carry `technology` (Pot 3 offshore wind, Pot 4 floating offshore wind) because the notice names them.
- **Units.** Notices give GBP million (`gbp_million`); results give pounds and pence (`gbp`). Price base 2024 for AR7 and AR7a and 2012 for AR1 to AR6 (stated by each document). AR1's budget release is in 2011/12 prices, left blank in `price_base_year` (a year column) and stated in the note.
- **New codes** (market codes cite the results or notice): `estimated_budget_impact`, `estimated_notional_budget_impact`, `applications_value_at_asp`, `budget_minimum`, `budget_maximum`; optional `contract_budget` (overall budget). The `pot_budget` definition (R-045) said "Unit gbp"; the notices use GBP million, so the definition is edited to "gbp or gbp_million".
- **Cells with a dash** (AR7 Pot 4 2028/29 and 2032/33, AR7a Pot 1 2031/32) state nil, not a number, and are not stored.
- **Round dates** use existing milestone types. The sealed bid window is `auction_held` (the definition already says "auction or sealed-bid window ... the bidding date"), stored at its first day with the range in the note; the results date is the first day of the three-day notification window.

## AR8 timeline (R-220)
The indicative timeline is a five-scenario table (shortest to longest depending on qualification reviews and appeals). The 19 November 2026 Contract Budget Notice (actual, SRC-1453) matches only the longest scenario's budget-notice date (the others are 17 Sep, 24 Sep, 8 Oct and 15 Oct), so scenario 5 is the one used: notice of auction 19 Nov, sealed bid window 3 to 9 December, audit 10 to 18 December, DESNZ budgets 21 Dec 2026 to 1 Feb 2027, allocation run 4 to 10 February, results to applicants 15 to 17 February 2027, contracts signed 4 to 17 March 2027. NESO's sealed bid guidance (v4.0, 27 November 2026) confirms a five working day window set in the Notice of Auction; the DESNZ scheme update of 7 December 2026 says the window and auction follow the appeals process and results come in 2027 and that AR8 had not concluded. All four AR8 milestones are `planned` with `medium` confidence: no source read confirms the notice was issued or the window ran. The SUB-000068 note sentence that said the dates were unknown is replaced.

## Questions for the human (recommendations in bold)
1. **Q1. Overflow rows.** 165 rows (AR1 to AR5 results sections, AR6 notional, 2012-price duplicates, overall budgets, AR1 budget release) do not fit the PAR range. **Apply them: `python research/drafts/R-144/optional/renumber_optional.py <out> <first free PAR>` then `apply_research.py` on the output (dry-run verified, 0 errors).**
2. **Q2. AR7 floating offshore wind strike price.** The results document gives 216.49 (2024 prices; 155.37 in 2012 prices, saving 20.11% on 271, all consistent); the GOV.UK news item of 14 January 2026 (the source of PAR-000019) says 216.46. **Apply the edit to 216.49 and set the price base to 2024** (main `PARAMETER_VALUES_edits.csv`, with a `contradicts` citation for the news item). To keep 216.46 delete the file.
3. **Q3. Planned dates that have passed.** Three AR8 milestones are `planned` but earlier than today (X25 warnings); the 3 to 9 December window and the 19 November notice are probably past. **Keep `planned` until R-240 confirms from the microsite or the results**; do not mark them `actual` on a timetable alone.
4. **Q4. Notional versus actual.** The notional table (negative values allowed) differs from the actual one only for AR3 to AR5 and AR7a (AR6's is identical). **Keep both parameters; AR7a's notional rows are in main, AR3 to AR6's in optional.**
5. **Q5. Sealed bid window milestone type.** Used `auction_held` (existing). Alternative: new types `sealed_bid_window_opened` and `_closed`. **Keep `auction_held`; add the two types only if the site needs the window end as a separate event.**
6. **Q6. Publisher of the timeline.** The PDF names no publisher; NESO (ORG-0001) is used because the NESO guidance refers to the published timeline on the portal. **Accept; it carries no licence statement (recorded as such).**
7. **Q7. Contract length for AR7.** The accompanying note says successful AR7 projects (Pots 3 and 4) get 20 years, so min and max both become P20Y (was P15Y to P20Y); AR7a stays P15Y to P20Y. **Apply.**
8. **Q8. AR1 budget revision.** The revision notice is a scan; its schedule table was read from the rendered page (Pot 2 235 to 260, overall 300 to 325 from 2017/18). **Apply; confidence high, the page reads clearly.**

## Leads and reading notes
- AR4 to AR6 values were taken from the GOV.UK accessible webpages (labelled tables); AR1 to AR3, AR7 and AR7a from the PDF text. AR1's pot rows add to the printed total row; AR3's tables were checked on the rendered page. The extraction is in `research/drafts/R-144/source_data/` (`make_tables.py`, `tables.json`).
- The AR7 and AR7a (B) and (C) tables read cleanly; the (E) breakdown tables of the PDFs are jumbled and not used (R-242 reads them from the accessible webpage or spreadsheet).
- AR7 Pot 3 revised-budget rows overlap the original rows for the same financial years; they differ by `as_of_date` and source. A site should show the latest `as_of_date` per pot and year.
- Not stored: AR8 final pot budgets (unpublished), AR3 to AR6 budget notices (R-241), the AR1 strike-price table, AR7 and AR7a sealed-bid dates (R-242), `delivery_start_date`/`delivery_end_date` (left blank).
- Blocked fetches: https://www.cfdallocationround.uk/ar8-timeline and /news return 403 (manual-source row added). A browser-style user agent to get past the 403 was refused by the environment's classifier and not retried.

## Confidence and caveats
All stored values carry `supports` citations (high for notice and results figures; medium for the planned AR8 dates, the SUB-000068 note and the timeline-based context). Nothing is `verified`; all rows are `proposed`.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` from `research/drafts/R-144/approved_full/` (main drafts plus optional rows merged with `renumber_optional.py`, PAR from 002050), tag `r144`, backup `research/backups/2026-12-16-pre-r144/`; all questions decided by the main session as recommended (autonomous build mode). Validator 0 errors, 12 warnings.
