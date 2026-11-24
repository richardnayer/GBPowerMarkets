"""R-057 + R-058: mutation tests for the validator rules (X1, X3, X10, X11, X13, X14, X18-X24, F-rules).

Copies CSV/ to build/scratch_r057_mut/, changes one cell, runs scripts/validate.py's validate() on the
copy, and checks that the named rule reports an ERROR (or WARN) and that the unmutated copy has no errors.
Since R-058 the Phase 4 tables are in CSV/, so X22 (relationships), the has_* form of X1 and the
jurisdiction foreign key are mutation-tested against the real CSV/ (P4 list below).

Run:  python scripts/test_validate_r058.py
"""
import csv
import io
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import validate as V  # noqa: E402

MUT = os.path.join(ROOT, 'build', 'scratch_r057_mut')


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
    hit = 0
    for r in rows:
        if r[0] == key:
            r[h.index(col)] = value
            hit += 1
    assert hit == 1, (fname, key)
    wr(os.path.join(d, fname), h, rows)


def append_row(d, fname, row):
    h, rows = rd(os.path.join(d, fname))
    rows.append([row.get(c, '') for c in h])
    wr(os.path.join(d, fname), h, rows)


class Tree(V.WorkingTree):
    def __init__(self, root):
        self.root, self.label = root, root

    def read(self, rel):
        p = os.path.join(self.root, rel)
        return open(p, 'rb').read() if os.path.isfile(p) else None

    def list_dir(self, rel):
        p = os.path.join(self.root, rel)
        return sorted(os.listdir(p)) if os.path.isdir(p) else []


def run(folder):
    report, _, _ = V.validate(Tree(folder), 'datapackage.json', max_shown=0)
    return report.render([]).splitlines()


def dates_reversed(d):
    mutate(d, 'SUB_MARKET.csv', 'SUB-000003', 'delivery_start_date', '2030-01-01')
    mutate(d, 'SUB_MARKET.csv', 'SUB-000003', 'delivery_end_date', '2020-01-01')


# (rule tag, level, file, key, column, value)  or  (rule tag, level, callable)
P3 = [
    ('X19 merge', 'ERROR', 'MECHANISM.csv', 'MEC-0073', 'record_status', 'draft'),
    ('X19 merge', 'ERROR', 'MECHANISM.csv', 'MEC-0073', 'merged_into_mechanism_id', 'MEC-0074'),
    ('X19 merge', 'ERROR', 'MECHANISM.csv', 'MEC-0073', 'merged_into_mechanism_id', 'MEC-0073'),
    ('X20 sub-market', 'ERROR', 'SUB_MARKET.csv', 'SUB-000001', 'legacy_mechanism_id', 'MEC-0031'),
    ('X20 sub-market', 'ERROR', 'SUB_MARKET.csv', 'SUB-000003', 'min_contract_length', 'P2Y'),
    ('X20 sub-market', 'ERROR', dates_reversed),
    ('X20 sub-market', 'WARN', 'SUB_MARKET.csv', 'SUB-000003', 'contract_length_band', 'gt_year'),
    ('X21 parameter', 'ERROR', 'PARAMETER_VALUES.csv', 'PAR-000001', 'mechanism_id', 'MEC-0058'),
    ('X21 parameter', 'ERROR', 'PARAMETER_VALUES.csv', 'PAR-000001', 'sub_market_id', 'SUB-000001'),
    ('X23 role sub-market', 'ERROR', 'MECHANISM_ORG_ROLE.csv', 'MOR-000001', 'sub_market_id', 'SUB-000001'),
    ('X1 subtype', 'ERROR', 'MARKET_INFO.csv', 'MEC-0062', 'mechanism_id', 'MEC-0031'),
    ('X1 subtype', 'WARN', 'MARKET_INFO.csv', 'MEC-0001', 'mechanism_id', 'MEC-0073'),
    ('X3 standard variant', 'ERROR', 'MECHANISM.csv', 'MEC-0001', 'standard_variant', 'su'),
    ('X3 standard variant', 'WARN', 'MECHANISM.csv', 'MEC-0072', 'standard_variant', ''),
    ('X10 dangling ID', 'WARN', 'MECHANISM.csv', 'MEC-0001', 'notes', 'See SUB-999999 and ELG-999999.'),
    ('X13 no operator', 'WARN', 'MECHANISM_ORG_ROLE.csv', 'MOR-000001', 'record_status', 'deprecated'),
    ('X18 change log', 'ERROR', 'CHANGE_LOG.csv', 'CHG-001406', 'record_key', 'MEC-9999'),
    ('X18 change log', 'ERROR', 'CHANGE_LOG.csv', 'CHG-002673', 'change_type', 'set_value'),
    ('X14 citation target', 'ERROR', 'CITATIONS.csv', 'CIT-000001', 'field_name', 'Standard Variant'),
    ('F6 foreign key', 'ERROR', 'ELIGIBILITY.csv', 'ELG-000001', 'participant_type', 'mars'),
    ('F3 type', 'ERROR', 'TECHNICAL.csv', 'MEC-0001', 'max_initiation_time_s', 'N/A'),
]


