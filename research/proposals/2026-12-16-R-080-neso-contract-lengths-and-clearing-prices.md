# R-080 Contract lengths and clearing prices for NESO services
**Backlog item:** R-080
**Status:** pending review
**Date:** 2026-12-16

## Summary
NESO services are bought in daily auctions in short fixed windows, so the contract length is the window length. I drafted 14 SUB_MARKET rows (one `auction_window` per mechanism for DC/DM/DR, Static FFR, QR, SR, BR and the closed STOR), the six EFA block times as 42 DELIVERY_WINDOW rows, and 12 monthly average clearing prices (Aug and Sep 2026) from NESO's Monthly Balancing Cost Reports. Drafts: `research/drafts/R-080/approved/` (builder `research/drafts/R-080/build_r080.py`). Dry run: validator 0 errors after a version-date fix (12 warnings, none new). `CSV/` untouched. IDs used: SUB-000800..813, DWN-000400..441, PAR-001150..1161, SRC-1100..1101, CIT-010000..010160.

| Table | Rows |
|---|---|
| SOURCES | 2 (SRC-1100 Aug 2026, SRC-1101 Sep 2026 Monthly Balancing Cost Report) |
| SUB_MARKET | 14 |
| DELIVERY_WINDOW | 42 |
| PARAMETER_VALUES | 12 |
| CITATIONS | 161 |

## What the sources say
- **EFA blocks.** Response Procurement Rules v6 (SRC-0047) define a Response Window as each consecutive four-hour period from 23:00 and the Service Day as 24 hours from 23:00; the Provider Guidance v14 (SRC-0281) example shows EFA 1 as 23:00 to 03:00; Static FFR Guidance (SRC-0255) states six four-hour windows running 23:00 to 23:00. No source lists all six times in a table, so EFA 2..6 are derived (citation confidence medium, EFA 1 high). Windows added for MEC-0001..0006 and MEC-0009 (6 each).
- **Contract length.** One contract per unit, per window and product: Response para 12.4 (4 h), Static FFR para 12.3 (EFA block, 4 h), QR para 13.4, SR para 13.4 (30 min), BR para 12.4 (30 min; Guidance says 48 windows a day). STOR: one-day contracts, daily pay-as-clear auction, closes 05:00 for 05:00-05:00 delivery, last auction 30 March 2026 (NESO STOR page, SRC-0148).
- **Timing** (in notes, not in `procurement_lead_time`, which differs by block): orders open 08:00 D-15 and close 14:00 the day before (Response, QR, SR, BR; results 16:00 for Response, 14:30 for QR/SR/BR); Static FFR opens 08:00 D-14, closes 11:00 D-1, results by 17:00.
- **Payment rates.** The Procurement Rules say the Maximum and Minimum Market Prices (price limits) are "notified in writing", and no NESO document I read states them, nor a fixed fee for any service. DFS, LCM, MFR and OFR pages give units only (OFR page: no amounts). Not stored. Only measured averages are published: the Aug 2026 report gives DM 4.22, DC 2.85, DR 1.73 and the Sep 2026 report DM 6.29, DC 4.27, DR 5.67 (monthly averages, GBP/MW/h).

## Questions for the human (each with a recommendation)
1. **Same average on High and Low rows.** The report gives one DC, DM and DR average, not High/Low. I stored it on both mechanisms with a qualifier (12 rows). Recommendation: keep. Alternative: store on the High rows only, or hold until a split exists.
2. **Unit.** NESO's report prints "GBP/MWh"; response is priced per MW per hour (Procurement Rules para 7.2.5). Stored `gbp_per_mw_h` with a note. Recommendation: keep; the unit is probably a typo in the report, but it is NESO's wording, so confidence is medium.
3. **Time series.** Monthly averages are only in text for the latest two months (other months are in charts). Recommendation: store monthly averages as PARAMETER_VALUES where a report states them, and open R-192 to decide on a results table (EAC auction results are daily and D15 excludes them).
4. **EFA 2..6 derived times.** Recommendation: keep (defined from a stated rule, flagged medium).
5. **STOR sub-market status `closed`.** Recommendation: keep.

## Not done
- Stability (Y-1, Y-4), DfC and restoration contract lengths: already R-134. DFS, LCM, OFR, MW Dispatch, MFR: no stated contract length or administered rate found (DFS procures per event; MFR prices are R-109). No DWN rows for the 30-minute QR/SR/BR windows (48 a day).

## New backlog items
R-192 (storage design for auction clearing-price time series), R-193 (back-fill monthly average prices from earlier Monthly Balancing Cost Reports, charts need manual reading), R-194 (find NESO notices of the EAC Maximum and Minimum Market Prices and the reserve price limits), R-195 (contract lengths for DFS, LCM, OFR, MW Dispatch).

## Sources consulted
NESO documents 378246, 384606, 364336, 378266, 369921, 378251, 303546, 384306, 372476, 276606, 379391, 379396, 277791, 352126, 189891, 134361; NESO pages for Fast Reserve, STOR, DFS and the Aug and Sep 2026 Monthly Balancing Cost Reports (https://www.neso.energy/august-2026-monthly-balancing-cost-report). `research/manual_sources/` had nothing relevant.

## Applied
Applied 2026-12-16 (tag `r080`; backup `research/backups/2026-12-16-pre-r080/`) from `research/drafts/R-080/approved/`. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`.
