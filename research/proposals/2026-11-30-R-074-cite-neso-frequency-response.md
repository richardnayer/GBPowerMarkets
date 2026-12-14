# R-074 Cite and verify the NESO frequency response rows, MEC-0001..0009
**Backlog item:** R-074
**Status:** pending review
**Date:** 2026-11-30

## Summary
Cited the values of MEC-0001..0009 (DC, DM, DR high/low, MFR LFSM and FSM, Static FFR) in `mechanism`, `market_info`, `technical` and `eligibility` against NESO's own documents. Drafts are in `research/drafts/R-074/` (builder `build_r074.py`). The dry-run passes (validator 0 errors); `CSV/` is untouched.

| Count | Value |
|---|---|
| Non-blank values in scope after the drafts (incl. 12 new values on new rows) | 330 |
| Uncited before (no `supports` citation) | 228 of 317 |
| Now cited (supports) | 318 of 330 |
| Corrected (source contradicts) | 1 (MEC-0009 `max_capacity_mw`) |
| Unsupported, left as is | 12 values, listed below (+ 6 supplier values with only the internal low-confidence source) |
| New rows | MARKET_INFO MEC-0008, TECHNICAL MEC-0008, ELIGIBILITY x5 (MEC-0007, MEC-0008) |
| New sources | SRC-0280..SRC-0286 (7) |
| New citations | CIT-001430..CIT-001690 (261: 252 supports, 8 context, 1 contradicts; 190 high, 65 medium, 6 low) |
| Existing rows edited | 1 cell (so the row becomes `proposed` on apply) |

Other IDs: ELG-000063..000067. No MIL IDs used, no new R-numbers beyond those below.

## Correction (old value recorded)
| File | Key | Column | Current | Proposed | Source |
|---|---|---|---|---|---|
| TECHNICAL | MEC-0009 | max_capacity_mw | not_applicable | 100 | Static FFR Procurement Rules v2.0, PDF p.20 (defined term "Maximum Sell Size": 100 MW per Static FFR Unit unless NESO notifies otherwise), https://www.neso.energy/document/384306/download (SRC-0050) |

The same 100 MW cap applies to DC, DM and DR (Response Procurement Rules, PDF p.23, and Provider Guidance p.6), already stored for MEC-0001..0006. NESO can notify a different maximum, so 100 is the default stated in the rules.

## MFR holding payment: which mode (MEC-0008 FSM, not MEC-0007 LFSM)
- CUSC section 4.1.3 (v1.33, PDF p.5-8, 16): the Mandatory Ancillary Service of Frequency Response ("Mode A") is delivered when NESO instructs a BM Unit to provide primary, secondary and/or high frequency response (4.1.3.4). Payment is a Holding Payment plus a Response Energy Payment (4.1.3.8), with holding rates set from the generator's monthly submission (4.1.3.13). Payment arises only for an instructed BM Unit.
- NESO's MFR FAQ (Jan 2025): LFSM is the default mode, "is not an ancillary service" and is not explicitly instructed; FSM is "an operating mode that can be instructed", "a paid service", and the holding price is what the generator submitted through the FRPS portal. Holding payment is quoted in GBP per hour; response energy payment in GBP per MWh.
- Grid Code ECC.8.1 Part 1(b) (Rev 33, PDF p.98) lists frequency control by frequency sensitive generation (ECC.6.3.7, BC3.5.1) as a System Ancillary Service, without separating LFSM and FSM. CC.8.1 (the Connection Conditions text) was not in the file I read and I did not find it in a current NESO download; the NESO MFR page says the obligation is in CC 8.1/ECC 8.1. So the Grid Code alone does not decide the mode; CUSC 4.1.3 and the FAQ do.
- Result: holding payment attaches to MEC-0008 (FSM). New MEC-0008 MARKET_INFO row: `availability_payment` yes, `availability_payment_unit` gbp_per_mw_h (NESO MFR prices spreadsheet, October 2026, headers Primary/Secondary/High Frequency price in GBP/MW/h; SRC-0285), `utilisation_payment` yes with unit gbp_per_mwh (response energy payment), `co_optimised` not_applicable (as MEC-0007 in R-087), a short note. No market structure, gate closure or trading period is stored for MEC-0008 (not an auction). MEC-0007 gets no payment flag (see question 2).
- The Grid Code Rev 33 and CUSC v1.33 are not the latest issues (Grid Code Rev 48, 3 Nov 2026); they were the files I could read. Re-check clause numbers against the latest before the human accepts.

