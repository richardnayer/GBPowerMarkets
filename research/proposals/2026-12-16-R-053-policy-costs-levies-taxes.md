# Other policy costs, levies and taxes on GB electricity (ECO4, GBIS, Warm Home Discount, Electricity Generator Levy, VAT)
**Backlog item:** R-053
**Status:** pending review
**Date:** 2026-12-16

## Summary
R-053 listed ten policy costs and taxes not yet in the database. None had a MECHANISM row (checked by grep; MEC-0123..0137 cover the network, system, CfD, CM, RO, FiT, RAB, AAHEDC, CCL, CPS and UK ETS rows). The run was limited to five new mechanism IDs (MEC-0200..0204), so the five with the strongest primary sources were drafted in full: ECO4, GBIS, Warm Home Discount, Electricity Generator Levy and VAT on electricity. The other five are new backlog items. Nothing in `research/manual_sources/` bore on these items. CSV/ is untouched.

Dry run (`apply_research.py --dry-run`, main drafts): validator 0 errors, 7 warnings (all existing: X13 on MEC-0121, 0122, 0195; X25 on MIL-000160/161; X7 on SRC-0117; X15 on CIT-009080). Main drafts plus the optional folder also dry-run clean. Builder: `research/drafts/R-053/build_r053.py`; drafts in `research/drafts/R-053/` and `approved/` (identical).

## Changes (main drafts)
| File | Rows | Notes |
|------|------|-------|
| MECHANISM | MEC-0200 ECO4 (policy_levy, gb, live); MEC-0201 GBIS (policy_levy, gb, closed); MEC-0202 Warm Home Discount (policy_levy, gb, live); MEC-0203 Electricity Generator Levy (tax, uk, live); MEC-0204 VAT on electricity (tax, uk, live) | all `proposed`, status_as_of 2026-12-16 |
| DESCRIPTION | 5 | own-word summaries |
| CHARGE_INFO | 5 | legal basis, charging basis, exemptions; rates in PARAMETER_VALUES |
| ELIGIBILITY | ELG-001120..001127 | charged parties (suppliers, domestic customers, generators) |
| MECHANISM_ORG_ROLE | MOR-001290..001297 | Ofgem operator and DESNZ policy owner (ECO4, GBIS, WHD); HMRC operator (EGL, VAT) |
| MILESTONE | MIL-000520..000532 | launches, closures, funding and rate changes |
| MECHANISM_RELATIONSHIP | REL-0470 | ECO4 coupled_with GBIS (75% of GBIS target could be met through ECO4) |
| PARAMETER_VALUES | PAR-001500..001521 | EGL rates 45%/55%, benchmark price 75.00 to 82.61, GBP 10m allowance, 50,000 MWh threshold; VAT 5%/0%/NI 5%; WHD GBP 150 rebate, 1,000-customer threshold, non-core targets 78 to 84 GBP m, core estimate 806 GBP m; ECO4 participant tests (150,000 customers; 300 GWh / 700 GWh) |
| SOURCES | SRC-1400..1419 | 20 primary sources (Ofgem, DESNZ, HMRC, legislation.gov.uk), reuse terms copied from each publisher's recorded wording |
| CITATIONS | CIT-013000..013185 | every new value cited; the VAT zero-rate end date carries two `contradicts` citations (see Q3) |
| LK_PARAMETER | rebate_amount, spending_target, spending_estimate, customer_threshold, volume_threshold, benchmark_price, revenue_allowance | market-side names |
| LK_CATEGORY | consumer_support, public_revenue | |
| LK_MILESTONE_TYPE | rate_changed, funding_changed | |

Optional: `optional/whd_spending_caps/` (3 PAR rows, boiler replacement 8, debt write-off 6, financial assistance 10 GBP m; new code `spending_cap`).

Key facts: ECO4 runs to 31 December 2026 (extended from 31 March 2026), no successor obligation, and its price-cap allowance is zero from 1 April 2026 together with GBIS; GBIS ended 31 March 2026. WHD 2026 Regulations (SI 2026/389) cover scheme years 16 to 20 to 31 March 2031. EGL rate rose from 45% to 55% for generation from 1 July 2026 (Taxation (Energy and Vehicles) Act 2026); the levy runs to 31 March 2028 and the government intends to extend it. VAT: temporary 0% for qualifying electricity in Great Britain from 1 October 2026 to 30 June 2027; Northern Ireland stays at 5%.

## Questions for the human (each with a recommendation)
1. **Class for ECO4, GBIS and WHD.** They are supplier obligations rather than rate-based levies, but `policy_levy` ("a charge on suppliers that pays for a government-backed scheme") is the nearest class and gives them CHARGE_INFO. Recommend keeping `policy_levy`; a `supplier_obligation` class could be added later if more arise.
2. **New category codes** `consumer_support` and `public_revenue`; **new milestone types** `rate_changed`, `funding_changed`. Recommend accepting (data-only lookup additions with primary sources).
3. **VAT zero-rate end date.** SI 2026/987 as made and the HMRC policy paper say 31 March 2027; HMRC Notice 701/19 (updated 28 October 2026) says 30 June 2027 after Budget 2026. The draft uses 30 June 2027 (latest primary source) with two `contradicts` citations; the amending instrument was not read. Recommend accepting, and re-checking the instrument (R-216).
4. **ECO4 `status` live.** It still runs under existing obligations to 31 December 2026 but funding is exhausted at most suppliers (council notices, not stored). Recommend `live` with the planned closure milestone.
5. **WHD milestone `closed` 2031-03-31** records the end of the current scheme period, not the end of the scheme; note says so. Recommend keeping as planned.
6. **GBIS legal basis and participant threshold** are blank: the Ofgem page names no instrument and the ECO4 Order page shows no GBIS mention. Stored nothing rather than infer.

## Confidence and caveats
- ECO4 and GBIS cost amounts (total obligation, price-cap allowance per customer before April 2026) were not found in a source read; not stored.
- WHD levy cost per customer, reconciliation rules for scheme years 16 to 20 (separate guidance not yet published) and the Scottish scheme figures are not stored.
- The 2026 WHD Regulations were read from the contents page only; figures come from Ofgem guidance v3.0 (OFG1164). The GBP 150 value has no end date in the source.
- VAT 5% GB reduced rate has no start date (not stated in a source read).
- EGL 45% is cited to the HMRC manual (EGL01100); the 55% to the statute and manual.
- Not drafted for lack of ID space (new backlog items): Supplier of Last Resort levy and Last Resort Supply Payments; Ofgem licence fees and DCC charges; Climate Change Agreements, the British Industry Competitiveness/Supercharger and network charging compensation; and the RO to Exchequer change from April 2026 (75% of domestic RO costs funded by government, Ofgem price-cap paper SRC-0111) which affects the existing MEC-0131 row.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r053`, backup `research/backups/2026-12-16-pre-r053/`), main drafts plus `optional/whd_spending_caps` (built with `scripts/merge_options.py`); Q1-Q6 decided by the main session as recommended (autonomous build mode).
