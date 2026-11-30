# R-087 / R-027 · MFR and Static FFR market fields, and the trading period

**Date:** 2026-11-30 · **Status:** proposed, pending review · **Items:** R-087, R-027 (R-041 part b answered below)
**Drafts:** `research/drafts/R-087/` (builder `build_r087.py`) · **Dry-run:** passes (validator 0 errors, 12 warnings, CHANGE_LOG +95)

## Summary

- **Trading period (R-088 meaning: the traded block).** DC, DM, DR High/Low and Static FFR go from 30 to **240** minutes. Source: Response Procurement Rules v6 define a Response Window as each consecutive four-hour period starting at 23:00 (PDF p.27); the Static FFR Guidance (July 2026) says six four-hour service windows (EFA blocks) a day (PDF p.45), and the NESO market information report says bids must span at least four hours (PDF p.9). QR (MEC-0010, 0011) stays at 30: the QR Procurement Rules define a QR Window as each 30-minute period (PDF p.24); cited only.
- **Static FFR gate closure** was 14:00 (unconfirmed, as the Procurement Rules defer to a published time). The Static FFR Guidance (PDF p.20-21) and the Frequency Response Market Information Report give **11:00 on D-1**. Changed to 11:00.
- **Static FFR is not co-optimised.** The Guidance calls it a standalone auction run independently of the Dynamic Response and Reserve auctions, and the EAC page lists only DC, DM, DR, BR and QR. `co_optimised` yes becomes **no**, and the "co-optimised with Response & Reserve" note is cleared. The EAC platform role (MOR-000024) is contradicted: bids go as csv files to a dedicated mailbox (Guidance PDF p.23). No `co_optimised_with` relationship exists for MEC-0007 or MEC-0009 in `CSV/`, so none is removed and none is added (REL-0046..0051 unused; this closes R-041 part b).
- **MFR (MEC-0007, MEC-0008).** SRC-0121 shows an obligation under the Grid Code (CC 8.1 / ECC 8.1) and the connection agreement, with generators submitting holding prices monthly. The copied-down auction fields are blanked; `co_optimised` becomes `no`; a sourced note replaces the old one. MEC-0008 gets a new MARKET_INFO row holding only the availability payment flag and its unit.
- DC/DM/DR gate closure (14:00 on the EFA day before) is confirmed from SRC-0047 PDF p.18, cited without change.

## Old and new values (MARKET_INFO edits)

| Mechanism | Field | Old | New | Main source |
|---|---|---|---|---|
| MEC-0001..0006 (DC, DM, DR High/Low) | min/max_trading_period_minutes | 30 / 30 | 240 / 240 | SRC-0047 PDF p.27 |
| MEC-0009 Static FFR | min/max_trading_period_minutes | 30 / 30 | 240 / 240 | SRC-0255 p.45, SRC-0256 p.9 |
| MEC-0009 | gate_closure_time | 14:00 | 11:00 | SRC-0255 p.21, SRC-0256 p.9 |
| MEC-0009 | co_optimised | yes | no | SRC-0255 p.20 |
| MEC-0009 | notes | "Co-optimised with Response & Reserve (was ..." | blank | SRC-0255 p.20 (contradicts) |
| MEC-0007 MFR LFSM | market_structure | single_buyer | blank | SRC-0121 (contradicts) |
| MEC-0007 | gate_closure_offset_days / gate_closure_time | -1 / 14:00 | blank | SRC-0121 |
| MEC-0007 | min/max_trading_period_minutes | 30 / 30 | blank | SRC-0121 |
| MEC-0007 | min/max_settlement_period_minutes | 30 / 30 | blank | none supports a value |
| MEC-0007 | auction_type / pricing_rule / market_objective | sealed_double_sided / pay_as_clear / maximise_social_welfare | blank | SRC-0121 |
| MEC-0007 | co_optimised | yes | no | SRC-0039 (five services, MFR absent), SRC-0121 |
| MEC-0007 | notes | "Co-optimised with Response & Reserve ..." | "Holding prices are submitted monthly by generators (FRPS); obligation set by the Grid Code and connection agreement, not a daily auction." | SRC-0121 |
| MEC-0008 FSM | new MARKET_INFO row | none | availability_payment yes; availability_payment_unit gbp_per_mw_h; same note | SRC-0121, SRC-0257 |

MEC-0007 availability and utilisation payment stay blank (see question 3). MEC-0009's remaining values are unchanged; SRC-0255 adds `high` citations for its auction type, pricing rule and objective (the old market_structure citation to SRC-0046 stays `medium`).