## New rows (draft)
- MARKET_INFO MEC-0008 (above). TECHNICAL MEC-0008: `dispatcher` operator, `dispatch_method` operator_instruction (CUSC 4.1.3.4; FAQ: reason codes via EDL). No timing values: primary, secondary and high responses differ (primary 10 s then 20 s more; secondary 30 s then 30 min; high 10 s indefinite, per the NESO MFR page) and one cell cannot hold three values.
- ELIGIBILITY (all `provider`, `applies` yes, `proposed`): ELG-000063..65 MEC-0007 bmu, generation, storage; ELG-000066..67 MEC-0008 bmu, generation. Each cited to the MFR FAQ. Not drafted: non_bmu, demand and supplier for MEC-0007; non_bmu, demand, storage, supplier for MEC-0008 (no source; the FAQ says MFR providers are BM Units).

## Citation highlights (what each source supports)
- DC/DM/DR (MEC-0001..0006): Service Terms (SRC-0280) and Provider Guidance v14 (SRC-0281) give initiation, time to full delivery, lag tolerance, ramp time, ramp rate lower bound (Table 4: 2, 2, 0.125 per second), delivery duration 15/30/60 min, 1 MW minimum, 100 MW maximum, aggregation within a GSP Group, automatic activation, BM and non-BM, generation/demand/energy-limited assets, availability payments only, price unit GBP/MW/h. DC post-fault and DM/DR pre-fault from the Procurement Rules definitions (SRC-0047 p.21). Co-optimisation from the EAC algorithm description (SRC-0046 p.4, p.11). Gate closure offset -1 from the Auction Closing Time definition.
- MEC-0009: Static FFR Guidance (SRC-0255) and Service Terms (SRC-0282) give 0.1 MW minimum, 30 s to full delivery, 30 minute maximum response period, national aggregation, frequency-trigger dispatch, BM and non-BM, post-fault, availability payments (GBP/MW/h).
- `status` and `status_as_of` were already cited; not repeated.

## Values with no primary support (left as is, not changed)
1. MEC-0001..0006 `mechanism.direction` (6 values: down for the high services, up for the low ones). The documents define "high" and "low" frequency services but I found no sentence stating that the response direction is down for high and up for low (a convention, plausible but not quoted).
2. MEC-0007 `technical.pre_fault` yes and `post_fault` yes. The FAQ calls LFSM a safety net for extreme conditions but does not say pre- or post-fault.
3. MEC-0009 `technical.max_initiation_time_s`, `lag_upper_bound_tolerance_s`, `ramp_time_upper_bound_s`, `ramp_rate_lower_bound_pu_per_s` (all `not_applicable`). The guidance says no maximum ramp-up rate and a 0-minute notice to start ramping, which is not a clear statement of these four parameters. Kept as is.
4. The six `supplier` eligibility rows (ELG-000006, 12, 18, 24, 30, 36, value `no`), cited only to SRC-0061 (internal, low). Checked against the Response Service Terms, Procurement Rules and Provider Guidance: they set eligibility by asset type and registered participant and nowhere name suppliers as excluded or included. A context citation (low) records this. The value `no` is unsupported; optional edit to `unknown` in `optional/ELIGIBILITY_edits.csv` (see question 3).
5. MEC-0009 has no `supplier` row; none added (no source).

Also not filled (no source or not a single value): `gate_closure_time_zone` and `delivery_window_start/end` for MEC-0001..0006 and 0009. The Service Day runs 23:00 to 23:00, which does not fit the daily HH:MM start/end form, and the time zone is not stated (R-061). MEC-0007 technical timing and capacity cells (LFSM is a droop rule of 2% per 0.1 Hz from 50.4/49.5 Hz, not a timed product; no column for it).

## Contradictions and observations (no change made)
- MEC-0007 `mechanism_class` is `so_ancillary_service`, but the NESO FAQ says LFSM "is not an ancillary service" (it is a Grid Code capability, not instructed, not separately paid). Recorded as a `context` citation. The class definition ("procures or requires") fits; see question 1.
- The MFR FAQ gives the holding payment in GBP per hour; the NESO prices spreadsheet gives the monthly price in GBP/MW/h. The stored unit follows the price spreadsheet.
- The Provider Guidance version history says "Ramp Rates removed" at v9, yet Table 4 (v14, June 2026) still lists the ramp rate lower bound. Used Table 4; Service Terms Schedule 3 uses the same limits.
- MFR prices are per BM Unit and monthly: not stored (D15 type high-frequency/volume results; per-unit data). Offer as R-108 if wanted (candidate for PARAMETER_VALUES with `zone` or unit scope).

