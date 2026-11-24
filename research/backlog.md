# Research Backlog

The researcher agent works through this queue top to bottom, one item per run.
Humans can add, reorder or remove items at any time.

**Status key:** `[ ]` open · `[~]` in progress · `[?]` blocked / needs human input · `[x]` done

**Priority:** P1 (do next) · P2 · P3

**Model:** researcher runs use Sonnet by default (set in `.claude/agents/gb-markets-researcher.md`). Items tagged **(opus)** redesign the database structure and are launched on Opus. Add or remove the tag to change this.

---

## Open

- [ ] **P1 · R-058 · Apply R-001 Phase 4,** per R-056, after main-session review. _Spec: proposal section 5. Expected result: 59 resources, 32 relationships, `jurisdiction` on all 112 mechanisms, and 177 CHANGE_LOG rows._
- [ ] **P1 · R-059 · After the restructure.**
  - Update the SQLite views (R-035), the validator and the researcher's instructions.
  - Convert the pending R-002/R-003 drafts to the new structure.
  - Re-plan the backlog for detailed research to fill the database.
  - _From R-056:_
    - Use `research/drafts/R-056/PHASE4_FACTS_FIT.csv` to place each fact, and add the lookup codes it lists.
    - _Done in R-057:_ the Phase 3 views (`v_mechanism`, `v_mechanism_all`, `v_mechanism_full`, `v_mechanism_role`, `v_sub_market` with the derived contract-length flags, `v_eligibility`, `v_parameter_values`, `v_dso_variant`, `v_citation`), the `missing_value_codes` table, and the researcher instructions for Phase 3. Still to do after R-058: `v_relationship` (both directions, using `inverse_label`), `vh_record_mechanism` for the Phase 4 tables, and the researcher instructions for the Phase 4 tables.

- [ ] **P3 · R-032 · Lookups for the remaining coded columns, and the publisher foreign key.** R-010 D5/D6.
  - Draft sourced lookups for SOURCES `source_type` and `doc_type`, and for the LK_DSO_PRODUCT_VARIANT columns `product_fit`, `payment_structure`, `availability_refinement` and `utilisation_instruction_timing` (FMR-PD Table 3).
  - Make SOURCES `publisher` a strict foreign key: add Companies House to ORGANISATIONS (it needs a sourced `org_type`), and allow a blank publisher only for `internal` sources (SRC-0042). _R-025 added two more publishers given as names: "legislation.gov.uk (The National Archives)" (SRC-0051..0053) and "NEMO Committee" (SRC-0054, SRC-0055)._
