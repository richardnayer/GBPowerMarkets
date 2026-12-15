# DSO details for SP Energy Networks North West (MEC-0094..0103)
**Backlog item:** R-071 (includes the old R-011)
**Status:** pending review
**Date:** 2026-12-15

## Summary
Cited and extended the six live SP Electricity North West (SP ENW, formerly Electricity North West) family rows (MEC-0094 OU-15, 0096 OU-2, 0098 PR, 0100 SU, 0102 VA OU-15, 0103 VA OU-2; the four others are deprecated and untouched). The April 2026 Procurement Statement (SRC-0014) was read in full (31 pages, from the Ofgem ZIP copy, because the ENWL URL in SRC-0014 resets the connection; the page numbers match those already cited). Three more SP ENW documents were found and read, and they hold most of the new content: the May 2026 Procurement Report (SRC-0700), Appendix 2 Technical Specification of the 2026 monthly tenders (SRC-0701; the product parameter table and Table 3-2 were checked as page images) and the January 2026 process-steps note (SRC-0702). The statement itself states no payment structure, grace factor or dispatch method (the lead in the backlog); Appendix 2 and the process note do. `CSV/` is untouched. Drafts: `research/drafts/R-071/` (builder `build_r071.py`; options in `optional/<option>/`, each applied on top of the main drafts). Nothing was needed from `research/manual_sources/` (checked first; it holds no SP ENW file).

Dry run (own scratch folder `build/scratch_r071`, so `build/scratch_apply` was not touched; same code as `scripts/apply_research.py`): **validator 0 errors, 12 warnings (all existing, none new)**. Each option was dry-run on top of the main drafts: 0 errors (`direction_keep_both` adds 1 warning; `summer_2026_round_milestones` adds 12 "planned date has passed" warnings, which is why it is an option).

| New or changed | Count |
|---|---|
| SOURCES | 3 (SRC-0700, SRC-0701, SRC-0702) |
| CITATIONS | 281 (CIT-006000..006292, with 12 unused numbers; options CIT-006450..006481) |
| MECHANISM edits | 12 (`direction` both to up and `status_as_of`, on 6 families) |
| SUB_MARKET edits | 40 (name, frequency, status_as_of, notes on 10 rows) |
| MARKET_INFO edits | 22 |
| TECHNICAL edits | 24 |
| ELIGIBILITY | 18 (ELG-000500..517) |
| PARAMETER_VALUES | 47 (PAR-000700..746) |
| MILESTONE | 4 (MIL-000220..223) |
| New lookup codes | LK_PARAMETER `availability_grace_factor`, `energy_dispatched` |
| Not used | SUB_MARKET, MECHANISM_RELATIONSHIP, ORGANISATIONS, ORDER_TYPES and MECHANISM_ORG_ROLE rows (no new roles; 18 confirming citations on the existing ElectronConnect and operator roles) |

