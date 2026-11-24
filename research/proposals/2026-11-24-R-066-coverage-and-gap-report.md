# Coverage and gap report (script, first results, backlog re-ordering)
**Backlog item:** R-066
**Status:** pending review
**Date:** 2026-11-24

## Summary
`scripts/coverage_report.py` (stdlib only, about 0.7 s) reads `CSV/` through `CSV/datapackage.json`, reusing `read_table` from `scripts/validate.py`. It counts only non-deprecated mechanisms (101 of 137 `mechanism` rows) and the rows of other tables that belong to them. It prints a text summary and writes three CSVs to `build/coverage/` (git-ignored): `gaps.csv` (one row per gap, with priority, gap type, mechanism, table, column, detail and the backlog item that covers it), `columns.csv` and `mechanisms.csv` (one completeness line per mechanism). Options: `--no-columns`, `--package`, `--out`. No change to `CSV/`. The "How to fill the database" note in the backlog gains a line pointing to it.

Note: R-066 asked for `build/coverage.md` and `build/coverage.csv`; the layout was changed to the folder `build/coverage/` as the task instructed. The R-074 text still says `build/coverage.md`; it should read `build/coverage/gaps.csv` (see re-ordering below).

## Definitions
- **filled**: a value other than blank, `not_applicable` or `unknown`. **blank** = not yet researched.
- **cited**: a filled value with a `supports` CITATIONS row for that field (or `*`), or on a row with a record-level `source_id`. Confidence is the best among the field's supports citations. This matches validator X17.
- Gap priorities: 1 = blocks use of a mechanism (no summary, no status, no citation at all, DSO without variant details); 2 = a core fact is missing; 3 = detail.

## Headline numbers (run on 2026-11-24)
| Measure | Value |
|---|---|
| Non-deprecated mechanisms | 101 (live 93, planned 7, blank 1) |
| Classes | so_ancillary_service 27, dso_flexibility 25, revenue_support_scheme 10, exchange_derivative 8, exchange_auction 8, policy_levy 8, others 15 |
| Filled / blank / n.a. or unknown cells (all profiled tables) | 5,079 / 3,406 / 99 |
| Filled cells with a supports citation or record source_id | 68%; supports citations: 410 high, 153 medium, 25 low; 2,916 covered only by a record `source_id` |
| `mechanism` table: filled values cited | 29% (769 filled) |
| `market_info` cited | 20%; `technical` 14%; `sub_market` 4%; `eligibility` 8%; `order_types` 0%; `description` 0% |
| `scheme_info`, `charge_info`, `parameter_values`, `mechanism_relationship`, `mechanism_org_role` | 100% (from R-064: citations or record source_id) |
| Mechanisms with a summary paragraph | 3 of 101 (7 description rows, 4 with no summary text) |
| Mechanisms with `status_as_of` | 28 of 101 (all 28 are the R-002/R-003 government and charge mechanisms; none of the NESO, DSO, exchange or futures rows) |
| Mechanisms with no citation row at all | 14 (NESO MEC-0008, 0012..0015 and others, plus the Balancing Mechanism) |

Weakest columns (0% cited, many filled): `direction` (51 filled), all `market_info` gate-closure, period and delivery-window columns, `availability_payment`, `utilisation_payment`, `payment_unit`, all numeric `technical` columns, `dispatch_method`, `pre_fault`, `post_fault`. `technical` is 32 rows with 247 blank cells; `sub_market` has 646 blank cells (mostly contract lengths, lead times and delivery dates: 53 sub-markets have no contract length).

## Gap counts by type (`gaps.csv`)
| Priority | Gap type | Count | Covered by |
|---|---|---|---|
| P1 | no_description | 98 | R-004 |
| P1 | dso_no_variant_details (no market_info or technical row on the family) | 25 | R-015 |
| P1 | no_citations_at_all | 14 | R-074..R-077 |
| P1 | blank_status (MEC-0018) | 1 | R-006 |
| P2 | missing_subtype_row (market_info 44, technical 41, instrument_info 10) | 95 | R-015, R-024, R-078, R-079, R-074..R-077 |
| P2 | no_status_date | 72 | R-006 |
| P2 | uncited_values (mostly below half cited) | 57 (+30 at P3) | R-074..R-077, R-068..R-073 |
| P2 | no_parameter_values (the 12 R-064 schemes, charges and ETS) | 12 | R-052, R-045, R-050, R-065, R-067 |
| P2 | no_operator (HPC, Sizewell C RAB, DPA, H2 power, WCfD, DUoS, CM supplier charge) | 7 | R-051, R-054; for the schemes, a new item |
| P3 | blank_cells in existing subtype rows | 72 | R-074..R-077 |
| P3 | no_contract_length | 53 | R-068..R-073, R-080 |
| P3 | no_eligibility | 77 | R-074..R-077 and the class items |

