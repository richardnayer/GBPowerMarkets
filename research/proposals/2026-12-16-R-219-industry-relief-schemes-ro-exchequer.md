# Industry relief schemes (CCA, EII exemption, Network Charging Compensation, BICS) and the RO to Exchequer scheme
**Backlog item:** R-219
**Status:** pending review
**Date:** 2026-12-16

## Summary
None of the five schemes existed as a mechanism row (checked by grep of MECHANISM, CHARGE_INFO, LK_PARAMETER; only the `eii_exempt_supply` parameter on the FiT levelisation row and the CCA 92% discount on the CCL row existed). The "Supercharger" is not a separate legal scheme: it is the EII exemption plus the Network Charging Compensation scheme, so it is described in the notes of those two rows rather than given its own row. The RO to Exchequer arrangement is its own scheme (a grant paid to suppliers under a ministerial direction), so it has a row (MEC-0225) that `relieves` MEC-0131; the existing `government_funded_share` value on MEC-0131 (PAR-000077) is kept and gains extra citations. Nothing in `research/manual_sources/` bore on these items. CSV/ is untouched.

Dry run (`apply_research.py --dry-run`, drafts `research/drafts/R-219/approved/`): validator 0 errors, 9 warnings (all existing, none new). Builder: `research/drafts/R-219/build_r219.py`; main drafts in `research/drafts/R-219/` and `approved/` (identical).

## Changes
| File | Rows | Notes |
|------|------|-------|
| MECHANISM | MEC-0225 RO to Exchequer scheme (live); MEC-0226 Climate Change Agreements (live, uk); MEC-0227 EII exemption for CfD, RO, FiT and CM (live); MEC-0228 Network Charging Compensation scheme (live); MEC-0229 British Industrial Competitiveness Scheme (planned) | class `relief_scheme`, all `proposed`, status_as_of 2026-12-16 |
| DESCRIPTION | 5 | own-word summaries |
| SCHEME_INFO | 5 | legal basis, allocation method, agreement length, eligibility summary |
| CHARGE_INFO edits | MEC-0127, 0131, 0132 `exemptions_summary` (blank to text) | points at the relief schemes; MEC-0129 already named the EII exemption |
| ELIGIBILITY | ELG-001220..001226 | beneficiaries (demand, suppliers) and the NCC levy charged party |
| MECHANISM_ORG_ROLE | MOR-001390..001400 | DESNZ, Ofgem, Environment Agency, DBT, Elexon |
| MILESTONE | MIL-000620..000637 | launches, rate changes, closures, BICS window and start dates; one on MEC-0131 (funding_changed 2026-04-01) |
| MECHANISM_RELATIONSHIP | REL-0520..0529 | 10 `relieves` links to the charges relieved |
| PARAMETER_VALUES | PAR-001750..001767 | 2.45 p/kWh discount and GBP 520.7m first-quarter spend; EII exemption 85% then 100%, test thresholds, GBP 168.78/MWh baseline price; NCC 60% then 90%; BICS bands, thresholds, up to GBP 40/MWh and 25% |
| ORGANISATIONS | ORG-0150 Department for Business and Trade | see Q4 |
| SOURCES | SRC-1650..1665 | 16 primary sources, reuse terms follow the recorded GOV.UK and legislation.gov.uk wording (the two PDFs state OGL v3.0 themselves) |
| CITATIONS | CIT-015500..015703 | every new value cited; 3 extra citations on PAR-000077; one `contradicts` on the EII 100% start date |
| LK_MECHANISM_CLASS | `relief_scheme` (scheme info only) | SRC-0042 |
| LK_CATEGORY | `industry_support` | |
| LK_RELATIONSHIP_TYPE | `relieves` | |
| LK_PARTICIPATION_ROLE | `beneficiary` | |
| LK_PARAMETER | volumetric_discount, exemption_level, compensation_rate, trade_intensity_threshold, electricity_intensity_threshold, max_saving | market-side names |