## What the sources say (and what changed)
- **R-011 (the VA OU-2 name).** Settled. The statement (p.11) says VAOU response times are "either two or fifteen minutes" and names the product Variable Availability + Operational Utilisation; FMR-PD Table 3 has VA OU-2. The family name already reads correctly; the old sub-market name (SUB-000056) lacked "Utilisation" and is renamed.
- **One tender, two response times.** SP ENW's requirement list is by product only. Operational products have a 15-minute maximum response; the provider confirms 2 or 15 minutes in technical pre-qualification, with 15 as the default, and faster declared times score higher in bid review (statement p.11; Appendix 2 PDF p.6, p.10, p.24). So OU-2 and OU-15 (and VA OU-2 and VA OU-15) are provider-declared options inside one tender, not separate tenders. The families stay (they map to FMR-PD variants), the shared figures sit on one family each and say so (Q2).
- **Two tender routes.** Long-term tenders (all four products; summer and winter from 2026/27, about four months each, requirements to 31 March 2028) and monthly tenders (PR, SU and OU only; first one in January 2026 for February delivery). VAOU is not procured monthly (statement p.10; Appendix 2 footnote, PDF p.13). The existing ten sub-markets were already one monthly and one long-term per product (R-008, bands `week_to_month` and `month_to_year`); they are renamed to say so, with `monthly` or `seasonal` frequency. VA OU-15 and VA OU-2 have only the long-term sub-market.
- **Pricing and market structure.** Pay-as-bid, with a ceiling (guide) price per zone from the ENA CEM tool, based on the annual deferral fee; bids above it are rejected (statement p.23; report p.25). SP ENW is the only buyer (`single_buyer`, medium).
- **Payment structure (the old lead).** Appendix 2 section 4 confirms utilisation-only for OU, SU and PR and availability plus utilisation for VAOU, in GBP/MW/h and GBP/MWh. The existing flags came from FMR-PD; these are extra citations, no value changes.
- **Settlement (grace factor and multiplier).** Appendix 2 Table 3-2: utilisation grace factor 5 percent (PR, SU, VAOU) and 10 percent (OU); performance multiplier 3 (PR, SU, VAOU) and 2 (OU); availability grace factor 5 percent for VAOU; no payment for over-delivery. Below the lower band limit (64 percent, or 45 percent for OU) there is no payment. Stored as PARAMETER_VALUES for the six families (reusing `utilisation_grace_factor`, `performance_multiplier`, unit `multiplier`; new code `availability_grace_factor`). Validity dates are not stated (the specification is for the 2026 monthly tenders). The Flexibility Market Rule on verification and settlement was not read (R-143).
- **Dispatch.** OU and VAOU: SP ENW instructs by API and/or email, with a DNO remote terminal unit for some OU providers and merit-order dispatch from the control room or ANM (Appendix 2 PDF p.14; process note 3.3.2). VAOU availability is refined a week ahead. PR and SU: the provider self-dispatches to the contracted schedule (process note 3.3.1; statement p.7). So `dispatcher`/`dispatch_method` are `operator`/`operator_instruction` for OU and VAOU and `self`/`self_dispatch` for PR and SU. Minimum utilisation time 30 minutes for all four (`min_continuous_delivery`, unit `minute`).
- **Minimum size and eligibility.** Directly contracted resources: 10 kW at HV and EHV, 5 kW at LV, no minimum per site inside an aggregated portfolio (statement p.22; Appendix 2 PDF p.9, p.23). `min_capacity_mw` 0.01 for OU and VAOU, 0.005 for SU and PR (lowest threshold, Q8). Eligibility: generation, storage and demand `yes` as providers for all six families (storage and generation under G59/G99 or G83/G98).
- **Direction.** Every service procured is a decrease in demand or an increase in export (statement p.22 4.3 c; Appendix 2 PDF p.10), which is `up` here; `both` was unsourced. Changed on the six families (Q3). Sub-market directions stay blank.
- **Delivery window.** OU availability window is all year, 24/7 (statement p.15): 00:00 to 24:00 on both OU families. SU, PR and VAOU windows are bespoke per requirement (generally April to October and October to March) and are not stored (R-140, R-161).
- **Volumes.** 2026/27 requirements by product (statement Table 2/4): OU 75.2, VAOU 604.44, PR 608.47 (includes SU and VAOU, not additive), SU 4.03 MW as `target_capacity` (`forecast`); the total ceiling-price sums are in the notes, not stored as values. From the 2025/26 report: tendered and contracted MW by round (Table 1), 2025/26 delivery contracted (Table 4: OU 0.09, VAOU 0.48, PR 2.00, SU 0.06) and MWh dispatched (Table 2: OU 0.24, VAOU 6.15, PR 8,736, SU 43.20; the PR figure is the Hattersley bespoke generator turn-down, 6 MW to 4 MW). Report tables do not split OU or VAOU by response time, so each value sits on the 15-minute family (qualifier says both).
- **Monthly tender result.** February and March 2026: 152.42 and 127.7 MW requirements, two bids (rejected as uneconomical), nothing contracted (report p.5, p.9). In the sub-market notes and the launch milestone.
- **Platform and roles.** ElectronConnect since March 2024; the 24-month contract was extended to March 2027 and SP ENW will re-tender platform services from then (statement p.20). No role change; confirming citations only. Piclo Max appears only as a signposting channel (p.23), not a role.

