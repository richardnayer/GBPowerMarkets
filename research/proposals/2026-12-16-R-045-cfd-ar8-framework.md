# CfD Allocation Round 8: framework, notices, pots, administrative strike prices and Clean Industry Bonus budget
**Backlog item:** R-045
**Status:** pending review
**Date:** 2026-12-16

## Summary
SUB-000068 (AR8) was a `planned` placeholder resting on a law-firm summary. The primary documents are now read: the Contract Allocation Framework (6 July 2026), the Application Window, Pot and Price, Contract Budget (19 November 2026), Clean Industry Bonus (CIB) initial and final budget notices, the AR8 CfD Agreement and Standard Terms, the government response (July 2026) and NESO's allocation process guidance. All are OGL (DESNZ) or NESO (terms recorded as in SRC-0031). Drafts: `research/drafts/R-045/approved/` (main) and `optional/` (main plus the SCHEME_INFO allocation method). Builder: `research/drafts/R-045/build_r045.py`. Dry run of both folders: validator 0 errors, 9 warnings (none new).

## Changes (main drafts)
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| SUB_MARKET (edit) | SUB-000068 | status, status_as_of | planned, 2026-11-23 | live, 2026-12-16 (applications closed 7 Aug, budget notice out, auction and results not yet reported) | SRC-1453 |
| SUB_MARKET (edit) | SUB-000068 | min / max_contract_length | blank | P15Y / P20Y (20 years for offshore, floating, other deepwater, onshore, remote island wind and solar PV; 15 for the rest) | SRC-1458 (generic agreement cl. 3) |
| SUB_MARKET (edit) | SUB-000068 | notes | "Application and results dates not read" | Pots, delivery years, notional budgets, two Pot 3 clearing prices, ASPs unchanged, Gate 1 exclusion, bid visibility, CIB budget, base year | SRC-1450..1462 |
| SCHEME_INFO (edit) | MEC-0031 | notes | says allocation method and indexation not recorded | Indexation (CPI from Base Year, AR8 base year 2024) described; points to the sub-market | SRC-1459, SRC-1458 |
| PARAMETER_VALUES | PAR-001550..1565 | administrative_strike_price | none for AR8 | 16 technologies, GBP/MWh in 2024 prices: ACT 307, AD 195, biomass CHP 238, EfW CHP 287, floating 271, geothermal 219, hydro 168, landfill gas 94, offshore wind 113, onshore 92, other deepwater 271, remote island 92, sewage gas 228, solar 75, tidal 371, wave 386 (same in every delivery year; unchanged from AR7) | SRC-1453 (also SRC-1450 App. 1, SRC-1452) |
| PARAMETER_VALUES | PAR-001566..1570 | pot_budget (new code) | none | Notional initial budgets: Pots 1 to 4 GBP 1, Pot 5 GBP 0 (final); 2024 prices | SRC-1453 (table read from the rendered page) |
| PARAMETER_VALUES | PAR-001571..1572 | clean_industry_bonus_budget (new code) | none | GBP 200m (5 May 2026, status draft), GBP 515m (final, 18 July 2026) | SRC-1455, SRC-1456 |
| PARAMETER_VALUES | PAR-001573..1574 | max_flexible_bids (new), capacity_limit | none | 4 flexible bids (technologies without bid visibility); 1,500 MW cap on a phased offshore wind unit | SRC-1450 |
| MILESTONE | MIL-000540..546 | launched 2026-04-23; announced 2026-07-06 (framework) and 2026-11-19 (budget notice); application window 20 Jul to 7 Aug 2026 (actual); CIB window 13 to 21 May 2026 (planned: confirmed by GOV.UK, no source shows it ran) | none | SRC-1457, 1464, 1451, 1453, 1461 |
| LK_PARAMETER / LK_TECHNOLOGY | | `pot_budget`, `clean_industry_bonus_budget`, `max_flexible_bids`; technology `other_deepwater_offshore_wind` (ODOW: not a conventional monopile, large jacket or gravity base, at least 50 m depth) | | SRC-1450, 1453, 1456 |
| SOURCES / CITATIONS | SRC-1450..1464, CIT-013500..013585 | 15 sources, 86 citations | | |

