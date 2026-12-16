# Sub-markets, contract lengths, values and follow-ups for the NESO stability (Y-1, Y-4), Demand for Constraints and restoration tenders
**Backlog item:** R-134 and R-135 (run together)
**Status:** pending review
**Date:** 2026-12-16

## Summary
The four NESO tender markets (MEC-0020 Demand for Constraints, MEC-0022 Y-1 stability, MEC-0023 Y-4 stability, MEC-0024 restoration) had no sub-market rows, so contract lengths and delivery periods were only in notes. This run reads the tender documents (ITT instructions, results tables and letters, the 20 October 2026 DfC slides) and drafts 12 `SUB_MARKET` rows with contract lengths and delivery dates, 32 dated values, 13 milestones, 2 delivery windows, 1 relationship and the R-135 follow-ups. Drafts are in `research/drafts/R-134/approved/` (builder `build_r134.py`); `optional/` holds the source-duplicate clean-up. `CSV/` is untouched.

Dry run: `python scripts/apply_research.py --item R-134 --tag r134 --proposal research/proposals/2026-12-16-R-134-nesostability-dfc-restoration-sub-markets.md --drafts research/drafts/R-134/approved --dry-run` gives **validator 0 errors, 9 warnings, none new** (all existing). The optional folder dry-run is also clean (0 errors). Nothing was written to `CSV/` or `CHANGE_LOG.csv`. The slide image of DfC slide 15 was read (the table the backlog item said was lost in text extraction).

| Count | Value |
|---|---|
| New SUB_MARKET rows | 12 (SUB-001100..001111): Y-1 rounds 1 to 4; Long-term 2029 (Y-4) tender; DfC tender; Northern, South East, South West and Midlands (2024) and nationwide wind restoration tenders; two earlier restoration events (Northern 2020 event, SW and Midlands 2019 event) |
| PARAMETER_VALUES | 32 (PAR-001700..001731) |
| MILESTONE | 13 (MIL-000600..000612) |
| DELIVERY_WINDOW | 2 (DWN-000700..000701) |
| MECHANISM_RELATIONSHIP | 1 (REL-0510) |
| New sources | 13 (SRC-1600..1612; all NESO primary documents) |
| New citations | 132 (CIT-015000..015131) |
| Edits | MECHANISM 4 cells, DESCRIPTION 3 summaries, TECHNICAL 2 cells, SOURCES 4 cells |
| New codes (data) | LK_UNIT `gva_s`; LK_MILESTONE_TYPE `compliance_deadline`; LK_MECHANISM_CLASS `innovation_project`; 8 LK_PARAMETER codes |

All new and edited rows become `proposed`. No mechanism, ELIGIBILITY, ORDER_TYPES, organisation or role rows were needed (the ID ranges for those were not used).

## Contract lengths and delivery dates (the R-134 core)
| Sub-market | Contract length | Delivery | Source |
|---|---|---|---|
| Y-1 Round 1 (2025/26) | P1Y | 1 Oct 2025 to 30 Sep 2026 (ended) | Round 1 ITT p.6, p.8 |
| Y-1 Round 2 (2026/27) | P1Y | 1 Oct 2026 to 30 Sep 2027 (running) | Round 2 ITT p.6 |
| Y-1 Round 3 (2027/28) | P1Y to P2Y offered; all awards one-year | 1 Oct 2027 to 30 Sep 2028 | Round 3 ITT p.7-8; results FAQ p.2; results table (start date 1 Oct 2027) |
| Y-1 Round 4 (2028/29) | P1Y to P2Y proposed (consultation) | from 1 Oct 2028; end blank (30 Sep 2029 or 2030 depending on award) | Round 4 EOI instructions p.8 |
| Long-term 2029 (Y-4) | max P11Y; no minimum stored | 1 Apr 2029 to 31 Mar 2040 (V5) | ITT V5 p.6; table p.8 still says 2039 |
| DfC tender | max P10Y | must end by Dec 2037 (stored 2037-12-31); start "as early as 2028", not stored | slides p.23, p.7 |
| Northern restoration tender (2022 launch) | P5Y | from 1 Nov 2025 | ITT Part 2 p.1 |
| South East restoration tender | P5Y | from 1 Jul 2025, until July 2030 (end month only, not stored) | ITT Part 2 p.1-2 |
| South West and Midlands 2024 | P5Y | from August 2027, expiry July 2032 (months only, not stored) | ITT Part 2 p.1, p.9 |
| Nationwide wind tender | P5Y to P6Y6M; no award | start Dec 2026 or Dec 2028 | ITT Part 2 p.1; results letter |
| Northern region 2020 event | P3Y | 1 Apr 2022 to 31 Mar 2025 | results letter 4 May 2021 |
| South West and Midlands 2019 event | P5Y | 1 Jul 2022 to 30 Jun 2027 | results letter 9 Nov 2020 |

Sub-market type is `allocation_round` for all twelve (a numbered round or event with its own results), `procurement_frequency` is `annual` for the Y-1 rounds and `ad_hoc` for the others, and the Y-1 lead time is `P1Y` ("award about one year before the delivery year", Round 3 ITT p.7).

