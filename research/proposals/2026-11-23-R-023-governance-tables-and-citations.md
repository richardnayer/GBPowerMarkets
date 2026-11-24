# Phase 2 governance tables: CITATIONS, record status and confidence, CHANGE_LOG (with R-033)
**Backlog item:** R-023 (with R-033, folded in by the human)
**Status:** applied 2026-11-24 as R-055 (approved 2026-11-23, decided by the main session under the human's delegation (2026-11-23, night); see "Decisions" at the end).
**Date:** 2026-11-23

Drafts are in `research/drafts/R-023/`. `CSV/` and `scripts/` are untouched. Everything here is flagged `proposed` for human review.

## Summary

R-001 Phase 2 is approved; this proposal drafts the rest of it. It adds:

- **Two new tables:** `CITATIONS` (field-level provenance) and `CHANGE_LOG`.
- **Five small lookups:** `LK_RECORD_STATUS`, `LK_CONFIDENCE`, `LK_CITATION_SUPPORT`, `LK_CHANGE_STATUS`, `LK_CHANGE_TYPE`.
- **Three record-level columns** on eight tables: `record_status`, `last_verified_date`, `last_verified_by`.
- **One internal source:** SRC-0061, the original six-file dataset.

It also seeds 201 citations from provenance we already hold, with no new research, and migrates the 407-row `research/change_log.csv` into 1,339 `CHANGE_LOG` rows.

Test result, on a scratch copy of `CSV/` with the drafts and the schema fragment merged:

- `python scripts/validate.py --package <scratch>/CSV/datapackage.json` gives **0 errors, 12 warnings**, over 34 resources (27 + 7).
- All 10 X9 warnings are gone, so every source is now reached by a foreign key.
- Of the 12 warnings, 8 existed before: X3 for MEC-0076, and 7 X7 publisher-name warnings for SRC-0002, 0042 and 0051..0055.
- SRC-0061 adds one X7 publisher warning (`This project`, the same cause as SRC-0042), so X7 now shows 8.
- The 3 X10 warnings are new and are discussed in "Validator".
- Mutation tests in the scratch copy: a bad `record_status`, a bad `confidence` and a duplicate `change_id` each produce an error.

## Design decisions (argued)

### 1. CITATIONS: shape, and how it points at rows in different tables

```
citation_id     CIT-000001            PK
table_name      resource name         e.g. key_data, mechanism_org_role, lk_platform
record_key      the table's PK value  e.g. MEC-0001, MOR-000049, neso_eac
field_name      column name or *      spelled as in the header at the time
source_id       FK -> sources
locator         page / section / para (PDF page numbers)
support         FK -> lk_citation_support   supports | contradicts | context
confidence      FK -> lk_confidence         high | medium | low
quote_or_note   short note, own words
```

R-001 Change 5 had `record_id`, `table_name`, `field_name`, `source_id`, `locator`, `quote_or_note`. I renamed `record_id` to `record_key` because it is not always an ID, and added `support` and `confidence`.

**How to point at rows in many tables.** Three options:

| Option | For | Against |
|---|---|---|
| (a) One nullable FK column per target table (`mechanism_id`, `org_id`, `role_id`, `lookup_code` ...) | Every reference is a real FK, which SQLite enforces | A column per table; lookup codes need one column per lookup, so 25+ columns; Phase 3 adds tables and this schema changes each time |
| (b) `table_name` + `record_key` (polymorphic) | One shape for every present and future table, including lookups keyed by `code` and role tables keyed by `MOR-`; no schema change when tables are added | No FK, so the database cannot enforce it |
| (c) One citation table per target table | Real FKs | Seven or more tables; no single "all citations" query |

**Recommend (b).** The cost is that a rule outside the schema must check the reference. The validator gets rule X14 and the SQLite build must do the same check. R-018 should know this, and it needs a derived view `v_record_mechanism` (below). Every citable table has a single-column primary key today, and Phase 3 keeps that, because `PAR-`, `SUB-` and `REL-` IDs are all single-column. So `record_key` always holds one value. `table_name` uses the resource name, so it is the same text in `CITATIONS`, `CHANGE_LOG` and the SQLite table names.

**Do not add a `mechanism_id` column.** "All sources for mechanism X" is the website's main query, but a stored `mechanism_id` would duplicate what the key already says and could drift. A view does it: `v_record_mechanism(table_name, record_key, mechanism_id)` is the union of `key_data`, `market_info`, `technical`, `dispatch`, `participants` and `description` (on `ID`) and `mechanism_org_role` (on `mechanism_id`). Phase 3 child tables add one line each. R-018 should create it.

**`field_name`** is a column header, or `*` for the whole record (R-001 Question 5). Headers still have the old human-readable spelling (`Standard Variant`). The Phase 3 snake_case rename must rewrite `field_name` in CITATIONS and CHANGE_LOG, and that rewrite is part of its apply step. CHANGE_LOG keeps the name as it was on the date of the change (see 4).

**`support`** (new, three codes). Without it, a citation can only say "here is a source". Seeding showed that this is not enough. Seven seeded citations point the other way: NESO's DFS page says it replaces the Local Constraint Market (MEC-0019 status), NESO has launched a Y-4 stability tender (MEC-0023 status), and ICE says the UK Base futures are physically delivered, which suggests `not_applicable` is wrong for MEC-0035..0039 Direction. Eight more are `context`, such as the EUPHEMIA description that does not mention GB. I considered leaving these out. I recommend recording them, because the doubt is the finding, and the website can show a flag. If the human prefers no `support` column, those 15 rows are dropped and the doubt stays in `research/`.

**Relationship to the existing `source_id` columns.** `LK_*`, `MECHANISM_ORG_ROLE` and `ORGANISATIONS` already carry one required `source_id`: the main source for the whole record. I keep them and do not copy them into CITATIONS as `*` rows, which would duplicate data. The two are complementary: `source_id` is "the record's basis" and CITATIONS is "field-level, and extra sources". A website view `v_all_citations` should `UNION` them. The CITATIONS description says so.

**`quote_or_note`.** The dataset will be published. Notes are in the project's own words; a quote, if any, must be short. The reuse terms of each source are in SOURCES.

### 2. `confidence`: on the citation, not on the record

**Recommend: on CITATIONS only.** Reasons:

- Confidence is a property of a claim, not of a row. PARTICIPANTS MEC-0001 holds ten values; `Suppliers = no` is doubtful and the other nine are not. A record-level confidence would mark the whole row low, or hide the doubt.
- One value can have two sources of different strength (SRC-0045 high for MEC-0086's variant, SRC-0044 medium). That only works per citation.
- A record-level confidence would need updating whenever any citation changes, so it would drift. Derive it instead: a view takes the lowest `confidence` over the record's `supports` citations. The website can show that.
- R-001 Change 7 offers either; Change 8 puts `record_status` on the record. That is the right split: **status says how far through review a record is; confidence says how well one source backs one value.**

Definition: `confidence` says how well *this source alone* justifies the stored value. High: stated directly in a primary document. Medium: a judgement drawn from what the source says, or a secondary source. Low: the source does not state it, or points the other way, or the value was carried over unchecked. For `context` and `contradicts` rows it is `low` or `medium` by the same test.

Values that have no citation have had no source recorded; their record is `draft`.

### 3. Record-level columns: which tables

```
record_status       FK -> lk_record_status   draft | proposed | verified | deprecated
last_verified_date  date
last_verified_by    text
```

**Recommend the eight curated content tables:** `key_data`, `market_info`, `technical`, `dispatch`, `participants`, `description`, `organisations`, `mechanism_org_role`. R-001 Change 8 named "the mechanism table". The six mechanism files are reviewed at different times (DESCRIPTION is R-004's whole job; TECHNICAL and DISPATCH are R-005 and R-015), and Phase 3 re-cuts them. So each carries its own status. A mechanism's overall status is derived (the lowest across its rows) in a view, not stored again.

**Not on SOURCES or the `LK_*` tables.**
- A source has no claim to verify. `accessed_date` and the human approval of its reuse terms (R-019) cover it.
- Lookup rows carry a required `source_id` and are approved through the proposal that adds them; CHANGE_LOG records that approval with `reviewer` and `decided_date`. Adding three columns to 25 lookups, most of them with 1-17 rows, is noise. This is open for the human's decision (D3), because project rule 2 says all additions are flagged.

`record_status` is required, so a new row cannot be added without a flag. `last_verified_date` and `last_verified_by` are filled when the status is `verified` and blank otherwise (validator X16).

Seeding (no verification has happened yet, so nothing is `verified`):
- **`draft`:** all 672 rows of the six mechanism files. They hold original-dataset values, most of them uncited.
- **`proposed`:** 37 `ORGANISATIONS` rows and 245 `MECHANISM_ORG_ROLE` rows. A researcher sourced every one, each row has its own `source_id`, and R-001's status line already calls Phase 2 content `proposed`.

`proposed` does not mean every field is cited. Citation coverage is a separate report (R-042); `verified` should require it (see X17 below).

### 4. CHANGE_LOG

```
change_id, backlog_item, proposal_file, table_name, record_key, field_name, change_type,
old_value, new_value, source_id, reason, status, reviewer, decided_date, applied_date, legacy_log_row
```

R-001 Change 8 listed `change_id, proposal_file, table_name, record_id, field_name, old_value, new_value, source_id, status, reviewer, decided_date, applied_date`. I made these changes:

- `record_id` became `record_key`, for the same reason as in CITATIONS.
- Added `backlog_item`, because the old log keys on it and the proposal file does not always map to one item.
- Added `change_type` (from `LK_CHANGE_TYPE`, nine codes). The old log mixes cell edits with new tables, renamed columns and the ID rename, and a bare `old_value` cannot tell them apart.
- Added `reason` (the old `reason/source` text), because most old rows give a decision, not a source.
- Added `legacy_log_row`, for traceability.
- `status` keeps R-001's four values. Only `applied` is written today, because pending and rejected proposals live in `research/proposals/`. Rows are written when the apply step runs. I kept the other values so a later workflow can write approvals early.

`CHANGE_LOG.source_id` is a pointer to one source where the reason names exactly one in SOURCES. CITATIONS is the authority for what supports a value. Only 12 of the 1,339 migrated rows have one (exact URL match), so the column is not relied on.

**Migration of `research/change_log.csv`.** The old columns are `date, backlog_item, file, id, column, old_value, new_value, reason/source`.

| Old | CHANGE_LOG | Rule |
|---|---|---|
| `date` | `decided_date`, `applied_date` | Both set to the date; every old row says "approved" and was applied the same day |
| `backlog_item` | `backlog_item`; `proposal_file` | Item-to-proposal map in `build_r023.py` (R-007, R-012, R-017 to the R-001 proposal; R-008; R-021 to R-009; R-025 to R-020) |
| `file` (`KEY_DATA.csv`) | `table_name` | Lower-case resource name (`key_data`); `datapackage.json` becomes `datapackage`; `(all six CSVs)` becomes `key_data` |
| `id` with `;`-joined IDs | **one row per ID** | `record_key` is in the current format (`029` becomes `MEC-0029`) |
| `id` = `(header)` / `(all rows)` | `record_key` blank | `change_type` is `rename_column`, `add_column` or `drop_column`, decided by the old and new text |
| `file` = `(new file)` / `column` = `(all)` | `record_key` blank, `add_table` | |
| `column` = `(rows)` | one `annotation` row for the group text, plus one `add_record` row per ID | Keeps the group's description once, not once per ID |
| R-017 `001` to `MEC-0001` | `rename_id`, `record_key` is the new ID, `old_value` is the old ID | One row per ID, as R-001 Change 1a asks |
| `column` | `field_name` | As written then (`Market Type`, `Market Operator` and `Market Platform` no longer exist) |
| `old_value`, `new_value` | the same | Verbatim |
| `reason/source` | `reason`; `source_id` only on an exact SOURCES URL match | |
| (none) | `reviewer` = `project owner`, `status` = `applied` | Placeholder; see D5 |

**Explode or not?** Recommended: **explode to one row per ID.** R-001 asked for `record_id` and `field_name` per row, so each row is one cell change and can be joined to a record's history. The cost: 407 rows become 1,339 (`set_value` 1,143, `rename_id` 112, `add_record` 23, `add_table` 21, `annotation` 18, `add_column` 9, `rename_column` 9, `drop_column` 3, `schema_change` 1). The alternative is a list-valued `record_key`, which SQLite cannot join (R-010 section 5). `legacy_log_row` lets anyone regroup the exploded rows.

**What happens to the old file.** After the apply step, `research/change_log.csv` is frozen: kept in git as the archive, and no more rows are appended. `scripts/apply_*.py` write to `CSV/CHANGE_LOG.csv` from now on, and `.claude/agents/gb-markets-researcher.md` must say so (a one-line follow-up for the apply step). Its own rows for the R-023 apply (new tables, new columns, seeded citations, cleared notes) are written by the apply script as `table`-level rows, in the way R-025 logged its tables.

**IDs.** `CHG-000001..CHG-001339` are issued in old-file order, then ID order within a grouped row, so they are reproducible. The next free is `CHG-001340`.

### 5. What happens to the R-021 qualifiers in `Notes`

R-021 kept qualifiers in `Notes` where a mapping dropped part of a value. Principle: **a `Notes` cell is free text and is never the only home of a sourced fact or a value qualifier.** Applying it:

| Notes text | Where it goes | What happens to the Notes cell |
|---|---|---|
| PARTICIPANTS MEC-0001..0006: "Suppliers = no is low confidence (was "No?")" | CITATIONS (6 rows): `Suppliers`, SRC-0061, `support` supports, `confidence` low. The original value `No?` is in CHANGE_LOG (the R-021 rows) | **Cleared** (6 cells, `NOTES_CLEARED.csv`) |
| MARKET_INFO MEC-0001..0007, 0009..0011: "Co-optimised with Response & Reserve" | The `yes` value is now cited to SRC-0039 (medium; MEC-0007 and MEC-0009 are `context`/low, see R-027). The "with Response & Reserve" qualifier waits for Phase 4 `co_optimised_with` rows | **Kept verbatim** until Phase 4 has the relationship table (R-041), then cleared by that apply step |
| MARKET_INFO MEC-0010/0011: "Utilisation is paid via the Balancing Mechanism" | Phase 4 `settles_via` relationship (R-041) | **Kept** until R-041 |
| MARKET_INFO MEC-0064/0065: "Clearing algorithm: EUPHEMIA" | SRC-0054 cited as `context`, low (it does not mention GB). Column and lookup come from R-026 if a primary source confirms | **Kept** until R-026 |
| MARKET_INFO MEC-0057..0060: a bare EPEX URL | Needs a SOURCES row (R-040). It cannot be made here: `accessed_date` is required, and the page was not read in this run | **Kept** until R-040 |
| KEY_DATA MEC-0083/0084: "Not a distinct product" | Not an R-021 qualifier. It is an R-008 flag, merged in Phase 3 | **Kept** |

So one set of cells is cleared now and four groups wait for a table or source that does not exist yet. I did not draft Phase 4 rows: Phase 4 is still pending review.

### 6. Seeding CITATIONS from provenance we already hold

201 rows, `CIT-000001..CIT-000201`, covering 179 distinct (table, record, field) cells. No new research: every row comes from the evidence file or notes named in `CITATIONS_SEED_ORIGIN.csv` (citation, group, evidence). Rows can be dropped individually.

| Group | Rows | From | Result |
|---|---|---|---|
| A | 51 | `research/drafts/R-009/KEY_DATA_DSO_COLUMNS.csv`: source and locator for each `Standard Variant` | 45 of 46 DSO rows cited (MEC-0076 is on hold and has no source), plus the second sources in the locator text (SRC-0029 x3, SRC-0044, SRC-0030, SRC-0026). Confidence is high where the DNO's own statement names the product, and medium for the 10 rows R-008 lists as medium (MEC-0074, 0083, 0084, 0085..0090, 0104). Clears X9 for SRC-0030, 0043, 0044 and 0045 |
| B | 15 | The X9 warnings, where existing text says what the source supports | SRC-0004 and SRC-0018 on ORGANISATIONS `notes`; SRC-0052 on the three CM/CfD `delivery_body` roles; SRC-0056 on six SSEN `dispatch_platform` roles; SRC-0054 on MEC-0064/0065; SRC-0048 on MEC-0010/0011 aggregation |
| C | 135 | The source named in each R-009 / R-020 VALUE_MAPPING note for a re-typed, filled or flagged value | Classes, categories and commodities for MEC-0022/23, 0029..0032, 0034, 0035..0056; EAC pricing, auction type, structure, objective, dispatcher and aggregation (SRC-0046..0050, 0055, 0059); co-optimisation (SRC-0039); the doubtful statuses; Suppliers |

By confidence: 103 high, 80 medium, 18 low. By support: 186 supports, 8 context, 7 contradicts.

Judgement calls to review:
- **Re-typed or filled classes and categories are `medium`**, because the project made the classification from what the source describes (a mapping with status `flag`). Direct statements (the EAC rules' "closed double-sided auction", "one clearing price") are `high`.
- **Co-optimisation (MEC-0001..0006, 0010, 0011)** is `medium`: the claim is taken from the SOURCES note on SRC-0039, and the page was not re-read in this run.
- **The Suppliers citations name SRC-0061** (the original dataset, as an internal source). A low-confidence value with no external source needs some source; the alternative is a null `source_id`, which the schema forbids.

Not seeded, with reasons:
- URLs named in mapping notes that are not in SOURCES (NESO Trading and DFS pages; the EPEX block-parameter PDF): R-040.
- The claims inside ORGANISATIONS `notes` (about 30 sentences naming SRC IDs): R-042.
- Platform and role rows: each already has its own `source_id`.

**SRC-0061** (new internal source): `research/backups/2026-11-23-pre-phase1/`, the six original files. Its text matches commit 3b09c8e, checked with line endings ignored. `publisher` is `This project`, which adds one X7 warning for R-032.

## Validator: what should change once CITATIONS exists

Scripts are not edited here; these are for the apply step (new item R-043).

| Rule | Now | Proposed | Why |
|---|---|---|---|
| **X9** (source reached by an FK) | warning | **error** | R-010 D8. With the drafts it finds nothing; all 10 warnings are cleared. The "mentioned only in free text" branch can go, since CITATIONS is where a source is reached |
| X10 (dangling ID in text) | warning | stays a warning, but **skip `change_log.old_value`, `new_value`, `reason`** and add `MOR`, `CIT`, `CHG` to the pattern | The log keeps historical text verbatim. 3 migrated rows mention ORG-0038, which R-020 D5 deliberately never created ("ORG-0038 not added"), so they warn though the text is correct. The pattern does not cover `MOR-` today |
| X7, X8, X3, X11, X13 | warning | unchanged | R-032, R-019 and R-006 govern them |
| X1..X6, X12 | error | unchanged | |
| **X14** (new) | - | **error** | Each citation names an existing `table_name`, an existing `record_key` in that table's primary key, and a `field_name` that is a column of it or `*`. This is the rule that replaces the FK a polymorphic reference cannot have |
| X15 (new) | - | warning | No two citations with the same table, record, field, source and locator |
| X16 (new) | - | error | `last_verified_date` and `last_verified_by` are filled exactly when `record_status` is `verified` |
| X17 (new) | - | warning, error for `verified` records | Every non-blank value in a `verified` record has a `supports` citation (or the table has a record-level `source_id`). Reported as coverage counts for other statuses |
| X18 (new) | - | error | CHANGE_LOG: `applied` rows have `applied_date`; `record_key` blank only for table, column or schema change types; `record_key` resolves for `set_value` and `add_record` rows where the table still exists, otherwise a warning (a record may have been retired) |

Also `report.notes['cross-table rules']` becomes `X1-X18`, and `MECHANISM_CHILDREN` and the new view must be extended in Phase 3.

## Schema additions (`datapackage_fragment.json`)

`research/drafts/R-023/datapackage_fragment.json` holds exactly what the apply step adds to `CSV/datapackage.json` (so it goes in the same commit, as R-031 requires). `build/scratch_apply.py` shows how to merge it. 27 resources become 34.

| Part | Content |
|---|---|
| `new_resources` (7) | `lk_record_status`, `lk_confidence`, `lk_citation_support`, `lk_change_status`, `lk_change_type`, `citations`, `change_log` |
| `added_fields` | `record_status` (required), `last_verified_date` (date), `last_verified_by` appended in that order to the eight tables |
| `added_foreign_keys` | `record_status` to `lk_record_status.code` on the same eight; the new tables' own FKs are inside their resources |
| `description_updates` | `sources` (it no longer says citations are future) |
| Not in the schema | The `table_name` and `record_key` reference of `citations` and `change_log`: no FK is possible (see 1). The descriptions say so |

**Before and after (new or changed tables).**

```
CITATIONS(citation_id PK, table_name, record_key, field_name, source_id FK, locator, support FK, confidence FK, quote_or_note)
CHANGE_LOG(change_id PK, backlog_item, proposal_file, table_name, record_key, field_name, change_type FK, old_value,
           new_value, source_id FK, reason, status FK, reviewer, decided_date, applied_date, legacy_log_row)
key_data, market_info, technical, dispatch, participants, description, organisations, mechanism_org_role
           + record_status FK, last_verified_date, last_verified_by
SOURCES    + SRC-0061 (a row)
PARTICIPANTS Notes: 6 cells cleared
```

New columns in old tables are snake_case (R-001 Question 3) and sit beside the old human-readable headers until Phase 3 renames those.

## Changes

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| `LK_RECORD_STATUS`, `LK_CONFIDENCE`, `LK_CITATION_SUPPORT`, `LK_CHANGE_STATUS`, `LK_CHANGE_TYPE` (new) | 4, 3, 3, 4, 9 codes | all | none | Drafts in `research/drafts/R-023/` | R-001 Change 7 and 8 (SRC-0042) |
| `CITATIONS.csv` (new) | `CIT-000001..000201` | all | none | `CITATIONS.csv` | `CITATIONS_SEED_ORIGIN.csv`; the sources in each row |
| `CHANGE_LOG.csv` (new) | `CHG-000001..001339` | all | none | `CHANGE_LOG.csv` | `research/change_log.csv` |
| `SOURCES.csv` | SRC-0061 | all | none | `SOURCES_additions.csv` | git commit 3b09c8e; `research/backups/2026-11-23-pre-phase1/` |
| 8 tables | every row | `record_status`, `last_verified_date`, `last_verified_by` | none | `RECORD_COLUMNS_<TABLE>.csv`: `draft` (672 mechanism rows), `proposed` (282 ORG and role rows) | R-001 Change 8 |
| `PARTICIPANTS.csv` | MEC-0001..0006 | `Notes` | "Suppliers = no is low confidence ..." | blank | `NOTES_CLEARED.csv`; citations CIT-000196..000201 |
| `datapackage.json` | resources | 27 resources | | 34, plus the added fields | `datapackage_fragment.json` |

## Apply step (for the main session)

1. Back up `CSV/` and `research/change_log.csv` to `research/backups/2026-11-23-pre-r023/`.
2. Write `scripts/apply_r023.py`, based on `build/scratch_apply.py`: append the record columns, clear the notes, append SRC-0061, add the seven tables, and merge the fragment into `CSV/datapackage.json`.
3. Append CHANGE_LOG rows for the apply itself (`add_table` x7, `add_column` x24, `add_record` for SRC-0061, `set_value` x6 for the cleared notes, `schema_change`), as `CHG-001340` onward.
4. Run `python scripts/validate.py` (expect 0 errors, 12 warnings) and re-run `build/build_r023.py`: it fails if a citation points at a missing record or field.
5. In the same commit: update the validator (X9 to error, X10, X14..X18) and the researcher agent instructions (log to `CSV/CHANGE_LOG.csv`, flag new rows `proposed` with citations).

Re-run `python research/drafts/R-023/build/build_r023.py` and `build/build_schema_fragment.py` to regenerate the drafts.

## Confidence and caveats

- **High:** the schema and the drafts pass the validator (0 errors in a scratch copy, with mutation tests). Every seeded citation points at an existing record and field (the build fails otherwise). The migration reproduces the old log's counts: 407 old rows, with 23 `add_record`, 21 `add_table` and 112 `rename_id`, as expected from the old file.
- **Medium:** the seeded confidence levels. They follow R-008's own confidence list and the VALUE_MAPPING `clean`/`flag` status, but are judgements. Group C's page locators were copied from the notes. I did not re-open the sources, so a reviewer should spot-check the paragraph numbers.
- **Not tested:** the SQLite build with the polymorphic reference (R-018 is running at the same time; the `v_record_mechanism` and `v_all_citations` views are specifications here, not code).
- `record_status = proposed` for ORGANISATIONS means a source is named in the row's `source_id`, not that every sentence in `notes` is cited (R-042).
- The old log has one date (2026-11-23) for everything, so `decided_date` and `applied_date` in migrated rows are an approximation: the real approval time is not recorded.
- `reviewer` is the placeholder `project owner`.

## Decisions needed from the human

| # | Decision | Recommended |
|---|---|---|
| D1 | CITATIONS shape: polymorphic `table_name` + `record_key` with validator rule X14 (not one FK column per table); no `mechanism_id` column, with a derived view instead; `support` column (supports / contradicts / context) | Approve |
| D2 | `confidence` lives on CITATIONS rows only; record-level confidence is derived in a view | Approve |
| D3 | The three record columns on the eight curated tables; not on SOURCES or the `LK_*` lookups (their review trail is CHANGE_LOG). Or add `record_status` to lookups too | Eight tables only |
| D4 | Seed statuses: `draft` for the six mechanism files, `proposed` for ORGANISATIONS and MECHANISM_ORG_ROLE; nothing `verified` until a human says so. Does your approval of a proposal make its rows `verified`? | Seed as drafted; approval alone does not set `verified` (you or a reviewer sets it by checking sources) |
| D5 | `reviewer` and `last_verified_by` format. This will be published. A role (`project owner`), your name, or a handle? The migrated rows say `project owner` for now | You choose; the placeholder stays until you do |
| D6 | SRC-0061 (the original six-file dataset) as the internal source for legacy values with doubt, e.g. Suppliers `No?` | Approve |
| D7 | The 201 seeded citations, in particular the 7 `contradicts` and 8 `context` rows and the `medium` classification rows. Rows can be dropped | Approve |
| D8 | Notes: clear the 6 PARTICIPANTS cells now; keep the other four groups until R-040, R-041 and R-026 | Approve |
| D9 | CHANGE_LOG: explode grouped rows to one row per ID (1,339 rows); freeze `research/change_log.csv` as an archive and write to `CSV/CHANGE_LOG.csv` from now on | Approve |
| D10 | Validator: X9 to error; X10 skips the change-log text columns; new rules X14..X18 | Approve (apply step) |
| D11 | The five new lookups (23 coded values, definitions sourced to SRC-0042) | Approve |

## New backlog items from this run

- **R-040:** Add SOURCES rows for the URLs named only in mapping notes and `Notes` (NESO Trading page, NESO DFS page, the EPEX block-parameter PDF), then cite them and clear MARKET_INFO MEC-0057..0060 `Notes`. Needs the pages read.
- **R-041:** Phase 4 relationship rows (`co_optimised_with`, `settles_via`) from the MARKET_INFO `Notes` of MEC-0001..0011, then clear them. Depends on the Phase 4 design.
- **R-042:** Citation coverage. Cite the claims inside ORGANISATIONS `notes`, and research and cite the PARTICIPANTS `Suppliers` value for MEC-0001..0006 (replace SRC-0061 with a primary source). Add a coverage report to the validator.
- **R-043:** Validator and agent-instruction changes from this proposal (X9, X10, X14..X18; log to `CSV/CHANGE_LOG.csv`), and tell R-018 about `v_record_mechanism` and `v_all_citations`.


## Decisions (2026-11-23, decided by the main session under the human's delegation (2026-11-23, night))

The human asked the main session to take over and complete the R-001 phases overnight. These follow the
main session's recommendations as reported to the human, and are open to the human's review:
- **D1-D4, D6-D11:** approved as recommended. CITATIONS has table + record + field and the `support`
  column. Confidence lives on citations only. Record-status columns go on the six mechanism files,
  ORGANISATIONS and MECHANISM_ORG_ROLE. Approval does not set `verified`. SRC-0061 is added. The 201
  seeded citations are accepted. Notes are handled as proposed. The change log is split into one row
  per record, and `research/change_log.csv` is frozen. The validator changes (X9 error, X10, X14-X18)
  and the five lookups are approved.
- **D5:** the reviewer appears in published data as the role label `project owner`, not a name. The
  human may change this.

## Applied (2026-11-24, R-055)

Applied with `scripts/apply_r055.py`; backup `research/backups/2026-11-24-pre-r055/` (the 8 tables, SOURCES, `datapackage.json`). Result: 7 tables added, SRC-0061 added, record columns on 8 tables (672 mechanism rows `draft`, 282 ORGANISATIONS and MECHANISM_ORG_ROLE rows `proposed`), 6 PARTICIPANTS notes cleared, schema 27 to 34 resources. CHANGE_LOG has the 1,339 migrated rows plus 39 rows for this apply (`CHG-001340..001378`: 7 `add_table`, 24 `add_column`, 1 `add_record`, 6 `set_value`, 1 `schema_change`). `research/change_log.csv` is frozen.

Validator (R-043): 0 errors, 9 warnings (the 12 in "Summary" minus the 3 X10 warnings, which the new skip rule removes). Differences from the draft design:
- X18 also lets `annotation` rows leave `record_key` blank. 3 migrated rows (CHG-001167, 001170, 001186) are table-level annotations written that way, so the rule as drafted would have failed on migrated data.
- X10 also skips the `record_key` columns of `citations` and `change_log` (X14 and X18 check them).
- X17 reports citation coverage per table as information for records that are not `verified`.
- The SQLite build exports `v_citation` and checks citation targets; `v_record_mechanism` and `v_all_citations` stay with R-035.
