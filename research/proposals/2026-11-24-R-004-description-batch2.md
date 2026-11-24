# R-004 batch 2: DESCRIPTION summaries for the NESO reserve services (MEC-0014..0018)
**Backlog item:** R-004 (batch 2)
**Status:** pending review
**Date:** 2026-11-24

## Summary
`DESCRIPTION.csv` has no row for MEC-0014..0018 (MEC-0010..0013 already have rows and are skipped). This batch adds 5 `proposed` rows with own-words summaries, 4 new SOURCES rows, 7 CITATIONS rows (5 for the summaries, 2 for milestones) and 2 MILESTONE rows. Nothing in `CSV/` is changed.

Drafts: `research/drafts/R-004/batch2/` (`DESCRIPTION.csv`, `SOURCES.csv`, `CITATIONS.csv`, `MILESTONE.csv`, generator and scratch test `build_batch2.py`).

Test: applied to `build/scratch_r004_b2/`; `python scripts/validate.py --package build/scratch_r004_b2/datapackage.json` gives 0 errors, 8 warnings (same as `CSV/`); `build_sqlite.py --csv-dir build/scratch_r004_b2` builds (73 tables, 24 views). Next free IDs after this batch: SRC-0151, CIT-000814, MIL-000005.

## Changes

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0014 PBR | summary_paragraph | no row | headroom bought firm at day ahead before the day-ahead energy market; availability price, one clearing price per window; utilisation via BOA; BM Unit, 1 MW | SRC-0147 |
| DESCRIPTION | MEC-0015 NBR | summary_paragraph | no row | as above for footroom | SRC-0147 |
| DESCRIPTION | MEC-0016 STOR | summary_paragraph | no row | 3 MW, 20 min response, 2 h; daily pay-as-clear one-day contracts from 1 Apr 2021; last auction 30 Mar 2026; Slow Reserve replaces it | SRC-0148 |
| DESCRIPTION | MEC-0017 OFR | summary_paragraph | no row | within-day; 25 MW, 2 min, >25 MW/min, 15 min; availability GBP/h plus utilisation GBP/MWh; ceases 17 Apr 2026; Quick Reserve replaces it | SRC-0149 |
| DESCRIPTION | MEC-0018 MW Dispatch | summary_paragraph | no row | DER-based transmission constraint management service; NGED and UKPN programmes; alongside the BM; Single Market Platform | SRC-0150 |
| MILESTONE | MIL-000003 | new row | none | MEC-0016, `auction_held`, 2026-03-30, day, actual: last STOR auction | SRC-0148 |
| MILESTONE | MIL-000004 | new row | none | MEC-0017, `closed`, 2026-04-17, day, actual: OFR scheduled to cease at 23:00 | SRC-0149 |
| SOURCES | SRC-0147..SRC-0150 | new rows | none | NESO web pages (Balancing Reserve, STOR, Fast reserve, Megawatt Dispatch), `reuse_terms` as SRC-0032, accessed 2026-11-24 | URLs in SOURCES.csv |
| CITATIONS | CIT-000807..000813 | new rows | none | table `description` (5) and `milestone` (2) | as above |

All sources are NESO web pages; their terms reserve IP, so the summaries are paraphrased.

## Contradictions and gaps in existing data (not changed)
1. **MEC-0016 STOR `status = live`.** SRC-0148 says NESO has stopped buying STOR (last auction 30 March 2026, Slow Reserve replaces it). Status should be `closed` or similar (R-006 batch 2). A `replaces` link from Slow Reserve to STOR could go in MECHANISM_RELATIONSHIP (check Slow Reserve's mechanism ID first).
2. **MEC-0017 OFR `status = live`.** SRC-0149 says OFR ceases at 23:00 on 17 April 2026; Quick Reserve (MEC-0010..0013) replaces it. By today (2026-11-24) the date has passed, so status should be closed, though the page states the schedule rather than reporting the closure (hence the milestone note). Relationship `replaces` from Quick Reserve to OFR is a candidate. A secondary search snippet (Ofgem) said NESO had earlier planned to retire OFR in December 2025; the NESO page confirms the extension.
3. **MEC-0018 MW Dispatch status is blank.** SRC-0150 does not say whether the service is live. It lists documents up to 12 June 2026, so it is being developed or run, but a go-live date is not stated. Left blank in the summary ("being developed").
4. **MEC-0018 direction = down** is not confirmed on the page fetched (it states no direction). A search snippet quoting NESO guidance describes curtailment (pay-as-bid for the curtailment period, five GSPs in UKPN's SPN area, no simultaneous BM participation), but the underlying document (neso.energy/document/347051) was not text-readable here. Held back from the summary; a follow-up should read the MW Dispatch Service Terms or guidance.
5. **MEC-0018 category/class:** the page sits under "system security services" on NESO's site while MECHANISM has `category = thermal_constraint`. Not necessarily wrong (it manages transmission constraints); noted for R-006 batch 3 / R-004 batch 3 overlap.
6. **MEC-0016 STOR direction is blank** in MECHANISM; the service is upward (extra power or demand cut). Fill from the STOR page (not done: not part of this item).
7. **MEC-0014/0015 MARKET_INFO, TECHNICAL:** no rows exist. The BR page gives eligibility rules (e.g. positive BR needs (MEL - PN) or (SIL - PN) at least the contracted capacity) and says contract length and windows are in the Service Terms and Procurement Rules, which were not read. No start date for Balancing Reserve on the page; a launch milestone is left for a follow-up.
8. MECHANISM_ORG_ROLE operator rows cite SRC-0032/0031 for MEC-0014..0018; they are fine (NESO operates all of them).

## Confidence and caveats
- The Balancing Reserve page was read twice on 2026-11-24; it lists Procurement Rules v3 effective 31 March 2026 and Service Terms v2 (14 Oct 2025). A combined Reserve and Dynamic Response Article 18 consultation (closing 8 January 2027) mentions locational procurement; not used in summaries.
- No NESO page shows its own date, so SOURCES `version_or_date` is blank and `accessed_date` is 2026-11-24.
- A web search summary gave an OFR/STOR "240 minutes" availability figure from an older STOR overview; it conflicts with the current page (20 minute response) and was not used.
- The STOR and OFR milestone dates rest on a single NESO page each (CITATIONS `high` because it is the operator's own statement).

## Follow-up
- R-006 batch 2: STOR and OFR statuses (see 1 and 2); MEC-0018 status.
- Read the Reserve Service Terms and Procurement Rules (Balancing Reserve) for contract length, service windows, gate closure and a start date; read the MW Dispatch Service Terms for direction, size and payment.
- Add `replaces` relationships (Slow Reserve to STOR, Quick Reserve to OFR) once the family IDs are checked.

## Applied

Approved by the human on 2026-11-24 with two changes: the OFR closure milestone (MIL-000004) is `planned`, not `actual`, and the MEC-0017 summary is in the present tense, until a source confirms the closure. Applied with `scripts/apply_research.py` from `research/drafts/R-004/batch2/approved/` (backup `research/backups/2026-11-24-pre-r004-b2/`, CHANGE_LOG +18). STOR goes to `closed` in R-006 batch 2.
