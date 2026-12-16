# R-156 Capacity Market auction history: targets, price caps and exact volumes (MEC-0029)
**Backlog item:** R-156
**Status:** pending review
**Date:** 2026-12-16

## Summary
R-067 stored 22 pre-2026 Capacity Market auctions but left the targets and price caps of nine auctions blank and used Ofgem's rounded volumes for the two February 2022 auctions. Two primary sources close most of the gap:
- **NESO (EMR Delivery Body) Capacity Market Register datasets** on the NESO data portal (NESO Open Data Licence): `Capacity Market Auction Static Data` (clearing price, auction target capacity in MW, total volume awarded in MW per auction since 2016/17) and `Capacity Market Auction Capacity and Cost` (MW awarded and forecast cost per delivery year, to three decimals).
- **The Secretary of State's parameter letters to National Grid** on GOV.UK (DECC, BEIS), which give target, demand curve and price cap for each auction, with the earlier targets that were later adjusted.

Nothing needed `research/manual_sources/` (it holds nothing on the Capacity Market). No GOV.UK Auction Monitor report exists for the February 2022 auctions; the NESO register gives their exact MW instead.

| Count | Value |
|---|---|
| New PARAMETER_VALUES | 18 (PAR-001900..001917): 9 `target_capacity`, 9 `price_cap`, all `final`, `proposed`, MEC-0029 |
| Edited PARAMETER_VALUES | 3 rows (PAR-000615, PAR-000631, PAR-000651), 11 cell edits |
| New SOURCES | 16 (SRC-1750..1765): 2 NESO register datasets (ORG-0001), 14 letters (ORG-0105 DECC, ORG-0106 BEIS) |
| New CITATIONS | 55 (CIT-016500..016554): 50 `supports`, 4 `contradicts`, 1 `context`; 48 `high`, 7 `medium` |
| In `optional/target_history/` | 11 superseded targets (PAR-001930..940), 11 citations (CIT-016900..910), 1 LK_VALUE_STATUS row `superseded` |
| Dry run | `apply_research.py --dry-run` on `research/drafts/R-156/`: validator 0 errors, 12 warnings (the same 12 as CSV/ today). Main plus optional merged: 0 errors, 12 warnings. |

New LK codes: none in the main drafts (all units and parameters exist). The optional folder adds `superseded` to LK_VALUE_STATUS (structural code, cites SRC-0042).

## New targets (final target for each auction, MW) and price caps (GBP per kW per year)
Drafts: `research/drafts/R-156/PARAMETER_VALUES.csv`. Each value has a citation to the Secretary of State letter and a second citation to the NESO register row; the two agree in every case.

| Auction (sub-market) | Delivery year | Target | Cap | Target source | Cap source |
|---|---|---|---|---|---|
| T-4 2014 (SUB-000002) | 2018/19 | 48,600 | 75 | Davey, 13 Oct 2014 (scanned, read from image) | Davey, 27 Jun 2014 |
| T-4 2015 | 2019/20 | 44,665 | 75 | Rudd, 12 Oct 2015 (scanned) | Rudd, 29 Jun 2015 |
| T-4 2016 | 2020/21 | 51,700 | 75 | Clark, 27 Oct 2016 (scanned) | Rudd, 6 Jul 2016 |
| Early Auction (SUB-000351) | 2017/18 | 53,600 | 75 | Clark, 27 Oct 2016 | Rudd, 6 Jul 2016 |
| T-3 (SUB-000350) | 2022/23 | 44,000 | 75 | Leadsom, 11 Dec 2019 | Skidmore, 18 Jul 2019 |
| T-4 2020 | 2023/24 | 43,100 | 75 | Kwarteng, 11 Feb 2020 | Kwarteng, 11 Feb 2020 |
| T-1 2020 (SUB-000001) | 2020/21 | 300 | 75 | Leadsom, 11 Dec 2019 (also 9 Jul 2019) | Leadsom, 11 Dec 2019 |
| TA 2016 (SUB-000352) | 2016/17 | 900 | 40 | Rudd, 12 Oct 2015 | Rudd, 29 Jun 2015 |
| TA 2017 | 2017/18 | 300 | 75 | Norman, Feb 2017 | Norman, Feb 2017 |

