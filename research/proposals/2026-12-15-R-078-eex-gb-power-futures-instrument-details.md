# R-078 Instrument details for the EEX GB power futures, MEC-0040, MEC-0047, MEC-0054
**Backlog item:** R-078
**Status:** pending review
**Date:** 2026-12-16

## Summary
Read the GB parts of EEX Contract Specifications release 0106a (20 November 2026; SRC-0228, still the current release on EEX's rules page, SRC-0901), EEX's power futures web page (SRC-0009) and ECC's company page (SRC-0900), and drafted the first INSTRUMENT_INFO rows, the clearing-house role and the citations. Drafts: `research/drafts/R-078/` (builder `build_r078.py`; alternatives in `optional/`). Dry run (re-run after R-024 was applied to CSV/): `python scripts/apply_research.py --item R-078 --tag r078 --proposal research/proposals/2026-12-15-R-078-eex-gb-power-futures-instrument-details.md --drafts research/drafts/R-078 --dry-run` gives **validator 0 errors, 12 warnings (none new)**. The three options merged together (`scripts/merge_options.py`) also dry-run clean. `CSV/` is untouched.

| Count | Value |
|---|---|
| New rows | INSTRUMENT_INFO 3, MECHANISM_ORG_ROLE 3 (MOR-000900..902), ORGANISATIONS 1 (ORG-0080 ECC), SOURCES 2 (SRC-0900, SRC-0901), PARAMETER_VALUES 18 (PAR-000900..917), LK_PARAMETER 1 |
| Edits | MECHANISM `status_as_of` (3), SUB_MARKET 2 rows (SUB-000010/11), SOURCES SRC-0228 `reuse_terms` |
| New citations | CIT-008000..008166 (167: 151 supports, 11 contradicts, 5 context) |
| Not used | MARKET_INFO (class `exchange_derivative` has none), ELG, MIL, REL, ORD, DWN |
| CHANGE_LOG | +204 rows on apply |

## New lookup codes (for de-duplication with R-024)
- **LK_PARAMETER `listed_maturities`** (new, mine; unit `count`; source SRC-0228). Number of maturities of one tenor listed at once. R-024 may want it for ICE's 156 months (R-172); reuse it there.
- **LK_PARAMETER `min_trade_size`**: already added by R-024; I reuse it (value 1, unit `mw`, three rows).
- **LK_INSTRUMENT_TYPE `spread`** (R-024, for the ICE spark spread): not used; the TB2 contract is a future on a spread index, so `future` fits.
- **ORG-0075 ICE Clear Europe** (R-024): not used. My ECC organisation is ORG-0080 (type `clearing_house`).
- Optional only: LK_LOAD_SHAPE `not_applicable` (TB2) and edits to the baseload and peakload definitions (see Questions 3 and 4). R-024 left LK_LOAD_SHAPE with the two original codes, so no clash.

## What was drafted
- **INSTRUMENT_INFO (MEC-0040 base, MEC-0047 peak, MEC-0054 TB2).** instrument_type `future`, exercise_style `not_applicable`, load_shape `baseload` / `peakload` / blank (TB2 is a spread index; option in Question 3), contract size 1 MW, tick GBP 0.01 per MWh (GBP, two decimals), settlement `financial`, last-trading rule in words by tenor (day: the day the spot auction is held; weekend: the Friday before; base week: the Friday of the delivery week; peak week: the exchange day before the last peak delivery day; month: the day the spot auction for the last delivery day is held; quarter, season, year: third exchange day before delivery and not later than the third ECC business day before it). `contract_code` blank: EEX's codes are per maturity slot (FU01..FU34 for the next 34 base days), not per contract. Notes carry delivery hours (base 00:00 to 24:00, peak 08:00 to 20:00 Monday to Friday, TB2 2 MWh per day and the index definition), cascading of quarters, seasons and years into months on the third ECC business day before delivery, cash settlement on the next ECC business day, and the web page's trading hours (08:00 to 18:00 CET).
- **Settlement type (lead a).** SRC-0009's "Cash settlement/ Physical fulfilment" is a generic cell; the specification says (s1.1.2.1) that no physically fulfilled EEX power future can currently be traded via the order book, and s1.1.2.2 lists GB as financially fulfilled. Stored `financial`, with a `contradicts` citation (medium) from SRC-0009 on `settlement_type`. The existing `commodity` citations (CIT-000095, 000102, 000109) rest on the web page; new citations from SRC-0228 (s1.1.1.1) now support `commodity` too.
- **Clearing house.** New ORG-0080 European Commodity Clearing AG and a `clearing_house` role for all three mechanisms, sourced to the specification (s D.1: Clearing Members settle with ECC under the Clearing Conditions, which prevail) and the ECC page (central counterparty for EEX Group venues). Existing `operator` roles (EEX AG, ORG-0012) left as they are.
- **Sub-markets (lead b and tenor check).** All 15 sub-markets of the three mechanisms match the specification (base: Day, Weekend, Week, Month, Quarter, Season, Year; peak: Week, Month, Quarter, Season, Year; TB2: Month, Quarter, Year), so the 17 old tenor rows are covered: 7 + 5 + 3 current, and the peak Day and Weekend rows (SUB-000010/11, legacy MEC-0047 and MEC-0048) are not in the GB list (s1.1.6.2) nor in the ISIN table. Drafted: deprecate those two with a note and `contradicts` citations (high). 60 `supports` citations for the other 15 sub-markets' name, contract lengths and status.
- **Listed maturities (new code).** 15 values from s1.1.8.1, scoped to each sub-market: base next 34 days, 5 weekends, current plus 4 weeks, current plus 6 months, next 7 quarters, 6 seasons, 10 years; peak the same for week to year; TB2 current plus 9 months, 11 quarters, 10 years. The web page gives shorter horizons (11 days, 2 weekends, 3 months, 4 quarters, 4 seasons, 2 years); recorded as medium `contradicts` citations, specification followed (the page is undated).
- **Minimum lot.** `min_trade_size` 1 MW for each mechanism (s1.1.7: one contract or a multiple).
- **Mechanism, description, market_info.** `status_as_of` moved to 2026-12-16 (MEC-0054's was blank) with citations: the release 0106a lists all three as tradable. Name, class, category, jurisdiction, commodity, direction, status are now cited to the specification (24 citations). The three DESCRIPTION summaries were checked against the specification and need no edit (delivery hours, 24/12/2 MWh, tick, tenors, index and ECC all agree). MARKET_INFO: none exists and the class does not allow one.

## Observations and not drafted
- MEC-0054 launch: the specification lists the TB2 Month/Quarter/Year futures but does not say trading began; MIL-000036 stays `planned` (R-179).
- TB2 year horizon: the specification's general rule gives 10 years; SRC-0229 (September 2026 webinar) is recorded in an earlier note as 6 years; not re-read (R-179). The note on PAR for SUB-000019 says so.
- The TB2 index definition in s2.2.1.2 uses eight highest and lowest 15-minute periods, with footnote 1 keeping two 60-minute periods for GB until GB adopts 15-minute periods; the existing MEC-0054 summary agrees.
- Cash settlement is on the next ECC business day for day, weekend, week and month futures (s2.2.3.1); quarter, season and year futures cascade first (s2.1). Stored as a note, not columns.
- No ELIGIBILITY: no source read states participant types (R-178). No MECHANISM_RELATIONSHIP: the specification says only "day-ahead auctions of the market area", not which GB auction (R-176). No MILESTONE: no launch dates for the base and peak contracts in the sources.
- The specification is the English courtesy version; the German version binds.
- Sources read in this run: the whole GB content of the PDF (sections A.1.1, B, C, D, 2.1, 2.2, the ISIN table); the ISIN table extracts in staggered order, so no exchange code is stored.

## Questions for the human (recommendation for each)
1. **Deprecate SUB-000010 (peak Day) and SUB-000011 (peak Weekend).** Recommendation: apply (main draft); they are not in the specification. Alternative `optional/keep_peak_day_weekend/` keeps the rows and only annotates them (to use it, drop the two `record_status` edits from the main SUB_MARKET_edits).
2. **`settlement_type` financial against the web page's cash/physical.** Recommendation: apply `financial` (primary specification, current release).
3. **TB2 `load_shape`.** Main leaves it blank. Option `optional/tb2_load_shape/` adds LK_LOAD_SHAPE `not_applicable` and sets MEC-0054 to it. Recommendation: apply the option if R-024's `spread` instrument type shows the same gap for the ICE spark spread (it has load_shape blank), otherwise keep blank.
4. **Venue-neutral definitions of `baseload` and `peakload`.** The peakload definition says 07:00 to 19:00 (ICE); EEX peak is 08:00 to 20:00, so the stored definition disagrees with the EEX row. Option `optional/venue_neutral_load_shapes/` rewrites both definitions to say the hours are set by the venue (ICE and EEX hours both given). Recommendation: apply.
5. **New parameter code `listed_maturities`** (data, unit `count`) and the 15 maturity values. Recommendation: apply; reuse for ICE (R-172).
6. **New organisation ECC (ORG-0080) and three clearing_house roles.** Recommendation: apply. Structure suggestion (no action now): INSTRUMENT_INFO columns for trading hours and delivery hours would hold what now sits in notes.

## Sources consulted
https://www.eex.com/fileadmin/EEX/Downloads/Rules/Contract_Specifications/20261120_EEX_Contract_Spezifications_0106a_E_FINAL.pdf (SRC-0228, fetched and read as text); https://www.eex.com/en/markets/power/power-futures (SRC-0009); https://www.eex.com/en/markets/trading-ressources/rules-and-regulations (SRC-0901, new); https://www.ecc.de/en/about-ecc/company (SRC-0900, new). Nothing relevant was in `research/manual_sources/`; no fetch failed.

## Applied
Applied 2026-12-16 (tag `r078`; backup `research/backups/2026-12-16-pre-r078/`) from `research/drafts/R-078/approved/` (main drafts plus `optional/venue_neutral_load_shapes`, via `scripts/merge_options.py`). Questions decided per the recommendations above, except Q3 (TB2 load shape left blank, no new code); see `research/review_queue.md`.
