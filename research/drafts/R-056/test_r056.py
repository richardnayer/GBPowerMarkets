#!/usr/bin/env python3
"""R-056 tests (draft). Run from the repository root after `migrate_r056.py maps` and `build`:

  python research/drafts/R-056/test_r056.py [build/scratch_r056]

1. Mutation tests: each mutation of a copy of the Phase 4 package must raise the named rule in
   validate_end_state.py; the unmutated copy must pass.
2. SQLite load: the Phase 3 and Phase 4 packages load into SQLite with every key and foreign key
   enforced (scripts/build_sqlite.py functions; the R-018 views are not built, because they still
   read key_data and are rewritten by R-059).
3. Losslessness: every non-blank cell of the six old mechanism files is found in the new package
   (as the same value, or as its mapped value), so nothing is dropped.
"""
import csv
import io
import os
import shutil
import sqlite3
import sys
import contextlib

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_end_state  # noqa: E402,F401  (patches validate)
import validate as V  # noqa: E402
import build_sqlite as B  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else 'build/scratch_r056'


def rd(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        rows = list(csv.reader(f))
    return rows[0], rows[1:]


def wr(path, header, rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\r\n').writerows([header] + rows)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        f.write(buf.getvalue())


def mutate(d, fname, key, col, value):
    h, rows = rd(os.path.join(d, fname))
    for r in rows:
        if r[0] == key:
            r[h.index(col)] = value
    wr(os.path.join(d, fname), h, rows)


def run(relpkg):
    report, pkg, tables = V.validate(V.WorkingTree(), relpkg, max_shown=0)
    return report


MUTATIONS = [
    ('X19 merge', 'MECHANISM.csv', 'MEC-0073', 'record_status', 'draft'),
    ('X19 merge', 'MECHANISM.csv', 'MEC-0073', 'merged_into_mechanism_id', 'MEC-0074'),
    ('X20 sub-market', 'SUB_MARKET.csv', 'SUB-000001', 'legacy_mechanism_id', 'MEC-0031'),
    ('X20 sub-market', 'SUB_MARKET.csv', 'SUB-000003', 'min_contract_length', 'P2Y'),
    ('X21 parameter', 'PARAMETER_VALUES.csv', 'PAR-000001', 'mechanism_id', 'MEC-0058'),
    ('X22 relationship', 'MECHANISM_RELATIONSHIP.csv', 'REL-0001', 'from_mechanism_id', 'MEC-0009'),
    ('X22 relationship', 'MECHANISM_RELATIONSHIP.csv', 'REL-0029', 'to_mechanism_id', 'MEC-0010'),
    ('X23 role sub-market', 'MECHANISM_ORG_ROLE.csv', 'MOR-000001', 'sub_market_id', 'SUB-000001'),
    ('X1 subtype', 'MARKET_INFO.csv', 'MEC-0062', 'mechanism_id', 'MEC-0031'),
    ('F6 foreign key', 'MECHANISM.csv', 'MEC-0001', 'jurisdiction', 'mars'),
    ('F3 type', 'TECHNICAL.csv', 'MEC-0001', 'max_initiation_time_s', 'N/A'),
    ('X14 citation target', 'CITATIONS.csv', 'CIT-000001', 'field_name', 'Standard Variant'),
    ('X18 change log', 'CHANGE_LOG.csv', 'CHG-001406', 'record_key', 'MEC-9999'),
]


def main():
    base = os.path.join(ROOT, OUT, 'phase4')
    mut = os.path.join(ROOT, OUT, 'mutation')
    fails = 0
    rep = run(f'{OUT}/phase4/datapackage.json')
    print(f'baseline phase4: {rep.count("ERROR")} errors, {rep.count("WARN")} warnings')
    fails += rep.count('ERROR') > 0
    for check, fname, key, col, val in MUTATIONS:
        shutil.rmtree(mut, ignore_errors=True)
        shutil.copytree(base, mut)
        mutate(mut, fname, key, col, val)
        rep = run(f'{OUT}/mutation/datapackage.json')
        hit = any(check in line for line in rep.render([]).splitlines() if 'ERROR' in line)
        print(f'  {"ok  " if hit else "FAIL"} {check:22s} {fname} {key}.{col} = {val!r}')
        fails += not hit
    shutil.rmtree(mut, ignore_errors=True)

    # SQLite load (tables, keys, foreign keys, citation targets)
    for phase in ('phase3', 'phase4'):
        d = os.path.join(ROOT, OUT, phase)
        with contextlib.redirect_stdout(io.StringIO()):
            report, pkg, tables = V.validate(B.DirTree(d), 'datapackage.json', max_shown=20)
        con = sqlite3.connect(':memory:')
        con.execute('PRAGMA foreign_keys = ON')
        order = B.load_order(pkg['resources'])
        by = {r['name']: r for r in pkg['resources']}
        con.execute('BEGIN')
        con.execute('PRAGMA defer_foreign_keys = ON')
        for n in order:
            con.execute(B.create_table_sql(by[n], True))
        B.load_tables(con, pkg, tables, order)
        B.check_foreign_keys(con, pkg, tables)
        B.check_citation_targets(con, pkg)
        con.execute('COMMIT')
        n = sum(con.execute(f'SELECT COUNT(*) FROM "{r["name"]}"').fetchone()[0] for r in pkg['resources'])
        print(f'SQLite {phase}: {len(pkg["resources"])} tables, {n} rows loaded, foreign keys and citation targets OK')

    # Losslessness: every non-blank old value appears in the Phase 4 package
    new_vals = set()
    for f in os.listdir(base):
        if f.endswith('.csv'):
            h, rows = rd(os.path.join(base, f))
            for r in rows:
                for v in r:
                    new_vals.add(v)
                    for part in v.split(';'):
                        new_vals.add(part)
    mapped = {'N/A': 'not_applicable', 'GBP/MW/h': 'gbp_per_mw_h', 'Auto': 'automatic_frequency',
              'BOA/OBP': 'operator_instruction', 'Self': 'self_dispatch'}
    missing = []
    skip_cols = {'Market Timing', 'Period Coverage', 'Market Period [mins]', 'Settlement Period [mins]',
                 'Maximum Block Size', 'Parent-Child Orders', 'Block Orders', 'BMUs', 'Non-BMUs',
                 'Generation', 'Demand', 'Storage', 'Suppliers'}   # split or reshaped: checked by the build
    for f in ('KEY_DATA', 'MARKET_INFO', 'TECHNICAL', 'DISPATCH', 'PARTICIPANTS', 'DESCRIPTION'):
        h, rows = rd(os.path.join(ROOT, 'CSV', f + '.csv'))
        for r in rows:
            for col, v in zip(h, r):
                if v and col not in skip_cols and mapped.get(v, v) not in new_vals:
                    missing.append((f, r[0], col, v[:60]))
    print(f'losslessness: {len(missing)} old non-blank values not found' + (f': {missing[:10]}' if missing else ''))
    fails += bool(missing)
    print('RESULT:', 'PASS' if not fails else f'{fails} FAILURE(S)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
