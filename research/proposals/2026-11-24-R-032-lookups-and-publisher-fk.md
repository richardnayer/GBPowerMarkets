# R-032: Lookups for the remaining coded columns, and the publisher foreign key

**Status:** proposed, awaiting human decisions. Draft only: `CSV/`, `scripts/validate.py` and `scripts/build_sqlite.py` are unchanged.
**Backlog item:** R-032 (carries out R-010 D5 and D6, approved 2026-11-23).
**Drafts:** `research/drafts/R-032/` (final column names). Run `python research/drafts/R-032/build_r032.py` to regenerate the CSVs, then `python research/drafts/R-032/apply_r032_test.py --scratch build/scratch_r032` to build the scratch copy.

## Result of the scratch test

- `CSV/` copied to `build/scratch_r032/`, drafts applied (6 new lookup tables, +5 `LK_ORG_TYPE`, +7 `SOURCES`, +5 `ORGANISATIONS`, +8 `CITATIONS`, 19 publisher edits, datapackage changes).
- **Draft validator: 0 errors, 7 warnings** (all X13, unrelated, already present). The 19 X7 warnings are gone. Without the drafts `CSV/` still gives 0 errors and 26 warnings (19 X7 + 7 X13).
- Negative test: a publisher written as a name and an unknown `doc_type` are both rejected (F4, F6, X7).
- **SQLite build needs a one-function fix** (D6). With the drafted package, the unmodified `build_sqlite.py` stops with "circular foreign keys", because `sources.publisher -> organisations` closes a loop with `organisations.source_id -> sources`. With the drafted builder: 65 tables, 19 views, builds in STRICT mode.

## Decisions for the human

| # | Decision | Recommended | Alternatives |
|---|---|---|---|
| D1 | Make `SOURCES.publisher` a strict foreign key to `ORGANISATIONS` (R-010 D5); blank allowed only for `internal` sources (SRC-0042, SRC-0061). `required` is removed from the column; X7 becomes an error for a name or a blank on a non-internal source | Approve | Split into `publisher_org_id` plus `publisher_name`; keep the warning |
| D2 | Six new lookup tables (`LK_SOURCE_TYPE`, `LK_DOC_TYPE`, `LK_PRODUCT_FIT`, `LK_PAYMENT_STRUCTURE`, `LK_AVAILABILITY_REFINEMENT`, `LK_UTILISATION_INSTRUCTION_TIMING`) and their foreign keys (R-010 D6) | Approve. Every code in use is covered; `secondary` is included because R-001 Change 5 defines it, although no row uses it yet | Drop `secondary` until a row needs it |
| D3 | Five new `LK_ORG_TYPE` codes: `registry` (Companies House), `official_publisher` (The National Archives), `contractual_body` (All NEMO Committee), `code_company` (DCUSA Limited), `legislature` (UK Parliament). Each defined in own words with a source | Approve. Each body differs in kind from the existing types, and the existing definitions would be stretched (for example `industry_body` is an association of licensed companies) | Fewer codes: put TNA, Companies House and Parliament under one `public_body` code and keep `contractual_body` and `code_company`; or fold everything into `government_department` and `industry_body` and widen their definitions |
| D4 | Five new organisations ORG-0041 to ORG-0045 (Companies House, The National Archives (publisher of legislation.gov.uk), All NEMO Committee, DCUSA Limited, UK Parliament), `proposed`, each with a source | Approve, after the human opens the Parliament page (D5) | Keep the publisher as a plain name (needs a column split, D1 alternative) |
| D5 | **UK Parliament (ORG-0045 / SRC-0145)** rests on a source I could not open: parliament.uk returned HTTP 403 to every automated fetch. The wording comes from a search-engine extract of the page. The citation is `low` | Human opens https://www.parliament.uk/about/how/role/ and confirms, or drops ORG-0045 and the SRC-0117 publisher edit (SRC-0117 itself was also not opened, see R-064) | Replace the source with one that can be read |
| D6 | Fix `scripts/build_sqlite.py` `load_order` so a foreign-key cycle no longer aborts the build (rows already load with deferred foreign keys and `foreign_key_check` runs afterwards). 7-line patch in `build_sqlite_r032.patch` | Approve (needed for D1) | Drop the `sources.publisher` foreign key from SQLite only (not recommended: loses the check) |
| D7 | **CMS (law firm) is not added.** The backlog names it, but its only source (SRC-0066) was dropped from the R-002 apply (R-059 note on R-002 D8), so no row in `SOURCES` has CMS as publisher. The reserved ORG range holds exactly the five bodies above | Do not add. Add `CMS` as an org (type `law_firm`, new code) only if SRC-0066 returns, for example when R-045 needs the AR8 summary | Add it now as an unused row (not recommended) |
| D8 | `ORG-0044` is `DCUSA Limited`, the company, not ElectraLink (the DCUSA Secretariat per Ofgem, SRC-0146). SRC-0113 (dcusa.co.uk document index) is given this publisher. I could not confirm that DCUSA Limited operates dcusa.co.uk (the site returned HTTP 403) | Approve for now; R-096 checks the site operator | Name ElectraLink as publisher of SRC-0113 once the site operator is confirmed |

