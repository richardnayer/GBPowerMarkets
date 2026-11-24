# R-086 Coverage report: release check and sources

Status: done, pending human review (tooling only; CSV/ unchanged).

## What changed (`scripts/coverage_report.py`)

- `--check` applies a small threshold table (`THRESHOLDS` constant near the top) and prints PASS/FAIL per check with the measured value. Exit 1 if any check fails, 0 if all pass, 2 for an unknown key in a thresholds file.
- `--thresholds FILE.json` overrides any default key (e.g. `{"min_cited_share_pct": 80}`).
- New "Sources and milestones" section in the normal report: SOURCES blank cells (`reuse_terms`, `accessed_date`, `publisher`, `version_or_date`, `archive_url`), sources not referenced by any citation or record `source_id`, and MILESTONE source coverage. `reuse_terms` and `publisher` are counted for non-internal sources only (the 3 internal sources have neither).
- The 73-resource package loads and profiles cleanly. `milestone` was already in scope (R-090); the R-089 optional columns were already in OPTIONAL.

## Result on today's data

Normal run: exit 0. `--check`: exit 1, 8 of 12 checks fail:

| Check | Measured | Default limit |
|---|---|---|
| min_cited_share_pct | 70.1 | at least 90 |
| min_filled_share_pct (non-optional columns) | 75.2 | at least 75 (passes narrowly) |
| max_live_without_summary | 89 | 0 |
| max_live_without_status | 1 (MEC-0018) | 0 |
| max_live_without_status_as_of | 73 | 0 |
| max_live_without_operator | 7 | 0 |
| max_live_without_citation | 13 | 0 |
| max_priority1_gaps | 128 | 0 |
| max_sources_blank_reuse_terms | 0 (non-internal) | 0 (pass) |
| max_sources_blank_accessed_date | 0 | 0 (pass) |
| max_sources_blank_publisher | 1 (SRC-0117) | 0 |
| max_milestones_blank_source | 0 | 0 (pass) |

Sources profile: 134 rows; blank `version_or_date` 48, blank `archive_url` 132 (both informational, not checked); 7 sources are not referenced by any citation (SRC-0027, 0057, 0122-0125, 0129). The backlog's "156 blank cells" has moved on: `accessed_date` is now complete and only the 3 internal sources lack `reuse_terms`.

## Decisions for the human (default thresholds)

1. Cited share of filled cells: 90% (today 70%). Raise to 95% or lower to 80% as you prefer.
2. Filled share of non-optional cells: 75% (today 75.2%). This is a floor to stop regressions; raise it as research proceeds.
3. Zero tolerance for live mechanisms with no summary, no status or `status_as_of`, no operator/delivery body, or no citation row.
4. Zero priority-1 gaps (includes DSO families without variant details).
5. Zero non-internal sources with blank `reuse_terms`, `accessed_date` or `publisher`; internal sources exempt.
6. Zero milestones without a `source_id`.
7. Not checked (suggest leaving informational): `archive_url` (132 blank; archiving is optional), `version_or_date`, unused sources.

Questions: should `archive_url` become a release requirement (affects R-019)? Should SRC-0117's publisher be filled (needs a sourced org)?
