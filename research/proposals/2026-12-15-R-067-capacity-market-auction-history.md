# R-067 Capacity Market auction history on MEC-0029 (T-4, T-3, T-1, Early and TA auctions, 2014 to 2025)
**Backlog item:** R-067
**Status:** pending review
**Date:** 2026-12-15

## Summary
Added the full history of Capacity Market auctions before 2026 (22 auctions: 10 T-4, 1 T-3, 8 T-1, 1 Early Auction, 2 Transitional Arrangements) as parameter values and milestones on MEC-0029, keyed to the existing T-1 and T-4 sub-markets (SUB-000001, SUB-000002) and to three new closed sub-markets for the one-off auction types (SUB-000350 T-3, SUB-000351 Early Auction, SUB-000352 Transitional Arrangements). Clearing price and capacity awarded come from the Deloitte Auction Monitor reports on GOV.UK (exact MW); targets and price caps come from Ofgem's annual reports on the Capacity Market. Nothing needed a manual source (`research/manual_sources/` holds nothing on the Capacity Market; GOV.UK and Ofgem fetched normally). The 2022/23 T-1 and 2025/26 T-4 (both held February 2022) have no Auction Monitor report on GOV.UK that I could find, so their price and volume come from Ofgem (volume to Ofgem's rounding).

| Count | Value |
|---|---|
| New SUB_MARKET rows | 3 (SUB-000350..352), `auction_window`, status `closed` as of 2026-12-15 |
| New PARAMETER_VALUES | 70 (PAR-000600..669): 22 `clearing_price`, 22 `capacity_procured`, 13 `target_capacity`, 13 `price_cap` |
| New MILESTONE | 20 `auction_held` (MIL-000200..219), all actual, day precision |
| New SOURCES | 27 (SRC-0650..0676): 20 Auction Monitor reports (publisher DESNZ ORG-0007), 7 Ofgem annual reports (ORG-0008) |
| New CITATIONS | 123 (CIT-005500..005622): 114 high, 9 medium, none low |
| In `optional/` | 2 `auction_held` milestones for the two TA auctions, with their 2 citations (placeholder ids, see Q1) |
| Dry run | `apply_research.py --dry-run` on `research/drafts/R-067/approved/`: validator 0 errors, 12 warnings (the same 12 as in CSV/ today; none new) |

## Auction table (what was stored)
Dates are the day the clearing round closed (same convention as the existing 2026 milestones MIL-000040/41). Prices GBP per kW per year; MW are de-rated capacity awarded agreements. Delivery year runs 1 October to 30 September.

| Auction (sub-market) | Delivery year | Date | Price | Capacity awarded | Target | Cap | Source of price and MW |
|---|---|---|---|---|---|---|---|
| T-4 | 2018/19 | 2014-12-18 | 19.40 | 49,258.938 MW | not stored | not stored | Monitor 2014 |
| T-4 | 2019/20 | 2015-12-10 | 18.00 | 46,353.569 | not stored | not stored | Monitor 2015 |
| T-4 | 2020/21 | 2016-12-09 | 22.50 | 52,425.302 | not stored | not stored | Monitor 2016 |
| T-4 | 2021/22 | 2018-02-08 | 8.40 | 50,410.119 | 49.2 GW | 75 | Monitor 2017 T-4 |
| T-3 (new sub-market) | 2022/23 | 2020-01-31 | 6.44 | 45,058.832 | not stored | not stored | Monitor T-3 |
| T-4 | 2023/24 | 2020-03-06 | 15.97 | 43,748.988 | not stored | not stored | Monitor 2019 T-4 |
| T-4 | 2024/25 | 2021-03-10 | 18.00 | 40,819.895 | 40.1 GW | 75 | Monitor 2020 T-4 |
| T-4 | 2025/26 | 2022-02-22 | 30.59 | 42.4 GW (rounded) | 42.1 GW | 75 | Ofgem 2020/21 and 2021/22 report |
| T-4 | 2026/27 | 2023-02-21 | 63.00 | 43,000.955 | 43.9 GW | 75 | Monitor T-4 2026/27 |
| T-4 | 2027/28 | 2024-02-27 | 65.00 | 42,830.829 | 44.0 GW | 75 | Monitor T-4 2027/28 |
| T-4 | 2028/29 | 2025-03-11 | 60.00 | 43,055.073 | 43.7 GW | 75 | Monitor T-4 2028/29 |
| T-1 | 2018/19 | 2018-02-01 | 6.00 | 5,782.892 | 4.9 GW | 75 | Monitor 2017 T-1 |
| T-1 | 2019/20 | 2019-06-12 | 0.77 | 3,626.196 | 3,684 MW | 75 | Monitor 2018 T-1 |
| T-1 | 2020/21 | 2020-02-07 | 1.00 | 1,024.409 | not stored | not stored | Monitor 2019 T-1 |
| T-1 | 2021/22 | 2021-03-02 | 45.00 | 2,252.116 | 2.4 GW | 75 | Monitor 2020 T-1 |
| T-1 | 2022/23 | 2022-02-15 | 75.00 | 4.996 GW (rounded) | 5.361 GW | 75 | Ofgem 2020/21 and 2021/22 report |
| T-1 | 2023/24 | 2023-02-14 | 60.00 | 5,782.777 | 5.8 GW | 75 | Monitor T-1 2023/24 |
| T-1 | 2024/25 | 2024-02-20 | 35.79 | 7,639.609 | 7.7 GW | 75 | Monitor T-1 2024/25 |
| T-1 | 2025/26 | 2025-03-05 | 20.00 | 7,936.289 | 7.5 GW | 75 | Monitor T-1 2025/26 |
| Early Auction (new) | 2017/18 | 2017-02-03 | 6.95 | 54,433.634 | not stored | not stored | Monitor EA 2017 |
| Transitional Arrangements (new) | 2016/17 | 2016-01-27 | 27.50 | 802.710 | n/a | n/a | Monitor TA 2016 |
| Transitional Arrangements | 2017/18 | 2017-03-22 | 45.00 | 312.171 | n/a | n/a | Monitor TA 2017 |

