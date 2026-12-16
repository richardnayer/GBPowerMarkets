# R-024 Instrument details and clearing house for the ICE UK electricity contracts, MEC-0035..0039
**Backlog item:** R-024
**Status:** pending review
**Date:** 2026-12-16

## Summary
Filled `INSTRUMENT_INFO` (empty until now) for the five ICE Futures Europe contracts from ICE's own contract specification pages and spec PDFs (https://www.ice.com/api/productguide/spec/<id>/pdf, generated 15 December 2026), added ICE Clear Europe Limited as an organisation with a `clearing_house` role on each contract, confirmed two `has_underlying` links and added a third, and recorded the minimum trade size history. Drafts: `research/drafts/R-024/` (builder `build_r024.py`; alternative in `optional/direction_both/`). Dry run: `python scripts/apply_research.py --item R-024 --tag r024 --proposal research/proposals/2026-12-15-R-024-ice-instrument-info-clearing-house.md --drafts research/drafts/R-024 --dry-run` gives **validator 0 errors, 12 warnings** (none new); the optional folder also dry-runs clean. `CSV/` is untouched. `MARKET_INFO` has no rows for these mechanisms and the class `exchange_derivative` does not allow one (`has_market_info` = no), so nothing is cited there.

| Count | Value |
|---|---|
| New rows | INSTRUMENT_INFO 5, SOURCES 2 (SRC-0850..0851), ORGANISATIONS 1 (ORG-0075), MECHANISM_ORG_ROLE 5 (MOR-000850..854), MECHANISM_RELATIONSHIP 1 (REL-0280), PARAMETER_VALUES 7 (PAR-000850..856), CITATIONS 90 (CIT-007500..007589) |
| Edits | DESCRIPTION MEC-0035 (own-words rewrite), MECHANISM `status_as_of` MEC-0035 and MEC-0037, MECHANISM_RELATIONSHIP REL-0031 and REL-0032 (source and notes) |
| New lookup codes (for de-duplication with R-078) | LK_INSTRUMENT_TYPE `spread` (source SRC-0227); LK_PARAMETER `min_trade_size` (source SRC-0215). No new LK_LOAD_SHAPE, LK_SETTLEMENT_TYPE, LK_EXERCISE_STYLE or LK_UNIT codes. EEX should reuse `min_trade_size` and `future`/`financial` rather than add its own. |
| Not used | ELG, MIL, SUB, ORD ranges: nothing sourced (see "Not drafted") |

## INSTRUMENT_INFO values (all `proposed`)
| Mechanism | Type / exercise | Load shape | Code | Size | Tick | Settlement |
|---|---|---|---|---|---|---|
| MEC-0035 season options | option / european | baseload | UBS | 1 MW lot | GBP 0.01/MWh | blank |
| MEC-0036 UBL future | future / not_applicable | baseload | UBL | 1 MW lot | GBP 0.01/MWh | physical |
| MEC-0037 options | option / european | baseload | UBL | 1 MW lot | GBP 0.01/MWh | blank |
| MEC-0038 UPL future | future / not_applicable | peakload | UPL | 1 MW lot | GBP 0.01/MWh | physical |
| MEC-0039 spark spread | spread (new) / not_applicable | blank | UBL / M | blank | blank | blank |

Last trading rules (in words), the full size formula (1 MW x days or weekdays x 23/24/25 or 12 hours), delivery hours, listing cycles and strike increments are in the row `notes` and cited. Not stored: the pages give the 156-month and 26-season listing as tenors (R-172).