## Other trading-period values in MARKET_INFO

| Mechanism | Value | Check |
|---|---|---|
| MEC-0010, 0011 (QR) | 30 / 30 | Confirmed, SRC-0048 PDF p.24 (citations only) |
| MEC-0057..0060, 0062..0065 (exchange and SEM auctions) | 30, 60 or 30 to 60 | Not checked here: needs the exchange product specifications. Left unchanged, new item R-104 |

## New rows

- **SOURCES** SRC-0255 (Static FFR Guidance v1, July 2026), SRC-0256 (Frequency Response Market Information Report, November 2023), SRC-0257 (MFR prices spreadsheet). NESO reuse terms as for other NESO documents.
- **CITATIONS** CIT-001300..001353 (54 rows).
- **MARKET_INFO** one new row, MEC-0008.
- **MECHANISM_ORG_ROLE**: none new (MOR-000302..0309 unused). **MECHANISM_RELATIONSHIP**: none (REL-0046..0051 unused).

## Optional (separate folder, apply only if the human agrees)

`research/drafts/R-087/optional/MECHANISM_ORG_ROLE_edits.csv` sets `record_status` to `deprecated` on three platform roles the sources do not support:

- MOR-000020 (MEC-0007, `neso_eac`): MFR is not among the EAC services (SRC-0039).
- MOR-000021 (MEC-0007, `neso_smp`): SRC-0121 describes onboarding through the connections process and a Mandatory Services Agreement, not the Single Markets Platform.
- MOR-000024 (MEC-0009, `neso_eac`): Static FFR is a standalone auction (SRC-0255 p.20).

MOR-000025 (MEC-0009, `neso_smp`, registration and pre-qualification, SRC-0050) is supported and kept. Static FFR's own auction platform is not named in any source seen (the rules say "Designated Auction Platform"; bids go as csv files to a mailbox), so no platform row is added.

## Contradictions and caveats

1. SRC-0050 (Procurement Rules v2.0) defers the Static FFR closing time to the market information report, and the latest report found is dated November 2023 (11:00). The July 2026 Guidance agrees, but is the only 2026 statement.
2. The Service Terms for Static FFR (doc 384301) do not define the EFA block; the 240 comes from the Guidance and the 2023 report plus the Response Rules definition of a four-hour window from 23:00. The Grid Code glossary (SRC-0038) has no EFA Block entry.
3. The MFR prices file (SRC-0257) lists primary, secondary and high-frequency prices per genset; it carries no date and sits on the NESO page as "current".
4. MEC-0007 is named "Limited Frequency Sensitive Mode" but the NESO MFR page does not mention LFSM or FSM. Whether holding payments apply to MEC-0007, MEC-0008 or both is not established, hence the payment fields go on MEC-0008 only.

## Questions for the human

1. Approve 240 for DC, DM, DR High/Low and Static FFR, with QR kept at 30?
2. Approve Static FFR gate closure 11:00 (D-1) and `co_optimised` no?
3. MFR payment fields: set `availability_payment` yes with unit `gbp_per_mw_h` on MEC-0008 only (as drafted), or on MEC-0007 as well, or neither until the LFSM/FSM split is sourced? Is a "holding payment" the same as an availability payment for this field?
4. Blank the 30/30 settlement period on MEC-0007 (no source supports it), or keep it?
5. For MEC-0007, is `co_optimised` `no` or `not_applicable` the better code (MFR has no clearing at all)?
6. Apply the three role deprecations in `optional/`?
7. Add R-104 (check the exchange and SEM auction trading periods against product specifications) and R-105 (find where NESO publishes the Static FFR auction platform and a 2026 market information report)?

## Follow-up

- R-104 and R-105 as above.
- R-027 and R-087 (and R-041 part b) can close when this is approved.

## Applied

Human decisions 2026-11-30, one by one: (Q1) 240 approved, QR 30; (Q2) Static FFR 11:00 D-1 and `co_optimised` no approved; (Q3) MFR payment held until a source ties it to FSM or LFSM (MEC-0008 row and SRC-0257 not applied; lead in R-074); (Q4) MEC-0007 auction fields blanked, including the settlement period; (Q5) MEC-0007 `co_optimised` = `not_applicable` (not `no`); (Q6) MOR-000020, 000021, 000024 deprecated; (Q7) R-105 kept, R-104 folded into R-077. Applied with `scripts/apply_research.py` from `research/drafts/R-087/approved/` (backup `research/backups/2026-11-30-pre-r087/`, CHANGE_LOG +92). `apply_research.py` now allows an edit that sets `record_status` itself.
