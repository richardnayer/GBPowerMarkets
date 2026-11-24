#!/usr/bin/env python3
"""R-059: apply the converted R-002 and R-003 drafts to a SCRATCH copy of CSV/ (test only; never CSV/).

  python research/drafts/R-059/apply_r059_test.py --scratch build/scratch_r059
  python scripts/validate.py --package build/scratch_r059/datapackage.json
  python scripts/build_sqlite.py --csv-dir build/scratch_r059 --out build/scratch_r059/test.sqlite --no-export

Refuses to write into CSV/ itself. Order: R-002, then R-003 (each folder: lookups, then core rows, then
subtype and long tables, then EDITS.csv). CHANGE_LOG rows are written as the real apply step would
(add_record per new row, set_value per edit). The real apply (after the human decides R-002 D1-D9 and
R-003 D1-D9) should reuse this script with the real dates and a reviewer.
"""
import argparse
import csv
import io
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
CSVD = os.path.join(ROOT, 'CSV')
PROPOSAL = 'research/proposals/2026-11-24-R-059-convert-r002-r003-drafts.md'
ORDER = ['LK_MECHANISM_CLASS', 'LK_CATEGORY', 'LK_COMMODITY', 'LK_ORG_TYPE', 'LK_ALLOCATION_METHOD', 'LK_INDEXATION',
         'LK_PRICE_BASIS', 'LK_INDUSTRY_CODE', 'LK_TARIFF_PERIOD', 'LK_PARTICIPANT_TYPE', 'LK_PARAMETER',
         'ORGANISATIONS', 'SOURCES', 'MECHANISM', 'SUB_MARKET', 'SCHEME_INFO', 'CHARGE_INFO', 'ELIGIBILITY',
         'PARAMETER_VALUES', 'MECHANISM_ORG_ROLE', 'MECHANISM_RELATIONSHIP', 'CITATIONS']


def rd(path):
    with open(path, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    return rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]


def wr(path, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    for r in rows:
        w.writerow([r.get(h, '') for h in header])
    with open(path, 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scratch', required=True, help='scratch folder, relative to the repository root')
    ap.add_argument('--date', default='2026-11-24')
    a = ap.parse_args()
    scratch = os.path.normpath(os.path.join(ROOT, a.scratch))
    if os.path.normcase(scratch) == os.path.normcase(CSVD) or not scratch.startswith(os.path.join(ROOT, 'build')):
        sys.exit('refusing: the scratch folder must be under build/ and not CSV/')
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    shutil.copytree(CSVD, scratch)
    pkg = json.load(open(os.path.join(scratch, 'datapackage.json'), encoding='utf-8'))
    pk = {r['name']: r['schema']['primaryKey'] for r in pkg['resources']}
    pk = {k: (v if isinstance(v, str) else v[0]) for k, v in pk.items()}
    hdr, log = rd(os.path.join(scratch, 'CHANGE_LOG.csv'))
    nxt = max(int(r['change_id'].split('-')[1]) for r in log) + 1
    new_log = []

    def logrow(table, key, field, ctype, old, new, src, reason):
        nonlocal nxt
        new_log.append({'change_id': f'CHG-{nxt:06d}', 'backlog_item': 'R-059', 'proposal_file': PROPOSAL,
                        'table_name': table, 'record_key': key, 'field_name': field, 'change_type': ctype,
                        'old_value': old, 'new_value': new, 'source_id': src, 'reason': reason,
                        'status': 'applied', 'reviewer': 'project owner', 'decided_date': a.date,
                        'applied_date': a.date, 'legacy_log_row': ''})
        nxt += 1

    counts = {}
    for draft in ('R-002', 'R-003'):
        folder = os.path.join(HERE, draft)
        for name in ORDER:
            p = os.path.join(folder, name + '.csv')
            if not os.path.exists(p):
                continue
            th, trows = rd(os.path.join(scratch, name + '.csv'))
            dh, drows = rd(p)
            if dh != th:
                sys.exit(f'{draft}/{name}.csv: header differs from CSV/{name}.csv\n  draft {dh}\n  table {th}')
            key = pk[name.lower()]
            have = {r[key] for r in trows}
            for r in drows:
                if r[key] in have:
                    sys.exit(f'{draft}/{name}.csv: key {r[key]} already exists')
                have.add(r[key])
                trows.append(r)
                logrow(name.lower(), r[key], '*', 'add_record', '', r.get('name') or r.get('code') or r.get('title') or r[key],
                       r.get('source_id', '') if name not in ('SOURCES',) else '', f'{draft} draft converted by R-059')
            wr(os.path.join(scratch, name + '.csv'), th, trows)
            counts[(draft, name)] = len(drows)
        pe = os.path.join(folder, 'EDITS.csv')
        if os.path.exists(pe):
            _, edits = rd(pe)
            for e in edits:
                name = e['table_name'].upper()
                th, trows = rd(os.path.join(scratch, name + '.csv'))
                key = pk[name.lower()]
                row = [r for r in trows if r[key] == e['record_key']]
                if len(row) != 1:
                    sys.exit(f'edit: {name} {e["record_key"]} not found')
                if row[0][e['column']] != e['old_value']:
                    sys.exit(f'edit: {name} {e["record_key"]}.{e["column"]} is {row[0][e["column"]]!r}, expected {e["old_value"]!r}')
                row[0][e['column']] = e['new_value']
                wr(os.path.join(scratch, name + '.csv'), th, trows)
                logrow(e['table_name'], e['record_key'], e['column'], 'set_value', e['old_value'], e['new_value'],
                       e['source_id'], e['reason'])
            counts[(draft, 'EDITS')] = len(edits)
    wr(os.path.join(scratch, 'CHANGE_LOG.csv'), hdr, log + new_log)
    for k, v in counts.items():
        print(f'{k[0]} {k[1]}: {v}')
    print(f'CHANGE_LOG: +{len(new_log)} rows')


if __name__ == '__main__':
    main()