## Changes

### 1. New lookup tables (6 files, `research/drafts/R-032/LK_*.csv`)

Columns `code, label, definition, source_id`. Sources: SRC-0042 (the R-001 Change 5 list of source and document types) for the two source lookups; SRC-0026 (FMR-PD v4.2, Tables 2 and 3) for `payment_structure`, `availability_refinement`, `utilisation_instruction_timing` and `standard`; SRC-0029 (ENA product review) for `legacy`; SRC-0012 (Northern Powergrid procurement statement, FlexAdvance under derogation) for `non_standard`.

| Lookup | Codes (all values now used in `CSV/`, plus `secondary`) |
|---|---|
| `LK_SOURCE_TYPE` | primary (118 rows), internal (2), secondary (0) |
| `LK_DOC_TYPE` | webpage 48, other 32, statute 12, decision 8, dataset 6, rulebook 6, consultation 5, contract_spec 2, service_terms 1 |
| `LK_PRODUCT_FIT` | standard 12, legacy 4, non_standard 1 |
| `LK_PAYMENT_STRUCTURE` | availability_and_utilisation 8, utilisation_only 4, not_applicable 5 |
| `LK_AVAILABILITY_REFINEMENT` | not_applicable 9, not_allowed 4, week_ahead 3, month_ahead 1 |
| `LK_UTILISATION_INSTRUCTION_TIMING` | real_time 6, not_applicable 5, at_trade 2, operational_day_ahead 2, operational_week_ahead 2 |

Reading of FMR-PD Table 3 (accessed 2026-11-24, v4.2 of 25/08/2026): "Payment Structure" is utilisation only for SU, PR and OU and availability and utilisation for SA OU and VA OU; "Availability Refinement timing" is "Not allowed" for SA OU, "Week Ahead" for VA OU-2, -15 and -DA, and "Month Ahead" for VA OU-WA; "Utilisation Instruction Timings" are "At trade" (SU, PR), "Real Time" (the 2- and 15-minute variants) and "Operational - Day Ahead" or "Week Ahead". These match the 12 standard rows in `LK_DSO_PRODUCT_VARIANT` exactly.

### 2. `LK_ORG_TYPE` +5, `ORGANISATIONS` +5, `SOURCES` +7, `CITATIONS` +8

