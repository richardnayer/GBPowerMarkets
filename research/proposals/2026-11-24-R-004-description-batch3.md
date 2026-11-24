# R-004 batch 3: DESCRIPTION summaries for NESO constraint, voltage, stability, restoration and trading services (MEC-0019..0028)
**Backlog item:** R-004 (batch 3)
**Status:** pending review
**Date:** 2026-11-24

## Summary
Of MEC-0019..0028, MEC-0018 already has a row (batch 2). This batch drafts 8 `proposed` DESCRIPTION rows: MEC-0019, 0020, 0021, 0022, 0023, 0025, 0027, 0028. Two are held back: **MEC-0024** (name does not match any NESO page; see 1) and **MEC-0026 Bids & Offers** (belongs to batch 4 with the Balancing Mechanism). Also 3 SOURCES, 14 CITATIONS and 2 MILESTONE rows. `CSV/` is not changed.

Drafts: `research/drafts/R-004/batch3/` (`DESCRIPTION.csv`, `SOURCES.csv`, `CITATIONS.csv`, `MILESTONE.csv`, generator `build_batch3.py`).

Test: `python scripts/apply_research.py --item R-004 --tag r004-b3 --proposal research/proposals/2026-11-24-R-004-description-batch3.md --drafts research/drafts/R-004/batch3 --dry-run` gives DRY RUN OK (all PASS; validator 0 errors, 10 warnings; changes: SOURCES +3, CITATIONS +14, DESCRIPTION +8, MILESTONE +2, CHANGE_LOG +27).

IDs used: SRC-0190..0192, CIT-000930..000943, MIL-000025..000026. Next free: SRC-0193, CIT-000944, MIL-000027.

## Changes

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0019 LCM | summary_paragraph | no row | B6 flexibility market; trials 2023, live Dec 2023; BM price comparison; extended to Jan 2027; DFS replaces it from 7 Oct 2026 (future tense) | SRC-0036, SRC-0160 |
| DESCRIPTION | MEC-0020 DFC | summary_paragraph | no row | planned, in design; webinars 23 Jun and 20 Oct 2026; not a formal procurement | SRC-0166 |
| DESCRIPTION | MEC-0021 | summary_paragraph | no row | proposed D-1 voltage market, not implemented, revisit 2027 at the earliest | SRC-0161, SRC-0162 |
| DESCRIPTION | MEC-0022 | summary_paragraph | no row | inertia in GVA.s; rounds 1 and 2 awards; round 3 at tender | SRC-0163, SRC-0165 |
| DESCRIPTION | MEC-0023 | summary_paragraph | no row | first Y-4 tender for 2029; simultaneous procurement; award planned | SRC-0164 |
| DESCRIPTION | MEC-0025 | summary_paragraph | no row | the NESO/SPEN/TNEI project Jan 2019 to Oct 2023, written in the past tense | SRC-0191, SRC-0190 |
| DESCRIPTION | MEC-0027 | summary_paragraph | no row | NESO pre-BM bilateral trading, GTMA, Schedules 7A and 8 | SRC-0192 |
| DESCRIPTION | MEC-0028 | summary_paragraph | no row | DFS history and the 9 Apr 2026 and 7 Oct 2026 changes | SRC-0160 |
| MILESTONE | MIL-000025 | new row | none | MEC-0019 `launched` 2023-12 (month), actual | SRC-0036 |
| MILESTONE | MIL-000026 | new row | none | MEC-0025 `launched` 2019-01 (month), actual (project start) | SRC-0191 |
| SOURCES | SRC-0190..0192 | new rows | none | NESO pages: Restoration Services, Distributed ReStart, Trading; terms as SRC-0032 | URLs in SOURCES.csv |
| CITATIONS | CIT-000930..000943 | new rows | none | 12 `description`, 2 `milestone` | as above |

SRC-0036 and SRC-0034 were fetched again (NESO pages); no new rows for them. SRC-0036 is the LCM page; SRC-0160..0166 are reused.

