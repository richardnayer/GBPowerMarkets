# R-004 batch 4: DESCRIPTION summaries for the Balancing Mechanism, OTC and the exchange auctions and continuous markets
**Backlog item:** R-004 (batch 4)
**Status:** pending review
**Date:** 2026-11-24

## Summary
Drafts 11 `proposed` DESCRIPTION rows: MEC-0026 (Bids & Offers, the Balancing Mechanism), MEC-0033 and MEC-0034 (OTC physical and financial), MEC-0057..0061 (EPEX SPOT GB IDA1, IDA2, day-ahead 60 min and 30 min, continuous intraday) and MEC-0064..0066 (SEM-GB IDA1 and IDA2, GB continuous intraday). MEC-0062 and MEC-0063 already have rows and are skipped; none of the mechanisms is deprecated. Also 3 SOURCES and 15 CITATIONS rows. No MILESTONE rows (none needed). `CSV/` is not changed; no status edits (R-006 batch 3 owns them).

Drafts: `research/drafts/R-004/batch4/` (`DESCRIPTION.csv`, `SOURCES.csv`, `CITATIONS.csv`, generator `build_batch4.py`).

IDs used: SRC-0193..SRC-0195, CIT-000944..CIT-000958. Next free: SRC-0196, CIT-000959, MIL-000027.

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0026 | summary_paragraph | no row | BM: half-hour periods, bids and offers, BM Units, BOAs, link to imbalance settlement | SRC-0037, SRC-0193 |
| DESCRIPTION | MEC-0033, 0034 | summary_paragraph | no row | OTC physical (delivery) vs financial (hedge, no delivery); Dec 2023 | SRC-0041 |
| DESCRIPTION | MEC-0057, 0058 | summary_paragraph | no row | EPEX GB IDA1 (17:30) and IDA2 (08:00), results, limits, ECC | SRC-0194 |
| DESCRIPTION | MEC-0059, 0060 | summary_paragraph | no row | EPEX GB day-ahead 60 min (09:20 GMT) and 30 min (15:30 GMT) | SRC-0194 |
| DESCRIPTION | MEC-0061 | summary_paragraph | no row | EPEX GB continuous on M7, 30 min contracts, 15 min lead time | SRC-0194 |
| DESCRIPTION | MEC-0064, 0065 | summary_paragraph | no row | Nord Pool SEM-GB IDA1 and IDA2 | SRC-0060, SRC-0195 |
| DESCRIPTION | MEC-0066 | summary_paragraph | no row | Nord Pool GB continuous: order matching and ranking, GBP | SRC-0008, SRC-0195 |
| SOURCES | SRC-0193 | new | none | Elexon Balancing Mechanism page | https://www.elexon.co.uk/operations-settlement/balancing-and-settlement/balancing-mechanism/ |
| SOURCES | SRC-0194 | new | none | EPEX SPOT Trading brochure 2024 (PDF) | https://www.epexspot.com/sites/default/files/2024-07/Trading%20brochure%20July%202024.pdf |
| SOURCES | SRC-0195 | new | none | Nord Pool Intraday Market Regulations (Sept 2025) | https://www.nordpoolgroup.com/49efe0/globalassets/download-center/rules-and-regulations/intraday-market-regulations-september-2025.pdf |
| CITATIONS | CIT-000944..000958 | new | none | 15 `description` rows | as above |

Reused (not duplicated): SRC-0037 (NESO BM page), SRC-0041 (Ofgem liquidity call for input), SRC-0060, SRC-0008. All four were re-read today and keep their rows.

Wording: the EPEX times are given as "EPEX's 2024 trading brochure shows" because the brochure is a 2024 edition. No scheduled changes are described.

