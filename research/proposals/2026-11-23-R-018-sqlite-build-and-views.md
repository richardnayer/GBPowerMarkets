# SQLite build with readable views
**Backlog item:** R-018
**Status:** approved 2026-11-23 (see "Human decisions" at the end).
**Date:** 2026-11-23

## Summary

`scripts/build_sqlite.py` turns `CSV/` into `build/gb_power_markets.sqlite`, with six readable views, and
writes each view to `build/views/*.csv` for Excel users. `CSV/` stays the master copy and `build/` is
git-ignored (R-001 Question 6). `CSV/`, `datapackage.json` and `scripts/validate.py` are untouched. No
external sources were used; this is engineering only.

The files delivered are:
- `scripts/build_sqlite.py` (new)
- `.gitignore` (new; one line, `build/`)

## How to run

```
python scripts/build_sqlite.py                  # build the database and the view CSVs
python scripts/build_sqlite.py --no-export      # database only
python scripts/build_sqlite.py --csv-dir PATH   # build from another folder (for example a scratch copy)
python scripts/build_sqlite.py --out PATH       # write the database somewhere else
```

Python standard library only. SQLite 3.37 or later gives STRICT tables (3.50.4 here); older versions still
build, with a note that the column types are advisory. Exit status: 0 built, 1 data failed, 2 could not run.
Then, for example: `sqlite3 build/gb_power_markets.sqlite "select * from v_mechanism limit 5"`, or open any
`build/views/*.csv` in Excel (UTF-8 with BOM, CRLF).

### What the build does

1. Runs the validator (imported from `scripts/validate.py`, using its typed reader) on the folder. Any
   error stops the build and prints the validator's report. Warnings (18 today) are counted only.
2. Creates 27 tables, one per resource, with the CSV header names as quoted column names (for example
   `"Market Name"`). Type mapping follows R-010 section 5: string, date, time, datetime, duration and any
   become TEXT; integer, year and boolean become INTEGER; number becomes REAL. `required` becomes NOT NULL,
   `unique` becomes UNIQUE, `primaryKey` becomes PRIMARY KEY, and each foreign key becomes a FOREIGN KEY
   (ORGANISATIONS self-references included). Tables are STRICT, so SQLite rejects a wrong-typed value.
3. Loads in dependency order inside one transaction with `PRAGMA foreign_keys=ON` and
   `defer_foreign_keys=ON`. A blank cell becomes NULL. A non-blank cell that does not cast to its type is a
   build error. `PRAGMA foreign_key_check` then runs, and any violation fails the build and names the table,
   row key and missing parent.
4. Adds an index on every foreign-key column set, creates the views, and checks that each table has the same
   row count as its CSV and that `v_mechanism` has one row per mechanism (112).
5. Builds into `gb_power_markets.sqlite.tmp` and renames on success. Each run deletes any older output first
   (after validation passes), so there is never a half-built file. If validation fails, the previous
   output is left as it was.

## Views

All are named `v_*`; `vh_*` are helpers used by them. Coded columns show the **lookup label under the
original column name** (for example `"Mechanism Class"` shows "System operator ancillary service" and not
`so_ancillary_service`). The code is still in the base table.

| View | Rows | What it shows |
|---|---|---|
| `v_mechanism` | 112 | One row per mechanism. All KEY_DATA columns with labels, then `Operator or Delivery Body`, `Operators`, `Delivery Bodies`, `Policy Owners`, `Market Platforms`, `Dispatch Platforms` (names from MECHANISM_ORG_ROLE), then `Notes`. |
| `v_mechanism_full` | 112 | KEY_DATA, MARKET_INFO, TECHNICAL, DISPATCH, PARTICIPANTS and DESCRIPTION side by side, 60 columns, codes as labels. The repeated `ID` and `Market Name` appear once; the four `Notes` columns become `Notes`, `Market Info Notes`, `Technical Notes` and `Participants Notes`. Column names are generated from the schema, so new columns appear automatically. |
| `v_mechanism_role` | 245 | One row per role: `Role ID`, `ID`, `Market Name`, `Organisation ID`, `Organisation`, `Role`, `Platform`, `Valid From`, `Valid To`, `Source ID`, `Source Title`, `Source URL`, `Notes`. Shows every role, current or not. |
| `v_dso_variant` | 45 | DSO mechanisms that have a Standard Variant (MEC-0076 has none and is on hold): operators, variant label and code, product label, whether the product is `standard` or `nearest product only`, and the variant's fit, payment structure, response time and instruction timing. |
| `v_organisation` | 37 | Organisation with type label, parent and predecessor names, dates, registry ID, number of mechanisms with a role, source title. |
| `v_platform` | 7 | Platform with operator name, URL, and how many mechanisms use it as market platform and as dispatch platform. |

