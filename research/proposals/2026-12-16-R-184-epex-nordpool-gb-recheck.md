# R-184 · Re-check EPEX GB rows (MEC-0057..0061) and Nord Pool GB continuous (MEC-0066)

Status: drafted 2026-12-16, pending review. CSV/ untouched. Drafts: `research/drafts/R-184/` (builder `build_r184.py`), options in `research/drafts/R-184/optional/`.

## What was checked
- `research/manual_sources/`: the EPEX block-parameter sheet (last update 13 Dec 2023) and the GB DAA 1 (60') results page (last update 14 Dec 2026) were already used (R-077). No GB-IDA1 or GB DAA 2 (30') results page and no monthly results file have been saved, so no new evidence there.
- Current EPEX source found: the **February 2026 trading brochure** (PDF created 12 Feb 2026), still served at `https://www.epexspot.com/sites/default/files/download_center_files/21-03-09_Trading%20Brochure.pdf` (old file name, new content). It downloaded directly (sha256 9db199d1282eedd4); the earlier "blocked" problem applied to the web pages, not to this file. New source SRC-1250.
- Every value that rested on the July 2024 brochure (SRC-0194) is unchanged in the February 2026 edition:

| Row | Value | Feb 2026 brochure |
|---|---|---|
| MEC-0057 GB-IDA1 | order book closes 17:30 D-1, results 18:00, GMT/BST, limits -450/4500 | same (p.7, p.10) |
| MEC-0058 GB-IDA2 | closes 08:00, results 08:30 | same |
| MEC-0059 DAA 1 (60') | 09:20 GMT, results from 09:30, limits -9000/9000 | same (p.5) |
| MEC-0060 DAA 2 (30') | 15:30 GMT, results from 15:45, limits -500/6000 | same |
| MEC-0061 continuous | 24/7 on M7, GB lead time 15 min for 30 min contracts, limits -500/6000 | same (p.6) |

## Status findings
- MEC-0059: `live`, as of 2026-12-14 (GB DAA 1 (60') results for 15 Dec 2026, local copy; unchanged).
- MEC-0057, 0058, 0060, 0061: no source newer than February 2026 could be read (epexspot.com pages return 403 or reset; the market-results pages need a manual save). The February 2026 brochure and the 19 Jan 2026 annual results (SRC-0219) both present them as running, so `live` stands. The main draft cites the brochure but does **not** move `status_as_of` (the evidence is dated earlier than the stored 2026-11-24). Optional `bump_status_as_of` sets it to 2026-12-16 (date the current brochure was read).
- MEC-0066 (Nord Pool GB continuous): still no source that shows it trading or closed. New evidence is only that it is in the rulebook: the General Terms effective 17 Feb 2025 (SRC-1251) list the GB Continuous Intraday Market for the GB Market, next to the SEM-GB IDA1/IDA2 auctions; Nord Pool's intraday page says it "also offers intraday trading in the UK". The June 2026 report and the October 2026 GB article (already cited) stay silent. Status `live` kept, `status_as_of` left blank, three low-confidence citations added. No GB product specification newer than 18 April 2023 and no GB-specific 2026 notice were found.

## Drafts (main)
- SOURCES: SRC-1250 (EPEX Feb 2026 brochure), SRC-1251 (Nord Pool General Terms 17 Feb 2025).
- CITATIONS: CIT-011500..011529 (30 rows): gate-closure fields and notes for MEC-0057..0060 (high), lead time for MEC-0061, description support, status support (medium) and three low MEC-0066 status citations.
- DESCRIPTION_edits (5): "EPEX's 2024 trading brochure" becomes "February 2026" for MEC-0057..0061. MEC-0061 also now says GB trades 30-minute and, like every EPEX country, 60-minute contracts (the brochure lists 60 minute contracts for all countries; 15-minute for all but GB); the old text said 30-minute only.
- MARKET_INFO_edits (4): the notes of MEC-0057..0060 now cite the February 2026 brochure.
- No new IDs outside the allowed ranges; no new tables, codes or columns.

## Optional folders (each dry-run clean)
1. `bump_status_as_of`: status_as_of 2026-12-16 for MEC-0057, 0058, 0060, 0061 (CIT-011800..011803).
2. `continuous_trading_period`: MEC-0061 min 30 / max 60 minutes (CIT-011810, 011811). Medium confidence: the brochure also mentions block contracts on M7 without saying whether GB has them.
3. `mec0066_status_as_of`: MEC-0066 status_as_of 2026-12-16 (CIT-011820), low confidence. Not recommended: no source shows it trading.

## Questions (with recommendations)
1. Move status_as_of for the four EPEX rows to 2026-12-16? Recommend yes (option 1): the brochure is the current edition on EPEX's site and nothing contradicts it; but the evidence is a February 2026 document.
2. Store 30-60 minute trading period for MEC-0061? Recommend yes (option 2), blocks caveat noted.
3. MEC-0066: keep `live` with blank status_as_of? Recommend yes; do not use option 3.

## Not settled (follow-up)
- market_structure, auction_type and pricing_rule (pay_as_clear, sealed_double_sided) for MEC-0057..0060 and pay_as_bid for MEC-0061 have no GB-specific primary source: the brochure does not state them (R-137 follow-up; needs the EPEX Market Rules / GB auction operational rules).
- GB-IDA1 and GB DAA 2 (30') results pages and the EPEX trading-products page (403) still wanted in `research/manual_sources/`.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r184`, backup `research/backups/2026-12-16-pre-r184/`), main drafts plus options `bump_status_as_of` and `continuous_trading_period` (built with `scripts/merge_options.py`); Q1-Q3 decided by the main session as recommended (autonomous build mode).