- [ ] **P2 · R-040 · SOURCES rows for URLs cited only in notes.** Found by R-023. The NESO Trading page (MEC-0027) and the NESO Demand Flexibility Service page (MEC-0028) are named in R-009 VALUE_MAPPING notes, and the EPEX block-parameter PDF is in MARKET_INFO `Notes` for MEC-0057..0060. None is in SOURCES, and a row needs a read `accessed_date`. Read the pages, add the rows, cite them in CITATIONS, then clear the EPEX `Notes` cells. _Added by R-056: also the 2 NESO URLs in DESCRIPTION `Useful References` (MEC-0010..0013). They are kept as `useful_references` after Phase 3 until they are read; then drop the column. The EPEX PDF is also the real source of the 16 PARAMETER_VALUES order limits, which cite SRC-0061 for now._
- [ ] **P3 · R-041 · Phase 4 relationship rows from the R-021 notes.** Needs the Phase 4 design approved first (R-001 Change 13). Turn MARKET_INFO `Notes` "Co-optimised with Response & Reserve" (MEC-0001..0007, 0009..0011) into `co_optimised_with` rows and "Utilisation is paid via the Balancing Mechanism" (MEC-0010/0011) into `settles_via` rows, then clear those Notes (R-023 proposal, section 5). _R-056: R-058 seeds these rows: 28 co_optimised_with rows for MEC-0001..0006, 0010 and 0011, and 2 settles_via rows to MEC-0026. It clears those 8 Notes. What remains for this item: (a) re-read SRC-0039/SRC-0046 and the QR payment clauses in SRC-0049, and raise or lower the medium confidence; (b) MEC-0007/0009 after R-027._
- [ ] **P3 · R-042 · Citation coverage.** Found by R-023. (a) Cite the claims inside ORGANISATIONS `notes` that name an SRC ID. (b) Research and cite PARTICIPANTS `Suppliers` for MEC-0001..0006 against the NESO service terms (SRC-0047), replacing the SRC-0061 low-confidence citations. (c) Add a coverage report (non-blank values with no citation, by table) so `verified` can be required to be fully cited (validator X17).
- [ ] **P3 · R-035 · Extend the SQLite views as new tables arrive.** When R-023 (CITATIONS, CHANGE_LOG), R-032 (lookups for source_type, doc_type and the DSO variant columns) and Phase 4 `INSTRUMENT_INFO` land, add or update views in `scripts/build_sqlite.py` (for example a citations view per fact, and labels in `v_dso_variant`). _R-018 decisions D1-D5 were answered and applied 2026-11-23 (see the R-018 proposal), so only the view extensions remain._
- [ ] **P3 · R-024 · Instrument settlement type and clearing houses.** Moved out of R-020 (its D12): no current column uses these; they belong to Phase 4 `INSTRUMENT_INFO`.
  - Draft `LK_SETTLEMENT_TYPE`: ICE physical via ECVN (SRC-0010), EEX cash or physical fulfilment (SRC-0009), OTC physical / financial (SRC-0041 para 2.13).
  - Add a `clearing_house` role (LK_ORG_ROLE) with rows for MEC-0035..0056. Add ICE Clear Europe Limited (Companies House 06219884, read in R-020) and European Commodity Clearing AG to ORGANISATIONS, each with a source that names it as the clearing house for these contracts.
  - Revisit Direction and Dispatcher `not_applicable` for the physically delivered ICE contracts (MEC-0035..0039).
- [ ] **P3 · R-026 · SEM-GB intraday auctions (MEC-0064/0065): algorithm, objective, pricing.** R-020 found no primary source on whether the SEM-GB IDAs still clear with EUPHEMIA after GB left SDAC:
  - Nord Pool's SEM-GB article (SRC-0060) names no algorithm.
  - The EUPHEMIA description (SRC-0054) does not mention GB.
  - SEMOpx's pages and two Ofgem 2019 decisions do not mention it either.

  Read the SEMOpx intraday auction rules or market rules, or a Nord Pool/EPEX SEM-GB rulebook. Then confirm or correct `Clearing Algorithm` = `euphemia`, fill MEC-0065 `Market Objective` (cleared from `Nor`), and check the Nord Pool GB auctions' objective (MEC-0062/0063). _Human decision 2026-11-23 (R-020 D9 amended): there is no `Clearing Algorithm` column yet. EUPHEMIA is recorded in MARKET_INFO `Notes` for MEC-0064/0065. If a primary source confirms it, propose the column and `LK_CLEARING_ALGORITHM` (draft in `research/drafts/R-020/LK_CLEARING_ALGORITHM.csv`)._
- [ ] **P3 · R-027 · Verify carried-over EAC values for MEC-0007 (MFR LFSM) and MEC-0009 (Static FFR).**
  - MEC-0007's MARKET_INFO values (platform, pricing, auction type, structure, objective) look copied down from the EAC rows (R-001 data-quality list). MFR is a Grid Code requirement, not an EAC product.
  - MEC-0009: the SMP is confirmed (SRC-0050), but EAC is not. SRC-0039 does not list Static FFR, and its rules name only a "Designated Auction Platform".

  Check NESO's MFR and Static FFR pages and documents, and propose corrections to the flagged R-020 role and mapping rows.