## Questions for the human
1. MEC-0007 (LFSM): the FAQ says it is not an ancillary service. Keep `mechanism_class` `so_ancillary_service` (class definition includes services NESO requires), or move to another class (new class, or leave as is)?
2. MEC-0007 payment flags: LFSM is stated to be unpaid (not an ancillary service, not instructed), but no sentence says "no payment". Set `availability_payment` and `utilisation_payment` to `no` for MEC-0007, or leave blank?
3. Supplier eligibility `no` for MEC-0001..0006 is unsupported. Apply `optional/ELIGIBILITY_edits.csv` (set to `unknown`), or keep `no`?
4. MEC-0008 TECHNICAL `dispatcher` operator / `dispatch_method` operator_instruction (NESO arms FSM by instruction, then the unit responds automatically). DC rows use `self`/`automatic_frequency` although NESO can disarm. Keep operator for FSM?
5. MEC-0008 `availability_payment_unit` gbp_per_mw_h: the FAQ says GBP per hour, the price sheet GBP/MW/h. Confirm the price-sheet unit.
6. Delivery window and time zone for the dynamic and Static FFR products (23:00 to 23:00 service day): leave blank until R-061, or store 23:00 to 23:00?
7. Should the 12 unsupported values be taken on trust from the original dataset or left in? (Left in, flagged here; not changed.) Direction for DC/DM/DR in particular.

## New backlog items suggested
- R-108: Static FFR and DC/DM/DR direction convention (find a NESO sentence, or Grid Code Glossary definition of High/Low Frequency Response) and the CC.8.1 text in the latest Grid Code issue.
- R-109: MFR monthly holding prices and capabilities (per BM Unit, GBP/MW/h) as a PARAMETER_VALUES candidate, if per-unit prices are wanted (D15 may exclude).

## Sources consulted
NESO: Response Services Procurement Rules v6 (378246), Response Service Terms (384606), Dynamic Response Provider Guidance v14 (276606), Static FFR Procurement Rules v2.0 (384306), Service Terms (384301), Guidance (372476), EAC Reserve and Response algorithm description (282401), MFR FAQ (352396), MFR prices October 2026 (276961), CUSC Section 4 v1.33 (91361), Serviced Grid Code Issue 6 Rev 33 (362676), the NESO Dynamic Services, MFR/CFR and SFFR pages. All under https://www.neso.energy/document/<id>/download.

## Applied

Applied on 2026-12-14 with `scripts/apply_research.py` from `research/drafts/R-074/approved/`, which `research/drafts/R-074/build_approved.py` builds from the drafts. Backup: `research/backups/2026-12-14-pre-r074/`. Human decisions, taken one by one:

1. **LFSM payment flags (MEC-0007):** `no` and `no`, cited to the MFR FAQ (SRC-0283), with CUSC 4.1.3 (SRC-0284) as context. The MARKET_INFO note was reworded: the monthly holding prices apply to FSM.
2. **LFSM class:** kept as `so_ancillary_service`. The last sentence of the description now says LFSM is not instructed and not separately paid, and is grouped here because NESO requires it.
3. **Supplier eligibility (MEC-0001..0006):** `unknown` (`optional/ELIGIBILITY_edits.csv`).
4. **FSM technical (MEC-0008):** dispatcher `self`, dispatch_method `automatic_frequency`. The note says NESO instructs the unit into FSM (CUSC 4.1.3); CIT-001654 now cites that note.
5. **FSM availability unit:** `gbp_per_mw_h`, as drafted.
6. **Delivery window (DC/DM/DR):** 23:00 to 23:00 next day, using the new R-110 column `delivery_window_end_offset_days`. Cited to the Procurement Rules (SRC-0047) PDF p.27: "Service Day" is each 24-hour period commencing at 23.00 hours.
7. **Direction (DC/DM/DR):**
   - Cited to the Provider Guidance v14 (SRC-0281) PDF p.6: "We procure low and high frequency services separately." Support `supports`, confidence medium; the up/down reading is the convention.
   - Also cited to the Procurement Rules p.27 (Response Products, Low and High), as context.
   - The other unsupported values stay and go to R-108.

CIT-001674 was dropped: it contradicted the old MEC-0009 `max_capacity_mw` value, which is now corrected to 100. The old value is in the CHANGE_LOG.