## Contradictions and gaps in existing data (not changed)
1. **MEC-0060 GB Day Ahead 30 min Auction, MARKET_INFO gate closure 09:20 GMT (offset -1).** The EPEX brochure (SRC-0194) puts the 30 min auction at 15:30 GMT; 09:20 is the 60 min auction (MEC-0059). The value looks copied across (R-077 / R-061).
2. **Gate-closure time zone.** The brochure gives the GB intraday auction times as "GMT/BST" (17:30 and 08:00) and the day-ahead times as GMT. MARKET_INFO stores `GMT` literally for MEC-0059..0065. R-061 should settle this. The Nord Pool article (SRC-0060) quotes CET (18:30, 09:00), which matches 17:30 and 08:00 UK time only in winter.
3. **SEMOpx timings (11:43 DAM, 17:55 IDA1, 08:25 IDA2, GMT/BST) differ from the 17:30 / 08:00 gate closures** for MEC-0064/0065 and MEC-0057/0058. The SEMOpx timings page was read through a summariser and does not tie the times to GB (SEMOpx's home page does not mention GB); not used. Needs the SEMOpx or Nord Pool SEM-GB rules (R-026).
4. **MEC-0064/0065 notes name EUPHEMIA** (unconfirmed, R-026). Nord Pool's Intraday Market Regulations (SRC-0195, s7.3) describe the social-welfare algorithm for SIDC auctions only, so the summaries state no algorithm.
5. **MEC-0057/0058 MARKET_INFO** have blank gate closure; the brochure supports 17:30 and 08:00 (R-077 can fill them). `pricing_rule = pay_as_clear` is neither supported nor contradicted by the brochure (it says only "blind auction"); not cited.
6. **MEC-0061:** `pay_as_bid` is consistent with continuous matching but no source read states it; MARKET_INFO trading period is blank, and the brochure gives 30-minute GB contracts (lead for R-077).
7. **MEC-0066** summary rests mainly on the Nord Pool rulebook (SRC-0195, generic to all Nord Pool intraday markets, with GB prices in GBP). SRC-0008 mentions GB intraday only through a link. Whether the N2EX and GB half-hour services still run is R-006 batch 3.
8. **MEC-0026:** `direction` is blank (BM is both ways). The NESO BM page as read says the auction gate "opens 60 to 90 minutes before real time" and gives a growth percentage that does not match its own figures; both look garbled in the summariser and are not used. Elexon's page does not describe acceptances. BSC Section Q is the primary rule source to read later (gate closure, bid-offer pairs).
9. **MEC-0033/0034:** `direction` is blank for MEC-0033 and `not_applicable` for MEC-0034. SRC-0041 does not speak to direction. Leads for R-079: standard contract forms and settlement type.
10. Existing summaries for MEC-0062/0063 give 15:30 CET for MEC-0063; MARKET_INFO says 14:30 GMT. These agree (15:30 CET is 14:30 GMT). Not changed.

## Confidence and caveats
- epexspot.com pages returned HTTP 403 or connection resets to the fetch tool. The EPEX facts come from one brochure PDF (a 2024 edition; text extracted locally with `pdftotext`), so times, price limits and lead times may since have changed; check at review. A December 2024 brochure was password-protected and was not read.
- The Nord Pool rulebook PDF has tracked-change artefacts ("Effective from 13 June September 2024"); only stable facts are used (order ranking, GBP quoting, auction price from curve crossing).
- Elexon and NESO web pages were read through a page summariser; the Ofgem document and the two PDFs were read as extracted text.
- The OTC summaries rest on one Ofgem document. No FCA or legislation page was read; no standard contract form is named because no source read says so.

## Follow-up
- Read BSC Section Q and NESO BM guidance for MEC-0026 gate closure and acceptance rules.
- R-077: add gate closure and trading period from SRC-0194; correct MEC-0060 gate closure (item 1).
- R-026: read the SEMOpx or Nord Pool SEM-GB product specifications for algorithm and timings.
- Re-check the EPEX site for current GB auction times (the brochure is from 2024).

## Test
`python scripts/apply_research.py --item R-004 --tag r004-b4 --proposal research/proposals/2026-11-24-R-004-description-batch4.md --drafts research/drafts/R-004/batch4 --dry-run`

## Applied

Approved 2026-11-30 as drafted (EPEX 2024 brochure accepted at medium confidence; refresh in R-099). MEC-0060 gate closure and the SEMOpx times to R-077; BSC Section Q for MEC-0026 to R-076. Applied with `scripts/apply_research.py` from `research/drafts/R-004/batch4/` (backup `research/backups/2026-11-30-pre-r004-b4/`, CHANGE_LOG +29).
