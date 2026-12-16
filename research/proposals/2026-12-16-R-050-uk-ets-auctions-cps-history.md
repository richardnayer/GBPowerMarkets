# UK ETS auctions, secondary market, regulators, caps and Carbon Price Support rate history
**Backlog item:** R-050
**Status:** pending review
**Date:** 2026-12-16

## Summary
Follows R-089 D8 (a): the allowance auctions and the ICE UKA derivatives are new mechanisms linked to MEC-0137. Drafts are in `research/drafts/R-050/` (builder `build_r050.py`; `approved/` is the merge of the main drafts, no optional folders). Dry run of `scripts/apply_research.py`: validator 0 errors, 6 warnings, none new (X13 on MEC-0121/0122, X25 on MIL-000160/161, X7 on SRC-0117, X15 on CIT-009080). CSV/ untouched.

Correction to the task brief: the auctioneer is DESNZ (appointed by HM Treasury); ICE Futures Europe is the auction platform and the secondary market. The registry administrator is the Environment Agency.

## Changes (counts; all rows `proposed`)
| File | Rows | Content | Main sources |
|---|---|---|---|
| MECHANISM | +4 | MEC-0190 UK ETS allowance auctions (class `allowance_auction`), MEC-0191 ICE UKA Futures, MEC-0192 UKA Daily Futures (DUK), MEC-0193 UKA Options; edits to MEC-0137 notes and status_as_of | SRC-1309, 1303-1306 |
| MARKET_INFO | +1 | MEC-0190: single seller, sealed single-sided, pay-as-clear, bidding window closes 14:00 UK, lot 500 | SRC-1310, 1301 |
| INSTRUMENT_INFO | +3 | UKA (1,000 tCO2e lot, GBP 0.01 tick, physical), DUK, options (European, on UKA futures) | SRC-1304..1306 |
| DESCRIPTION | +4 | own-words summaries | as above |
| CHARGE_INFO edits | 2 | MEC-0137 notes (30 April surrender, GBP 100/t penalty, 31 March and 28 February dates) and exemptions_summary (electricity generators get free allocation only for measurable heat from high-efficiency cogeneration or district heating; gas used for electricity not eligible) | SRC-1313, 1314, 1315, 1316 |
| PARAMETER_VALUES | +46 (PAR-001400..001445) | CPS rates 1 Apr 2013/14/15 (gas, LPG, coal, gas oil, fuel oil, carbon price equivalent) and 2016 carbon price equivalent, gas oil, fuel oil (2016 gas, LPG, coal already exist: cross-check citations added); auction reserve price GBP 22 (22 Apr 2021 to 7 Apr 2026), 28 (from 8 Apr 2026), 29.01 (from 1 Jan 2027); cost containment multiples 2 / 2.5 / 3 and months 3 / 3 / 6; base and final caps and reduction factors for 2021-25 and 2026-30; annual auction volumes 2025, 2026, 2027 (sums of the calendars); first auction (6,052,000 offered and sold); 6 Oct 2021 partial clear (5,187,500 offered, 4,149,000 sold, GBP 60.00); minimum bid 500; late-surrender penalty GBP 100/t | SRC-1300..1316 |
| MILESTONE | +9 (MIL-000480..488) | UK ETS launch 2021-01-01; first auction 2021-05-19; partial clear 2021-10-06; UKA futures launch; maritime 2026-07-01; UK-EU linking May 2025 and 2026-11-20; CCM decision Dec 2025; CPS first rate 2013-04-01 | SRC-1307, 1309, 1312, SRC-0108 |
| MECHANISM_RELATIONSHIP | +4 (REL-0450..0453) | auctions part_of MEC-0137; UKA futures has_underlying MEC-0137; DUK variant_of UKA; options has_underlying UKA futures | |
| MECHANISM_ORG_ROLE | +15 (MOR-001250..001264) | DESNZ delivery_body and ICE market_platform, HMT policy_owner, FCA regulator, ICE Clear Europe clearing_house for MEC-0190; EA, SEPA, NRW, OPRED regulators and EA registry_administrator for MEC-0137; ICE operator and clearing roles for MEC-0191..0193 | |
| ORGANISATIONS | +5 (ORG-0115..0119) | EA, SEPA, NRW, OPRED, FCA | SRC-1313, 1309 |
| ELIGIBILITY | +1 | MEC-0190 generation may bid | SRC-1309 |
| SOURCES | +17 (SRC-1300..1316) | ICE circulars 26/109, 26/173, 25/098; ICE specs (auction, futures, daily, options); ICE 2021 press release and auction page; GOV.UK markets page, Participating, How to comply, FAQ; SI 2021/484 text; SI 2026/214; HMRC Environmental Taxes Bulletin; SI 2023/1387 note | |
| CITATIONS | +220 (CIT-012000..012219) | | |
| Lookups | | LK_ORG_TYPE +2 (environmental_regulator, financial_regulator), LK_ORG_ROLE +1 (registry_administrator), LK_AUCTION_TYPE +1 (sealed_single_sided), LK_MARKET_STRUCTURE +1 (single_seller), LK_MILESTONE_TYPE +2 (announced, scope_extended), LK_UNIT +3 (tco2e, gbp_per_litre, month), LK_PARAMETER +10 | |

Not stored (D15 and missing primary source): per-auction results and prices, monthly cost containment averages (June to November 2026 on the DESNZ page), the first auction clearing price (only press reports, GBP 43.99).

## Questions for the human (recommendation in brackets)
1. Separate mechanisms for auctions and futures as drafted (R-089 D8 a)? [yes]
2. DESNZ as `delivery_body` rather than a new `auctioneer` role code? [yes; avoids a new code and X13 warning]
3. HM Treasury `policy_owner` on MEC-0190 (sourced to SI 2026/214 made by the Treasury and regs 6 and 20)? Earlier HMT CPS roles were dropped as unsourced. [keep, medium confidence]
4. Cost containment periods: the legislation (reg 12(3)) keys them to the year of the last month (2021, 2022, 2023+); GOV.UK words them by month (to Jan 2022, Feb 2022 to Jan 2023, from Feb 2023). Drafted from the legislation. [keep]
5. Cap figures are stored as stated per allocation period; the source does not say period total or yearly. [keep with note; check in R-209]
6. Annual volumes are computed sums of the circular calendars (2026 52,846,000; 2027 45,502,500; 2025 55,964,500), consistent with GOV.UK "just under 53 million" and "just over 45.5 million". [keep]
7. Per-auction calendar storage (50 rows for 2026-27) is deferred to R-208. [accept]
8. NIEA is the fifth regulator but not added (ORG range exhausted). [add in R-208]

## Confidence and caveats
- ICE circulars and specs have no stated reuse terms (R-019). Spec PDFs are generated pages dated 16 December 2026.
- MEC-0193 contract symbol and option settlement type left blank (not legible or not stated).
- SI 2023/1387 note was read from the draft-instrument copy (titles match).
- MEC-0136 notes remain stale about the Treasury statement (R-210 / R-054).

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r050`, backup `research/backups/2026-12-16-pre-r050/`); Q1-Q7 decided by the main session as recommended (autonomous build mode).