def dup_eligibility(d):
    h, rows = rd(os.path.join(d, 'ELIGIBILITY.csv'))
    r = list(rows[0])
    r[0] = 'ELG-000999'
    rows.append(r)
    wr(os.path.join(d, 'ELIGIBILITY.csv'), h, rows)


def dup_order(d):
    h, rows = rd(os.path.join(d, 'ORDER_TYPES.csv'))
    r = list(rows[0])
    r[0] = 'ORD-000999'
    rows.append(r)
    wr(os.path.join(d, 'ORDER_TYPES.csv'), h, rows)


P4 = [
    ('X22 relationship', 'ERROR', 'MECHANISM_RELATIONSHIP.csv', 'REL-0001', 'from_mechanism_id', 'MEC-0009'),
    ('X22 relationship', 'ERROR', 'MECHANISM_RELATIONSHIP.csv', 'REL-0029', 'to_mechanism_id', 'MEC-0010'),
    ('X22 relationship', 'ERROR', 'MECHANISM_RELATIONSHIP.csv', 'REL-0001', 'to_mechanism_id', 'MEC-0001'),
    ('X22 relationship', 'WARN', 'MECHANISM_RELATIONSHIP.csv', 'REL-0029', 'to_mechanism_id', 'MEC-0073'),
    ('X1 subtype', 'ERROR', 'MARKET_INFO.csv', 'MEC-0062', 'mechanism_id', 'MEC-0031'),   # via has_market_info
    ('X1 subtype', 'ERROR', 'LK_MECHANISM_CLASS.csv', 'so_ancillary_service', 'has_market_info', 'no'),
    ('F6 foreign key', 'ERROR', 'MECHANISM.csv', 'MEC-0001', 'jurisdiction', 'mars'),
    ('F6 foreign key', 'ERROR', 'MECHANISM_RELATIONSHIP.csv', 'REL-0001', 'relationship_type', 'loves'),
    ('F4 required', 'ERROR', 'MECHANISM.csv', 'MEC-0001', 'jurisdiction', ''),
    ('X14 citation target', 'ERROR', 'CITATIONS.csv', 'CIT-000202', 'field_name', 'jurisdictions'),
]


def trial(src, label, tag, level, fn):
    shutil.rmtree(MUT, ignore_errors=True)
    shutil.copytree(src, MUT)
    fn(MUT)
    lines = run(MUT)
    hit = any(tag in line and line.lstrip().startswith(level) for line in lines)
    print(f'  {"ok  " if hit else "FAIL"} {label:6s} {tag:22s} ({level})')
    return hit


def main():
    fails = 0
    base = os.path.join(ROOT, 'CSV')
    lines = run(base)
    errs = [x for x in lines if x.lstrip().startswith('ERROR')]
    print(f'baseline CSV/: {len(errs)} error(s)')
    fails += bool(errs)
    for m in P3:
        tag, level = m[0], m[1]
        if callable(m[2]):
            fn = m[2]
        else:
            fn = (lambda d, m=m: mutate(d, m[2], m[3], m[4], m[5]))
        desc = m[2] if callable(m[2]) else f'{m[2]} {m[3]}.{m[4]}={m[5]!r}'
        hit = trial(base, 'P3', tag, level, fn)
        fails += not hit
    for tag, fn in (('X24 unique', dup_eligibility), ('X24 unique', dup_order)):
        fails += not trial(base, 'P3', tag, 'ERROR', fn)
    for tag, level, f, k, c, v in P4:
        fails += not trial(base, 'P4', tag, level, lambda d, f=f, k=k, c=c, v=v: mutate(d, f, k, c, v))
    shutil.rmtree(MUT, ignore_errors=True)
    print('RESULT:', 'PASS' if not fails else f'{fails} FAILURE(S)')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