- The TA rows were not in the backlog item; the same sources gave them with no extra work (R-067 had stored "n/a").
- The 2016 TA cap is GBP 40/kW, lower than the main auctions' GBP 75/kW (Table 2 of the 29 June 2015 letter; the October 2015 letter says other parameters are unchanged).
- Caps are in the price base the letter states (the 2014 letter says 2012 prices, indexed to the delivery year by CPI; later letters give an indexation base period). `price_base_year` is left blank, as for the R-067 rows; the note records the point where the letter states it.
- Units are `mw` for all new targets (the register and most letters are in MW). R-067 mixed `gw` and `mw` for targets; both are valid.
- Letter pages: each SOURCES row has the GOV.UK publication page in its notes. Five letters are scanned images (Davey 13 Oct 2014, Rudd 29 Jun 2015, 12 Oct 2015, 6 Jul 2016, Clark 27 Oct 2016): read from rendered images and flagged in the source notes.

## Exact volumes for the February 2022 auctions (edits to R-067 rows)
| Row | Old | New | Source |
|---|---|---|---|
| PAR-000615 T-4 2025/26 `capacity_procured` | 42.4 GW (Ofgem rounding) | 42,364.314 MW | NESO capacity-and-cost register (also in the static-data dataset); forecast cost GBP 1,295,924,365 / 30.59 reproduces it |
| PAR-000631 T-1 2022/23 `capacity_procured` | 4.996 GW | 4,996.224 MW | same; forecast cost GBP 374,716,800 / 75 reproduces it |

`source_id` of both rows moves to the register dataset (SRC-1751); the R-067 Ofgem citations stay (price, date). R-067 Q3 asked for exactly this replacement.

## Findings and conflicts (please read)
1. **T-1 2019/20 target (PAR-000651): corrected from 3,684 MW to 2,700 MW (edit).** The Secretary of State's 9 May 2019 letter confirms 2.7 GW for the replacement T-1 auction (held 11 to 12 June 2019) and the NESO register has 2,700 MW. Ofgem's 2018/19 report (SRC-0671, para 3.7 and 4.2) says 3,684 MW / 3.68 GW "final". The Ofgem figure may be the January 2019 target of the postponed auction, but no source read says so. The main draft replaces the value and keeps Ofgem as a `contradicts` citation (medium). Alternative (Q2): leave 3,684 and only record the conflict.
2. **T-4 2021/22 target (PAR-000644, 49.2 GW, Ofgem): left unchanged, conflict recorded.** NESO register: 49,500 MW. The 5 July 2017 letter: 50,100 MW to be auctioned (50,500 MW less 400 MW set aside), described as open to refinement after prequalification. Ofgem takes 49.2 GW from the January 2018 Auction Guidelines, whose link is dead. Citations added: register `contradicts` (medium), July 2017 letter `context`. Follow-up R-244.
3. **Awarded volume differs between the Auction Monitor and the NESO register for two auctions**: T-4 2021/22 (monitor 50,410.119 MW stored, register 50,415.403) and T-1 2018/19 (monitor 5,782.892 stored, register 5,798.214). The other 20 volumes and all 22 clearing prices agree exactly with the register (checked by script for every R-067 row). Both are primary; the stored monitor values are kept and the register is added as `contradicts` (medium). Follow-up R-244.
4. **The register lists the Early Auction as "2017-18 (T-1) One Year Ahead Capacity Auction"** and the TA auctions as "(TR) Transitional". Matched on clearing price and volume (54,433.634 MW and 6.95 for the Early Auction, which R-067 stored as SUB-000351).
5. **Targets that were later adjusted.** Letters give a first target and then a revised one after prequalification (for example T-4 2014: 50,800 then 48,600 MW). The main draft stores the final target (the one the register holds). The earlier ones are in the optional folder.
6. **Table slip in the 12 October 2015 letter**: the first row of Table 1 reads "2014 T-4 auction", but the heading and text say the 2015 auction for 2019/20; 44.665 GW is stored against 2019/20 (matches the register).
7. **Existing targets cross-checked.** The register agrees with all 11 stored targets it covers (T-4 2024/25 to 2028/29, T-1 2018/19, 2021/22 to 2025/26), so second `supports` citations were added to them, plus the 21 January 2022 letter on the two February 2022 targets (42.1 and 5.361 GW) and caps (GBP 75).
8. The register's T-4 2022/23 row is blank (the 2018 T-4 auction was suspended, as R-067 recorded).

