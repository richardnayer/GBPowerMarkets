# R-004 batch 1: DESCRIPTION summaries for the NESO frequency response mechanisms (MEC-0001..0009)
**Backlog item:** R-004 (batch 1)
**Status:** pending review
**Date:** 2026-11-24

## Summary
`DESCRIPTION.csv` has no row for MEC-0001..0009. This batch adds 9 `proposed` rows with an own-words `summary_paragraph` (2-4 sentences), 2 new SOURCES rows and 17 CITATIONS rows. `useful_references` is left blank (legacy field). Nothing in `CSV/` is changed.

Drafts: `research/drafts/R-004/batch1/` (`DESCRIPTION.csv`, `SOURCES.csv`, `CITATIONS.csv`, generator and scratch test `build_batch1.py`).

Test: applied to `build/scratch_r004_b1/` and `python scripts/validate.py --package build/scratch_r004_b1/datapackage.json` gives 0 errors, 26 warnings (the same 26 as `CSV/`). Next free IDs after this batch: SRC-0122, CIT-000732.

## Changes

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0001 DCH | summary_paragraph | no row | post-fault, high-frequency half of DC; 0.5 s / 1 s / 15 min; daily EAC auction per four-hour EFA window | SRC-0120, SRC-0047 |
| DESCRIPTION | MEC-0002 DCL | summary_paragraph | no row | as above, low-frequency half | SRC-0120, SRC-0047 |
| DESCRIPTION | MEC-0003 DMH | summary_paragraph | no row | pre-fault, fast-acting, volatile periods; 0.5 s / 1 s / 30 min | SRC-0120, SRC-0047 |
| DESCRIPTION | MEC-0004 DML | summary_paragraph | no row | as above, low half | SRC-0120, SRC-0047 |
| DESCRIPTION | MEC-0005 DRH | summary_paragraph | no row | slower standard pre-fault; 2 s / 10 s / 60 min | SRC-0120, SRC-0047 |
| DESCRIPTION | MEC-0006 DRL | summary_paragraph | no row | as above, low half | SRC-0120, SRC-0047 |
| DESCRIPTION | MEC-0007 MFR (LFSM) | summary_paragraph | no row | obligation on larger stations (connection agreement, Grid Code); LFSM reacts only above 50.4 Hz; monthly holding prices | SRC-0121, SRC-0038 |
| DESCRIPTION | MEC-0008 MFR (FSM) | summary_paragraph | no row | as above; FSM output follows frequency; 3-5% droop | SRC-0121, SRC-0038 |
| DESCRIPTION | MEC-0009 SFFR | summary_paragraph | no row | relay-triggered non-dynamic response; six daily auctions, one per EFA block; availability payment | SRC-0050 |
| SOURCES | SRC-0120 | new row | none | NESO Dynamic Services (DC/DM/DR) page, `reuse_terms` = NESO website terms (as SRC-0032) | https://neso.energy/industry-information/balancing-services/Frequency-Response-Services/Dynamic-Regulation |
| SOURCES | SRC-0121 | new row | none | NESO Mandatory and Commercial Frequency Response page, same reuse terms | https://neso.energy/industry-information/balancing-services/Frequency-Response-Services/Mandatory-Frequency-Response |
| CITATIONS | CIT-000715..000731 | new rows | none | 17 rows, table `description`, field `summary_paragraph`; SRC-0047 and SRC-0038 citations are `medium` (see caveats) | as above |

Existing sources reused: SRC-0047 (Response Services Procurement Rules v6, effective 31 July 2026), SRC-0050 (Static FFR Procurement Rules v2.0), SRC-0038 (Grid Code glossary, Issue 6 Rev 40). All are NESO documents whose reuse terms reserve IP, so the summaries are paraphrased and carry facts only.

## Contradictions and gaps in existing data (not changed; for follow-up)
1. **MEC-0007 MARKET_INFO** records `single_buyer`, `sealed_double_sided`, `pay_as_clear`, gate closure D-1 14:00 and `co_optimised = yes`. SRC-0121 says MFR is an obligation in the connection agreement and Grid Code (generators submit their own monthly holding prices), not a daily auction. The auction fields look copied from the dynamic services; they should probably be blank or `not_applicable`. MEC-0008 has no MARKET_INFO row (consistent with this).
2. **MARKET_INFO market period (MEC-0001..0006, 0009):** `min/max_market_period_minutes` is 30, but the Procurement Rules (SRC-0047) define the Response Window as a four-hour block, and the Static FFR rules (SRC-0050) auction per EFA block. If "market period" means the traded block it should be 240; if it means the settlement period, 30 may be right (it is also in the settlement columns). Needs a definition decision.
3. **MEC-0009 gate closure:** MARKET_INFO has D-1 14:00. SRC-0050 defines the Auction Closing Time as the time NESO publishes in its Frequency Response Market Information Report, so 14:00 is unconfirmed for Static FFR (confirmed for DC/DM/DR in SRC-0047: 14:00 on the EFA day before). SRC-0050 gives opening at 08:00 on the 14th EFA day before the service day; SRC-0047 gives D-15 08:00 for the dynamic products.
4. **MEC-0007 and MEC-0009 notes** say "co-optimised with Response & Reserve". SRC-0121 and SRC-0050 do not support this for MFR or Static FFR (not checked against the EAC algorithm description SRC-0046).
5. **MEC-0007/0008 direction and technical fields** are not covered by SRC-0121 (the page has no FSM/LFSM detail). The Grid Code defines both LFSM-O (reduce output above a frequency) and LFSM-U (increase below), so `direction = both` for MEC-0007 is plausible but unchecked.
6. Confirmed, no change needed: delivery durations 15/30/60 minutes and initiation and full-delivery times for DC, DM and DR (SRC-0120); Static FFR auction type and pricing already cited.

## Confidence and caveats
- DC, DM, DR figures come from the NESO page (SRC-0120), which shows no date of its own; the page lists Procurement Rules v6 and Service Terms dated 23 July 2026 as current. The Response Service Terms themselves were not read (the PDF is not text-extractable through the fetch tool), so activation behaviour is left out of the summaries.
- "High" versus "Low" is inferred from the Product Direction definition in SRC-0047 (upward deviations pair with output curtailment or demand turn-up). The NESO page does not explain the suffix. Hence the `medium` citations.
- The link between MFR and the Grid Code FSM/LFSM definitions follows the mechanism names; SRC-0121 does not mention the modes (`medium`).
- The old NESO URL for the MFR page may be redirected; the URL recorded is the one fetched on 2026-11-24.

## Follow-up
- R-087: confirm the MARKET_INFO auction and gate-closure fields for MEC-0007 and MEC-0009 and the market-period definition (items 1-4 above).
- Fetch the Response Service Terms and the Static FFR Service Terms for activation details (Service Terms were not text-readable here).

## Applied

Approved by the human on 2026-11-24 and applied the same day with `scripts/apply_r004_b1.py` (DESCRIPTION +9, SOURCES +2, CITATIONS +17, CHANGE_LOG +28, CHG-003708..003735; backup `research/backups/2026-11-24-pre-r004-b1/`). Validator: 0 errors, 26 warnings. Rows stay `proposed`. The contradictions above go to R-087 and R-027.