- `LK_ORG_TYPE_additions.csv`, `ORGANISATIONS_additions.csv` (ORG-0041 to ORG-0045, all `proposed`), `SOURCES_additions.csv` (SRC-0140 to SRC-0146), `CITATIONS.csv` (CIT-000800 to CIT-000807).
- New sources: SRC-0140 Companies House GOV.UK page; SRC-0141 legislation.gov.uk About us; SRC-0142 nemo-committee.eu; SRC-0143 Ofgem annex 4 (2008 draft DCUSA, defines DCUSA Ltd and its number); SRC-0144 Companies House search result for DCUSA LIMITED (05812381, incorporated 10 May 2006); SRC-0145 parliament.uk (not opened, D5); SRC-0146 Ofgem 2024 letter designating ElectraLink as DCUSA Secretariat.
- Reuse terms recorded where seen (Open Government Licence on GOV.UK and legislation.gov.uk; "All rights reserved" on the NEMO Committee site); the rest say "not checked (R-019)".

### 3. `SOURCES.publisher` edits (19 rows, `SOURCES_publisher_edits.csv`)

SRC-0002 to ORG-0041; the 12 legislation.gov.uk sources (SRC-0051, 0052, 0053, 0073, 0079, 0081, 0083, 0084, 0095, 0105, 0106, 0107) to ORG-0042; SRC-0054 and SRC-0055 to ORG-0043; SRC-0113 to ORG-0044; SRC-0117 to ORG-0045; SRC-0042 and SRC-0061 (internal) to blank. The apply step writes one `set_value` CHANGE_LOG row per edit (not done in the scratch test).

### 4. `CSV/datapackage.json` (full change set in `datapackage_fragment.json`)

- Six new resources, copied from `lk_unit` (59 to 65 tables).
- Foreign keys to the new lookups from `sources.source_type`, `sources.doc_type` and the four `lk_dso_product_variant` columns; the "No lookup table yet" wording in the field descriptions is replaced.
- `sources.publisher`: foreign key to `organisations.org_id`, `required` removed, pattern `ORG-[0-9]{4}`, description rewritten.
- The scratch test rewrites the whole file with `json.dump`; the real apply should make these edits in place to keep the file's compact formatting.

### 5. Validator and builder

- `validate_r032.py` / `validate_r032.patch`: X7 now errors on a publisher that is a name, or blank on a non-internal source; header text updated. The generic F6 check already covers the new foreign keys.
- `build_sqlite_r032.py` / `build_sqlite_r032.patch`: `load_order` breaks a foreign-key cycle (D6).
- The README or backlog counts ("59 tables", "8 X7 warnings") need updating after apply.

## Findings and follow-ups

1. **Legacy and non-standard rows use `not_applicable` for the FMR-PD columns, even where their own text says otherwise.** For example `legacy_secure` and `legacy_dynamic` are described as availability and utilisation products, yet `payment_structure` is `not_applicable`. The new lookup defines `not_applicable` as "no FMR-PD value" so the rows are valid, but a reader of `v_dso_variant` could be misled (new item R-095).
2. The X7 warnings were 19, not the 8 or 20 in the backlog: R-064 is applied, and SRC-0066 (CMS) is not in `CSV/`.
3. SRC-0143 is a 2008 draft of the agreement (the only readable Ofgem text); the current DCUSA text was not read (403 on dcusa.co.uk). R-096 re-checks DCUSA Limited and the dcusa.co.uk operator and opens the Parliament page.
4. R-035 (a) (labels in `v_dso_variant`) can proceed once D2 is applied.

## Next free IDs after this draft

ORG-0046 (the range ORG-0041 to 0045 is used up), SRC-0147 (SRC-0140 to 0146 used), CIT-000808 (CIT-000800 to 0807 used). The apply step re-checks these against any rows that R-089 adds.

## Applied

Human decisions 2026-11-24: D1-D4 and D6-D8 approved as recommended; D5: UK Parliament dropped for now. Applied the same day with `scripts/apply_r032.py` (backup `research/backups/2026-11-24-pre-r032/`). Left out: ORG-0045, SRC-0145, CIT-000807 and the `legislature` org type. SRC-0117's publisher is blank; `validate.py` X7 treats a blank publisher on a non-internal source as a warning (not yet confirmed), not an error. CHANGE_LOG +75 (CHG-003739..003813). Validator 0 errors, 8 warnings; SQLite builds 65 tables. R-096 re-checks Parliament.