## Corrections and findings worth knowing
- **Y-1 Round 3 awards were all one-year contracts** even though two-year prices were invited (results FAQ p.2). So Round 3's delivery end is 30 September 2028. The stored contract range is the range offered.
- **Y-4 end date is internally inconsistent in ITT V5.** Section 2 (p.6) says the initial contract runs to 31 March 2040 ("an extension from the initial end date of March 2039") but the summary table on p.8 and the later-start paragraph still say 31 March 2039. I stored 2040 (the explicit V5 clarification) and kept the 2039 text as a `contradicts` citation at medium confidence. The tender deadline moved from 1 May 2026 (V4) to 1 June 2026 (V5); contract award is planned for July 2027 (V5 timeline), and the page still shows the award as planned on 16 December 2026 (R-135 Y-4 follow-up: unchanged, still planned).
- **Nationwide wind tender: no award.** NESO's letter of 27 March 2024 says no contract was awarded. The stored MEC-0024 summary said the wind tender had service starts in December 2026 or 2028, which read as if contracts existed. The new summary says it closed without an award.
- **Restoration outcomes for the 2022-launch tenders (Northern, South East) and the 2024 South West and Midlands tender are not published** on the page (a later NESO FOI reply says the typical contract is five years and that 27 generators were contracted at 11 December 2025). Their sub-market status is left blank.
- **DfC slide 15 table (read from the image):** notice 2 minutes or less for non-zero FPN units, 15 minutes or less for zero FPN units (NDZ); time to full delivery 30 minutes (struck through 10); activation period at least 1 minute (non-zero FPN) or a minimum non-zero time of 0 to 8 hours (zero FPN); recovery period at most 1 minute or a minimum zero time of 0 to 4 hours; minimum contract size 1 MW, or for zero FPN units a stable import limit between -25 MW and 0 MW; all units BM registered and dispatched by Bid-Offer Acceptance. These are design proposals in a webinar, stored as `proposed` values. The 1,800 second time to full delivery goes in `TECHNICAL.max_time_to_full_delivery_s`; the rest, which differ by FPN class, go to PARAMETER_VALUES with the class in `qualifier` (existing codes `min_activation_period`, `recovery_period` plus the new codes below). DfC volumes: up to 150 MW in 2028 and up to 300 MW thereafter.
- **Y-1 Round 1 to 3 results**: capacity procured (GVA.s), estimated contract value, contracts and providers, and the Round 3 consumer benefit (up to 112.6 million GBP) are stored as dated values scoped to each round. Round 4 target 15 GVA.s is `proposed`.
- **Y-1 Round 4 outcome (R-135):** still at expression-of-interest stage on 16 December 2026 (consultation feedback 15 January 2027, EOI deadline 29 January 2027, ITT week commencing 14 February 2027, ITT deadline 26 May 2027, award October 2027, all indicative). The MEC-0022 summary was refreshed in R-076; the draft edit updates it again for the one/two-year contract outcome of Round 3 and the Round 4 options.
- **ESR Standard compliance date (R-135):** NESO's Restoration Standard page and an FOI reply say the standard must be met by 31 December 2026. Stored as a planned milestone of type `compliance_deadline` (new code) on MEC-0024.

## Drafts by file (all in `research/drafts/R-134/approved/`)
- **SOURCES** (13): Y-1 Round 1 and 2 ITT instructions; Round 3 results table and results FAQ; Round 4 EOI instructions (V2, 11 December 2026); the wind tender results letter; Northern, South East, wind and South West and Midlands 2024 ITT Part 2 invitations (each is a zip of documents; the invitation PDF inside was read); two earlier restoration results letters (Northern 2022-25, South West and Midlands 2022-27); the FOI/25/169 reply. All publisher ORG-0001 with the NESO terms wording already used (R-019). Letters of 2020 to 2021 carry the National Grid ESO letterhead; NESO is the successor.
- **SUB_MARKET** (12), **PARAMETER_VALUES** (32), **MILESTONE** (13), **DELIVERY_WINDOW** (2), **MECHANISM_RELATIONSHIP** (1), **CITATIONS** (132).
- **Delivery windows:** only the two earlier restoration events state a daily window ("24/7 year round", 00:00 to 24:00). The current tenders, Y-1, Y-4 and DfC state delivery periods in years and availability across all settlement periods, not a daily window, so no row was drafted for them. The DfC day-ahead notice applies to the whole of the next day, 00:00 to 23:59; it is a notice, not a delivery window.
- **REL-0510** MEC-0023 `coupled_with` MEC-0024: the Long-term 2029 tender is one bundled procurement of stability, voltage and restoration services (ITT V5 p.6).
- **Edits:** MECHANISM `status_as_of` for MEC-0022/0023/0024 re-checked on 16 December 2026; MEC-0025 `mechanism_class` to `innovation_project` (new class, no subtype tables); DESCRIPTION summaries for MEC-0022, 0023, 0024 (old text quoted exactly by the builder); TECHNICAL MEC-0020 (`max_time_to_full_delivery_s` 1800 and a notes update); SOURCES SRC-0309 notes (now says the table was read from the rendered slide) and `accessed_date` for SRC-0163, 0164, 0172.
- **Optional (`optional/`):** CITATIONS_edits re-pointing three citations from the duplicate rows SRC-0191 and SRC-0190 to SRC-0171 and SRC-0172, and notes on the duplicate source rows saying to cite the retained row.

