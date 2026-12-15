# R-065 CfD allocation rounds AR1 to AR6 on MEC-0031
**Backlog item:** R-065
**Status:** pending review
**Date:** 2026-12-15

## Summary
Added the six historic Contracts for Difference allocation rounds as `allocation_round` sub-markets of MEC-0031 (SUB-000200..205), with dates, contract length and status, and the results of AR3 to AR6 (strike prices and capacity awarded by technology). All figures come from the DESNZ, BEIS and DECC documents on GOV.UK (results documents, allocation round notices, CfD agreements); nothing came from NESO or LCCC pages, and no manual source was needed (`research/manual_sources/` holds nothing on CfD; GOV.UK fetched normally). The run's PAR range (50 ids) is too small for all six rounds, so AR1 and AR2 values and the administrative strike prices are drafted in `optional/` with placeholder ids and a renumbering script.

| Count | Value |
|---|---|
| New SUB_MARKET rows | 6 (SUB-000200..205): name, code AR1..AR6, `P15Y` min and max, status `closed` as of 2026-12-15, notes with dates and delivery years |
| New MILESTONE rows | 19 (MIL-000140..158): application window opened (6), application window closed (5; AR1 close date not found), results published (6), round end `closed` (AR2, AR3) |
| New PARAMETER_VALUES (main) | 45 (PAR-000300..344): AR3 9, AR4 14, AR5 10, AR6 12 |
| New SOURCES | 20 (SRC-0500..0519), all GOV.UK primary, publisher ORG-0007 (see Q4) |
| New CITATIONS | 127 (all `supports`: 113 high, 14 medium; ids in CIT-004000..004180 with gaps, the gaps being the optional rows' citations) |
| Edit | MECHANISM MEC-0031 `notes` (replaces "AR1 to AR6 are not yet added") |
| In `optional/` | PARAMETER_VALUES AR1 (10 strike and 5 capacity rows), AR2 (5 and 3), administrative strike prices AR2 to AR6 (29); LK_PARAMETER `administrative_strike_price`; 4 delivery-body roles; SCHEME_INFO `indexation` = `cpi`; their citations |
| Dry run | `apply_research.py --dry-run` on `research/drafts/R-065/`: validator 0 errors, 10 warnings (all pre-existing; none new). The optional rows (except the roles) were also dry-run together with the main drafts: 0 errors. |

## What was found, by round
| Round | Applications open to close | Results published | Delivery years | Contract | Technologies awarded (MW at GBP/MWh, 2012 prices) |
|---|---|---|---|---|---|
| AR1 | opened 16 Oct 2014 (round notice 29 Aug 2014; close not found) | 26 Feb 2015 | 2015-16 to 2018-19 | 15 years | onshore wind 748.55, offshore wind 1,162, solar 71.55, EfW with CHP 94.75, ACT 62 (prices 50.00 to 119.89, optional) |
| AR2 | 3 to 21 Apr 2017 (round end 11 Sep 2017) | 11 Sep 2017 | 2021/22 to 2022/23 | 15 years | offshore wind 3,196 (74.75 and 57.50), ACT 64.31 (74.75 and 40.00), dedicated biomass with CHP 85.64 (74.75) (optional) |
| AR3 | 29 May to 18 Jun 2019 (round end 29 Nov 2019) | 20 Sep 2019 (revised 11 Oct 2019) | 2023/24 to 2024/25 | 15 years | offshore wind 5,466; remote island wind 275.22; ACT 33.60 (39.65 for 2023/24 and 41.611 for 2024/25) |
| AR4 | 13 Dec 2021 to 14 Jan 2022 | 7 Jul 2022 | 2023/24 to 2026/27 | 15 years | offshore 6,994.34 at 37.35; solar 2,209.41 at 45.99; onshore 887.96 at 42.47; remote island 597.60 at 46.39; tidal 40.82 at 178.54; floating 32 at 87.30; EfW CHP 30 at 45.99 |
| AR5 | 30 Mar to 24 Apr 2023 | 8 Sep 2023 | 2025/26 to 2027/28 | 15 years | solar 1,927.68 at 47.00; onshore 1,480.74 at 52.29; remote island 223.60 at 52.29; tidal 53.04 at 198; geothermal 12 at 119 (no offshore wind) |
| AR6 | 27 Mar to 19 Apr 2024 | 3 Sep 2024 | 2026/27 to 2028/29 | 15 years | offshore 3,363.07 at 58.87 plus 1,578.51 at 54.23 (Permitted Reduction); solar 3,288.31 at 50.07; onshore 990.37 at 50.90; floating 400 at 139.93; tidal 28 at 172 |

All strike prices are stated by the sources in 2012 prices (`price_base_year` 2012). Contract length is 15 years in every round: each round's generic CfD Agreement sets the Specified Expiry Date at the 15th anniversary of the earlier of the Start Date and the end of the Target Commissioning Window. The AR1 bracketed alternative (31 March 2027) is a template alternative for a different case and is not used. This agrees with the existing SCHEME_INFO range P15Y to P20Y (20 years starts at AR7).

## Conventions used in the drafts
- `strike_price` and `capacity_awarded` are keyed on the round's `sub_market_id` and the `technology` code (all codes already exist in LK_TECHNOLOGY). `as_of_date` is the results date, `value_status` `final`, no validity dates (same as the AR7 rows).
- Where a round cleared at different prices by delivery year (AR1, AR2, AR3), there is one `strike_price` row per delivery year, with qualifier `delivery year 2023/24` and the MW at that price in the note, and one `capacity_awarded` row for the technology total (blank qualifier). The total is stated by the source for AR2 and AR3 and is the sum of the project rows for AR1 (the AR1 document has no totals). Where the price is the same in every delivery year (AR4 to AR6) there is one price row and one total row.
- AR6 "Offshore Wind Permitted Reduction" is its own line in the source with its own price and MW. It is stored under `offshore_wind` with qualifier `Permitted Reduction`.
- Round names follow the source titles ("Allocation Round 1"), codes AR1..AR6, as for the existing AR7 row. Status `closed` means the allocation is finished (results published); contract signing and project delivery are not tracked here. For AR2 and AR3 the round notices give an end date, stored as a `closed` milestone; AR1 and AR4 to AR6 notices give none.

## Leads and reading notes
- **PDF versus webpage.** The AR4, AR5 and AR6 results PDFs lose their table layout when text is extracted (technology labels detach from the numbers). The same tables were read from the GOV.UK accessible webpages, which label each table; the SRC rows give both URLs. The values were cross-checked: AR5 totals reconcile with the (F) table prices; AR2 administrative prices agree with the published percentage savings; AR6 capacities sum to the 9,648.26 MW in section (G).
- **AR3 revised.** The AR3 document was corrected on 11 October 2019; the revised PDF was used, and `as_of_date` is its original publication date, 20 September 2019.
- **AR1 totals are derived.** The AR1 document lists projects only. The per-technology totals in `optional/` are sums of those rows by me (confidence `medium`, flagged in the notes), not published totals.
- **AR1 round notice.** The 29 August 2014 allocation round notice is not on the GOV.UK pages found; the date is cited from the 2 October 2014 budget notice. The AR1 application close date was not found (the framework gives only the opening), so there is no closing milestone for AR1.
- **Dates not stored.** `delivery_start_date`/`delivery_end_date` are left blank on SUB_MARKET: sources give financial-year delivery years, not start and end dates, and a project's contract starts at its own commissioning. The delivery years are in the notes.
- **Existing AR7 rows.** AR7 and AR7a have no milestones or round dates yet (R-144); AR7 prices are in 2024 prices, so values across rounds are not comparable without re-basing (no CPI adjustment is applied or stored).

## Questions for the human (recommendations in bold)
1. **Q1. Parameter ID range and the AR1/AR2 split.** The main drafts hold AR3 to AR6 (45 rows). AR1, AR2 and the administrative strike prices (52 rows) are in `optional/PARAMETER_VALUES_AR1_AR2_and_asp.csv` with placeholder ids PAR-009001+. **Apply them: run `optional/renumber_optional.py <out> <first free PAR> <first free CIT>` and then `apply_research.py` on the output (dry-run verified: 0 errors).**
2. **Q2. Administrative strike prices.** Add the new LK_PARAMETER code `administrative_strike_price` (definition cites the AR6 results) and the 29 ASP rows (AR2 to AR6) so a website can show the saving against the ceiling. **Yes, apply. AR1's ceilings are in the budget notice by year and are not drafted (R-144).**
3. **Q3. AR1 totals derived from project rows.** **Apply, since each row states how it was built and carries `medium` confidence;** if you want only published totals, drop the five AR1 `capacity_awarded` rows and keep the price rows.
4. **Q4. Publisher of the AR1 to AR3 sources.** DECC (AR1) and BEIS (AR2, AR3 and AR4) published these; ORGANISATIONS has neither, so the drafts use DESNZ (ORG-0007), the successor department that now hosts the pages. **Accept for now; add DECC and BEIS as organisations with `predecessor` links under R-145, then repoint the six `publisher` cells.**
5. **Q5. Delivery-body roles.** The four roles (AR3 to AR6, National Grid ESO ORG-0002, `delivery_body`, sourced from the round notices) raise four new X11 warnings (a former-name holder on a live mechanism) because a role has no end date in any source. They are in `optional/MECHANISM_ORG_ROLE.csv` (ids MOR-000500..503), not in the main drafts. **Hold them until R-145 decides how to date the roles (AR1 and AR2 need a National Grid Electricity Transmission org first).** Applying them as they are costs four warnings and no errors.
6. **Q6. `closed` milestones for round end dates (AR2 and AR3).** The notices give "end date of the round"; I stored it as `closed`. **Keep:** the sub-market status is `closed` and the dates are sourced. Alternative: delete MIL-000157 and MIL-000158 (the two `closed` rows) and keep the status only.
7. **Q7. SCHEME_INFO `indexation` = `cpi`.** From the 4 December 2013 policy decision (payments indexed to CPI) with the 2012-price convention in the results. The citation is `medium`. **Apply** (file `optional/SCHEME_INFO_edits.csv`); price_basis and allocation_method stay blank (R-146).
8. **Q8. MEC-0031 `notes` edit.** Replaces the "AR7, AR7a and AR8 so far; AR1 to AR6 are not yet added" wording with "(AR1 to AR7a and AR8)". **Apply.**

## Confidence and caveats
- Every stored value has a `supports` citation (high for dates and prices read from the document; medium for `status`, `external_code`, derived AR1 sums, and the AR3 delivery-body role). No `low`. Nothing is `verified`; all rows are `proposed`.
- The AR5 and AR6 capacity tables on GOV.UK are in MW to two decimals; AR2's offshore total (3,196) is rounded in the source.
- Where the source writes "Pot 1" and so on, it is kept in the note, not in a column.
- Not stored: round budgets and the value of applications (R-144), supply chain plan outcomes, individual project names, unsuccessful bids (not published).

## Applied
Applied 2026-12-15 (tag `r065`; backup `research/backups/2026-12-15-pre-r065/`) from `research/drafts/R-065/approved/`, built with `optional/renumber_optional.py approved 500 4200` (optional PAR rows renumbered PAR-000500..000551; citations CIT-004200..004297). Delivery-body roles not applied (Q5). All questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`.