- [ ] **P3 · R-019 · Publication readiness.** The dataset will be published, and later used for an open-source lookup website. Research and draft: a data licence (e.g. CC BY 4.0 or ODbL; the repo's MIT licence covers code only); the reuse terms of the main sources (Open Government Licence, NESO, Elexon, DNOs); a `README.md` (the current `README.me` is empty and misnamed); `CITATION.cff`; a data dictionary; versioned releases with a Zenodo DOI. Choosing the licence is the human's decision.
- [ ] **P2 · R-045 · Read the primary AR8 Allocation Framework and the AR8 timeline.** SRC-0066 (law-firm summary) is the only source for the AR8 administrative strike prices, pots and indexation. Read the Allocation Framework (6 July 2026) and Budget Notice, and the application and results dates (cfdallocationround.uk returned 403). Replace the `medium` facts in `research/drafts/R-002/PHASE4_FACTS.csv`.
- [ ] **P3 · R-046 · Closed government schemes not yet drafted.** FIDeR investment contracts (2014), Capacity Market Transitional Arrangements (2016-17), SBR/DSBR, Offshore Hybrid Asset pilot. Sources are listed in the R-002 proposal inventory but were not read.
- [ ] **P3 · R-047 · Verify R-002 details left at medium confidence.** LDES Window 1 final decision (check Ofgem after the August 2026 consultation); CM and DPA funding routes (with R-003); SEG policy owner (read the Order's preamble and the supply licence conditions); HPC contract indexation; base REGO Regulations 2003; the end of the WCfD consultation page.
- [ ] **P2 · R-004 · Fill DESCRIPTION summaries.** `DESCRIPTION.csv` summary paragraphs and references are largely blank. Draft sourced summaries, in batches of about 10 markets per run.
- [ ] **P3 · R-005 · Data-quality sweep.** Find blank cells, uncertain values (e.g. "No?"), inconsistent units and mismatched market names across files.
- [ ] **P3 · R-006 · Verify Live/Status values.** Check that each market's `Status` is current against primary sources. Start with the doubtful DSO statuses listed in R-008 Change 6. _Added by R-009: MEC-0019 LCM (NESO says the Demand Flexibility Service replaces it from 7 Oct 2026); MEC-0023 Y-4 Stability Market (NESO launched its first long-term tender in 2025, so it may not be `Planned`); MEC-0021 short-term reactive market (not mentioned on NESO's reactive power page). Record a `status_as_of` date for each._
- [ ] **P3 · R-011 · Confirm ID 103 SPENW product name.** Check whether `Variable Availability Operational + 2 mins` should read `Variable Availability Operational Utilisation + 2 mins` (and whether a 2-minute variant exists). Use SPENW tender documents: the ITT 111546 technical specification (password-protected PDF) at https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/monthly-tender/itt111546---sp-enw-flexibility-services-monthly-tenders-2026---appendix-2---technical-specification.pdf, or Service Terms v3.2. _Note from R-008 (2026-11-23): primary-source evidence already found. SP ENW's April 2026 Procurement Statement (PDF p.11) says VA+OU response times are "either two (2) or fifteen (15) minutes", and Elexon FMR-PD v4.2 defines variant `VA OU-2`. See research/proposals/2026-11-23-R-008-dso-product-taxonomy.md. This item can probably close with those citations._
- [ ] **P2 · R-014 · Elexon Flexibility Market Catalogue as a DSO source.** The catalogue (https://www.elexon.co.uk/flexibility-markets/implementation-monitoring/flexibility-market-catalogue/) lists every GB flexibility sub-market with its FMR-SMD parameters, but it is a Power BI embed that automated fetches cannot read. _Human input 2026-11-23: the DSO rows were taken from this catalogue, and it has no data-export option._ Look for another route (a downloadable version elsewhere on Elexon's site, or Elexon's sub-market registration documents). Failing that, ask the human to read the few specific entries by eye. Use it to (a) confirm NPg IDs 076, 083 and 084, (b) find the original source of the DSO rows, and (c) fill sub-market parameters (platform, contract length, instruction trigger).
- [ ] **P2 · R-015 · Fill DSO MARKET_INFO/TECHNICAL fields from FMR-PD.** Elexon FMR-PD v4.2 Table 3 gives, for each standard variant: payment structure, availability and utilisation payment units (GBP/MW/h, GBP/MWh), max response time (2 or 15 min), minimum utilisation time (30 min) and instruction timing. Draft sourced values for the 41 standard-mapped DSO rows. _R-008 approved 2026-11-23. Use the KEY_DATA `Standard Variant` codes and `LK_DSO_PRODUCT_VARIANT` (R-021)._
- [ ] **P3 · R-013 · Verify DSO `Direction` values.** All 46 DSO rows say `Up/Down`. Most DSO sub-markets are demand turn-down / generation turn-up (DTD/GTU) only. FMR-SMD and NGED split DTD/GTU from DTU/GTD (e.g. NGED `SU_HV_DTUGTD`, `SAOU_DA_DTUGTD`). Check each row against the DNO's own statement.
- [ ] **P3 · R-016 · DSO coverage gaps.** Products found in 2026/27 DNO statements but missing from the CSV: SSEN "Legacy-Secure" and the LMA Interim Payment service; NGED `SU_SPP`/`SU_SEP`, DTU variants and FlexUp; SPEN's day-ahead DTU at the B6 boundary. Decide which to add as rows (or as windows, under R-001 Question 4).
- [ ] **P2 · R-050 · UK ETS detail.** Allowance auctions (platform, reserve price GBP 28 from 2026 was only seen in search results), secondary market, regulators (EA, SEPA, NRW, DAERA, OPRED), cap, free allocation for power, surrender date. Check scope against R-002 first. _From R-003._
- [ ] **P2 · R-051 · Connection charges and DUoS rates.** Read one charging statement per DNO (SSEN's 2026/27 PDF returned an error in R-003) to confirm the six DUoS operator role rows, who pays and the zone basis; add connection charging (CUSC s14, DCUSA, Ofgem connection charging methodology) and confirm the CM supplier charge invoicing body (MEC-0146). _From R-003, D6._
- [ ] **P2 · R-052 · Rate histories for charges.** Collect dated rates for PHASE4_FACTS: TNUoS 2025/26 and earlier, BSC specified charges, FiT levelisation (Ofgem XLSX), CfD interim levy rates 2025/26 (EMRS PDF columns did not extract), CCL and RO exemptions (EII). Needs the Phase 4 design (R-056). _From R-003._
- [ ] **P3 · R-053 · Other policy costs and taxes.** Not researched in R-003: ECO/GBIS (bill funding ends 1 April 2026), Warm Home Discount, Supplier of Last Resort levy, Ofgem licence fees, DCC charges, Electricity Generator Levy, VAT on electricity, network charging compensation, Climate Change Agreements, BIC Scheme. Use primary sources (Ofgem, HMRC, GOV.UK).
- [ ] **P2 · R-054 · Read the Carbon Price Support statement.** Open the Commons written statement of 16 April 2026 (SRC-0121 in the R-003 drafts; GOV.UK and Hansard returned 403) and confirm the April 2028 removal, the rate, and the publisher of SRC-0112. Also decide whether BSC imbalance cash-out belongs here or with the market mechanisms. _From R-003, D7._
- [ ] **P3 · R-060 · NESO Open Balancing Platform as a dispatch platform.** _From R-056._ Phase 3 maps DISPATCH `BOA/OBP` (MEC-0010/0011) to `dispatch_method = operator_instruction`, and keeps "Bid-Offer Acceptance or Open Balancing Platform" in TECHNICAL `notes`. Source OBP from a NESO page, then add an `LK_PLATFORM` row (operator NESO) and `dispatch_platform` role rows. After that, clear the note.
- [ ] **P3 · R-061 · Gate-closure time zones.** _From R-056._ MARKET_INFO keeps `GMT` literally as `gate_closure_time_zone` for MEC-0059..0065. The EAC rows (MEC-0001..0011) have no time zone. Check each exchange's and NESO's rules: is the time UK local time (`Europe/London`), CET, or truly GMT? Then correct the values with citations.
- [ ] **P3 · R-062 · (opus) · Dated milestones.** _From R-056 (J8)._ Facts such as a final investment decision, a first contract signed, or a scheme's end window are kept as cited notes for now. If more appear (in R-059 or R-046), design a small `MILESTONE` table (mechanism or sub-market, milestone type, date, source).
- [ ] **P3 · R-063 · Technology vocabulary for PARAMETER_VALUES.** _From R-056._ CfD strike prices, AR8 administrative strike prices and capacity awarded are qualified by technology (offshore wind, floating offshore, onshore wind, solar, tidal). For now the qualifier is free text. Draft a sourced `LK_TECHNOLOGY` (DESNZ allocation framework technology types), and a `technology` column to replace the free-text qualifier where it applies.

## Blocked / needs human input

- [?] **P3 · R-034 · Install the pre-commit hook (human action).** The human chose not to install it yet (2026-11-23). When ready, run `git config core.hooksPath scripts/hooks` from the repository root; to undo it, run `git config --unset core.hooksPath`. Until then, run `python scripts/validate.py` before committing changes to `CSV/`.
  - If D3 is approved, also remove the KEY_DATA `Market Operator` foreign key, and add the rule "platform row org_id = LK_PLATFORM.operator_org_id".
  - Run `python scripts/validate.py` before committing.

## Done

- [x] **P1 · R-057 · Apply R-001 Phase 3,** per R-056. _Done 2026-11-24 (pending main-session review; not committed)._
  - _`scripts/apply_r057.py` (imports the build stage of `research/drafts/R-056/migrate_r056.py`) turned KEY_DATA into MECHANISM and added SUB_MARKET, ORDER_TYPES, ELIGIBILITY and PARAMETER_VALUES plus 9 lookups. It merged DISPATCH into TECHNICAL, slimmed MARKET_INFO and DESCRIPTION, and removed KEY_DATA, DISPATCH and PARTICIPANTS. Backups are in `research/backups/2026-11-24-pre-r057/`._
  - _Result: 45 resources, CHANGE_LOG 1,378 → 2,673 (CHG-001379..002673), 36 deprecated mechanisms, 81 deprecated role rows. `scripts/validate.py` (X1, X3, X10, X11, X13, X18 changed; X2 retired; X19-X24 added; mutation-tested by `scripts/test_validate_r057.py`) gives 0 errors and 8 warnings (the known X7 publisher names). `scripts/build_sqlite.py` builds on the new structure._
  - _Phase 4 (R-058) and the R-002/R-003 drafts are not applied._
- [x] **P1 · R-056 · (opus) · R-001 Phases 3 and 4: detailed design and migration spec.** _Done 2026-11-24 (pending main-session review)._
  - _Proposal: `research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md`. The spec, mapping tables, lookups, end-state `datapackage.json`, reference script and tests are in `research/drafts/R-056/`._
  - _Design: KEY_DATA becomes MECHANISM. 46 DSO rows become 25 families, plus CM (1) and EEX (3). 36 rows are deprecated with a merge pointer, and 65 SUB_MARKET rows are created. ORDER_TYPES, ELIGIBILITY and PARAMETER_VALUES are added in Phase 3. DISPATCH is merged into TECHNICAL. Phase 4 adds the subtypes, 32 relationships and `jurisdiction`._
  - _Result: 34 → 45 → 59 resources._
  - _Tests: the proposed rules give 0 errors. The unchanged validator gives 42 X18 errors (expected). SQLite loads with keys enforced. The data-loss check passes, and 13 mutation tests are all caught. 196 of the 208 R-002/R-003 facts fit._
  - _Judgement calls J1-J10. Follow-ups R-060..R-063._
- [x] **P3 · R-022 · (opus) · Contract length: band, min/max or yes/no per duration?** _Settled in R-056 (section 4)._
  - _Actual lengths are recorded as ISO 8601 `min_contract_length`/`max_contract_length` on SUB_MARKET (scheme-wide ones as `min/max_agreement_length` on SCHEME_INFO)._
  - _The FMR-SMD band stays on SUB_MARKET, with a new open-ended `gt_year` band._
  - _Yes/no flags per duration are derived in a view (R-059), not stored._

- [x] **P1 · R-055 · Apply R-023 (Phase 2 completion), with R-043.** _Done 2026-11-24 (pending main-session review)._ `scripts/apply_r055.py` added the 7 tables (5 lookups, CITATIONS with 201 rows, CHANGE_LOG with 1,378 rows), SRC-0061, the three record columns on 8 tables, cleared 6 PARTICIPANTS notes, and merged the schema (27 to 34 resources). Backup `research/backups/2026-11-24-pre-r055/`. Validator: 0 errors, 9 warnings. `research/change_log.csv` is frozen; apply steps now log to `CSV/CHANGE_LOG.csv`. _Proposal: `research/proposals/2026-11-23-R-023-governance-tables-and-citations.md` (Applied note)._
- [x] **P2 · R-043 · Validator and agent-instruction changes for R-023.** _Done 2026-11-24 with R-055._ `scripts/validate.py`: X9 is an error, X10 skips the change_log text columns and knows MOR/CIT/CHG, X14-X18 added (each mutation-tested). `scripts/build_sqlite.py` loads the new tables, checks citation targets and exports `v_citation`. `.claude/agents/gb-markets-researcher.md` updated. `v_record_mechanism` and `v_all_citations` remain for R-035 (only the helper `vh_record_mechanism` and `v_citation` exist).

- [x] **P2 · R-002 · Scope gap: government mechanisms.** _Done 2026-11-24 (pending review): 10 core rows (MEC-0113..0122, provisional), 23 role rows, SRC-0062..0097, `certificate_scheme` and `decarbonisation`, 10 corrections to MEC-0029..0032, 80 Phase 4 facts and 95 draft citations. Scratch validation 0 errors. Drafts in `research/drafts/R-002/`; proposal `research/proposals/2026-11-24-R-002-government-support-mechanisms.md` (decisions D1-D9). Follow-ups R-045..R-047._
- [x] **P2 · R-003 · Scope gap: system charges and taxes.** _Done 2026-11-24 (pending review): 15 core rows (MEC-0140..0154), inventory, 33 role rows, 3 organisations, 24 sources, 11 lookup rows, 151 citations and 128 Phase 4 facts in `research/drafts/R-003/`. Scratch validation: 0 errors. Proposal: `research/proposals/2026-11-24-R-003-charges-levies-and-taxes.md` (D1-D9). Follow-ups R-050..R-054._

- [x] **P2 · R-023 · Phase 2 governance tables, with R-033 (machine-readable citations).** _Done 2026-11-23 (pending review of D1-D11)._ Drafts in `research/drafts/R-023/`: CITATIONS (201 seeded rows, clears all 10 X9 warnings), CHANGE_LOG (407 old rows to 1,339), record-status columns on 8 tables, 5 lookups, SRC-0061, schema fragment. Scratch validation: 0 errors, 12 warnings. Follow-ups: R-040 to R-043. _Proposal: `research/proposals/2026-11-23-R-023-governance-tables-and-citations.md`._
- [x] **P2 · R-033 · Machine-readable citations for the R-009 facts.** _Folded into R-023, done 2026-11-23: the unlinked sources (SRC-0004, 0018, 0030, 0043..0045, 0048, 0052, 0054, 0056) are cited in the R-023 CITATIONS draft. SRC-0023, 0039 and 0040 were already reached by foreign keys._

- [x] **P2 · R-018 · SQLite build with readable views.** _Done 2026-11-23 (pending review of D1-D5)._
  - _`scripts/build_sqlite.py` and `.gitignore` (`build/`). It validates first, builds 27 STRICT tables with keys and foreign keys, creates 6 `v_*` views and exports them to `build/views/*.csv`._
  - _Tested: current data builds; a broken foreign key and a broken type each fail with a clear message._
  - _Proposal: `research/proposals/2026-11-23-R-018-sqlite-build-and-views.md`._

- [x] **P2 · R-025 · Apply R-020 (after approval)** and **R-031 · Schema entries for R-020's tables.** _Done 2026-11-23 in one commit, with `scripts/apply_r025.py`._
  - _Decisions: the human approved D1-D12, with D5 amended (Flexible Power is a platform operated by NGED, not an organisation; ORG-0038 not created) and D9 amended (EUPHEMIA kept in Notes; no `Clearing Algorithm` column)._
  - _Data: 9 new tables (8 lookups and MECHANISM_ORG_ROLE, 245 rows). KEY_DATA `Market Operator` and MARKET_INFO `Market Platform` dropped. 6 text columns converted to codes._
  - _Schema: `CSV/datapackage.json` now has 27 resources._
  - _Validator: X11 now reads MECHANISM_ORG_ROLE; X12 (platform rows) and X13 (every mechanism except OTC has an operator) added. It passes with 0 errors and 18 warnings._
  - _Also: SRC-0051..0053 `version_or_date` reworded date-first to fit the schema (meaning unchanged)._
  - _Records: 46 rows in research/change_log.csv; backup in `research/backups/2026-11-23-pre-r025/`._

- [x] **P2 · R-020 · Remaining lookups and MECHANISM_ORG_ROLE.** _Done 2026-11-23 (pending review):_
  - _Drafts in `research/drafts/R-020/`, regenerated and machine-checked by `build/build_r020.py`:_
    - _9 lookups (LK_PLATFORM 7 rows, LK_ORG_ROLE 8, plus pricing, auction type, market structure, objective, clearing algorithm, dispatcher, aggregation);_
    - _MECHANISM_ORG_ROLE (245 rows, `MOR-` IDs);_
    - _ORG-0036..0038 (Piclo, Electron, Flexible Power), SRC-0046..0060;_
    - _VALUE_MAPPING (51 rows covering the 7 text columns and Market Operator) and COLUMN_ACTIONS._
  - _NESO's CM and CfD delivery-body role is sourced from legislation (Capacity Regulations reg 2/24, CfD Allocation Regulations reg 2, Energy Act 2013 s.8(3)/s.27(6))._
  - _GSP is GSP Group in the current NESO rules._
  - _MEC-0061 is continuous trading, so it should be pay-as-bid._
  - _The DSO platform rows come from the 2026-27 statements._
  - _EUPHEMIA for SEM-GB is unconfirmed (R-026)._
  - _Proposal: `research/proposals/2026-11-23-R-020-remaining-lookups-and-org-roles.md` (D1-D12). Follow-ups: R-024..R-027._
- [x] **P1 · R-030 · Apply R-010 decisions (after approval).** _Done 2026-11-23:_
  - _The human approved D1-D8 with D3 amended: no `.gitattributes`; instead `scripts/validate.py` check F1 accepts LF or CRLF, one style per file (mixed endings or a bare CR are still errors)._
  - _D1: the three files are committed, the hook as executable._
  - _D2, D4 and D8 are as drafted. D5/D6 go to R-032._
  - _D7: the human chose not to install the hook yet (R-034)._

- [x] **P2 · R-010 · Schema metadata and validator.** Write a `datapackage.json` (Frictionless Table Schema) declaring primary keys, foreign keys, allowed values and the ID patterns from R-001 Change 1a. Add a stdlib-only Python validator and a git pre-commit hook. Decided in R-001 Question 6. _Done 2026-11-23 (pending review):_
  - _`CSV/datapackage.json` (Data Package v2): 18 resources, 146 described fields, 42 foreign keys; allowed values are foreign keys to the lookups, not enums._
  - _`not_applicable` and `unknown` stay codes; `missingValues` is `[""]` (D2)._
  - _`scripts/validate.py` (stdlib only): passes with 0 errors and 12 warnings; tested with 29 mutation cases._
  - _`scripts/hooks/pre-commit` checks the staged copies; not installed (D7)._
  - _Finding: git stores the CSVs with LF, so CRLF holds only in Windows checkouts (D3)._
  - _Proposal: `research/proposals/2026-11-23-R-010-schema-and-validator.md`, decisions D1-D8. Follow-ups: R-030 to R-033._
- [x] **P1 · R-021 · Apply R-009 (after approval).** _Done 2026-11-23: human approved D1-D11, with D8 amended (`Standard Variant` only) and two human changes. Applied with `scripts/apply_r021.py`: 12 new tables in `CSV/` (ORGANISATIONS, SOURCES, 10 `LK_*`). KEY_DATA now has `Mechanism Class`, `Category` and `Standard Variant` in place of `Market Type`, and its coded columns and the yes/no columns hold codes. 8 columns are left as text for R-020. 141 rows in research/change_log.csv; backup in `research/backups/2026-11-23-pre-r021/`._
- [x] **P2 · R-009 · Draft lookup tables and the ORGANISATIONS table.** _Done 2026-11-23: drafts are in `research/drafts/R-009/`: ORGANISATIONS (35 rows), SOURCES (45), 10 lookups (incl. LK_DSO_STANDARD_PRODUCT 5 and LK_DSO_PRODUCT_VARIANT 17; new LK_ORG_TYPE), VALUE_MAPPING (111 rows covering every value in 27 categorical columns, machine-checked) and KEY_DATA_DSO_COLUMNS (R-008 Change 2 in the new codes; MEC-0076 on hold). Proposal: `research/proposals/2026-11-23-R-009-lookups-and-organisations.md`, with decisions D1-D11. Remaining lookups and MECHANISM_ORG_ROLE moved to R-020; applying moved to R-021._
- [x] **P1 · R-017 · Prefixed permanent IDs.** Rename mechanism IDs `001`-`112` to `MEC-0001`-`MEC-0112` in all six CSVs (R-001 Change 1a). _Done 2026-11-23: human approved; applied with `scripts/apply_mec_ids.py`; 112 mapping rows in research/change_log.csv; backup in `research/backups/2026-11-23-pre-mec-ids/`. Older proposals and logs keep the 3-digit form (`067` = `MEC-0067`)._
- [x] **P2 · R-008 · Verify the ENA Open Networks DSO product taxonomy.** Confirm the standard products (Sustain/Secure/Dynamic/Restore; SU/SAOU/VAOU/OU) from the ENA Feb 2024 alignment report (automated fetch returned 403) and map the 46 DSO rows to them. Resolve NPg tender lines that differ only by number (076/077, 082-084). _Done 2026-11-23: the ENA PDF was read via the Wayback Machine. The current standard is Elexon FMR-PD v4.2: 5 products (SU, PR, OU, SA+OU, VA+OU) with 12 variants. Sustain/Secure/Dynamic/Restore are legacy. All 46 rows mapped: 41 standard, 3 legacy (NGED 067/069/071), 2 non-standard (NPg FlexAdvance 080/081). The NPg numbers are NPg's own sub-market numbers. 076 is probably a mislabelled Sub-Market 2; 083/084 are windows or duplicates of 082 (no Sub-Markets 9/10). Proposal: `research/proposals/2026-11-23-R-008-dso-product-taxonomy.md`. Human decisions 2026-11-23: Changes 4, 5 and 7 and the `SUB_MARKET` name applied; Changes 1-2 folded into R-009; Change 3 on hold; Change 6 passed to R-006._
- [x] **P3 · R-012 · `Nordpool` in MARKET_INFO.Market Platform.** IDs 062-065 still read `Nordpool` / `Nordpool / EUPHEMIA`. Phase 1 Change 4 only covered KEY_DATA `Market Operator`. Propose `Nord Pool` (or fold this into the Phase 2 ORGANISATIONS / platform role design). _Done 2026-11-23: human approved; 062-065 changed to `Nord Pool`, logged in research/change_log.csv._
- [x] **P1 · R-007 · Apply R-001 Phase 1 (after approval).** Add `ID` to all five child CSVs using the positional mapping, split the `Capacity Market` row into T-1/T-4, and fix header and name typos. Record each change in a CHANGE_LOG. _Done 2026-11-23: applied after human approval. 95 rows logged in `research/change_log.csv`. Backup is in `research/backups/2026-11-23-pre-phase1/`. The `No?` and missing-value items are deferred to Phase 2 Change 7._

- [x] **P1 · R-001 · Review database structure.** Review the six CSV files in `CSV/` and recommend structural changes: primary keys (KEY_DATA has an `ID` column but the other files join on `Market Name`, and KEY_DATA has 112 rows vs 111 elsewhere), column naming/typos, units, controlled vocabularies, splitting/adding tables, and how to store sources/references and review status. Output a proposal only; no CSV changes until approved. _Done 2026-11-23: proposal `research/proposals/2026-11-23-R-001-database-structure-review.md` (pending review; 7 design questions)._
