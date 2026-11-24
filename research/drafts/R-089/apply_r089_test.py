#!/usr/bin/env python3
"""R-089: apply the structure drafts to a SCRATCH copy of CSV/ (test only; never CSV/).

  python research/drafts/R-089/build_r089.py
  python research/drafts/R-089/apply_r089_test.py --scratch build/scratch_r089
  python scripts/validate.py --package build/scratch_r089/datapackage.json              (unchanged rules)
  python research/drafts/R-089/validate_r089.py --package build/scratch_r089/datapackage.json  (+ X25-X27)
  python scripts/build_sqlite.py --csv-dir build/scratch_r089 --out build/scratch_r089/test.sqlite --no-export
  python research/drafts/R-089/build_sqlite_r089.py --csv-dir build/scratch_r089 --out build/scratch_r089/test_r089.sqlite --no-export
  python research/drafts/R-089/test_r089.py

Refuses to write into CSV/. It writes CHANGE_LOG rows as the real apply step would (add_table, add_column,
rename_column, drop_column, drop_record, add_record, set_value), so the real apply after the human's
decisions can reuse it with the real dates. Decisions not taken are simply left out of schema_r089.json and
the draft files.
"""
import argparse
import copy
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
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import apply_r058 as A  # noqa: E402  (dumps: the repository's datapackage.json formatter)

