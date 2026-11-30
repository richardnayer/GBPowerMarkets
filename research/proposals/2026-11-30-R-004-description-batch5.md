# R-004 batch 5: DESCRIPTION summaries for the futures
**Backlog item:** R-004 (batch 5)
**Status:** pending review
**Date:** 2026-11-30

## Summary
Drafts 7 `proposed` DESCRIPTION rows for the futures family rows: MEC-0036 (ICE UK Base Future), MEC-0037 (ICE UK Base Options), MEC-0038 (ICE UK Peak Future), MEC-0039 (ICE UK Spark Spread, past tense: closed), MEC-0040 (EEX GB Base), MEC-0047 (EEX GB Peak) and MEC-0054 (EEX GB TB2; the launch is described as the date EEX confirmed, not as done). Skipped: MEC-0035 (has a row) and the 14 deprecated rows (MEC-0041..0046, 0048..0053, 0055, 0056). Also 5 SOURCES and 14 CITATIONS rows. No MILESTONE rows (MIL-000035/36 already exist). `CSV/` is not changed; no status edits.

Drafts: `research/drafts/R-004/batch5/` (`DESCRIPTION.csv`, `SOURCES.csv`, `CITATIONS.csv`, generator `build_batch5.py`).

IDs used: SRC-0225..SRC-0229, CIT-001041..CIT-001054. Unused of the reserved ranges: SRC-0230..0244, CIT-001055..001099, MIL-000037..000044. No new R-numbers.

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0036 | summary_paragraph | no row | UBL: flat 1 MW physical delivery, GBP/MWh, 156 months, ICE Clear Europe, minimum trade 3 to 1 lot | SRC-0010, SRC-0215 |
| DESCRIPTION | MEC-0037 | summary_paragraph | no row | European options on UBL, strikes, last trading, automatic exercise | SRC-0226 |
| DESCRIPTION | MEC-0038 | summary_paragraph | no row | UPL: peak 07:00-19:00 Mon-Fri, same terms | SRC-0225, SRC-0215 |
| DESCRIPTION | MEC-0039 | summary_paragraph | no row | spark spread (gas leg vs UBL), delisted 12 Dec 2025 (past tense) | SRC-0227, SRC-0215 |
| DESCRIPTION | MEC-0040 | summary_paragraph | no row | EEX GB base, financially settled, maturities | SRC-0228, SRC-0009 |
| DESCRIPTION | MEC-0047 | summary_paragraph | no row | EEX GB peak 08:00-20:00, week to year only | SRC-0228 |
| DESCRIPTION | MEC-0054 | summary_paragraph | no row | EEX GB TB2 index, settlement; go-live date confirmed | SRC-0228, SRC-0229, SRC-0218, SRC-0216 |
| SOURCES | SRC-0225..0227 | new | none | ICE product pages for UPL, UK Base Electricity Options and UK Spark Spread | ice.com/products/20799523, /83049946, /67738090 |
| SOURCES | SRC-0228 | new | none | EEX Contract Specifications release 0106a (20 Nov 2026) | https://www.eex.com/fileadmin/EEX/Downloads/Rules/Contract_Specifications/20261120_EEX_Contract_Spezifications_0106a_E_FINAL.pdf |
| SOURCES | SRC-0229 | new | none | EEX TBx webinar slides, 17 Sep 2026 | https://www.eex.com/fileadmin/EEX/Markets/Power_Derivates_Market/Power_Renewables/20260917_EEX_-_TBx_Webinar.pdf |
| CITATIONS | CIT-001041..001054 | new | none | 14 `description` rows | as above |

Reused (not duplicated): SRC-0009, SRC-0010, SRC-0215, SRC-0216 and SRC-0218. For SRC-0218 I read the `/en/` address of the same EEX page (the row has `/de/`); the content matched. Note that the EEX specification URL carries the release number and the older release (0104a) now returns 404; if EEX replaces 0106a, the URL will need refreshing.

