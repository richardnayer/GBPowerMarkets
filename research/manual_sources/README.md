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
| [~] saved, not yet used | `EPEX SPOT_Power Spot Auctions_Block Parameters.pdf` | EPEX SPOT Power Spot Auctions: Block Parameters | https://www.epexspot.com/sites/default/files/download_center_files/EPEX%20SPOT_Power%20Spot%20Auctions_Block%20Parameters.pdf | none yet (R-040) | epexspot.com blocks automated reads. Block products and trading periods for MEC-0057..0060 (R-040, R-077). |
| [ ] not found | `epex-monthly-results-2026-07.pdf` | EPEX SPOT monthly trading results, July 2026 (or latest) | https://www.epexspot.com (Media > Press releases / Market results) | none yet | Current status of the GB auctions and continuous market, MEC-0057..0061 (R-099). |
| [~] saved, not yet used | `Market Results _ EPEX SPOT.pdf` | EPEX SPOT GB-IDA1 market results page | https://www.epexspot.com/en/market-results (select GB, intraday auction) | none yet | Whether GB-IDA1 still runs (R-099). |
| [~] saved, not yet used | `Written Statements 2026-04-16.txt` | House of Commons written statements, 16 April 2026 (Carbon Price Support) | https://hansard.parliament.uk/html/Commons/2026-04-16/WrittenStatements | SRC-0117 | HTTP 403 to automated fetches; the source row is still "not opened" and has no publisher (X7 warning). |
| [~] saved, not yet used | `Intraday Auctions Market _ SEMOpx.pdf` and `SEMOpx Operating Procedures V9.0.docx` | SEMOpx market timings page | https://www.semopx.com/markets/intraday-market and the SEMOpx timings page | SRC row for semopx.com | Read only through a summariser; gate closure times conflict (17:30/08:00 vs 17:55/08:25), R-077 (b), R-061. |
| [ ] not found | `elexon-flexibility-market-catalogue.xlsx` (any export) | Elexon Flexibility Market Catalogue | https://www.elexon.co.uk/flexibility-markets/implementation-monitoring/flexibility-market-catalogue/ | none yet (R-014) | Power BI embed, unreadable by fetch. Only if you find a way to export or copy it; you noted it has no export option. |
| [ ] not downloaded | `bsc-section-q.pdf` (and `bsc-section-t.pdf`) | BSC Section Q (Balancing Mechanism Activities) and Section T (settlement of BM prices), current version (V50.0, effective 5 November 2026) | https://bscdocs.elexon.co.uk/bsc/bsc-section-q-balancing-mechanism-activities (use the page's Download PDF button; same for Section T) | none yet (R-133) | The page renders its text with JavaScript, so a fetch returns only the contents list. Needed for BM acceptance rules, pricing rule (pay-as-bid or not) and gate closure; the BM `pricing_rule` is blank until read. |

Not listed: the NESO document 365006 (password-protected PDF, R-089); a browser download won't help unless NESO
publishes an open copy.