Key facts:
- **RO to Exchequer:** government pays 75% of domestic RO costs from 1 April 2026 to 31 March 2029 by monthly grant to suppliers that signed a deed with DESNZ (direction under s22(1)(b)(iv) Energy Prices Act 2022); 2026-27 discount 2.45 p/kWh; GBP 520.7m spent in 1 April to 30 June 2026.
- **CCA:** new six-year scheme from 1 January 2026, target periods to 2030, administered to 31 March 2033 by the Environment Agency; CCL discount values already held on MEC-0135.
- **EII exemption:** up to 100% of CfD, RO, FiT and CM indirect costs from 1 April 2024 (up to 85% before); certificate normally lasts to 30 June the next year.
- **NCC:** 60% from April 2024, 90% from 1 April 2026 (not backdated) on BSUoS, DUoS and TNUoS paid; Elexon administers; funded by the EII Support Levy on GB suppliers.
- **BICS:** RO and FiT exemption from April 2027, CM from October 2027, five-year eligibility, 33 MWh a year minimum; year-one applications closed 14 December 2026; planned, with the legislation not confirmed as made.

## Questions for the human (each with a recommendation)
1. **New class `relief_scheme`.** The five rows relieve consumers of a charge rather than charge or allocate anything; no existing class fits (`policy_levy` is a charge on suppliers). Recommend accepting it, with scheme info and no charge info.
2. **New codes** `relieves` (relationship), `beneficiary` (participation role) and category `industry_support`. Recommend accepting; the human-decided links list had no type for relief.
3. **RO to Exchequer as its own row.** It relieves MEC-0131 and carries the grant mechanics, while PAR-000077 (75%) stays on MEC-0131. Recommend keeping both, with no duplicate 75% value.
4. **Department name.** The EII guidance (May 2026) and the BICS consultation response (July 2026) say Department for Business and Trade; GOV.UK pages from August to December 2026 show the publisher as the Department for Business, Innovation, Science and Trade. ORG-0150 uses the DBT name with a note and no URL. Recommend keeping, and re-checking whether a rename occurred (R-237).
5. **BICS status `planned`.** Applications have closed and exemptions start in April 2027, but the amending legislation was not confirmed as made in the sources read. Recommend `planned` until it is.
6. **Dates in conflict.** EII 100% start: GOV.UK page says 3 April 2024, the DESNZ RO page and the Supercharger release say 1 April 2024 (draft uses 1 April, with a `contradicts` citation). BICS year-one window: July 2026 response says identification to 8 January 2027, December 2026 guidance says applications close 14 December (draft uses 14 December). Recommend accepting.
7. **Exemption bands for BICS** stored as three `exemption_level` rows with the band in `qualifier`; the SAU report words the 25% boundary differently from the guidance. Recommend keeping the guidance wording.
8. **EII Support Levy** is described in the NCC row but has no row or rate; the levy rate was not found. Recommend a later row (R-236).

## Confidence and caveats
- BICS guidance page read to its first 100,000 characters (the rest had no relevant detail); the funding policy PDF, technical annex and data tables were not opened, so no Exchequer provision figures are stored. The Exchequer cost by year for the RO scheme (reported in a search summary) was not read from a page and is not stored.
- EII certificate guidance and the BICS response were read from PDFs by text extraction. SI 2024/409 was read from its contents page only: powers and commencement not seen; the 2026 amending regulations were not read.
- CCA discount rates for gas and other fuels, the 70% rule detail and the CCA sector list were not stored.
- CCA legal basis cites Finance Act 2000 Schedule 6 paragraph 52A onwards as named in the guidance; the Schedule 6 paragraph for the discount itself was not read.
- The ECO cost reductions in the RO to Exchequer guidance (0.31 p/kWh gas, 0.89 p/kWh electricity) are not stored (R-238).
- NCC and BSUoS/DUoS links, and the CM exemption relationship to the CM settlement levy, are not drafted (REL ID range used up; R-236).

## Applied
Not yet applied.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r219`, backup `research/backups/2026-12-16-pre-r219/`); all questions decided by the main session as recommended (autonomous build mode).