## Contradictions and gaps in existing data (not changed)
1. **MEC-0024 "Electricity System Restoration Events" (ESRE) has no matching source.** NESO's ESRS page (SRC-0034) and Restoration Services page (SRC-0190) do not use that name or describe events. The mechanism's operator role cites SRC-0034 (the Standard, which sets a target and does not itself buy anything). The record may be mislabelled: the procurable thing is NESO's **Restoration Services** (formerly Black Start; regional tenders, nationwide wind tender results published 27 March 2024 with service from December 2026 or December 2028, availability payment per settlement period). No summary drafted. Human question: what does ESRE mean, and should it be renamed or merged with a Restoration Services family?
2. **MEC-0025 Distributed ReStart `status = live`.** SRC-0191 says it was a project that ran January 2019 to October 2023, not a service. Status should probably be `closed`/not a market (R-006 batch 2), or the row should be replaced by the restoration tender services. The summary is written about the project.
3. **MEC-0019 LCM** `status = live` is kept (R-006 decision). The summary says DFS will replace it from 7 October 2026, in the future tense. The date has passed (today 2026-11-24), and a fetched NESO page (SRC-0036) still states it in the future tense. Validator X25 on MIL-000007 (planned date in the past) still warns.
4. **MEC-0028 DFS category `energy`, class `so_ancillary_service`.** NESO's balancing-services page lists DFS as a system management service for peak demand and, from 7 October 2026, for constraints; no change proposed.
5. **MEC-0027 Trading** has `category = energy`. SRC-0192 shows NESO trades "before the Balancing Mechanism" to manage balancing and constraints; it is NESO's own trading, not a market open to all, so class and status may need a note (R-006). `direction` is blank for MEC-0019..0028. The Trading page does not state a direction.
6. **MEC-0020 DFC** `status = planned` agrees with SRC-0166 (design in progress, no go-live date). SRC-0166 does not say how DfC is procured or who may take part; MARKET_INFO, ELIGIBILITY are not supported yet.
7. **MEC-0022 Y-1 round 2:** SRC-0163 (via fetch) says round 2 sought 15 GVA.s but awarded 7.3 GVA.s; I used only the awarded figure. The 7.3 GVA.s award is also in MIL-000010.
8. **MEC-0023 Y-4:** the page lists ITT documents dated 2026 (Instructions to Tenderers 28 May 2026) next to the 2025 ITT launch notice; the summary uses only the launch notice. The page does not give contract length or the number of providers.
9. Reactive power Y-4 (voltage) market has no MECHANISM row of its own (the long-term 2029 tender covers stability, voltage and restoration together). Candidate for a new mechanism or a note, for the human.

## Confidence and caveats
- All pages are NESO web pages without their own date; `accessed_date` is 2026-11-24. They were read through a page summariser, so exact numbers (0.1 MW threshold, 9 April 2026, 27 November 2024, 4 November 2022 Ofgem approval, 10.3 of 11.7 million GBP) were taken from that rendering; the 2026-dated figures should be checked at review. The DFS "Ofgem approval 4 November 2022" is on the DFS page.
- The MEC-0020 purpose clause ("aimed at reducing the cost of thermal constraints") is read from the page wording on assessing DfC value; its citation is `medium`.
- The restoration summary (MEC-0025) draws on one project page and one services page; the Redhouse battery trial (June 2023) appeared only in search snippets and is not used.

## Follow-up
- Resolve MEC-0024 (see 1) before drafting its summary; also decide MEC-0025's status.
- Read the Y-1 and Y-4 service terms for contract length, payment and eligibility; read the LCM service page (Piclo) for pricing and size.
- Add `replaces` relationship DFS to LCM is already REL-0043; add MEC-0023 `part_of` links if the human wants a stability market family.

## Applied

Approved 2026-11-24 with one wording change: the MEC-0019 summary says NESO "has announced that the Demand Flexibility Service is to replace it from 7 October 2026". MEC-0024 held for R-076. Applied with `scripts/apply_research.py` from `research/drafts/R-004/batch3/approved/` (backup `research/backups/2026-11-24-pre-r004-b3/`, CHANGE_LOG +27).