Source IDs: 1450 allocation framework, 1451 application window notice, 1452 pot and price notice, 1453 contract budget notice, 1454 its accompanying note, 1455 initial CIB budget notice, 1456 final CIB budget notice, 1457 allocation round notice, 1458 generic CfD agreement, 1459 standard terms and conditions v8, 1460 government response, 1461 CIB GOV.UK page, 1462 NESO process guidance, 1463 statutory notices page, 1464 contract framework notice.

Optional (`optional/`): SCHEME_INFO `allocation_method` = new code `sealed_bid_auction` (sealed bids ranked by strike price, pay-as-clear, capped at the ASP) with 3 more citations.

## Findings worth knowing
- AR8 is the first round where government sees anonymised bids across several technologies (solar, onshore, remote island, offshore, floating, other deepwater) and sets real budgets afterwards; initial budgets are notional (GBP 1). Pot 5 gets GBP 0: no emerging-technology contracts in AR8.
- Delivery years: Pots 1 and 2 2028/29 to 2030/31; Pots 3 and 4 2029/30 to 2031/32; Pot 5 2029/30 to 2030/31. Valuation years follow (to 2033/34).
- New technology category Other Deepwater Offshore Wind (Pot 4, ASP 271). Pot 3 offshore wind clears at two prices (Scotland-type zones against the rest); no minima or maxima.
- ASPs are unchanged from AR7 and are in 2024 prices; the CPI inflator to May 2026 prices is 1.0635 and to Sept 2026 prices 1.0762 (not stored; derivable).
- Eligibility: Gate 1 connection offers are excluded unless Gate 1 capacity reservation (G2tWQ notification evidence); decelerated and advanced applicants are allowed for AR8 only; surrendered capacity permanently barred; phased offshore wind up to 1,500 MW with the first phase at least 25%.
- Auction: closed, pay-as-clear, cheapest first within the monetary budget profile (NESO guidance, budget note). Applications are valued, the Contract Budget Notice follows within five working days, then notice of auction and sealed bids (at least 15 working days after the notice for the closing date).
- Indexation: Base Year 2024; Base Year CPI = October 2023 CPI.

## Confidence and caveats
- Not found in any primary source: the notice of auction, the sealed-bid window, the auction and results dates (microsite timeline, 403; manual-source row added). The framework (rule 8.2) says the indicative timeline is there. A law-firm article suggests results in early 2027 and a mid-March 2027 longest case: secondary, not stored.
- The budget table and some Standard Terms Notice tables have scrambled text layers; the budget table was read from the rendered page (values GBP 1 and 0). Standard Terms Notice values (longstop, RIC, pre-commissioning costs) were not stored (R-221).
- The "List of changes" and the "with changes" framework files are the draft-stage documents; the final framework PDF was used. Government response chapters 8 and 9 were revised after publication (revision note not read).
- Clean Industry Bonus window dates are `planned`: the GOV.UK change note gives them but no source read shows the window ran. The initial CIB budget is marked `draft` as it was superseded; its notice does not give a valid-to date.
- The Pot 3 clearing-price groups are in notes, not data: tariff zones 1 to 12 and licence areas 17 to 18 against 13 to 27 and 10 to 16, 19 to 23.
- Does not duplicate R-144 (budgets, applications, AR7 round dates); AR8 rows here supersede its AR8 part.

## Questions for the human (with recommendations)
1. Status of SUB-000068: set `live` (applications closed, auction pending)? Recommend yes; `planned` would be wrong now.
2. Mark CIB window milestones `planned` or `actual`? Recommend `planned` (no source shows it ran); switch when the CIB results or the final framework confirm it.
3. Store the notional GBP 1 pot budgets as data? Recommend yes with the explanatory note; they matter because the real budgets will follow with results (R-220).
4. Apply the optional `sealed_bid_auction` allocation method scheme-wide? Recommend yes after R-146 confirms AR1 to AR7 used the same sealed-bid, pay-as-clear rule; until then keep it optional.
5. Round-specific rules (R-222): leave in notes for now? Recommend yes; a structure item is queued.

## New backlog items
R-220 (sealed-bid window, auction and results dates, final budgets), R-221 (reference prices, load factors, standard terms tables), R-222 (structure: round-specific rules), R-223 (Clean Industry Bonus as a scheme).

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r045`, backup `research/backups/2026-12-16-pre-r045/`), main drafts only; Q1-Q5 decided by the main session as recommended (autonomous build mode).