PROPOSAL = 'research/proposals/2026-11-24-R-089-structure-completeness.md'
REASON = 'R-089 structure completeness check (scratch test of the recommended options)'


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
    ap.add_argument('--scratch', required=True, help='scratch folder under build/, relative to the repository root')
    ap.add_argument('--date', default='2026-11-24')
    a = ap.parse_args()
    scratch = os.path.normpath(os.path.join(ROOT, a.scratch))
    if os.path.normcase(scratch) == os.path.normcase(CSVD) or not scratch.startswith(os.path.join(ROOT, 'build')):
        sys.exit('refusing: the scratch folder must be under build/ and not CSV/')
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    shutil.copytree(CSVD, scratch)
    P = lambda name: os.path.join(scratch, name)  # noqa: E731
    with open(P('datapackage.json'), encoding='utf-8') as fh:
        pkg = json.load(fh)
    with open(os.path.join(HERE, 'schema_r089.json'), encoding='utf-8') as fh:
        S = json.load(fh)
    res = {r['name']: r for r in pkg['resources']}
    hdr, log = rd(P('CHANGE_LOG.csv'))
    nxt = max(int(r['change_id'].split('-')[1]) for r in log) + 1
    new_log = []

    def logrow(table, key, field, ctype, old='', new='', src=''):
        nonlocal nxt
        new_log.append({'change_id': f'CHG-{nxt:06d}', 'backlog_item': 'R-089', 'proposal_file': PROPOSAL,
                        'table_name': table, 'record_key': key, 'field_name': field, 'change_type': ctype,
                        'old_value': old, 'new_value': new, 'source_id': src, 'reason': REASON,
                        'status': 'applied', 'reviewer': 'project owner', 'decided_date': a.date,
                        'applied_date': a.date, 'legacy_log_row': ''})
        nxt += 1

    def append_rows(fname, draft_path):
        th, trows = rd(P(fname))
        dh, drows = rd(draft_path)
        if dh != th:
            sys.exit(f'{draft_path}: header {dh} differs from {fname} {th}')
        key = th[0]
        have = {r[key] for r in trows}
        for r in drows:
            if r[key] in have:
                sys.exit(f'{draft_path}: key {r[key]} already exists in {fname}')
            have.add(r[key])
            trows.append(r)
            name = os.path.splitext(fname)[0].lower()
            logrow(name, r[key], '*', 'add_record', '', r.get('label') or r.get('title') or r.get('milestone_type') or r[key],
                   r.get('source_id', '') if name != 'sources' else '')
        wr(P(fname), th, trows)
        return len(drows)

    counts = {}
    # 1. sources first (the lookups cite them)
    counts['SOURCES'] = append_rows('SOURCES.csv', os.path.join(HERE, 'SOURCES.csv'))

    # 2. lookups: new resources (cloned from an existing header-only lookup), seeded empty ones, additions
    template = res['lk_instrument_type']
    lk_dir = os.path.join(HERE, 'lookups')
    for name in S['new_lookups']:
        rname = name.lower()
        if rname in res:
            sys.exit(f'{rname} already exists')
        r = copy.deepcopy(template)
        title, desc = S['lookup_desc'][name]
        r['name'], r['path'], r['title'] = rname, name + '.csv', title
        r['description'] = desc + ' Lookup table (R-001 Change 6): columns code, label, definition, source_id. To add a value, add a row with a sourced definition.'
        pkg['resources'].append(r)
        res[rname] = r
        shutil.copyfile(os.path.join(lk_dir, name + '.csv'), P(name + '.csv'))
        logrow(rname, '', '', 'add_table', '', name + '.csv')
        _, rows = rd(P(name + '.csv'))
        for row in rows:
            logrow(rname, row['code'], '*', 'add_record', '', row['label'], row['source_id'])
        counts[name] = len(rows)
    for name in ('LK_INSTRUMENT_TYPE', 'LK_LOAD_SHAPE', 'LK_SETTLEMENT_TYPE'):     # header-only since R-058
        counts[name] = append_rows(name + '.csv', os.path.join(lk_dir, name + '.csv'))
        res[name.lower()]['description'] = res[name.lower()]['description'].replace(
            'Codes to be added by R-059/R-024.', 'Seeded by R-089 (D6); R-024, R-078 and R-079 add codes with a source.')
    for name in ('LK_ORG_ROLE', 'LK_ORG_TYPE', 'LK_MECHANISM_CLASS', 'LK_RELATIONSHIP_TYPE'):
        counts[name] = append_rows(name + '.csv', os.path.join(lk_dir, name + '_additions.csv'))

    # 3. new tables
    rec_fields = [copy.deepcopy(f) for f in res['sub_market']['schema']['fields'] if f['name'] in
                  ('record_status', 'last_verified_date', 'last_verified_by')]
    rec_fk = [copy.deepcopy(k) for k in res['sub_market']['schema']['foreignKeys'] if k['fields'] == ['record_status']]
    for t in S['new_tables']:
        t['schema']['fields'] += rec_fields          # the three record columns, as on every mechanism table
        t['schema']['foreignKeys'] += rec_fk
        pkg['resources'].append(t)
        res[t['name']] = t
        shutil.copyfile(os.path.join(HERE, t['path']), P(t['path']))
        logrow(t['name'], '', '', 'add_table', '', t['path'])
        _, rows = rd(P(t['path']))
        for row in rows:
            logrow(t['name'], row[t['schema']['primaryKey'][0]], '*', 'add_record', '', row['milestone_type'], row['source_id'])
        counts[t['path']] = len(rows)

    # 4. renamed fields (before the additions that are placed after them)
    for rn in S['rename_fields']:
        r = res[rn['resource']]
        f = [x for x in r['schema']['fields'] if x['name'] == rn['old']][0]
        f['name'], f['description'] = rn['new'], rn['description']
        for k in r['schema'].get('foreignKeys', []):
            k['fields'] = [rn['new'] if x == rn['old'] else x for x in k['fields']]
        th, trows = rd(P(r['path']))
        th = [rn['new'] if h == rn['old'] else h for h in th]
        for row in trows:
            row[rn['new']] = row.pop(rn['old'])
        wr(P(r['path']), th, trows)
        ch, crows = rd(P('CITATIONS.csv'))
        for c in crows:
            if c['table_name'] == rn['resource'] and c['field_name'] == rn['old']:
                c['field_name'] = rn['new']
        wr(P('CITATIONS.csv'), ch, crows)
        logrow(rn['resource'], '', rn['old'], 'rename_column', rn['old'], rn['new'])
    for ad in S['add_fields']:
        r = res[ad['resource']]
        names = [x['name'] for x in r['schema']['fields']]
        after = ad['after'] if ad['after'] in names else [x['new'] for x in S['rename_fields'] if x['old'] == ad['after']][0]
        i = names.index(after) + 1
        r['schema']['fields'].insert(i, ad['field'])
        r['schema'].setdefault('foreignKeys', []).append(ad['fk'])
        th, trows = rd(P(r['path']))
        th.insert(th.index(after) + 1, ad['field']['name'])
        for row in trows:
            row[ad['field']['name']] = ''
        wr(P(r['path']), th, trows)
        logrow(ad['resource'], '', ad['field']['name'], 'add_column', '', ad['field']['name'])
    for dr in S['drop_fields']:
        r = res[dr['resource']]
        r['schema']['fields'] = [x for x in r['schema']['fields'] if x['name'] != dr['field']]
        th, trows = rd(P(r['path']))
        old = {row[th[0]]: row[dr['field']] for row in trows if row[dr['field']]}
        th = [h for h in th if h != dr['field']]
        for k, v in old.items():
            logrow(dr['resource'], k, dr['field'], 'set_value', v, '')
        # a 1:1 row that is left with no value at all is dropped (a row exists only if it holds a value)
        keep, gone = [], []
        for row in trows:
            row.pop(dr['field'])
            vals = [row[h] for h in th[1:] if h not in ('record_status', 'last_verified_date', 'last_verified_by')]
            (keep if any(vals) else gone).append(row)
        for row in gone:
            logrow(dr['resource'], row[th[0]], '*', 'drop_record', 'record with no value after dropping ' + dr['field'], '')
        wr(P(r['path']), th, keep)
        logrow(dr['resource'], '', dr['field'], 'drop_column', dr['field'], '')
        counts[f'{dr["resource"]} rows dropped'] = len(gone)
    for name, d in S['resource_descriptions'].items():
        res[name]['description'] = d
    touched = sorted({x['resource'] for x in S['add_fields'] + S['rename_fields'] + S['drop_fields']}
                     | set(S['resource_descriptions']) | {'lk_instrument_type', 'lk_load_shape', 'lk_settlement_type'})
    for name in touched:
        logrow(name, '', '*', 'schema_change', '', 'datapackage.json: field or description changes (R-089)')

    # 5. parameter_values: technology out of the free-text qualifier
    th, trows = rd(P('PARAMETER_VALUES.csv'))
    _, edits = rd(os.path.join(HERE, 'PARAMETER_VALUES_technology_edits.csv'))
    byid = {r['parameter_value_id']: r for r in trows}
    for e in edits:
        r = byid[e['parameter_value_id']]
        if r['qualifier'] != e['old_qualifier']:
            sys.exit(f'{e["parameter_value_id"]}: qualifier is {r["qualifier"]!r}, expected {e["old_qualifier"]!r}')
        r['technology'] = e['technology']
        logrow('parameter_values', r['parameter_value_id'], 'technology', 'set_value', '', e['technology'], r['source_id'])
        if e['new_qualifier'] != r['qualifier']:
            logrow('parameter_values', r['parameter_value_id'], 'qualifier', 'set_value', r['qualifier'], e['new_qualifier'], r['source_id'])
            r['qualifier'] = e['new_qualifier']
    wr(P('PARAMETER_VALUES.csv'), th, trows)
    counts['PARAMETER_VALUES edits'] = len(edits)

    # 6. citations
    counts['CITATIONS'] = append_rows('CITATIONS.csv', os.path.join(HERE, 'CITATIONS.csv'))

    # 7. change log and descriptor
    wr(P('CHANGE_LOG.csv'), hdr, log + new_log)
    with open(P('datapackage.json'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(A.dumps(pkg) + '\n')
    for k, v in counts.items():
        print(f'{k}: {v}')
    print(f'resources: {len(pkg["resources"])}; CHANGE_LOG: +{len(new_log)} rows '
          f'({new_log[0]["change_id"]}..{new_log[-1]["change_id"]})')


if __name__ == '__main__':
    main()