## Questions for the human (main session decides; recommendations given)
1. **Sub-market type.** All twelve use `allocation_round` ("one numbered round or event with its own results"). No `tender_round` type exists. Recommendation: keep `allocation_round`; add a `tender_round` code later only if the website needs to separate tenders from scheme allocation rounds (data change under D14, no structure change).
2. **Y-1 Round 3 contract range.** Stored P1Y to P2Y (offered) although every award was P1Y; delivery end 30 Sep 2028. Recommendation: keep, as in the note. Alternative: P1Y to P1Y once awards are the only fact stored.
3. **Y-4 end date 2040 versus 2039.** Recommendation: store 2040 (the stated V5 change) and keep the contradiction citation; re-read when NESO republishes the ITT or issues the award.
4. **MEC-0025 class `innovation_project`.** R-076 flagged `so_ancillary_service` as a poor fit. Recommendation: apply the new class (data code, definition cited to the design source SRC-0042). Alternative: leave `so_ancillary_service`; drop the MECHANISM edit and the LK_MECHANISM_CLASS row.
5. **New codes** (`gva_s`, `compliance_deadline`, eight LK_PARAMETER codes: `awarded_contract_value`, `contracts_awarded`, `providers_awarded`, `estimated_consumer_benefit`, `notice_period`, `min_contract_size`, `stable_import_limit_min`, `stable_import_limit_max`). Recommendation: apply; each is a data code with a primary source (D14, D16). The two stable import limit codes are unusual (a range split into two numbers because PARAMETER_VALUES has one value per row); a `min_value`/`max_value` structure would be neater (not proposed here).
6. **Duplicate source rows (SRC-0171/0191, SRC-0172/0190).** `merge_record` does not fit: SOURCES has no `record_status` or merge pointer, and SRC-0171 and SRC-0191 have different URLs (the page is reachable at `/future-energy/projects/distributed-restart` and `/about/our-projects/distributed-restart`; text agreed in R-076). A merge would need a structure change (R-232 suggested: `record_status` and `merged_into_source_id` on SOURCES). Recommendation: apply the optional folder (re-point the three live citations and label the duplicates); leave the two rows and MIL-000026 (deprecated, still cites SRC-0191) until R-232 decides. Alternative: do nothing.
7. **Restoration tender status blanks.** Northern (2022), South East and SW and Midlands (2024) are left blank because the page lists no outcomes. Recommendation: leave blank; R-233 will look for outcomes.
8. **DfC `procurement initiated October 2026` milestone** was dropped because the date has passed and no source says it happened; the later DfC dates are `planned`.

## Not stored / left for follow-up
- Y-1 Round 1 to 3 per-solution details (providers, technologies) from the results tables; the page only needs the totals.
- Round 1 and 2 results spreadsheets (documents 347836 and 377596) were downloaded but only the Round 3 table was read in detail.
- Restoration tender contract terms: only contract length and dates were taken; the ESR Standard timeline detail is in the page.
- Tender platforms (Ariba earlier rounds, Ivalua from Round 4): new platform and organisation codes needed; see R-235.
- Y-4 later-start backstop (31 March 2032) is in the sub-market note, not as a value.

## New backlog items suggested
- R-232: structure proposal, `record_status` and `merged_into_source_id` for SOURCES (duplicate source merges SRC-0171/0191, SRC-0172/0190), then run the merge.
- R-233: restoration tender outcomes (Northern 2022, South East, SW and Midlands 2024) and the Restoration Services market RFI (June 2026).
- R-234: re-check Y-1 Round 4 (ITT February 2027, award October 2027), Long-term 2029 award (July 2027 planned), DfC consultation (March 2027), after those dates.
- R-235: tender platform roles (Ariba, Ivalua) for the stability, DfC and restoration tenders, with LK_PLATFORM and organisation rows.

## Sources consulted
NESO (https://www.neso.energy, documents at /document/<id>/download): Mid-term (Y-1) Stability Market page; Long-term 2029 Tender page; Restoration Services page; Electricity System Restoration Standard page; documents 299646, 355656, 390696, 390686, 390711, 390716, 390756 (Y-1 rounds 1 to 4); 365156, 365171 (Long-term 2029); 388931 (DfC slides, slide 15 read from a rendered image); 315541, 191171, 179711 (restoration results letters); 285631, 280516, 285626, 322536 (restoration ITT Part 2 zips); 375156 (FOI/25/169). Documents read with `pdftotext -layout`; zip packages unzipped to read the invitation PDFs. Nothing was in `research/manual_sources/` for these.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r134`, backup `research/backups/2026-12-16-pre-r134/`); all questions decided by the main session as recommended (autonomous build mode).
