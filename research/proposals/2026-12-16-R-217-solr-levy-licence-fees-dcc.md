# Supplier of Last Resort levy, Ofgem licence fees and Smart DCC charges (GB electricity)
**Backlog items:** R-217 (SoLR levy and Last Resort Supply Payments) and R-218 (Ofgem licence fees and DCC charges)
**Status:** pending review
**Date:** 2026-12-16

## Summary
None of the three had a MECHANISM row (checked by grep for SoLR, last resort, licence fee, DCC across CSV/). Three mechanisms drafted (MEC-0215 SoLR levy, MEC-0216 Ofgem licence fee, MEC-0217 Smart DCC Service Charges) with descriptions, CHARGE_INFO, eligibility, roles, milestones, 37 dated values, 19 sources (SRC-1550..1568), 3 organisations and 160 citations. Nothing in `research/manual_sources/` bore on these items. CSV/ is untouched. Builder: `research/drafts/R-217/build_r217.py`; drafts in `research/drafts/R-217/` and `approved/` (identical).

Dry run (`apply_research.py --dry-run`, main drafts): validator 0 errors, 9 warnings, all existing (X13 on MEC-0121, 0122, 0195; X25 on MIL-000160, 161, 545, 546; X7 on SRC-0117; X15 on CIT-009080). Main drafts plus both optional folders also dry-run clean (0 errors, same 9 warnings).

## Changes (main drafts)
| File | Rows | Notes |
|------|------|-------|
| MECHANISM | MEC-0215 SoLR levy (policy_levy, gb, live); MEC-0216 Ofgem licence fee (policy_levy, gb, live); MEC-0217 Smart DCC Service Charges (system_charge, gb, live) | all `proposed`, status_as_of 2026-12-16 |
| DESCRIPTION | 3 | own-word summaries |
| CHARGE_INFO | 3 | legal basis (licence conditions), charging basis, unit, exemptions |
| ELIGIBILITY | ELG-001180..001187 | charged parties; licence fee: supplier and generation recorded `no` |
| MECHANISM_ORG_ROLE | MOR-001350..001354 | Ofgem operator (SoLR, fee); DCC2 operator from 2 Nov 2026; DCC1 operator to 1 Nov 2026; Ofgem regulator of DCC |
| MILESTONE | MIL-000580..000589 | multi-claim process, true-up decision, SLO decision and start, fee principles, DCC licence grants, Required Revenue decision, transfer to DCC2 |
| PARAMETER_VALUES | PAR-001650..001686 | see below |
| ORGANISATIONS | ORG-0140 Smart DCC Ltd, ORG-0141 DCC 2 Ltd, ORG-0142 SECCo | |
| SOURCES | SRC-1550..1568 | Ofgem reuse wording copied from R-019; Smart DCC documents: no reuse licence found, recorded as such |
| CITATIONS | CIT-014500..014659 (optional folders 014660..014672) | every new field and value cited; the 55% share and the GBP 645.4m DCC cost each carry a second, corroborating citation |
| LK_PARAMETER | consented_claim, recovery_return_share, repayment_amount, licence_fee_surplus, minimum_charge, fixed_charge, ch_fixed_charge, alt_han_fixed_charge, required_revenue, total_cost_estimate | market-side names |
| LK_CATEGORY | supplier_failure_cost_recovery, regulatory_cost_recovery, smart_metering_cost_recovery | |
| LK_MILESTONE_TYPE | operator_changed | |
| LK_PARTICIPANT_TYPE | network_licensee | charged parties that are networks, not suppliers |
| LK_INDUSTRY_CODE | sec (Smart Energy Code) | |
| LK_ORG_TYPE | smart_metering_licensee | |

Optional (not in main): `optional/solr_levy_duos_link/` (REL-0500 SoLR levy funded_by DUoS, inference) and `optional/dcc_gas_groups/` (12 values, PAR-001687..001698: gas suppliers g3 and gas transporters g5 fixed, CH and Alt HAN charges).

### Values
- **SoLR levy (6):** about GBP 2.3bn cost of the 2021-22 failures (draft, not final); consents for British Gas as SoLR of Rebel Energy (electricity GBP 3,859,309.11 and gas GBP 3,157,616.54, effective 23 Oct 2026; total GBP 7,016,925.65 = credit balances 6,283,539.65 + other costs 733,386.00); EDF Utility Point final electricity claim GBP 4,470.43 (18 Sep 2026); 55% of any liquidation recoveries reduces and is repaid on these consents; Octopus (GoTo) GBP 15,720.93 repayment direction, repayments from April 2027.
- **Ofgem licence fee (7):** fee income GBP 138.441m (2024-25) and GBP 154.444m (2025-26); surplus returned GBP 3.3m and 2.7m; Ofgem 2026-27 resource limit GBP 177.2m and capital GBP 16.6m; minimum fee GBP 500.
- **DCC (24):** monthly Fixed Charges per Smart Metering System for g1 import suppliers, g2 export suppliers and g4 electricity distributors, CH Fixed Charges g1 and g2, Alt HAN g1, total DCC cost estimate, for RY2025/26 (final), RY2026/27 (final) and RY2027/28 (indicative, Issue 3.0, `draft`); Ofgem Required Revenue GBP 334.888m (2 Nov 2026 to 31 Mar 2027), GBP 828.147m (RY2027/28), GBP 1,163.035m total. Example: g1 Fixed Charge GBP 0.936, 1.006, 0.921 per MSMS per month.