The 2026/27 T-1 and 2029/30 T-4 (and the 2027/28 and 2030/31 targets and caps) were already in CSV/ (R-059) and are not repeated. Every price was cross-checked against Ofgem's table 1 to 4 in the 2025/26 annual report: all 22 agree.

## Findings and discrepancies worth knowing
- **Ofgem labels its annual reports by the year they cover, not the delivery year.** "The 2022/23 T-4 cleared at 63" means the February 2023 auction for delivery year 2026/27. The mapping to delivery years above was checked against the auction dates and the Auction Monitor titles.
- **First T-4 auction date.** Ofgem's table 1 (2025/26 report) gives 02-Jan-15 for the 2018/19 T-4; that is the date the monitor report was published. The clearing round closed on 18 December 2014 (auction 16 to 18 December). I used the monitor report and noted the discrepancy on the SOURCES row for Ofgem's 2018/19 report (SRC-0671).
- **Ofgem text slip.** Paragraph 1.21 of the 2025/26 report says the June 2019 T-1 was "for delivery of capacity in 2020/21"; its own table 2, the monitor report and the 2018 label all say 2019/20. Used 2019/20.
- **The T-3.** The 2018 T-4 auction (delivery year 2022/23) was suspended, and a T-3 auction was held in its place on 30 to 31 January 2020 (price 6.44, 45.06 GW). It does not fit "T-4", so it has its own sub-market, SUB-000350, with a `P3Y` lead time from the monitor report title. Its contract length is blank (no source read).
- **Early Auction** is "Supplementary Capacity Auction 2017" on GOV.UK; Ofgem calls it "Early Auction". Name used: Early Auction.
- **Monitor report quirks.** The GOV.UK attachment for the March 2021 T-4 is titled "(T-1)" but is the T-4 report; the T-3 file name says 2021_22 but is for 2022/23; the June 2019 T-1 PDF has spaced-out text (read after removing spaces). All noted on the SOURCES rows.
- **Capacity awarded is the monitor's "aggregate Bidding Capacity of Capacity Agreements"**, i.e. de-rated MW, consistent with the existing R-059 rows (7,192.317 MW for the 2026/27 T-1).
- **Price cap.** Ofgem states GBP 75/kW/yr for every auction from the 2017 T-4 onwards; the 2014 to 2016 caps and the 2020/21 T-1, 2022/23 T-3 and 2023/24 T-4 caps and targets are not stored (not in any source read; Ofgem's 2019/20 report was not fetched).

## Questions for the human (recommendations in bold)
1. **Q1. IDs for the two TA milestones.** The run's 20 milestone ids (MIL-000200..219) cover the 20 non-TA auctions. The two TA `auction_held` milestones are in `optional/MILESTONE_TA.csv` and `optional/CITATIONS_TA.csv` with placeholder ids MIL-009901/02 and CIT-009901/02. **Apply them with the next free ids (the dates are also on the TA parameter rows' `as_of_date`, so nothing is lost if they wait).**
2. **Q2. New sub-markets for the one-off auctions.** **Apply SUB-000350..352 (T-3, Early Auction, Transitional Arrangements)** rather than putting them under T-4/T-1 with a qualifier, because their lead times and purposes differ. Alternative: store them under SUB-000002/SUB-000001 with qualifiers "T-3 auction, delivery year 2022/23" (no sub-market rows).
3. **Q3. Rounded Ofgem volumes for the two February 2022 auctions** (42.4 GW and 4.996 GW, unit `gw`, confidence medium). **Apply; replace with exact MW when the NESO final results are found (R-156).** Alternative: drop those two `capacity_procured` rows.
4. **Q4. Auction date = clearing round close.** For two-to-four-day auctions this is the last day, not the opening day; the open day is in the row note. **Keep (matches MIL-000040/41).**
5. **Q5. Publisher of the monitor reports.** The pre-2023 reports were published by DECC and BEIS; they are stored under DESNZ ORG-0007, the same compromise as R-065 Q4. **Accept; repoint with R-145.**
6. **Q6. Status of the three new sub-markets** is `closed` (no further auctions of these types) on Ofgem's historical tables, citation `medium`. **Keep.**

## Not done (follow-ups, see backlog)
- Targets and caps for the 2014 to 2016 auctions, the T-3 (2022/23), T-4 2023/24 and T-1 2020/21 (need the Ofgem 2014/15 to 2019/20 reports or the DECC and BEIS parameter letters) and exact MW for the February 2022 auctions: R-156.
- Multi-year agreement lengths and capex thresholds for pre-2026 auctions, the agreement lengths per auction on SUB_MARKET, the TA and Early Auction agreement lengths: R-157.

## Confidence and caveats
- Every stored value has a `supports` citation; none is `low`. All rows are `proposed`; nothing is `verified`.
- Reuse terms: GOV.UK OGL v3.0 and Ofgem OGL (https://www.ofgem.gov.uk/copyright) recorded on the SOURCES rows.
- Notes are in my own words; no source text copied beyond figures and dates.

## Applied
Applied 2026-12-15 (tag `r067`; backup `research/backups/2026-12-15-pre-r067/`) from `research/drafts/R-067/approved/` plus `optional/MILESTONE_TA.csv` and `optional/CITATIONS_TA.csv`, renumbered MIL-000260/261 and CIT-005623/5624. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`. Validator 0 errors, 12 warnings.