## Questions for the human (each with a recommendation)
1. **Accept the drafts as a whole?** Recommend yes; all new rows are `proposed`.
2. **Keep six families (OU-15/OU-2, VA OU-15/VA OU-2)?** The tender is one OU and one VAOU; response time is declared per provider. Recommend keep (R-008 and FMR-PD variants; market data per variant will come from the Elexon catalogue). Combined figures are on the 15-minute family. Option `requirement_on_both_response_times` repeats 75.2 and 604.44 on the 2-minute families (PAR-000747, 748) so each shows a number; risk of double counting. Recommend not applying it. A parent-product grouping is structure item R-160.
3. **Direction `both` to `up`.** Recommend accept (high confidence). Option `direction_keep_both` reverses it.
4. **Long-term sub-market bands (`month_to_year`).** Contracts from the 2025 rounds run October 2025 to March 2028, so the band does not fit them (citations `contradicts`, medium). Main drafts change nothing. Options: `blank_long_term_bands` (store only what is sourced) or `long_term_band_gt_year` (medium: shorter long-term contracts may exist). Recommend `blank_long_term_bands`. The monthly sub-markets keep `week_to_month` (consistent, not stated).
5. **Summer 2026 round milestones** (tender opens 15 June, awards 21 October; statement Figure 4, p.10 and p.22). The dates have passed and holding is unconfirmed, so as `planned` they add 12 validator warnings. Kept in `optional/summer_2026_round_milestones/` (12 rows on the long-term sub-markets, MIL-000224..235). Recommend skip unless the held dates are confirmed (R-162); the timetable is in the sub-market notes.
6. **Long-term `procurement_frequency` = `seasonal`** (summer and winter, twice a year). Recommend accept (medium); NGED's annual round used `annual`.
7. **New lookup codes** `availability_grace_factor` (cites SRC-0701) and `energy_dispatched` (cites SRC-0700). Recommend accept. Other pending DSO runs may add the same codes; a duplicate would be dropped when applying.
8. **Minimum capacity.** OU and VAOU 0.01 MW; SU 0.005; PR 0.005 (lowest of 10 kW HV/EHV and 5 kW LV; medium). Recommend accept. Alternative: leave PR blank.
9. **PR and SU dispatcher.** Unlike NGED and SPEN, where SU was left blank, SP ENW states that the provider self-dispatches, so `self`/`self_dispatch` is set. Recommend accept.
10. **Grace factors without validity dates.** Appendix 2 is for the 2026 monthly tenders but lists all four products; VAOU is not monthly. Recommend accept as drafted (dates blank, noted); confirm against the Standard Flexibility Agreement v3 in R-161.
11. **Peak Reduction tendered volumes not stored** (report Table 1; they duplicate SU and VAOU), and the PR requirement of 608.47 MW is kept with a "not additive" qualifier. Recommend accept.
12. **Aggregation level.** Option `aggregation_level` adds the code `constraint_management_zone` and sets it on the six families (medium: the specification says each site or group must be in a CMZ). Recommend accept if you want the column filled for DSO families.

## Gaps and leads (not stored)
- Appendices 1, 3 and 4 and the ITT (standard agreement, per-zone site requirements with ceiling prices and service windows, two-year half-hourly forecasts) and the Open Data Portal were not read; the per-zone requirements and the statement's substation tables (p.15-20) are not stored (R-161).
- Monthly tender calendar (publication and award dates each month) and monthly results after March 2026 (R-162).
- Contract lengths for the standard long-term contracts; the SP ENW "products and response times" guide and the full product parameter table behind the statement's link (R-161).
- Pre-fault and post-fault use are not set: the statement gives restoring supplies after an outage as the OU use case only.
- Per-substation procured MW (report p.10 onwards) and per-region MW (Cumbria 487.84, Lancashire 25.75, Greater Manchester 170.08) are not stored; `LK_ZONE` is empty and these are not product values.
- The ENWL URL in SRC-0014 resets the connection to automated clients; the document was read from the Ofgem ZIP (https://www.ofgem.gov.uk/sites/default/files/2026-06/Procurement-statements-2026-2027.zip, file "Distribution Flexibility Procurement Statement 2026_230426.pdf"). The canonical SP ENW file name should be checked on the site by a person.

## Confidence and caveats
Report and specification pages: the report cites the "n of 29" footers; Appendix 2 cites PDF pages (document page plus 1). The Appendix 2 product table and Table 3-2 were read as page images because the text extraction was scrambled. Reuse terms for SP ENW documents are not checked (R-019 wording). New structure suggestions (not done): R-160.

## Applied
Not applied (pending review).

## Applied
Applied 2026-12-15 (tag `r071`; backup `research/backups/2026-12-15-pre-r071/`) from `research/drafts/R-071/approved/` (main drafts plus `optional/blank_long_term_bands`). Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`. Validator 0 errors, 12 warnings.