## Optional: superseded targets (`optional/target_history/`)
Eleven earlier targets from the letters, as dated rows (qualifier "target in force from <date>", `as_of_date` = letter date, `value_status` = `superseded`): T-4 50,800 / 45,400 / 52,000 MW, Early Auction 53,800, TA 1,500 and 300, T-4 2021/22 50,100 (initial), T-1 2018/19 6,000 (initial), T-3 44,200, T-4 2023/24 43,500 then 43,300. Needs the new `superseded` value status. Dry-run clean when merged with the main drafts (it cannot run alone: it uses the main sources). Not needed for the main result.

## Questions for the human (recommendations in bold)
1. **Q1. T-1 2019/20 target.** **Replace 3,684 MW with 2,700 MW** (two primary sources against Ofgem's report).
2. **Q2. If you prefer to keep Ofgem's value**, drop the three PAR-000651 value, source and note edits and the three PAR-000651 citations CIT-016552..016554 (or leave the citations and say no edit); the conflict stays visible. **Not recommended.**
3. **Q3. Exact volumes for the two February 2022 auctions.** **Apply the edits** (value, unit, source, note). Alternative: add the exact values as extra rows and keep the rounded ones; not recommended (duplicate values).
4. **Q4. Superseded targets.** **Apply the optional folder** with the new `superseded` value status, so the move from first to final target is on record (the earlier figures are what many reports quote). Alternative: leave them out.
5. **Q5. Unit for new targets.** **MW** (matches the register). The R-067 GW rows stay as they are.
6. **Q6. Publisher for the letters.** DECC (ORG-0105) for 2014 to July 2016 and BEIS (ORG-0106) after, consistent with the department names at the letter dates. This differs from R-067 Q5 (monitor reports under DESNZ, repoint with R-145), which R-145 has since done.

## Not done (follow-ups, see backlog)
- R-244: the T-4 2021/22 target, the two volume differences and Ofgem's 3,684 MW.
- R-245: superseded targets for the rest of the auctions and the demand-curve parameters (new codes needed).
- R-246 (structure): the register's termination fee rates, penalty caps, base period and per-delivery-year volumes.
- R-157 (existing): agreement length and capex thresholds. The letters also give the 15-year and 3-year thresholds (for example GBP 255/kW and 130/kW for 2015 and 2016), useful there.

## Confidence and caveats
- Every new value has a `supports` citation from a Secretary of State letter and a second from the NESO register. Confidence `high`, except the 9 July 2019 letter citations on the T-1 2020/21 rows (`medium`: jumbled table text layer).
- The NESO register does not define "Auction Target Capacity"; in every row checked it equals the final target in the SoS letters. The portal page names the NESO Open Data Licence v1.0 (recorded on the SOURCES rows).
- GOV.UK letters: OGL v3.0 recorded.
- Notes are in my own words; figures and dates only are taken from the sources.
- All rows `proposed`; nothing `verified`.
- Files: `research/drafts/R-156/` (`build_r156.py`, `SOURCES.csv`, `PARAMETER_VALUES.csv`, `PARAMETER_VALUES_edits.csv`, `CITATIONS.csv`, `optional/target_history/`).

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r156`, backup `research/backups/2026-12-16-pre-r156/`), main drafts plus `optional/target_history`; all questions decided by the main session as recommended (autonomous build mode).