## Notes on the choices
- **Settlement type blank for the options and spark spread.** The option pages state no settlement method (exercise gives a UBL futures position, which is physically delivered); the spark spread settles "into underlying legs". A guessed `physical` or `financial` would be unsupported. The citation `context` rows record the gap.
- **Contract size is the 1 MW lot** (unit of trading), with the volume formula in notes, because `contract_size` has one number and the energy per contract varies with the month.
- **Spark spread tick and size blank.** The page says tick "0.01 pence/MWh" and price "Sterling and pence per MW", which are inconsistent, and the 3-lot minimum mixes electricity and gas lots. Minimum 3 (electricity leg) is in PARAMETER_VALUES.
- **Load shape for options** is taken from the underlying (the UBL base future) and cited at `medium`.
- **ICE Clear Europe.** The product pages list clearing venue `ICEU`; the UBL and UPL pages also name the "ICE Clear Europe Clearing Rules" (roles cited `high`). For the other three the mapping ICEU = ICE Clear Europe rests on ICE Clear Europe's own disclosure document being published as `ICEU_EMIR_Disclosure_Statement` (SRC-0851): `medium`, flagged in R-174. Organisation type `clearing_house` is cited to SRC-0851 (authorised CCP under UK EMIR, supervised by the Bank of England; the Bank of England page listing it as an authorised UK CCP was also read but not used, to avoid a new Bank of England organisation row); registry number to Companies House (SRC-0002).
- **Minimum trade size.** UBL and UPL: 3 MW to 29 January 2026, 1 MW from 30 January 2026 (circular 25/144, SRC-0215, "subject to regulatory processes"; product pages read 15 December 2026 show 1 lot). Options 1 MW, season options 1 MW (no history read), spark spread 3.
- **Relationships.** REL-0031 and REL-0032 (low/medium confidence from the original dataset) now cite the ICE pages, which say the options expire into the UBL future. REL-0280: spark spread has_underlying UBL. The gas leg is not a mechanism (R-173).
- **MEC-0035 description** was a near-verbatim copy of ICE's text; replaced by an own-words paragraph.
- **Status.** MEC-0035 and MEC-0037 get `status_as_of` 2026-12-15 (page live in ICE's product guide, no status statement; `medium`). MEC-0039 stays closed (milestone MIL-000035).

## Corrections
None to stored values. The earlier `direction` contradicts citations (CIT-000090..094) stay.

## Not drafted
`ELIGIBILITY` (who may trade: ICE membership rules not read; R-175), `SUB_MARKET` tenor rows (R-172), `MILESTONE` (no sourced launch dates), `MARKET_INFO` (class does not allow it), TECHNICAL `dispatcher`, `dispatch_method`, `pre_fault`, `post_fault` (`not_applicable` on all five, uncited, meaningless for a derivative; recommend leaving; a blank-out edit would be a structural decision).

## Questions for the human (recommendation for each)
1. **New code `spread`** in LK_INSTRUMENT_TYPE for the spark spread. Recommendation: apply. Alternative: leave `instrument_type` blank for MEC-0039.
2. **New code `min_trade_size`** in LK_PARAMETER, unit `mw` (1 lot = 1 MW) instead of a new `lots` unit. Recommendation: apply; R-078 should reuse it.
3. **`direction` for physically delivered contracts** (R-005/R-024 lead). Recommendation: keep `not_applicable` (long and short are the two sides of any derivative, not a service direction). Alternative: `optional/direction_both/MECHANISM_edits.csv` sets `both` on all five.
4. **`dispatcher` and `dispatch_method` `not_applicable`.** Recommendation: keep.
5. **Organisation ICE Clear Europe Limited (ORG-0075) with the Bank of England not added as an organisation.** Recommendation: apply; add the Bank of England as a regulator org later (R-174 or another item).
6. **Clearing roles for MEC-0035, 0037, 0039 at `medium`** (ICEU read as ICE Clear Europe). Recommendation: apply and let R-174 raise to high.
7. **Settlement type blank for options and spark spread.** Recommendation: leave blank (alternative: `physical` for options, as exercise gives a physically delivered future; unsourced).
8. **Status date edits for MEC-0035/0037.** Recommendation: apply.

## Sources consulted
https://www.ice.com/products/20788778/UK-Base-Electricity-Future-Gregorian and spec PDF (SRC-0010); .../20799523/... (SRC-0225); .../83049946/UK-Base-Electricity-Options (SRC-0226); .../83049566/UK-Base-Electricity-1x-Season-Options (SRC-0850); .../67738090/UK-Spark-Spread (SRC-0227); https://www.ice.com/publicdocs/circulars/25144.pdf (SRC-0215); https://www.ice.com/publicdocs/clear_europe/ICEU_EMIR_Disclosure_Statement.pdf (SRC-0851); Companies House 06219884 (SRC-0002); https://www.bankofengland.co.uk/financial-stability/financial-market-infrastructure-supervision/who-are-we (read, not cited); https://www.ice.com/clear-europe (read, does not describe the legal status). No local copies needed (research/manual_sources/ has nothing for ICE).

## Applied
Applied 2026-12-16 (tag `r024`; backup `research/backups/2026-12-16-pre-r024/`) from the main drafts; `optional/direction_both` not used. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`.