## Contradictions and gaps in existing data (not changed)
1. **EEX settlement type.** The EEX specification (SRC-0228, s1.1.2.1 and 1.1.2.2) says GB power futures are financially fulfilled and that no physically fulfilled EEX power futures can currently be traded via the order book. EEX's power futures web page (SRC-0009) lists "Cash settlement/ Physical fulfilment", and CIT-000095..000111 (the `commodity` citations for MEC-0040..0056) rest on it. The summaries follow the specification. R-078 should use the specification for `settlement_type` (financial).
2. **MEC-0047 sub-markets.** SUB-000010 (Day) and SUB-000011 (Weekend) exist under EEX GB Power Peak Futures, but the specification lists only Week, Month, Quarter, Season and Year for GB peak (s1.1.5, 1.1.8 and the ISIN table). Base has all seven tenors (matches SUB-000003..000009) and TB2 has Month, Quarter and Year (matches SUB-000017..000019). Suggest checking the two peak rows in R-078 (the old rows MEC-0048 and MEC-0049 came from the legacy list).
3. **Season tenor horizon.** SRC-0228 s1.1.8: GB season futures are listed for up to 6 full seasons. A fact for SUB_MARKET lead time or maximum horizon work.
4. **MEC-0039 product page.** The ICE page (SRC-0227) still reads as an active listing and carries no delisting notice; the closure rests on circular 25/144 (SRC-0215, MIL-000035). The page was last used for the contract description only.
5. **MEC-0038 page wording.** ICE's UPL page still names National Grid as the transmission system operator (NESO has held the role since 2024). Not used in the summary.
6. **Status fields.** MEC-0037 and MEC-0054 have `status` `live` with no `status_as_of` and `record_status` draft (not covered by R-006 batch 3; for R-099). MEC-0054's launch is `planned` (MIL-000036); the summary says only that EEX confirmed 21 September 2026. The EEX notice (11 Sep 2026) and the webinar header "Live 21 September 2026" both predate the date; no source read reports trading as started.
7. **TB2 index basis.** The specification (SRC-0228 footnote 1) says the GB TB2 index uses two highest and two lowest 60-minute periods until GB introduces 15-minute MTUs. The webinar's GB row (SRC-0229 slide 8) shows both "2 x 60-min" and "8 x 15-min" without saying when each applies; the specification is used and the summary says only that the index is expected to move to 15-minute periods.
8. **Base and peak reference price.** No source read names the exact reference auction for the base and peak GB futures (the spec says "the mean value of all auction prices of the Day-Ahead contracts traded for the respective market area"). The TB2 reference (EPEX SPOT GB 60-minute auction) is on SRC-0218. The summaries do not name an auction for base and peak.
9. **EEX trading hours.** SRC-0009 gives 8:00-18:00 CET for exchange trading, but it may be a page-wide statement across EEX power futures; not used.
10. **MEC-0035** (existing row) describes the 1x Season option; MEC-0037 covers ICE's UK Base Electricity Options (product 83049946), which lists a monthly series. Whether the two belong in one family is a structure question; I did not change either.

## Contract facts for R-024 and R-078 (INSTRUMENT_INFO not drafted)
- **ICE UBL** (SRC-0010, SRC-0215): symbol UBL, hub UK Grid, MIC IFEU, 1 lot = 1 MW (contract size 1 MW x days x 23, 24 or 25 hours), tick GBP 0.01/MWh, physical delivery via ECVN, baseload (all hours), minimum futures trade 1 lot (3 lots until 30 Jan 2026), last trading 17:00 LLT two business days before delivery, daily settlement price from 16:05-16:15 London, ICE Clear Europe, up to 156 months.
- **ICE UPL** (SRC-0225): same pattern, peakload 07:00-19:00 LLT Monday-Friday, 12 hours per weekday, clearing admin name "UK Peak Greg".
- **ICE UK Base Electricity Options** (SRC-0226): option on UBL, European exercise style, premium futures style, GBP 0.01 tick, 1 lot = 1 MW, minimum 10 strikes at GBP 1.00 steps, last trading when the underlying intraday settlement is set (five calendar days before the contract month), automatic exercise if one tick or more in the money, clearing admin name "O-UK Base Greg". The page shows the symbol as UBL (the underlying's).
- **ICE UK Spark Spread** (SRC-0227): symbol UBL / M, screen name "UK Spark Spr (NBP)", settles "into underlying legs", delisted 12 Dec 2025.
- **EEX GB futures** (SRC-0228): financial fulfilment only; base 00:00-24:00, peak 08:00-20:00 local time; 1 MW lot, 24 MWh per base day and 12 MWh per peak day; GBP 0.01/MWh tick; ECC clearing; ISIN and exchange codes in the specification's table (for example base month FUB3, peak month FUBY, TB2 month FUP4; the codes and names in that table extract in staggered order, so check against the PDF before storing). GB TB2 codes in the webinar-linked page: UT2M, UT2Q, UT2Y (SRC-0218, from the web page as read). Last trading day: base week is the Friday of the delivery week; month is the day the spot auction for the last delivery day is held; quarter, season and year are the third exchange day before delivery starts (s1.1.2 of the last-trading section).
- **TB2**: 2 MWh per delivery day per MW lot, cash-settled via ECC, maturities current plus 9 months, 11 quarters and 6 years (SRC-0229, SRC-0228).

## Confidence and caveats
- ICE pages were read through a page summariser; the circular and the two EEX PDFs were read as extracted text (pdftotext). The ICE UPL "1 lot" figure agrees with the circular; a search summary had shown an older "3 lots" figure from a test copy, which I did not use.
- The EEX specification is the English courtesy translation (the German version is binding).
- The spark spread's heat rate and settlement come from a summarised page at medium confidence.

## Follow-up
- R-078: settlement type, peak Day/Weekend sub-markets, SUB_MARKET lead times, ECC clearing role.
- R-024: ICE contract fields (above), clearing_house role.
- R-099: statuses of MEC-0037 and MEC-0054, and the delisting/launch milestones.

## Test
`python scripts/apply_research.py --item R-004 --tag r004-b5 --proposal research/proposals/2026-11-30-R-004-description-batch5.md --drafts research/drafts/R-004/batch5 --dry-run`

## Applied

Approved 2026-11-30 as drafted; EEX settlement type and peak tenors passed to R-078. Applied with `scripts/apply_research.py` from `research/drafts/R-004/batch5/` (backup `research/backups/2026-11-30-pre-r004-b5/`, CHANGE_LOG +26).