Note: no_sub_market found nothing (DSO families and the CM all have sub-markets); `dso_no_variant` found nothing (all 25 DSO families have a `standard_variant`, including the legacy ones).

## Top gaps (what research should do first)
1. 98 of 101 mechanisms have no summary paragraph (R-004).
2. 25 DSO families have no payment or response-time details at all (no market_info, no technical row) (R-015).
3. 73 mechanisms have no `status_as_of`, so none of the NESO, DSO, exchange and futures statuses is dated (R-006), and MEC-0018 has no status.
4. 14 mechanisms have no citation row (13 NESO services and the Balancing Mechanism), and the NESO rows are 14-20% cited overall (R-074..R-077).
5. Outside the DSO families (gap 2), 16 NESO and BM mechanisms have no `technical` row and 19 have no `market_info` row (17 NESO services, the BM and one continuous market).
6. 8 exchange futures families and the 2 OTC contracts have no `instrument_info` (R-024, R-078, R-079).
7. 12 R-064 mechanisms (schemes, charges, ETS, certificates) have no dated values in `parameter_values` (R-052, R-045, R-050, R-065, R-067).
8. 7 of those have no operator or delivery body (X13 warnings); the CfD-type schemes need a source for the counterparty.
9. 53 sub-markets have no contract length (DSO and NESO windows).
10. `eligibility`: 77 mechanisms have no rows and only 8% of the 264 filled values are cited; `direction` is 0% cited.

## Suggested re-ordering of the backlog (proposed, not applied)
The numbers support these changes:
1. **Move R-006 batches 2 and 3 up to P1, next to R-004.** Only 28 of 101 mechanisms have a status date, none of them NESO, DSO or exchange. A status without a date cannot be reviewed; the three dated batches are cheap (one page read per service).
2. **Merge R-074..R-077 with a "technical and market_info for NESO services" item, or add one:** the NESO services have the largest blocks of blank cells (15 `technical` and 17 `market_info` rows missing for NESO services, 1 each for the BM) as well as the lowest citation share. R-074..R-077 as written only cite existing values; add "fill the missing rows" to their scope. Rank them above R-067 and R-065 (auction history), which add depth to mechanisms that already have the core facts.
3. **Keep R-015 at P1** (25 DSO families with no details), and run it before R-068..R-073, which depend on its pattern.
4. **Add a P2 item for the 7 operator-less R-064 schemes and 12 schemes with no dated values** (counterparty and delivery-body roles for HPC, Sizewell C RAB, DPA, H2 power, WCfD; first rates). It is currently only implied by R-045, R-050, R-051, R-052, R-054. Added as R-085.
5. **Re-label R-066's use in R-074:** change `build/coverage.md` to `build/coverage/gaps.csv` (a typo-level edit).
6. **Demote R-040, R-041 and R-042 (P3) unchanged**; the report shows they affect a handful of cells.
7. **Add to R-066-style follow-up (R-086, P3):** an optional `--check` mode (exit 1 when a threshold is missed) so a pre-release gate can use the numbers; and extending the report to the ORGANISATIONS and SOURCES `reuse_terms` gaps (156 blank cells in `sources`, relevant to R-019).

## Caveats
- A blank cell can be correct (the value may not exist); the script counts it as "not researched", as the project does. The `OPTIONAL` list in the script excludes columns where blank is normal (notes, dates, scope columns) from the blank-cell gaps, though not from the per-column counts.
- `gaps.csv` rows for `uncited_values` and `blank_cells` summarise one mechanism (and table), not each cell. Per-cell counts are in `columns.csv`.
- "Cited" for tables with a record `source_id` (PARAMETER_VALUES, roles, relationships, ORGANISATIONS, SOURCES) is 100% by construction; the report shows the split ("recsrc"). It cannot judge whether a cited source supports the value.
- No data is changed; the script has not been added to the pre-commit hook.