Key facts: a SoLR claim needs Ofgem consent under supply licence condition 9 and is paid by the distributors first, then recovered through network charges. The temporary multi-claim process (December 2021) is now permanent; from 1 October 2025 the SoLR Levy Offset obliges suppliers to give a deed of undertaking so networks can claim in a failed supplier's insolvency. Ofgem's own licence fee is paid only by network licensees (gas transporters, NESO as system operator, DNOs), not suppliers; half the electricity share goes to the system operator. DCC moved from Smart DCC Ltd to DCC 2 Ltd on 2 November 2026 under a new licence (Condition 27) with a first ex ante price control to March 2028; charges for 2026/27 are unchanged by the transfer.

## Questions for the human (each with a recommendation)
1. **Class for the SoLR levy and Ofgem licence fee.** `policy_levy` is the nearest class (its definition covers "running costs of the bodies that deliver" a scheme and a rate fixed by a licence condition), but neither is charged on suppliers: the SoLR levy is paid first by networks and the licence fee falls on network licensees only. Recommend keeping `policy_levy`, with the payer shown by the new `network_licensee` charged party; a future `regulatory_charge` class could be added if more arise.
2. **New codes** (categories, parameters, `operator_changed`, `network_licensee`, `sec`, `smart_metering_licensee`). Recommend accepting; all are data-only additions with primary sources. `sec` and `smart_metering_licensee` cite Smart DCC and Ofgem documents.
3. **DCC class `system_charge`.** The definition names central service costs billed under an industry code; the SEC is one. Recommend accepting.
4. **DCC reuse terms.** No reuse licence or copyright statement was found on smartdcc.co.uk or in the PDFs ("DCC Public"). Values and facts only are stored; recommend leaving the publication decision for the DCC rows to the project owner and asking DCC for explicit permission (R-228).
5. **RY2027/28 DCC values are indicative.** Issue 3.0 (Nov 2026) differs a lot from Issue 2.0 (July 2026; g1 1.000, g4 0.121); stored as `draft` for Issue 3.0 only. Recommend keeping, and re-reading after the January 2027 issue (R-229).
6. **REL-0500 (SoLR levy funded_by DUoS)** is an inference from "recovered through network charges". Kept in optional/. Recommend accepting, since the electricity pass-through item sits in the distribution licence.
7. **Gas charging groups** (optional) are outside the electricity scope of the item, but are part of the same DCC table. Recommend accepting the optional folder so the statement table is complete.
8. **SECCo organisation type** (`code_company`) is a judgement; no source states it. Recommend accepting at medium confidence.
9. **Ofgem 2026-27 licence fee total** was not found (the Main Estimate memorandum was not read); the 177.2m figure is Ofgem's whole resource limit, not the fee. Recommend keeping the qualifier as written (R-230).

## Confidence and caveats
- The Ofgem decision page for "ending the temporary LRSP process" (August 2023) actually keeps the process until at least after winter 2023/24; the milestone note says so. The true-up decision is dated 15 September 2022 in its own text, 21 September 2022 in the 2026 notice; the earlier is used.
- The SLO decision text was read to para 2.9 (chapters 1 and 2 and the licence list); chapters 3 and 4 and the appendices were not. Final decision date: publication 5 August 2025, stage table 4 August 2025.
- The 55% condition in the consents is stated without explanation; not interpreted.
- Ofgem 2021-22 total GBP 2.3bn is given as not final.
- DCC RY2025/26 values are from Issue 1.0 (March 2025); in-year amendments were not checked. The RY2026/27 final statement is Issue 1.0 of November 2026, a text-only update of the March 2026 charges (the March notice letter corroborates the GBP 645.4m total; the enclosed CS26 v1.0 PDF itself was not found).
- SEC Section K was read through the DCC-hosted Charging Methodology PDF; the SEC text on the SEC website was not read. SoLR Zog final consent (EDF) and EDF's Utility Point gas consent were not read; Zog and the 2025 British Gas claims (Bluegreen, Zebra, People's Energy, Together) are not stored.
- Not stored: DCC Explicit Charges, charging group weighting factors, per-licensee allocation percentages in SoLR consents, the Supplier financial resilience report and price cap SoLR cost allowance.

## Dry run
`python scripts/apply_research.py --item R-217 --tag r217 --proposal research/proposals/2026-12-16-R-217-solr-levy-licence-fees-dcc.md --drafts research/drafts/R-217/approved --dry-run`: 0 errors, 9 warnings (none new).

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r217`, backup `research/backups/2026-12-16-pre-r217/`), main drafts plus both optional folders (built with `scripts/merge_options.py`); Q1-Q9 decided by the main session as recommended, except Q4 (asking DCC) left for the human.
