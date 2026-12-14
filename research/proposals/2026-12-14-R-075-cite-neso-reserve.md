# R-075 Cite and verify the NESO reserve rows, MEC-0010..0018
**Backlog item:** R-075
**Status:** pending review
**Date:** 2026-12-14

## Summary
Cited the values of MEC-0010..0018 (Positive and Negative Quick Reserve, Slow Reserve and Balancing Reserve, STOR, Optional Fast Reserve, Megawatt Dispatch) in `mechanism`, `market_info`, `technical` and `eligibility` against NESO documents, on the pattern of R-074. Drafts are in `research/drafts/R-075/` (builder `build_r075.py`; optional decisions in `optional/`). The dry-run passes (`python scripts/apply_research.py --item R-075 --tag r075 ... --dry-run`: validator 0 errors, 11 warnings, all existing; the R-110 X25 warning on the OFR closure date is gone). `CSV/` is untouched and no CHANGE_LOG rows were written.

| Count | Value |
|---|---|
| Non-blank values in scope before | 131 (99 with no `supports` citation) |
| Non-blank values in scope after the drafts (incl. 167 new values on new rows and blank cells) | 298 |
| Cited (supports) after | 294 of 298 |
| Corrections (a source contradicts the stored value) | 2 values on 2 rows (QR `max_initiation_time_s`) plus 1 status (OFR live to closed, with `status_as_of`) and 1 milestone (MIL-000004 planned to actual) |
| Unsupported, left as is | 4 values (QR `ramp_time_upper_bound_s` and `ramp_rate_lower_bound_pu_per_s`, `not_applicable`, MEC-0010 and 0011) + 2 only partly supported (SR `pre_fault` no) |
| New rows | MARKET_INFO 7 (MEC-0012..0018), TECHNICAL 5 (MEC-0014..0018), ELIGIBILITY 18, MILESTONE 2, MECHANISM_RELATIONSHIP 40, LK_UNIT 1 |
| Edits to existing rows | MARKET_INFO 10 cells (MEC-0010/0011), TECHNICAL 18 cells (MEC-0010..0013), MECHANISM 2 cells (MEC-0017), MILESTONE 3 cells (MIL-000004) |
| New sources | SRC-0287..SRC-0299 (13, all NESO, all primary) |
| New citations | CIT-001727..CIT-001990 (264: 262 supports, 2 contradicts; 198 high, 64 medium, 2 low) |
| Other IDs | ELG-000068..000085, MIL-000046..000047, REL-0046..0085 |

Every value in scope is now cited except the four above. Existing rows that gain an edit become `proposed` on apply.

## Corrections (old value recorded)
| File | Key | Column | Current | Proposed | Source |
|---|---|---|---|---|---|
| TECHNICAL | MEC-0010, MEC-0011 | max_initiation_time_s | 300 | 0 | Quick Reserve Guidance v5, PDF p.7: "Notice to start ramping: 0 minutes" (SRC-0289; contradicts citation, plus a supports citation for 0). 300 s equals the 5-minute Minimum Activation Period, a different parameter. Service Terms Schedule 2 (SRC-0049 p.32) gives 1 minute to full delivery from the instructed start time, already stored (60 s). |
| MECHANISM | MEC-0017 | status | live | closed | NESO "Retired Reserve services" page: "The Fast reserve service has now ceased" (SRC-0287, read 2026-12-14) |
| MECHANISM | MEC-0017 | status_as_of | (blank) | 2026-12-14 | Date the page was read |
| MILESTONE | MIL-000004 | date_status | planned | actual | Same source; the OFR page (SRC-0149) only said "will cease operation at 23:00 on Friday 17 April 2026". `source_id` SRC-0149 to SRC-0287 and the note reworded (old note in `MILESTONE_edits.csv`). |

