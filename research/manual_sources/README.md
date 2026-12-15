# Manual sources

Documents the researcher could not fetch automatically (blocked, server error, or not text-extractable).
Download each one in a browser and save it in this folder under the file name given (any name is fine; update the table). The researcher
reads files here before trying the web, and cites them by their URL and SOURCES row as usual.

Downloaded files are **not committed** (see `.gitignore`): most publishers' terms reserve copyright, and the
dataset will be published. Only this README is tracked. Facts and links go into the database; the
documents themselves stay local.

When a fetch fails, the researcher adds a row to the table below rather than guessing the content.
When a file has been used, tick it off (keep the row, so the list records what was read from a local copy).

| Status | File | What | Where to get it | Source row | Why it's needed |
|---|---|---|---|---|---|
| [x] used 2026-12-14 (R-004 batch 8) | `fmr-pd-product-definitions v4.2.pdf` | Elexon FMR-PD Product Definitions v4.2 | https://bscdocs.elexon.co.uk/flex-market/flexibility-market-rules/fmr-pd-product-definitions (use the page's PDF or print to PDF) | SRC-0026 | Table 3 was read through a summariser; the PDF download returned HTTP 500. Needed before any DSO row is marked verified (R-004 batch 8 Q2, R-015, R-101). |
| [x] used 2026-12-15 (R-077) | `EPEX SPOT_Power Spot Auctions_Block Parameters.pdf` | EPEX SPOT Power Spot Auctions: Block Parameters | https://www.epexspot.com/sites/default/files/download_center_files/EPEX%20SPOT_Power%20Spot%20Auctions_Block%20Parameters.pdf | SRC-0400 (R-077; clears the R-040 EPEX part) | epexspot.com blocks automated reads. Block products and trading periods for MEC-0057..0060 (R-040, R-077). |
| [ ] not found | `epex-monthly-results-2026-07.pdf` | EPEX SPOT monthly trading results, July 2026 (or latest) | https://www.epexspot.com (Media > Press releases / Market results) | none yet | Current status of the GB auctions and continuous market, MEC-0057..0061 (R-099). |
| [x] used 2026-12-15 (R-077) | `Market Results _ EPEX SPOT.pdf` | EPEX SPOT market results page; the saved copy is GB DAA 1 (60'), delivery 15 December 2026, not GB-IDA1 (a GB-IDA1 and a GB DAA 2 (30') page are still wanted, R-099/R-137) | https://www.epexspot.com/en/market-results (select GB, intraday auction) | SRC-0401 | Whether GB-IDA1 still runs (R-099). |
| [~] saved, not yet used | `Written Statements 2026-04-16.txt` | House of Commons written statements, 16 April 2026 (Carbon Price Support) | https://hansard.parliament.uk/html/Commons/2026-04-16/WrittenStatements | SRC-0117 | HTTP 403 to automated fetches; the source row is still "not opened" and has no publisher (X7 warning). |
| [x] used 2026-12-15 (R-077) | `Intraday Auctions Market _ SEMOpx.pdf` and `SEMOpx Operating Procedures V9.0.docx` | SEMOpx market timings page | https://www.semopx.com/markets/intraday-market and the SEMOpx timings page | SRC-0223 (page) and SRC-0402 (Operating Procedures v9.0) | Read in full: 17:30/08:00 confirmed; 17:55/08:25 appears in neither (R-077). |
| [ ] not downloaded | `epex-trading-brochure-2024.pdf` | EPEX SPOT trading brochure (the July 2024 / December 2024 edition) | https://www.epexspot.com/sites/default/files/2024-07/Trading%20brochure%20July%202024.pdf (a December 2024 edition: https://epexspot.com/sites/default/files/2024-12/_Trading%20brochure%202024%20December%20%281%29.pdf) | SRC-0194 (R-137) | epexspot.com resets automated connections. Source of the EPEX gate closures, price limits and delivery facts for MEC-0057..0061 (read only once, in R-004 batch 4); needed to verify them and to fill the still-uncited market_structure, auction_type and pricing_rule values. |
| [ ] not found | `elexon-flexibility-market-catalogue.xlsx` (any export) | Elexon Flexibility Market Catalogue | https://www.elexon.co.uk/flexibility-markets/implementation-monitoring/flexibility-market-catalogue/ | none yet (R-014) | Power BI embed, unreadable by fetch. Only if you find a way to export or copy it; you noted it has no export option. |
| [ ] not downloaded | `bsc-section-q.pdf` (and `bsc-section-t.pdf`) | BSC Section Q (Balancing Mechanism Activities) and Section T (settlement of BM prices), current version (V50.0, effective 5 November 2026) | https://bscdocs.elexon.co.uk/bsc/bsc-section-q-balancing-mechanism-activities (use the page's Download PDF button; same for Section T) | none yet (R-133) | The page renders its text with JavaScript, so a fetch returns only the contents list. Needed for BM acceptance rules, pricing rule (pay-as-bid or not) and gate closure; the BM `pricing_rule` is blank until read. |
| [ ] not downloaded | `ena-rationalisation-of-dso-flexibility-products-2024-12.pdf` | ENA, Rationalisation of DSO flexibility products (December 2024) | https://www.energynetworks.org/assets/images/202412-rationalisation-of-dso-flexibility-products-(1)-(2).pdf | none yet (R-141) | HTTP 403 to automated fetches. A search snippet says NGED retires its SU (Blocks) product at the end of the 2024 rounds; needed to define SU_SPP, SU_SEP and the legacy Sustain, Secure, Dynamic, Restore directions for NGED (R-068, R-141). |

Not listed: the NESO document 365006 (password-protected PDF, R-089); a browser download won't help unless NESO
publishes an open copy.