Design choices:
- **Several organisations in one role** are joined with `; `, each name once, alphabetical, in `v_mechanism`
  only. Today this happens for market platforms (for example MEC-0001, `NESO Enduring Auction Capability (EAC);
  NESO Single Markets Platform (SMP)`). Operators are single-valued in the data, but the same rule would apply.
- **Platform roles** show the LK_PLATFORM label when the role row names one, and the organisation name when
  not (so the column reads as platform names, as asked).
- **"Current"**: `v_mechanism` uses roles whose `valid_to` is blank or not yet reached and whose
  `valid_from` is blank or past, tested against `date('now')` when the view is queried. No role has a
  `valid_to` today, so current = all.
- `Operator or Delivery Body` is the two roles combined; `Operators` and `Delivery Bodies` are also given
  separately. It is blank for 2 mechanisms: the OTC rows (rule X13 allows this).
- **Sorting**: `group_concat` order is not guaranteed by SQLite, but the helper view sorts first and SQLite
  keeps that order when the outer query is an aggregate. Output was checked to be alphabetical.
- Unlooked-up text codes remain as codes in `v_dso_variant` (for example `not_applicable`) until R-032 adds
  lookups for them.
- A fresh SQLite connection has foreign keys off. Anyone editing the generated file should run
  `PRAGMA foreign_keys = ON`; the build itself enforces them.

## Tests (run 2026-11-23)

1. **Current data:** `python scripts/build_sqlite.py` gives "Built ... 27 tables, 8 views (incl. vh_ helpers)"
   (6 `v_*` and 2 `vh_*`), 6 view CSVs, exit 0, `PRAGMA foreign_key_check` empty. `python scripts/validate.py`
   is still 0 errors, 18 warnings.
2. **Broken foreign key:** scratch copy with KEY_DATA MEC-0001 `Category` set to `no_such_category`. Exit 1,
   no database written, message: `ERROR [F6 foreign key] MEC-0001: 'no_such_category' not found (Category -> lk_category.code)`.
3. **Broken type:** scratch copy with MARKET_INFO MEC-0001 `Max Parents per Child` set to `abc`. Exit 1:
   `ERROR [F3 type] line 2 (MEC-0001), 'Max Parents per Child': 'abc' is not an integer (type integer)`.
4. **The build's own checks, validator bypassed** (by patching the validator to drop F3/F6 errors, to show the
   second layer works on its own): the same two scratch copies fail with
   `broken reference(s): key_data (MEC-0001): Category = 'no_such_category' does not exist in lk_category` and
   `type problem in market_info (MEC-0001): 'abc' is not a valid integer`.

### Sample queries

Query 1, mechanisms with names in place of codes:
```
select "ID","Market Name","Mechanism Class","Status","Operator or Delivery Body","Market Platforms","Dispatch Platforms"
from v_mechanism where "ID" in ('MEC-0001','MEC-0035','MEC-0067','MEC-0090');
```
```
MEC-0001  Dynamic Containment High  System operator ancillary service  Live  National Energy System Operator Limited  NESO Enduring Auction Capability (EAC); NESO Single Markets Platform (SMP)  (null)
MEC-0035  UK Base Electricity 1x Season Options  Exchange-traded derivative  Live  ICE Futures Europe  (null)  (null)
MEC-0067  Dynamic LT  DSO flexibility service  Live  National Grid Electricity Distribution  NGED Market Gateway; Piclo Flex  Flexible Power portal
MEC-0090  Operational Utilisation - 15 Minutes  DSO flexibility service  Live  SP Energy Networks  ElectronConnect  ElectronConnect
```

