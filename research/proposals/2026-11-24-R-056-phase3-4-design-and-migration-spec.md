# R-001 Phases 3 and 4: detailed design and migration spec
**Backlog item:** R-056 (also settles R-022)
**Status:** pending review (main session, under the human's delegation of 2026-11-23)
**Date:** 2026-11-24
**IDs:** mechanism IDs in the `MEC-0029` form. Older proposals use `029`.

## Summary

This is the detailed design for R-001 Phase 3 (Changes 9-12) and Phase 4 (Change 13). It follows the answered Questions 2-7 and Change 1a, and the human decisions in R-008, R-009, R-010, R-018, R-020 and R-023. It also settles R-022 (how to record contract length).

The spec can be run by a machine. `research/drafts/R-056/` holds:
- the mapping tables;
- the new lookup rows;
- the end-state `datapackage.json`, which is also the data dictionary;
- a reference script, `migrate_r056.py`, that builds both phases from `CSV/` using only those files.

R-057 and R-058 can reuse the script's `build` stage, pointed at `CSV/`, after a backup. `CSV/` and `scripts/` were not touched.

Design in brief:
- **Core table.** `KEY_DATA` becomes `MECHANISM` and keeps every ID. It holds only the attributes common to all mechanisms. Phase 4 adds `jurisdiction`, `status_as_of` and `closed_to_new_entrants_from`.
- **Product families (Question 4).**
  - The 46 DSO rows collapse to 25 family rows, as R-008 found. CM T-1/T-4 become one family, and the 17 EEX futures rows become 3.
  - Each family reuses one existing ID: the lowest member ID that is not anomalous. The other members (36 rows) are kept as `deprecated`, with `merged_into_mechanism_id` pointing at the family row.
  - Every old row, including the family row's own, becomes a `SUB_MARKET` row (65 rows) with `legacy_mechanism_id`.
- **Subtype tables are optional 1:1 tables.** `MARKET_INFO`, `TECHNICAL` (with DISPATCH merged in) and `DESCRIPTION` keep only rows that hold a value. `LK_MECHANISM_CLASS` gains `has_*` columns (Phase 4) that say which subtypes each class may have. `INSTRUMENT_INFO`, `SCHEME_INFO` and `CHARGE_INFO` are added empty in Phase 4; R-059 fills them from the R-002/R-003 drafts.
- **Long tables.**
  - `ORDER_TYPES` (Change 9).
  - `ELIGIBILITY` (was PARTICIPANTS; Change 10). It has a `participation_role` column so it can also record who pays a charge.
  - `PARAMETER_VALUES` (dated numbers). It is created in Phase 3 because the order-type limits need a home.
  - `MECHANISM_RELATIONSHIP` (Phase 4), seeded with 32 rows.
- **No data is lost.** A test checks every non-blank cell of the six old files against the new package (0 missing).

Tests:
- The reference build of both phases loads into SQLite with every key and foreign key enforced.
- The proposed rules give **0 errors** (8 warnings, all X7 publisher names, which are already known).
- The *unchanged* `scripts/validate.py` gives 42 errors, all in rule X18 (the change-log rule), of the two kinds that section 6 changes. Every schema, type and foreign-key check passes unchanged.
- The 208 R-002/R-003 Phase 4 facts map onto the design: 196 fit, 7 fit as notes (dated milestones), and 5 are research-gap notes, not facts.

## 1. Conventions (data dictionary rules)

- **Table names.** Resource names are snake_case (`mechanism`, `sub_market`); files are `UPPER.csv`. Lookups are `LK_*` with `code, label, definition, source_id`.
- **Column names (Question 3).**
  - snake_case, with the unit as a suffix: `_s` (seconds), `_minutes`, `_days`, `_mw`, `_pu_per_s`. `_minutes` is spelled out so that it is not read as "minimum".
  - Ranges are `min_<quantity>_<unit>` / `max_<quantity>_<unit>`.
  - ISO 8601 durations carry their own unit (`min_contract_length = P1Y`).
  - References end `_id`. Coded columns use the concept name (`status`, `jurisdiction`), and their foreign key is to the lookup. Existing names `platform_code` and `role` are kept.
- **Missing values (Change 7).**
  - A blank means not yet researched.
  - Coded columns use `not_applicable` and `unknown` as real codes, as now.
  - **Numeric columns** also accept `not_applicable` and `unknown`. These are declared as *labelled field-level missing values*, a feature of Frictionless Table Schema v2 that `validate.py` already supports (`missingValues: [{"value": "not_applicable", "label": ...}]`). So `N/A` becomes `not_applicable`, the column type stays `number`, and `N/A` itself is a type error (mutation-tested).
  - The SQLite build stores NULL for these codes until R-059 adds a small `missing_value_codes` table; the spec allows "loading the missing values for a field in a separate, additional column".
- **Not used: list-typed columns.** The SQLite build rejects them (R-010 section 5). Multi-valued cells become min/max pairs (`30 / 60`), child rows, or roles.
- **IDs (Change 1a).**
  - `SUB-` (6 digits), `PAR-` (6) and `REL-` (4) as listed in Change 1a.
  - Two new prefixes: **`ORD-`** (6) for ORDER_TYPES and **`ELG-`** (6) for ELIGIBILITY. CITATIONS needs a single-column key on every citable table (R-023 D1), and neither prefix looks like a month.
- **Record status of new rows.**
  - Rows that only reshape original-dataset values inherit the status of the row they came from (`draft`): SUB_MARKET, ORDER_TYPES, ELIGIBILITY, PARAMETER_VALUES, and the merged TECHNICAL rows.
  - Rows that assert new, sourced facts are `proposed`: the 32 relationships.
  - Every row of a deprecated mechanism is `deprecated`. See J4.

## 2. Target schema (end state, 59 resources)

The full schema, with types, constraints, keys, foreign keys and descriptions, is in `research/drafts/R-056/datapackage.json`. The Phase 3 subset (45 resources) is in `datapackage_phase3.json`. Summary:

| Table | Key | Columns (beyond key and the three record columns) | Phase |
|---|---|---|---|
| mechanism | mechanism_id MEC- | name, acronym, mechanism_class, category, jurisdiction (P4), status, status_as_of (P4), closed_to_new_entrants_from (P4), commodity, direction, standard_variant, merged_into_mechanism_id, notes | 3 (rename), 4 |
| market_info (1:1) | mechanism_id | market_structure, gate_closure_offset_days, gate_closure_time, gate_closure_time_zone, min/max_market_period_minutes, min/max_settlement_period_minutes, delivery_window_start/end, auction_type, pricing_rule, market_objective, co_optimised, availability_payment, utilisation_payment, payment_unit (LK_UNIT), notes | 3 |
| technical (1:1) | mechanism_id | max_initiation_time_s, max_time_to_full_delivery_s, lag_upper_bound_tolerance_s, ramp_time_upper_bound_s, ramp_rate_lower_bound_pu_per_s, delivery_duration_minutes, min_capacity_mw, max_capacity_mw, aggregation_level, dispatcher, dispatch_method, pre_fault, post_fault, notes | 3 |
| description (1:1) | mechanism_id | summary_paragraph, useful_references (legacy; R-040) | 3 |
| instrument_info (1:1) | mechanism_id | instrument_type, load_shape, contract_code, contract_size, contract_size_unit, tick_size, tick_size_unit, currency, settlement_type, last_trading_rule, notes | 4 |
| scheme_info (1:1) | mechanism_id | legal_basis, allocation_method, allocation_frequency, min/max_agreement_length, price_basis, indexation, eligibility_summary, notes | 4 |
| charge_info (1:1) | mechanism_id | legal_basis, governing_code, governing_code_section, charging_basis, charging_unit, tariff_period, locational, zone_basis, single_published_rate, exemptions_summary, notes | 4 |
| sub_market | sub_market_id SUB- | mechanism_id, sub_market_type, name, external_code, legacy_mechanism_id, contract_length_band, min/max_contract_length, procurement_lead_time, procurement_frequency, delivery_start/end_date, status, status_as_of, notes | 3 |
| order_types | order_type_id ORD- | mechanism_id, order_type, supported, notes | 3 |
| eligibility | eligibility_id ELG- | mechanism_id, participant_type, participation_role, applies, conditions, notes | 3 |
| parameter_values | parameter_value_id PAR- | mechanism_id, sub_market_id, order_type_id, parameter, qualifier, value, unit, price_base_year, valid_from, valid_to, as_of_date, value_status, source_id, notes | 3 |
| mechanism_relationship | relationship_id REL- | from_mechanism_id, to_mechanism_id, relationship_type, valid_from, valid_to, source_id, notes | 4 |
| mechanism_org_role | role_id MOR- | + **sub_market_id** (optional: a role for one sub-market only) | 3 |
| organisations, sources, citations, change_log | unchanged | descriptions updated | - |

Not duplicated in the subtypes:
- Venue, counterparty, policy owner, charging body and clearing house are MECHANISM_ORG_ROLE rows. That table stays the only record of who does what.
- Underlying and funding route are relationships.
- Payers are ELIGIBILITY `charged_party` rows.

New lookups:
- **Phase 3, seeded:**
  - `LK_SUB_MARKET_TYPE`: dso_sub_market, auction_window, allocation_round, contract_tenor.
  - `LK_FREQUENCY`.
  - `LK_ORDER_TYPE`: parent_child, block.
  - `LK_PARTICIPANT_TYPE`: the 6 in use.
  - `LK_PARTICIPATION_ROLE`: provider, charged_party.
  - `LK_DISPATCH_METHOD`.
  - `LK_UNIT`: 20 units, including all those in the R-002/R-003 facts.
  - `LK_PARAMETER`: the 4 order limits.
  - `LK_VALUE_STATUS`: final, draft, forecast, proposed.
- **Phase 4, seeded:**
  - `LK_JURISDICTION`: gb, gb_sem, uk.
  - `LK_RELATIONSHIP_TYPE`: 7 types, with `inverse_label` and `symmetric`.
- **Phase 4, header only (R-059 adds sourced codes):** `LK_INSTRUMENT_TYPE`, `LK_LOAD_SHAPE`, `LK_SETTLEMENT_TYPE` (R-024), `LK_ALLOCATION_METHOD`, `LK_PRICE_BASIS`, `LK_INDEXATION`, `LK_INDUSTRY_CODE`, `LK_TARIFF_PERIOD`. The codes the R-002/R-003 facts need are listed in `PHASE4_FACTS_FIT.csv`.
- **Structural definitions** are sourced to SRC-0042 (the R-001 design), like the existing LK_YESNO and LK_DIRECTION codes. `dso_sub_market` cites FMR-SMD (SRC-0027) and `gb_sem` cites SRC-0060.

Changed lookups:
- `LK_CHANGE_TYPE` + rename_table, drop_table, move_value, merge_record, drop_record.
- `LK_CONTRACT_LENGTH_BAND` + `gt_year` (min P1Y, max blank), with `max_duration_inclusive` made optional.
- `LK_MECHANISM_CLASS` + has_market_info, has_technical, has_instrument_info, has_scheme_info, has_charge_info (Phase 4; values in `lookups/LK_MECHANISM_CLASS_subtype_columns.csv`).
  - The reserved classes take: certificate_scheme → scheme_info; network_charge, system_charge, policy_levy, tax and emissions_trading → charge_info.

## 3. Phase 3 (R-057), step by step

Do the steps in this order. Each step is driven by the named file in `research/drafts/R-056/`. `migrate_r056.py build` does exactly this.

1. **Back up** the 34 files and `datapackage.json`. Change `scripts/validate.py` first (section 6) so that the new package validates.
2. **Lookups.** Add the 9 Phase 3 lookups (`lookups/*.csv`), the 5 LK_CHANGE_TYPE codes and the `gt_year` band.
3. **KEY_DATA → MECHANISM** (Question 2).
   - Rename the file and the resource, and rename the columns per `COLUMN_MAP.csv`.
   - Add `merged_into_mechanism_id`.
   - Apply `ROW_MAP_MECHANISM.csv`: 29 family rows are renamed (`new_name`); MEC-0031 is renamed `Contracts for Difference`; 36 rows get `record_status = deprecated` and a merge pointer; 46 rows are unchanged.
   - Move `Contract Length Band` to SUB_MARKET (every filled value is a DSO row), then drop the column.
4. **SUB_MARKET** (Change 12). Create it from `SUB_MARKET_SEED.csv` (65 rows; see 3.5).
5. **MARKET_INFO** (Change 9).
   - Drop the 7 empty columns and the `Market Name` copy.
   - Split `Market Timing`, `Period Coverage` and the two period columns, and convert `Payment Unit`, per `VALUE_MAP.csv`.
   - Move the order columns to ORDER_TYPES (17 rows: 13 parent_child, 4 block) and their limits to PARAMETER_VALUES (16 rows, each scoped by `order_type_id`, `source_id` SRC-0061, the original dataset).
   - Keep only rows with a value (19). The 93 blank rows become `drop_record` log rows.
6. **TECHNICAL + DISPATCH + PARTICIPANTS.Aggregation** (Changes 10-11).
   - Rename the columns with unit suffixes, and turn `N/A` into `not_applicable` (11 cells).
   - Merge DISPATCH: `Dispatch Type` maps Auto→automatic_frequency, Self→self_dispatch, N/A→not_applicable, BOA/OBP→operator_instruction. For BOA/OBP, the "BOA or Open Balancing Platform" detail goes to `notes` until R-060 adds the OBP platform and role rows.
   - Add `aggregation_level`.
   - Keep the 46 rows with a value. 14 of them belong to deprecated EEX rows: their `not_applicable` dispatch values are kept, and the rows are deprecated.
   - The record status is the lowest of the merged rows (all `draft`). Drop DISPATCH.
7. **PARTICIPANTS → ELIGIBILITY** (Change 10). Each filled yes/no cell becomes one row with `participation_role = provider`: 45 rows (`ELG-000001..045`, in ID then column order). Drop PARTICIPANTS.
8. **DESCRIPTION.** Rename the columns. Keep the 7 rows with a value. Keep `useful_references` (the 4 NESO URLs are not in SOURCES and need reading; R-040).
9. **MECHANISM_ORG_ROLE.**
   - Add `sub_market_id`.
   - A role row of a merged mechanism that duplicates a family-row role (same org, role, platform and dates) is set to `deprecated`, with a note naming the row it duplicates. That is 81 rows: 62 DSO, 5 CM T-4 and 14 EEX. `mechanism_id` is left unchanged, so the history still reads correctly.
   - A role row that is not a duplicate would instead be moved to the family row, with `sub_market_id` set. There are none in the current data.
10. **CITATIONS**: rewrite the targets per `COLUMN_MAP.csv` (321 cell changes across 201 rows).
    - `key_data` → `mechanism`, with snake_case `field_name`.
    - `dispatch.Dispatcher` → `technical.dispatcher`.
    - `participants.Aggregation` → `technical.aggregation_level`.
    - `participants.Suppliers` → `eligibility.applies`, with `record_key` = the matching ELG- ID.
    - Citations on deprecated rows stay on those rows, because the rows still exist.
11. **CHANGE_LOG.** Historical rows are **not** rewritten: they keep the table and field names of their day, as R-023 decided. The apply writes one row per changed cell or record, plus table-level `rename_table`, `drop_table` and `move_value` rows (1,295 rows, CHG-001379..002673). Validator X18 follows these rows to resolve old names (section 6).
12. **Schema.** Replace `datapackage.json` with `datapackage_phase3.json`, then validate.

### 3.5 Change 12: exactly which rows merge

**DSO: 46 rows become 25 family rows** (R-008 Finding 4). Families are grouped by operator and standard variant. 21 rows are deprecated. Notes on the grouping:
- **MEC-0076** (R-008 Change 3 on hold) is grouped as labelled (SA OU-WA), and is never chosen as a family row. Its SUB row's note says it may belong to NPg SU (J2).
- **MEC-0083/0084** become SUB rows of Sub-Market 8 (MEC-0082). Their notes are kept.

**CM.** MEC-0029 becomes the family row `Capacity Market`. MEC-0030 is deprecated. They become `auction_window` SUB rows `T-1 auction` and `T-4 auction`. MEC-0030's blank status stays blank on its SUB row; R-002 proposes `live`. No `variant_of` relationship is needed, because the SUB rows and the merge pointer record the link (J6).

**CfD.** MEC-0031 is already one row for the scheme. It is renamed `Contracts for Difference`. Its rounds (AR1..AR8, AR7a) become `allocation_round` SUB rows when R-059 converts the R-002 facts. No row merges.

**Futures.** The 17 EEX rows become 3 families: Base (7 tenors), Peak (7) and TB2 (3). Each old row becomes a `contract_tenor` SUB row with `min_contract_length = max_contract_length` set from its tenor: Day P1D, Weekend P2D, Week P7D, Month P1M, Quarter P3M, Season P6M, Year P1Y. The five ICE rows (MEC-0035..0039) are already one row per product and are not merged.

| Family row (kept, renamed) | New name | Members: old ID -> SUB row (* = deprecated) |
|---|---|---|
| MEC-0029 | Capacity Market | 0029->000001, 0030*->000002 |
| MEC-0040 | EEX GB Power Base Futures | 0040->000003, 0041*->000004, 0042*->000005, 0043*->000006, 0044*->000007, 0045*->000008, 0046*->000009 |
| MEC-0047 | EEX GB Power Peak Futures | 0047->000010, 0048*->000011, 0049*->000012, 0050*->000013, 0051*->000014, 0052*->000015, 0053*->000016 |
| MEC-0054 | EEX GB TB2 Power Futures | 0054->000017, 0055*->000018, 0056*->000019 |
| MEC-0067 | NGED Dynamic (legacy ENA product) | 0067->000020 |
| MEC-0068 | NGED Operational Utilisation, 15 min (OU-15) | 0068->000021 |
| MEC-0069 | NGED Restore (legacy ENA product) | 0069->000022 |
| MEC-0070 | NGED Scheduled Availability + Operational Utilisation, day ahead (SA OU-DA) | 0070->000023 |
| MEC-0071 | NGED Secure (legacy ENA product) | 0071->000024 |
| MEC-0072 | NGED Scheduled Utilisation (SU) | 0072->000025, 0073*->000026, 0074*->000027 |
| MEC-0075 | NPg Scheduled Utilisation (SU) | 0075->000028, 0085*->000029, 0087*->000030, 0088*->000031 |
| MEC-0077 | NPg Scheduled Availability + Operational Utilisation, week ahead (SA OU-WA) | 0076*->000032, 0077->000033, 0078*->000034, 0079*->000035, 0086*->000036 |
| MEC-0080 | NPg FlexAdvance (non-standard) | 0080->000037, 0081*->000038 |
| MEC-0082 | NPg Scheduled Availability + Operational Utilisation, 15 min (SA OU-15) | 0082->000039, 0083*->000040, 0084*->000041 |
| MEC-0089 | SPEN Operational Utilisation, 15 min (OU-15) | 0089->000042, 0090*->000043 |
| MEC-0091 | SPEN Scheduled Availability + Operational Utilisation, day ahead (SA OU-DA) | 0091->000044 |
| MEC-0092 | SPEN Scheduled Utilisation (SU) | 0092->000045, 0093*->000046 |
| MEC-0094 | SPENW Operational Utilisation, 15 min (OU-15) | 0094->000047, 0095*->000048 |
| MEC-0096 | SPENW Operational Utilisation, 2 min (OU-2) | 0096->000049, 0097*->000050 |
| MEC-0098 | SPENW Peak Reduction (PR) | 0098->000051, 0099*->000052 |
| MEC-0100 | SPENW Scheduled Utilisation (SU) | 0100->000053, 0101*->000054 |
| MEC-0102 | SPENW Variable Availability + Operational Utilisation, 15 min (VA OU-15) | 0102->000055 |
| MEC-0103 | SPENW Variable Availability + Operational Utilisation, 2 min (VA OU-2) | 0103->000056 |
| MEC-0104 | SSEN Operational Utilisation, 2 min (OU-2) | 0104->000057 |
| MEC-0105 | SSEN Scheduled Availability + Operational Utilisation, day ahead (SA OU-DA) | 0105->000058, 0106*->000059 |
| MEC-0107 | SSEN Scheduled Utilisation (SU) | 0107->000060, 0108*->000061 |
| MEC-0109 | SSEN Variable Availability + Operational Utilisation, week ahead (VA OU-WA) | 0109->000062 |
| MEC-0110 | UKPN Scheduled Availability + Operational Utilisation, day ahead (SA OU-DA) | 0110->000063 |
| MEC-0111 | UKPN Scheduled Utilisation (SU) | 0111->000064, 0112*->000065 |

On every family row:
- the old name becomes the SUB row's `name`;
- the contract length band moves to the SUB row;
- `standard_variant`, `status` and the other common columns are unchanged.

Every deprecated row keeps all its values, its citations and its role rows.

## 4. R-022 settled: contract length

- **The actual lengths go where the contract is offered.**
  - On `SUB_MARKET`, as `min_contract_length` and `max_contract_length` (ISO 8601 durations). Examples: CM T-1 P1Y..P1Y; T-4 P1Y..P15Y; CfD AR7 P15Y..P20Y; a futures tenor P1M..P1M.
  - For a scheme with no windows, as SCHEME_INFO `min/max_agreement_length` (HPC P35Y, FIT P10Y..P25Y).
- **The band stays**, as `sub_market.contract_length_band`, because FMR-SMD and the DNO statements publish only the band. `gt_year` (more than 1 year, open-ended) covers multi-year agreements (R-002 D3; R-003 D3).
- **Yes/no flags per set duration** (day / week / month / year / multi-year) are **derived in a view**, not stored. A flag is true when its duration lies between min and max, or inside the band. Storing them as well would let them drift from the lengths.
- **Validator X20.** min ≤ max is an error. Lengths outside the stated band give a warning.

## 5. Phase 4 (R-058), step by step

1. Add the Phase 4 lookups: 2 seeded and 8 header only.
2. Add the `has_*` columns to `LK_MECHANISM_CLASS` (values in `lookups/LK_MECHANISM_CLASS_subtype_columns.csv`). The mechanism class now decides which subtype tables apply (validator X1).
3. **MECHANISM.**
   - Add `jurisdiction` (required): `gb` for 110 rows and `gb_sem` for MEC-0064/0065. The two `gb_sem` values get 2 new citations (SRC-0060, high; CIT-000202..000203). `uk` is seeded for the R-003 UK-wide taxes.
   - Add `status_as_of` (blank; for R-006).
   - Add `closed_to_new_entrants_from` (blank; the R-002 D1 rows fill it: RO 2017-03-31, FIT 2019-04-01).
4. Add `INSTRUMENT_INFO`, `SCHEME_INFO` and `CHARGE_INFO`, header only. Their content comes from the pending R-002/R-003 drafts (R-059) and R-024.
5. Add `MECHANISM_RELATIONSHIP` and seed it from `RELATIONSHIP_SEED.csv`. These 32 rows are `proposed`, and each has a record-level `source_id`.
   - **28 `co_optimised_with`** rows: every pair of MEC-0001..0006, 0010 and 0011, stored once with from < to. Source SRC-0039, at the medium confidence of CIT-000186..000193 (R-041). MEC-0007 and MEC-0009 are left out because R-027 doubts them, so their notes stay.
   - **2 `settles_via`** rows: MEC-0010/0011 → MEC-0026 (Bids & Offers), source SRC-0049. These come from the "via BM" notes.
   - **2 `has_underlying`** rows: MEC-0035 → MEC-0036 (the original description, SRC-0061, medium) and MEC-0037 → MEC-0036 (inferred from the names, low). Both are flagged for R-024.
   - The relationship direction reads "from `relationship_type` to". Change 13's `underlying_of` becomes `has_underlying`, so that the options → futures example reads correctly. `inverse_label` gives the reverse reading.
6. Clear the co-optimisation and BM text from MARKET_INFO `notes` for the 8 mechanisms (8 cells), as R-023 section 5 planned. MEC-0007/0009 keep theirs.
7. Replace `datapackage.json` with the end state (59 resources) and validate. The Phase 4 change log has 177 rows (CHG-002674..002850).

## 6. Validator and build changes

`research/drafts/R-056/validate_end_state.py` implements all of these as a wrapper around the unchanged `scripts/validate.py`. R-057 should copy them into the real file.

| Rule | Change |
|---|---|
| X1 | Rewritten: a 1:1 subtype row must have a mechanism whose class allows it (`has_<table> = yes`; before Phase 4 a built-in map); a subtype row of a deprecated mechanism should itself be deprecated (warning) |
| X2 | Retired: child tables no longer copy the name |
| X3 | Reads `mechanism.standard_variant`; the warning skips deprecated rows (MEC-0076's warning goes) |
| X5 | No change needed: the open top band passes (tested) |
| X10 | Pattern adds SUB/PAR/ORD/ELG (6) and REL (4) |
| X11, X13 | Read `mechanism`; skip deprecated mechanisms and deprecated role rows |
| X14-X17 | Unchanged (`MECHANISM_CHILDREN` becomes empty) |
| X18 | `rename_table`, `drop_table` and `move_value` may leave `record_key` blank. table_name is followed through `rename_table` rows. Rows about a dropped table, or about a record that a later `drop_record` row removed, are counted as information, not warned one by one. Without this change: 24 errors (old Phase 1 name fixes on blank child rows that Phase 3 drops), 18 errors (blank keys on the new table-level rows) and 954 warnings |
| X19 (new) | Merge pointer: set only on a deprecated row; it points at a different, non-deprecated mechanism (error) |
| X20 (new) | sub_market: belongs to a non-deprecated family; `legacy_mechanism_id` is the family row or was merged into it; min ≤ max and start ≤ end (error); lengths inside the band (warning) |
| X21 (new) | parameter_values: `sub_market_id` and `order_type_id` belong to the same mechanism; valid_from ≤ valid_to (error) |
| X22 (new) | relationships: no self-links; symmetric types stored once with from < to; no duplicates (error); links to deprecated mechanisms (warning) |
| X23 (new) | `mechanism_org_role.sub_market_id` belongs to the row's mechanism (error) |
| X24 (new) | eligibility unique on (mechanism, participant_type, role); order_types unique on (mechanism, order_type) (error) |

Each new rule, and the changed X1, X14 and X18, was mutation-tested in a scratch copy (`test_r056.py`: 13 mutations, all caught).

Build (`scripts/build_sqlite.py`, R-059 / R-035):
- `v_mechanism`, `v_mechanism_full`, `v_mechanism_role`, `v_dso_variant` and `v_citation` now read `mechanism` and the new subtype tables.
- `v_mechanism` shows active rows by default and adds the merge pointer.
- New views:
  - `v_sub_market` (with family name and derived contract-length flags; R-022);
  - `v_relationship` (both directions, using `inverse_label`);
  - `v_parameter_values`;
  - `v_eligibility`;
  - `vh_record_mechanism` (extended to the new tables).
- The build should also keep the numeric `not_applicable` / `unknown` codes in a `missing_value_codes` table, because a STRICT REAL column stores them as NULL.
- The row-count check uses `mechanism`.
- The tables themselves already load with the current build functions. Tested: Phase 3 has 45 tables and 3,725 rows; Phase 4 has 59 tables and 3,946 rows; foreign keys and citation targets are OK.

## 7. Mapping files (machine-actionable)

All files are in `research/drafts/R-056/` (UTF-8 with BOM, CRLF):

| File | Content |
|---|---|
| `COLUMN_MAP.csv` | Every old column of the six mechanism files → new table.column, with its rule (rename, move, split, convert, to_*, drop_empty, drop_copy) (88 rows) |
| `ROW_MAP_MECHANISM.csv` | All 112 mechanism rows: action (keep, rename, family_row, merge), new name, merge target, new record status, SUB type and name |
| `SUB_MARKET_SEED.csv` | The 65 SUB_MARKET rows |
| `VALUE_MAP.csv` | Every value conversion (dispatch method, unit, timing, coverage, periods, block size, N/A) |
| `RELATIONSHIP_SEED.csv` | The 32 Phase 4 relationships |
| `lookups/` | 19 new lookups; additions to LK_CHANGE_TYPE and LK_CONTRACT_LENGTH_BAND; the LK_MECHANISM_CLASS subtype columns |
| `datapackage.json`, `datapackage_phase3.json` | End-state and Phase 3 schema (the data dictionary) |
| `EXPECTED_ROW_COUNTS.csv` | Rows per file now, after Phase 3 and after Phase 4 |
| `PHASE4_FACTS_FIT.csv` | Each of the 208 R-002/R-003 facts → target table and column or parameter code, unit code and fit |
| `migrate_r056.py` | `maps` regenerates the files above from `CSV/`; `build` applies them to scratch packages |
| `validate_end_state.py`, `test_r056.py`, `fit_phase4_facts.py` | Proposed rules; tests; facts fit |

## 8. Expected row counts

| Table | Now | After Phase 3 | After Phase 4 |
|---|---|---|---|
| KEY_DATA → MECHANISM | 112 | 112 (36 deprecated, 76 active) | 112 |
| MARKET_INFO | 112 | 19 | 19 |
| TECHNICAL (+ DISPATCH 112) | 112 | 46 (14 deprecated) | 46 |
| PARTICIPANTS → ELIGIBILITY | 112 | 45 | 45 |
| DESCRIPTION | 112 | 7 | 7 |
| SUB_MARKET | - | 65 | 65 |
| ORDER_TYPES | - | 17 | 17 |
| PARAMETER_VALUES | - | 16 | 16 |
| MECHANISM_RELATIONSHIP | - | - | 32 |
| INSTRUMENT_INFO / SCHEME_INFO / CHARGE_INFO | - | - | 0 / 0 / 0 |
| MECHANISM_ORG_ROLE | 245 | 245 (81 deprecated) | 245 |
| CITATIONS | 201 | 201 (re-pointed) | 203 |
| CHANGE_LOG | 1,378 | 2,673 | 2,850 |
| ORGANISATIONS / SOURCES | 37 / 61 | unchanged | unchanged |
| Lookups (files) | 23 | 32 | 42 |
| Resources | 34 | 45 | 59 |

## Changes

Changes are structural; the cell-level detail is in the mapping files (section 7). Every new row or changed value is logged in CHANGE_LOG by the apply step.

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| KEY_DATA.csv | all | (file) | KEY_DATA | MECHANISM.csv, columns per COLUMN_MAP | R-001 Q2, Q3 (SRC-0042) |
| KEY_DATA.csv | 29 family rows, MEC-0031 | Market Name | as now | `new_name` in ROW_MAP_MECHANISM | R-001 Q4, Change 12; R-008 Finding 4 (SRC-0026, SRC-0027) |
| KEY_DATA.csv | 36 merged rows | record_status / merged_into_mechanism_id | draft / (new) | deprecated / family row | R-001 Change 1a, Change 12 |
| KEY_DATA.csv | 20 DSO rows | Contract Length Band | band | moved to SUB_MARKET | R-001 Change 12; FMR-SMD (SRC-0027) |
| MARKET_INFO.csv | 19 rows | 27 columns | wide | slimmed + ORDER_TYPES + PARAMETER_VALUES | R-001 Change 9 |
| DISPATCH.csv | 46 rows | 4 columns | separate file | TECHNICAL columns | R-001 Change 10 |
| PARTICIPANTS.csv | 9 rows | 7 columns | wide | ELIGIBILITY (45 rows) + technical.aggregation_level | R-001 Change 10 |
| TECHNICAL.csv | MEC-0005, 0006, 0009, 0010, 0011 | 5 numeric columns | N/A | not_applicable (11 cells) | R-001 Change 7, 11 |
| MECHANISM_ORG_ROLE.csv | 81 rows of merged mechanisms | record_status | proposed | deprecated (duplicate of the family row's role) | R-001 Change 12 |
| CITATIONS.csv | 201 rows | table_name / record_key / field_name | old names | new names (321 cells) | R-023 section 1 |
| (new) MECHANISM.csv | all | jurisdiction | - | gb; gb_sem for MEC-0064/0065 | R-001 Q7; SRC-0060 |
| (new) MECHANISM_RELATIONSHIP.csv | REL-0001..0032 | all | - | RELATIONSHIP_SEED | SRC-0039, SRC-0049, SRC-0061 |
| MARKET_INFO.csv | MEC-0001..0006, 0010, 0011 | Notes | co-optimisation / via-BM text | blank (now relationships) | R-023 section 5; R-041 |

## Judgement calls (beyond the answered questions)

The main session decides these under the delegation. None of them loses data.

| # | Question | Recommended default |
|---|---|---|
| J1 | A family row reuses one member's ID (lowest non-anomalous) rather than a new ID for every family | Reuse. That member's citations and roles stay current, and 36 rows are deprecated instead of 82 (with 46 new IDs) |
| J2 | MEC-0076 (R-008 Change 3 on hold) is grouped as labelled under NPg SA OU-WA | Yes. If Change 3 is accepted, moving it to NPg SU is a one-cell change to its SUB row |
| J3 | Blank 1:1 subtype rows are dropped, not kept for every mechanism | Drop (Change 13: a row exists only if it applies). 433 `drop_record` log rows; no value is lost, and validator X18 learns to read them |
| J4 | New rows that only reshape original values inherit `draft`; only rows with new sourced facts (relationships) are `proposed` | Inherit. `proposed` means "sourced by a researcher", which reshaped original data is not |
| J5 | `parent_mechanism_id` (named in Change 13) is not added | Omit. SUB_MARKET and `variant_of` relationships hold the hierarchy, and one place avoids drift |
| J6 | CM T-1/T-4 are SUB_MARKET rows, with no `variant_of` relationship | Yes (Question 4) |
| J7 | Co-optimisation rows leave out MEC-0007 and MEC-0009 (R-027 doubts) | Yes. Their notes stay until R-027 |
| J8 | Dated milestones (FID, first contract, scheme end) stay as cited notes; no milestone table yet | Yes. Revisit if more cases appear (R-062) |
| J9 | `GMT` is kept literally as the gate-closure time zone | Yes. R-061 checks Europe/London |
| J10 | The relationship code is `has_underlying` (Change 13 said `underlying_of`) | Yes. It reads correctly from options to futures |

## Confidence and caveats

- **High confidence:** the mapping is lossless, and the reference build passes all schema, key and foreign-key checks, the proposed rules and a SQLite load. The row counts come from that build.
- **Facts asserted for the first time:**
  - The tenor durations (Weekend = P2D is assumed from EEX's Saturday-Sunday weekend contract; not re-read).
  - The `has_underlying` links (medium and low).
  - The `settles_via` source (SRC-0049 says NESO instructs through the BM; the payment clause was not re-read).
  - `jurisdiction`.

  They are flagged in notes and follow-ups (R-024, R-041).
- **Family names are the project's own wording.** They combine the operator's short name with the FMR-PD variant label. R-059 or the human may prefer the DNO's product name.
- **CHANGE_LOG grows by about 1,470 rows**, most of them `drop_record` (433) and citation re-pointing (321). This follows R-023's one-row-per-change rule. A grouped form would be shorter but harder to join.
- **The SQLite views are not rewritten here.** They fail until R-059 rewrites them, so R-057 should not run `build_sqlite.py` until then, or should change the views in the same commit.
- **The pending R-002/R-003 drafts** use KEY_DATA-shaped files and provisional IDs (SRC-0062.., CIT-000202..). They must be converted after R-058 (R-059). Their CITATIONS start after CIT-000203.

## Decisions (2026-11-24, main session under the human's delegation)

The main session re-ran `test_r056.py`: both phases build with 0 errors, all 13 mutations are caught,
SQLite loads with every key enforced, and no non-blank value is lost. J1-J10 take the recommended
defaults, because none of them loses data:
- J1: a family reuses a member's ID.
- J2: MEC-0076 is grouped as labelled.
- J3: blank subtype rows are dropped (logged as `drop_record`).
- J4: reshaped rows inherit `draft`.
- J5: no `parent_mechanism_id` column.
- J6: CM T-1/T-4 become sub-markets.
- J7: MEC-0007/0009 are left out of the co-optimisation rows.
- J8: milestones stay as notes (R-062).
- J9: `GMT` is kept as written (R-061).
- J10: the relationship code is `has_underlying`.

R-057 applies Phase 3, and R-058 applies Phase 4. The human may revisit any of these.

## Applied (Phase 3)

Applied on 2026-11-24 by R-057 (`scripts/apply_r057.py`, which reuses the build stage of `migrate_r056.py`). Phase 4 (R-058) is not applied.
- **Result.** 45 resources; CHANGE_LOG 2,673 rows (CHG-001379..002673 added); row counts match `EXPECTED_ROW_COUNTS.csv` (after_phase3); no non-blank old value is lost.
- **Backup.** `research/backups/2026-11-24-pre-r057/` holds the 12 changed or removed files, with `SHA256SUMS.txt`.
- **Validator.** `scripts/validate.py` carries the section 6 rules (X1, X3, X10, X11, X13, X18 adapted; X2 retired; X19-X24 added). The Phase 4-only checks (X22, and X1's `has_*` form) are in place and skip while their tables are missing. 0 errors, 8 warnings. Mutation tests: `scripts/test_validate_r057.py`.
- **Build.** `scripts/build_sqlite.py` views are rewritten (section 6 build list, except `v_relationship` and the Phase 4 `vh_record_mechanism` tables, which wait for R-058/R-059) and it keeps the numeric missing-value codes in `missing_value_codes`.
- **Differences from the draft wrapper.** None in the rule logic. The datapackage.json is written with the repository's formatter (LF, as before), not the draft's indent=1.

## Applied (Phase 4)

Applied on 2026-11-24 by R-058 (`scripts/apply_r058.py`). It starts from the Phase 3 `CSV/` and reads only the seed and lookup files in `research/drafts/R-056/`; it does not use `migrate_r056.py` (that script builds from the pre-Phase 3 files).
- **Result.** 59 resources; row counts match `EXPECTED_ROW_COUNTS.csv` (after_phase4). CHANGE_LOG 2,850 rows (CHG-002674..002850 added); CITATIONS 203 (CIT-000202/203 for `gb_sem`). The 14 new files (10 lookups, 4 tables) and the 6 changed files (LK_MECHANISM_CLASS, MECHANISM, CITATIONS, MARKET_INFO, CHANGE_LOG, datapackage.json) are byte-identical to the `build/scratch_r056/phase4/` reference build. Every other file is unchanged.
- **Data.** No non-blank cell is lost; the only cleared cells are the 8 MARKET_INFO notes (MEC-0001..0006, 0010, 0011), each covered by `co_optimised_with` rows (and `settles_via` MEC-0026 for MEC-0010/0011). MEC-0007/0009 keep their notes (J7).
- **Backup.** `research/backups/2026-11-24-pre-r058/` holds the 6 changed files, with `SHA256SUMS.txt`.
- **Validator.** X22 and the `has_*` form of X1 are required (the built-in fallback map is gone; a missing `mechanism_relationship` table or `has_*` column is an error). 0 errors, 8 warnings. Mutation tests: `scripts/test_validate_r058.py` (renamed from `test_validate_r057.py`; 33 mutations, all against the real `CSV/`).
- **Build.** `v_mechanism_relationship` (each stored row in both directions, `inverse_label` for the reverse), `vh_record_mechanism` extended to the 4 new tables, jurisdiction label in `v_mechanism`.
- **Differences from the spec.** None.
