#!/usr/bin/env python3
"""R-089: mutation tests for the drafted rules (X25-X27, MIL- IDs) and the new foreign keys.

  python research/drafts/R-089/apply_r089_test.py --scratch build/scratch_r089   (first)
  python research/drafts/R-089/test_r089.py

Each case copies build/scratch_r089 to build/scratch_r089_mut, changes one cell, runs the draft validator
(validate_r089.py) and checks that the expected check fires at the expected level. The baseline must give
0 errors. Never touches CSV/.
"""
import csv
import io
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import validate_r089 as V  # noqa: E402

BASE = os.path.join(ROOT, 'build', 'scratch_r089')
MUT = os.path.join(ROOT, 'build', 'scratch_r089_mut')
REL = 'build/scratch_r089_mut/datapackage.json'


def edit(fname, key, col, value):
    p = os.path.join(MUT, fname)
    with open(p, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    h = rows[0]
    hit = [r for r in rows[1:] if r[0] == key]
    assert len(hit) == 1, (fname, key)
    hit[0][h.index(col)] = value
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\r\n').writerows(rows)
    with open(p, 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


def run(changes):
    if os.path.exists(MUT):
        shutil.rmtree(MUT)
    shutil.copytree(BASE, MUT)
    for c in changes:
        edit(*c)
    report, _, _ = V.validate(V.WorkingTree(), REL, max_shown=0)
    return report.items


CASES = [
    # (name, changes, level, check substring)
    ('milestone: sub-market of another mechanism', [('MILESTONE.csv', 'MIL-000001', 'sub_market_id', 'SUB-000001')], 'ERROR', 'X25'),
    ('milestone: month precision but not the 1st', [('MILESTONE.csv', 'MIL-000001', 'date_precision', 'month')], 'ERROR', 'X25'),
    ('milestone: year precision but not 1 January', [('MILESTONE.csv', 'MIL-000002', 'date_precision', 'year')], 'ERROR', 'X25'),
    ('milestone: on a deprecated mechanism', [('MILESTONE.csv', 'MIL-000001', 'mechanism_id', 'MEC-0030')], 'ERROR', 'X25'),
    ('milestone: actual date in the future', [('MILESTONE.csv', 'MIL-000001', 'milestone_date', '2099-01-01')], 'WARN', 'X25'),
    ('milestone: planned date passed', [('MILESTONE.csv', 'MIL-000002', 'date_status', 'planned')], 'WARN', 'X25'),
    ('milestone: unknown type (foreign key)', [('MILESTONE.csv', 'MIL-000001', 'milestone_type', 'groundbreaking')], 'ERROR', 'F6'),
    ('milestone: bad ID pattern', [('MILESTONE.csv', 'MIL-000002', 'milestone_id', 'MIL-0002')], 'ERROR', 'F4'),
    ('sub-market direction differs from a one-direction family', [('SUB_MARKET.csv', 'SUB-000001', 'direction', 'up')], 'ERROR', 'X26'),
    ('sub-market direction unknown code (foreign key)', [('SUB_MARKET.csv', 'SUB-000001', 'direction', 'sideways')], 'ERROR', 'F6'),
    ('utilisation unit without utilisation payment', [('MARKET_INFO.csv', 'MEC-0001', 'utilisation_payment_unit', 'gbp_per_mwh')], 'WARN', 'X27'),
    ('availability unit without availability payment', [('MARKET_INFO.csv', 'MEC-0001', 'availability_payment', 'no')], 'WARN', 'X27'),
    ('parameter technology unknown code (foreign key)', [('PARAMETER_VALUES.csv', 'PAR-000017', 'technology', 'fusion')], 'ERROR', 'F6'),
    ('parameter zone not in the empty LK_ZONE (foreign key)', [('PARAMETER_VALUES.csv', 'PAR-000017', 'zone', 'scotland')], 'ERROR', 'F6'),
    ('clearing algorithm unknown code (foreign key)', [('MARKET_INFO.csv', 'MEC-0064', 'clearing_algorithm', 'magic')], 'ERROR', 'F6'),
    ('dangling MIL- ID in a note', [('MECHANISM.csv', 'MEC-0001', 'notes', 'see MIL-000099')], 'WARN', 'X10'),
]
CONTROLS = [  # must not raise the rule
    ('DSO family (both) with an up sub-market', [('SUB_MARKET.csv', 'SUB-000021', 'direction', 'up')], 'X26'),
    ('utilisation unit with utilisation payment', [('MARKET_INFO.csv', 'MEC-0010', 'utilisation_payment_unit', 'gbp_per_mwh')], 'X27'),
    ('year precision on 1 January', [('MILESTONE.csv', 'MIL-000002', 'date_precision', 'year'),
                                     ('MILESTONE.csv', 'MIL-000002', 'milestone_date', '2024-01-01')], 'X25'),
]


def main():
    fails = 0
    base = run([])
    ne = sum(1 for i in base if i[0] == 'ERROR')
    print(f'baseline: {ne} error(s), {len(base) - ne} warning(s)')
    fails += ne != 0
    for name, changes, level, check in CASES:
        items = run(changes)
        new = [i for i in items if i not in base]
        ok = any(i[0] == level and i[2].startswith(check) for i in new)
        fails += not ok
        print(f'{"PASS" if ok else "FAIL"}  {name}: expect {level} {check}'
              + ('' if ok else f'; got {[(i[0], i[2]) for i in new][:5]}'))
    for name, changes, check in CONTROLS:
        items = run(changes)
        new = [i for i in items if i not in base and i[2].startswith(check)]
        ok = not new
        fails += not ok
        print(f'{"PASS" if ok else "FAIL"}  control: {name}: no new {check}' + ('' if ok else f'; got {new[:3]}'))
    shutil.rmtree(MUT)
    print(f'{len(CASES) + len(CONTROLS) + 1 - fails} of {len(CASES) + len(CONTROLS) + 1} passed')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