Query 2, count by class (`select "Mechanism Class", count(*) from v_mechanism group by 1 order by 2 desc`):
```
DSO flexibility service 46 | System operator ancillary service 27 | Exchange-traded derivative 22 | Exchange auction 8
Revenue support scheme 2 | Over-the-counter (bilateral) contract 2 | Exchange continuous trading 2 | Capacity mechanism 2 | Balancing Mechanism 1
```

Query 3, roles for one mechanism (`select "Market Name","Organisation","Role","Platform","Source Title" from v_mechanism_role where ID='MEC-0001'`):
```
Dynamic Containment High  National Energy System Operator Limited  Operator         (null)                                   Enduring Auction Capability (EAC)
Dynamic Containment High  National Energy System Operator Limited  Market platform  NESO Enduring Auction Capability (EAC)  Enduring Auction Capability (EAC)
Dynamic Containment High  National Energy System Operator Limited  Market platform  NESO Single Markets Platform (SMP)      Single Markets Platform
```

Query 4, DSO variants (`select "ID","Standard Variant","Product","Product Basis" from v_dso_variant limit 3`, after MEC-0067):
```
MEC-0067  Dynamic (legacy ENA product)                Scheduled Availability + Operational Utilisation (SA+OU)  nearest product only
MEC-0068  OU-15: Operational Utilisation, 15 min      Operational Utilisation (OU)                              standard
MEC-0069  Restore (legacy ENA product)                Operational Utilisation (OU)                              nearest product only
```

Query 5, platforms (`select "Platform","Operator","Mechanisms (Market Platform)","Mechanisms (Dispatch Platform)" from v_platform`, 4 of 7 rows):
```
ElectronConnect                         Chaddenwych Services Limited              21  15
Flexible Power portal                   National Grid Electricity Distribution     0  14
NESO Enduring Auction Capability (EAC)  National Energy System Operator Limited   10   0
NGED Market Gateway                     National Grid Electricity Distribution     8   0
```

Query 6, the wide view (`... from v_mechanism_full where "ID"='MEC-0001'`):
```
Dynamic Containment High  Single buyer (one-to-many)  Sealed (closed) double-sided auction  Pay-as-clear (uniform price)  Self-dispatched  Within one GSP Group
```

## Decisions for the human

- **D1. Column names.** The build keeps the CSV headers (quoted), as asked. Names such as
  `"Max. Initiation Time [s]"` need quoting in SQL. I recommend deferring snake_case to Phase 3, so the
  build, the views and the CSV stay aligned; the build handles any name, so the later rename is a change
  in `CSV/` and the view definitions only. Approve (defer) or ask for it now.
- **D2. Labels under the original column names in views.** Recommended for readability. The alternative is
  both (`"Status"` code and `"Status Label"`), which doubles the width. Approve or choose.
- **D3. Definition of "current" role** (`valid_to` blank or not yet reached). Approve or give another rule.
- **D4. When to run the build.** In the pre-commit hook (R-034) or only at release (R-019)? I recommend
  release and on demand: it adds nothing to the validator's checks.
- **D5. Extra `build_info` table** (build date, git commit, row counts) so a published SQLite file says where
  it came from. Not added, because the brief was one table per resource. Say if wanted.

## Confidence and caveats
- Tested on SQLite 3.50.4 and one Python install on Windows only; the code has nothing platform specific.
- A view CSV cell starting with `=` would be read by Excel as a formula. No cell does today.
- The script sets `sys.dont_write_bytecode` so that running it leaves no `scripts/__pycache__`. Running
  `validate.py` or other scripts may still create one, and `.gitignore` has only `build/`, as instructed.
  Consider adding `__pycache__/` (a human decision).

## Human decisions (2026-11-23)

- **D1-D4:** approved as recommended. Column names stay as in the CSVs until Phase 3. Views show labels
  under the original column names. A role is current if `valid_to` is blank or not yet reached. The
  build runs on demand and at release, not in the pre-commit hook.
- **D5:** add `build_info` (main session's recommendation, approved). Done: it holds the build time,
  the git commit, whether `CSV/` had uncommitted changes, the package name, the SQLite version and the
  row count per table.
- **`.gitignore`:** `__pycache__/` added.
- **Main-session review fix (approved):** the view export used to delete every `.csv` in its folder,
  and `build()` can be called with any `export_dir`. It now deletes only its own `v_*.csv` files.
  Tested: an unrelated CSV in `build/views/` survives a rebuild.