## Leads resolved
- **OFR closure (R-076 lead c):** done. MEC-0017 closed, MIL-000004 actual, and Quick Reserve `replaces` OFR (REL-0046 for MEC-0010, REL-0047 for MEC-0011; NESO's Fast reserve page says OFR "has now been replaced by Quick Reserve"). The LCM to DFS part of that lead (MEC-0019) is outside this range and stays on R-076.
- **Slow Reserve go-live notice (R-076 lead d):** read NESO document 378736 (16 March 2026, SRC-0288). First auction opening 17 March 2026, SR Go-Live Date 31 March 2026, for delivery from the Service Day starting 23:00 that day. MIL-000046 (MEC-0012) and MIL-000047 (MEC-0013), `launched`, 2026-03-31, `actual`.
- STOR closure (MIL-000003, MIL-000016) is confirmed by the same Retired Reserve services page ("STOR service has now ceased"); no change needed, and the STOR page itself (SRC-0148) already gives the last auction (30 March 2026).

## What was drafted, per mechanism
- **MEC-0010/0011 Quick Reserve (existing rows).** Cited every stored value. Added delivery window 23:00 to 23:00 with `delivery_window_end_offset_days` 1 (Service Day, QR Procurement Rules v4 p.25), `availability_payment_unit` gbp_per_mw_h, `utilisation_payment_unit` gbp_per_mwh (guidance worked example, GBP45/MWh, p.60, medium) and `max_capacity_mw` 300 (Maximum Sell Size, p.22). pre_fault and post_fault yes are supported (guidance p.4: dispatched in both).
- **MEC-0012/0013 Slow Reserve.** New MARKET_INFO rows as for QR (closed double-sided, pay-as-clear, co-optimised, 14:00 D-1, 30-minute windows, 23:00 service day, availability and utilisation payments). The transitional linked windows for Positive SR (06:00-10:30, 10:30-15:00, 15:00-21:00) are in the MEC-0012 note, not in the trading period (question 4). TECHNICAL cells filled by edit: time to full delivery 900 s (Service Terms Schedule 2), notice 840 s (guidance: up to 14 minutes), 1 MW minimum, 300 MW Maximum Sell Size, aggregation per GSP group, dispatcher operator, operator_instruction. Eligibility: BM and non-BM yes.
- **MEC-0014/0015 Balancing Reserve.** New MARKET_INFO and TECHNICAL rows: BM-only (Primary or Secondary BM Unit), 1 MW, notice 120 s, delivery within 600 s of the BOA, dispatch by BOA, pre- and post-fault yes (guidance v7 p.6), co-optimised (Market Welfare spans response, QR, SR and BR, Procurement Rules v3 p.20), 14:00 D-1, 48 half-hour windows, availability GBP/MW/h, utilisation paid per BOA under the BSC (no unit stated, left blank). Eligibility: bmu yes, non_bmu no.
- **MEC-0016 STOR (closed).** New MARKET_INFO and TECHNICAL rows describing the service as run from 1 April 2021: auction closes 05:00 D-1, service day 05:00 to 05:00 (offset 1), pay-as-clear, availability and utilisation payments, availability unit gbp_per_mw_h, 3 MW minimum, respond within 20 minutes (1200 s), sustain 120 minutes. Eligibility: BM, non-BM, generation, demand.
- **MEC-0017 OFR (closed).** New MARKET_INFO (availability fee GBP per hour, utilisation GBP/MWh; new unit code `gbp_per_h`, question 3) and TECHNICAL (start within 120 s, 25 MW, 15 minutes; the 25 MW per minute ramp has no pu per second column). Eligibility: bmu, non_bmu, generation, storage, demand.
- **MEC-0018 Megawatt Dispatch.** New MARKET_INFO (utilisation payment only, GBP/MWh, Trading Day 05:00 to 05:00, price-revision deadline 16:00 D-1, note) and TECHNICAL (1 MW, operator instruction, pre-fault yes). Eligibility: generation (batteries reduce generation only). Direction `down` is now supported ("turn to zero"); the category `thermal_constraint` is supported ("pre-fault thermal constraints").
- **Co-optimisation links.** 38 `co_optimised_with` rows (REL-0048..0085): DC/DM/DR (MEC-0001..0006), QR, SR and BR products are cleared together; the existing rows already cover response x QR and QR positive x negative.

## Values with no primary support (left as is, not changed)
1. MEC-0010 and MEC-0011 `ramp_time_upper_bound_s` and `ramp_rate_lower_bound_pu_per_s` (`not_applicable`, 4 values). The guidance says minimum ramp-up and ramp-down rates are "in line with Time to Full Delivery" and there is no maximum, so a lower ramp bound does exist; `not_applicable` is not supported for the rate. Optional edit to a derived value in `optional/TECHNICAL_edits.csv` (question 5).
2. MEC-0012 and MEC-0013 `pre_fault` `no` (partly supported, cited `low`): the guidance says SR "will typically be dispatched in post-fault scenarios" and does not exclude pre-fault dispatch. Optional edit to `unknown` in `optional/TECHNICAL_pre_fault_edits.csv` (question 6).
3. MEC-0018 `status` is blank and stays blank: the NESO page and guidance describe the service and its documents but never state `live`, `trial` or similar.

Not filled, no single primary value: `gate_closure_time_zone` for all (R-061); `delivery_duration_minutes` for QR and SR (the 30-minute window or the Minimum Activation Period of up to 5 and 30 minutes, ambiguous); `lag_upper_bound_tolerance_s`; `ramp_time_upper_bound_s` for SR and BR; BR `max_capacity_mw` and `aggregation_level`; STOR `min/max_trading_period_minutes`, `auction_type`, `co_optimised`, `market_objective`; OFR market structure and gate closure; MW Dispatch response time (the UKPN guidance sets it by capacity, 60 s and up; the NGED guidance, not read in detail, says 2 minutes), `post_fault` and `aggregation_level`; ELIGIBILITY for demand, storage and supplier rows of QR, SR, BR and MW Dispatch (no source states them).

## Contradictions and observations (no change made)
- **BR description versus Procurement Rules.** The BR web page (SRC-0147) and the stored summary say BR is procured "ahead of the day-ahead energy market". The BR Procurement Rules v3 (effective 31 March 2026) close the auction at 14:00 on D-1, and the guidance says BR is now co-optimised in the EAC auction with response, QR and SR, which would be after the day-ahead energy auctions close. Check the MEC-0014/0015 summaries (R-111).
- **QR page document list.** NESO's QR page lists a "Quick Reserve Procurement Rules (Version 3) - Effective 29/10/26"; the date looks like a typing slip for 29/10/25. Not used.
- **Document status.** QR Service Terms are v2.1 (effective 2 September 2025); Procurement Rules v4 (31 March 2026). SR Service Terms v1.0 (31 March 2026) and Procurement Rules v1.0. BR Service Terms v2.0 (29 October 2025) and Procurement Rules v3. NESO launched a combined Reserve and Dynamic Response Article 18 consultation on 20 November 2026 (open to 8 January 2027: locational procurement, response unit suspension, GC0166 housekeeping), so these terms may change soon (R-113).
- **MEC-0010..0013 summaries.** The backlog (R-004 batch 2) says MEC-0010..0013 already have DESCRIPTION rows; the coverage report shows none (only MEC-0014..0018 have). Raised as R-111.
- **MEC-0016 STOR guidance** is the 2021 version of the participation guidance (the auction go-live edition); the closure facts come from the NESO pages. Values describe the service as it ran until 30 March 2026.

## Questions for the human
1. **QR initiation time 300 to 0** (MEC-0010/0011, correction above). Recommendation: apply. The guidance states 0 minutes notice to start ramping; 300 s looks like the Minimum Activation Period.
2. **OFR closed and MIL-000004 actual** (with the REL-0046/0047 `replaces` links). Recommendation: apply. The Retired Reserve services page uses the past tense ("has now ceased"); `status_as_of` is the read date, as for other status rows.
3. **New LK_UNIT code `gbp_per_h`** for the OFR availability fee (GBP per hour per unit, not per MW; NESO's page says "GBP/hour"). Recommendation: add the code (source SRC-0149). Alternative: leave `availability_payment_unit` blank for MEC-0017.
4. **Slow Reserve trading period.** Positive SR windows are linked into 270, 270 and 360 minute blocks under a Linking Notice of 24 February 2026 whose end is unspecified. Drafted `min/max_trading_period_minutes` 30 with a note. Recommendation: keep 30 and the note; revisit when NESO ends the notice (R-113). Alternative: 30 to 360 for MEC-0012 only.
5. **Ramp rate lower bound (optional file).** QR: "in line with Time to Full Delivery" (1 minute, so 1/60 pu per second, 0.0166667); SR: "not less than 100% per 15 minutes" (1/900, 0.00111111). The unit conversion is arithmetic on a stated rule. Recommendation: apply for SR (stated rule) and QR (replaces `not_applicable`, which the guidance contradicts); otherwise leave all four blank.
6. **SR `pre_fault` `no`** (optional file). Recommendation: set to `unknown`, as for the R-074 supplier values; a source that says "typically post-fault" does not support `no`.
7. **Co-optimisation links (38 rows).** Recommendation: apply. They follow the R-041 pattern and are cited to the SR guidance p.17-18 and BR Procurement Rules p.20.
8. **MW Dispatch gate closure.** The 16:00 D-1 price-revision deadline is stored as gate closure with an explanatory note (not an auction). Recommendation: keep; alternative: drop the three gate cells and keep the note only.
9. **Eligibility `no` for BR non-BM units** (ELG for MEC-0014/0015 non_bmu `no`) rests on "a BR Unit must be a Primary or Secondary BM Unit". Recommendation: keep.

## New backlog items suggested
- R-111: DESCRIPTION rows for MEC-0010..0013 (QR, SR) and re-check the BR summaries (MEC-0014/0015) against Procurement Rules v3; add `neso_eac` platform roles (MECHANISM_ORG_ROLE) for MEC-0012..0015 (only MEC-0010/0011 have them).
- R-112: MW Dispatch regional variants (NGED 2023 guidance: 2-minute response; UKPN Dec 2024: response by capacity table, 0.05 MW deadband) as sub-markets or notes, and a status source for MEC-0018.
- R-113: Reserve milestones and pending changes: QR Phase 2 effective date, BR first auction date, end of the SR Linking Notice, the November 2026 Article 18 consultation outcome, and reserve price limits (technical min/max prices, SR 1,800 MW day-one requirement) as PARAMETER_VALUES (overlaps R-080).

## Sources consulted
NESO (all under https://www.neso.energy): Retired Reserve services page; Quick Reserve, Slow Reserve, Balancing Reserve, STOR, Fast reserve and Megawatt Dispatch pages; documents 378266 (QR Procurement Rules v4), 364276 (QR Service Terms v2.1), 365006 (QR Guidance v5), 378736 (SR Go-Live Notice), 377621 (SR Linking Notice), 369916, 369921, 375811 (SR Service Terms, Procurement Rules, Guidance), 369846, 378251, 303546 (BR Service Terms, Procurement Rules, Guidance v7), 189891, 189926 (STOR Auction Rules, Participation Guidance), 134361 (Fast Reserve Tender Rules Issue 4), 300496 (MW Dispatch UKPN guidance); documents 275511, 347046 read for context only. All under https://www.neso.energy/document/<id>/download.

## Applied

Applied on 2026-12-14 from `research/drafts/R-075/approved/`, which `research/drafts/R-075/build_approved.py` builds from the drafts. Backup: `research/backups/2026-12-14-pre-r075/`. Human decisions, one by one:

1. **QR initiation time, 300 to 0: approved.** The 300 s was the Minimum Activation Period, which had no other home, so it was recorded first:
   - New LK_PARAMETER codes `min_activation_period` and `recovery_period`, and LK_UNIT `minute`.
   - PAR-000091..098: QR 5 and 3 minutes, from the QR Service Summary v5.0 (SRC-0300, supplied by the human); SR 30 and 60 minutes, from the SR Service Terms p.29-32.
   - The stored values are upper limits on what the provider declares.
   - The contradicts citations CIT-001971/72 were dropped.
2. **OFR closed: approved, with a change.**
   - The closure date stays 17 April 2026 (MIL-000004, now `actual`). The milestone keeps SRC-0149, which gives the date; SRC-0287 is cited for `date_status` only, because it gives no date.
   - `status_as_of` (2026-12-14) is the date the status was checked.
   - REL-0046/47: Quick Reserve replaces OFR.
3. **`gbp_per_h`: approved.**
4. **Human query before Q4:** the Linking Notice (SRC-0301, p.1 para 3(a)) requires each Positive SR unit to register a maximum utilisation period of at least two hours, including ramping. The SR Guidance v2 p.13 confirms the concept. The Procurement Rules' two-hour Flexible Group minimum is a different, bid-format rule.
   - Stored from the market side as a minimum: LK_PARAMETER `min_continuous_delivery`, PAR-000099, 120 minutes for MEC-0012.
   - It is valid from 2026-02-24 and applies to the linked windows only.
5. **Q4: approved.** Positive SR trading period is 30 to 360 while the Linking Notice is in force, cited to SRC-0301 and Procurement Rules para 9.7. Negative SR stays 30. The Flexible Group minimum goes to R-113.
6. **Q5: approved.** Ramp rate lower bounds: QR 0.0166667 (medium, derived from the 1-minute time to full delivery) and SR 0.00111111 (high).
7. **Q6: approved.** SR `pre_fault` becomes `unknown`; its citations are now context; follow-up in R-108.
8. **Q7: approved.** 38 co-optimisation links.
9. **Q8: approved.** The MW Dispatch 16:00 D-1 deadline stays as gate closure.
10. **Q9: approved.** BR non-BM units are not eligible.
