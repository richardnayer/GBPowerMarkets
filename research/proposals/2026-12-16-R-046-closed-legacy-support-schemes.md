# Closed and legacy support schemes (FIDeR, SBR, DSBR, OHA pilot; RO and FIT histories)
**Backlog item:** R-046
**Status:** pending review
**Date:** 2026-12-16

## Summary
Drafts in `research/drafts/R-046/` (builder `build_r046.py`). Dry run with `scripts/apply_research.py --item R-046 --tag r046 --drafts research/drafts/R-046 --dry-run`: validator 0 errors, 9 warnings (3 new: X11 on MEC-0195 roles MOR-001270/001271 because DECC is a former name; X13 no operator for MEC-0195).

## Changes
| Table | Rows | Notes |
|---|---|---|
| MECHANISM | MEC-0195 FIDeR (revenue_support_scheme, live, status_as_of blank, closed to new 2014-04-23); MEC-0196 SBR and MEC-0197 DSBR (so_ancillary_service, closed); MEC-0198 OHA pilot (planned) | Capacity Market Transitional Arrangements NOT added: SUB-000352 and its prices, volumes and milestones exist from R-067 |
| DESCRIPTION, SCHEME_INFO | 4 and 2 (FIDeR, OHA); SCHEME_INFO_edits 5 cells for RO and FIT (allocation_method, eligibility_summary, FIT indexation cpi) | |
| PARAMETER_VALUES | PAR-001450..001495 (46): RO buy-out 2009-10..2023-24 and obligation 2009-10..2024-25 on MEC-0131; FIDeR strike prices (8, technology and project qualifier, 2012 prices); SBR/DSBR total_cost by winter (5); FIT year 17 mutualisation range (2, MEC-0132) | |
| MILESTONE | MIL-000500..000513: FIDeR 3, SBR 2, DSBR 2, OHA 3, RO 3 (closure to new capacity 2017-04-01, grace end 2019-03-31, planned end 2037), FIT 1 (closure 2019-04-01) | |
| MECHANISM_ORG_ROLE, ELIGIBILITY, MECHANISM_RELATIONSHIP | 8, 7, 5 | RO and FIT: generation provider and supplier charged_party rows |
| SOURCES, CITATIONS | SRC-1350..1365 (16), CIT-012500..012684 (185) | includes acronym and commodity citations for MEC-0116/0117 |
| LK_TECHNOLOGY, LK_PARAMETER | `biomass_conversion`, `total_cost` | |

Sources: see SOURCES.csv in the drafts (Ofgem decision letters for SBR/DSBR, Grant Thornton and GOV.UK for FIDeR, Ofgem OHA decisions, Ofgem RO page and FIT determination).

## Questions (recommendations)
1. Milestone type for closure to new entrants: LK_MILESTONE_TYPE says `closed` is not for this, so RO and FIT use `application_window_closed`. Recommend keep.
2. MEC-0195 status `live` with blank status_as_of: no source after October 2015 (Drax and Lynemouth contracts were awaiting State aid approval). Recommend keep until R-214.
3. FIDeR `funded_by` MEC-0127 (REL-0461) is medium confidence (inferred from transfer to LCCC). Recommend keep, or drop if you want strict sourcing.
4. SBR/DSBR `launched` milestone is the Ofgem approval month (December 2013), not first delivery. Recommend keep with the note.
5. FIT generation tariffs not stored (about 900 rows, parameter ID range exhausted): R-212.

## Confidence and caveats
SBR 2016/17 cost file is named "draft" but is the 28 April 2017 decision. SBR/DSBR BSUoS funding is stated explicitly only for tender option payments. DECC roles trigger X11 warnings; successor roles are unsourced. RO values for 2010-11 on cross-check two Ofgem pages; 2009-10 rests on one. Northern Ireland levels and pre-2009 history are in R-213.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r046`, backup `research/backups/2026-12-16-pre-r046/`); Q1-Q5 decided by the main session as recommended (autonomous build mode). One change: MOR-001270/001271 (DECC) given `valid_to` 2016-07-13, clearing two X11 warnings. Validator 0 errors, 7 warnings.
