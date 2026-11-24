"""Apply R-032: lookups for the remaining coded columns, and SOURCES.publisher as a foreign key (human 2026-11-24).

ONE-OFF SCRIPT, on the pattern of apply_hmt_drop.py. Takes the drafts in research/drafts/R-032/ with the human's
decisions: D1-D4 and D6-D8 approved as recommended; D5: UK Parliament is dropped for now, so ORG-0045, SRC-0145,
CIT-000807 and the `legislature` org type are left out, and SRC-0117's publisher is left blank (a warning, not an
error) until R-096 confirms it.

What it does
  1. Adds 6 lookups (LK_SOURCE_TYPE, LK_DOC_TYPE, LK_PRODUCT_FIT, LK_PAYMENT_STRUCTURE,
     LK_AVAILABILITY_REFINEMENT, LK_UTILISATION_INSTRUCTION_TIMING) and their resources and foreign keys.
  2. Adds 4 org-type codes, ORG-0041..0044, SRC-0140..0144 and SRC-0146, CIT-000800..000806.
  3. Sets SOURCES.publisher to an ORG- ID for 16 sources; blank for SRC-0042, SRC-0061 (internal) and SRC-0117.
  4. datapackage.json: publisher becomes optional with a foreign key to organisations; field descriptions updated.
     Written with the repository formatter (apply_r058.dumps), which round-trips the file.
  5. CHANGE_LOG rows for every change.
The script changes to validate.py (X7) and build_sqlite.py (FK cycle) are made in the same commit, not here.

Run:  python scripts/apply_r032.py --dry-run
      python scripts/apply_r032.py
"""
import argparse
import copy
import datetime
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
DRAFTS = os.path.join(ROOT, 'research', 'drafts', 'R-032')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r032_apply')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (parse, ser, sha, rb, Tree, dumps)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-11-24-R-032-lookups-and-publisher-fk.md'
ITEM = 'R-032'
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
TODAY = datetime.date.today().isoformat()
LOOKUPS = ['LK_SOURCE_TYPE.csv', 'LK_DOC_TYPE.csv', 'LK_PRODUCT_FIT.csv', 'LK_PAYMENT_STRUCTURE.csv',
           'LK_AVAILABILITY_REFINEMENT.csv', 'LK_UTILISATION_INSTRUCTION_TIMING.csv']
DROP = {'ORG-0045', 'SRC-0145', 'CIT-000807', 'legislature'}
REASON = 'R-032 approved by the human 2026-11-24 (D1-D4, D6-D8; D5: UK Parliament dropped for now).'
SRC0117_NOTE = (' Publisher left blank (R-032 D5, human decision 2026-11-24): UK Parliament is not added to '
                'ORGANISATIONS until its page is read (R-096).')
PUB_DESC = ('Publisher of the source: an ORG- ID in ORGANISATIONS (foreign key since R-032). Blank for internal '
            'sources, or while the publisher is not yet confirmed (a warning; scripts/validate.py X7).')
FILES = LOOKUPS + ['LK_ORG_TYPE.csv', 'ORGANISATIONS.csv', 'SOURCES.csv', 'CITATIONS.csv', 'CHANGE_LOG.csv',
                   'datapackage.json']
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def draft(name):
    return A.parse(A.rb(os.path.join(DRAFTS, name)))


def build(old):
    new = {}
    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = []

    def add(table, key, field, ctype, o='', nv='', src=''):
        nonlocal n
        log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, table, key, field, ctype, o, nv, src, REASON, 'applied',
                    REVIEWER, DECIDED, TODAY, ''])
        n += 1

    # 1. lookups
    for f in LOOKUPS:
        check(f not in old, f'{f} does not exist yet')
        h, rows = draft(f)
        check(h == ['code', 'label', 'definition', 'source_id'], f'{f}: lookup header')
        new[f] = A.ser(h, rows)
        table = f[:-4].lower()
        add(table, '', '', 'add_table', '', f'{len(rows)} rows')
        for r in rows:
            add(table, r[0], '*', 'add_record', '', '', r[3])

    # 2. rows appended
    for f, dname, table in (('LK_ORG_TYPE.csv', 'LK_ORG_TYPE_additions.csv', 'lk_org_type'),
                            ('ORGANISATIONS.csv', 'ORGANISATIONS_additions.csv', 'organisations'),
                            ('SOURCES.csv', 'SOURCES_additions.csv', 'sources'),
                            ('CITATIONS.csv', 'CITATIONS.csv', 'citations')):
        h, rows = A.parse(old[f])
        dh, drows = draft(dname)
        check(dh == h, f'{dname}: header matches {f}')
        keep = [r for r in drows if r[0] not in DROP]
        check(not {r[0] for r in rows} & {r[0] for r in keep}, f'{f}: no key clash')
        for r in keep:
            add(table, r[0], '*', 'add_record')
        new[f] = (h, rows + keep)

    # 3. publisher edits
    sh, srows = new['SOURCES.csv']
    pi, ni = sh.index('publisher'), sh.index('notes')
    eh, edits = draft('SOURCES_publisher_edits.csv')
    byid = {r[0]: r for r in srows}
    for e in edits:
        d = dict(zip(eh, e))
        sid, val = d['source_id'], d['new_value']
        if sid == 'SRC-0117':
            val = ''
        r = byid[sid]
        check(r[pi] == d['old_value'], f'{sid}: publisher was {d["old_value"]!r}')
        add('sources', sid, 'publisher', 'set_value', r[pi], val)
        r[pi] = val
    r = byid['SRC-0117']
    add('sources', 'SRC-0117', 'notes', 'set_value', '', SRC0117_NOTE.strip())
    r[ni] = r[ni] + SRC0117_NOTE
    for f in ('LK_ORG_TYPE.csv', 'ORGANISATIONS.csv', 'SOURCES.csv', 'CITATIONS.csv'):
        new[f] = A.ser(*new[f])

    # 4. datapackage
    pkg = json.loads(old['datapackage.json'].decode('utf-8'))
    check(A.dumps(pkg) + '\n' == old['datapackage.json'].decode('utf-8'), 'datapackage.json round-trips')
    frag = json.loads(A.rb(os.path.join(DRAFTS, 'datapackage_fragment.json')).decode('utf-8'))
    res = {r['name']: r for r in pkg['resources']}
    for r in frag['new_resources']:
        check(r['name'] not in res, f'resource {r["name"]} is new')
        pkg['resources'].append(r)
    res = {r['name']: r for r in pkg['resources']}
    for c in frag['changed_fields']:
        fld = [x for x in res[c['resource']]['schema']['fields'] if x['name'] == c['field']][0]
        fld['description'] = c['description']
        if c['resource'] == 'sources' and c['field'] == 'publisher':
            fld['description'] = PUB_DESC
            fld['constraints'] = copy.deepcopy(c['constraints'])
        elif 'pattern' in fld.get('constraints', {}):
            del fld['constraints']['pattern']   # a foreign key now checks the value
    for fk in frag['new_foreign_keys']:
        res[fk['resource']]['schema'].setdefault('foreignKeys', []).append(
            {'fields': fk['fields'], 'reference': fk['reference']})
    add('datapackage', '', '', 'schema_change', f'{len(res) - len(LOOKUPS)} resources',
        f'{len(res)} resources; 7 foreign keys added; sources.publisher optional')
    new['datapackage.json'] = (A.dumps(pkg) + '\n').encode('utf-8')

    new['CHANGE_LOG.csv'] = A.ser(ch, chrows + log)
    return new, len(log)


def post_checks(folder, label, nlog, old):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=30)
    nerr = rep.count('ERROR')
    print(rep.render([f'Validation of {folder}']) if nerr else '', end='')
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')
    got = len(A.parse(A.rb(os.path.join(folder, 'CHANGE_LOG.csv')))[1])
    want = len(A.parse(old['CHANGE_LOG.csv'])[1]) + nlog
    check(got == want, f'{label}: CHANGE_LOG has {got} rows ({want} expected)')
    sh, srows = A.parse(A.rb(os.path.join(folder, 'SOURCES.csv')))
    pi = sh.index('publisher')
    names = [r[0] for r in srows if r[pi] and not r[pi].startswith('ORG-')]
    check(not names, f'{label}: no publisher is a plain name {names}')
    blank = sorted(r[0] for r in srows if not r[pi])
    check(blank == ['SRC-0042', 'SRC-0061', 'SRC-0117'], f'{label}: blank publishers {blank}')
    _, orows = A.parse(A.rb(os.path.join(folder, 'ORGANISATIONS.csv')))
    check('ORG-0045' not in {r[0] for r in orows}, f'{label}: ORG-0045 not added')


def main():
    ap = argparse.ArgumentParser(description='Apply R-032.')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r032')
    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM and r[2] == PROPOSAL for r in chg):
        sys.exit('CHANGE_LOG already has R-032 rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists. Nothing written.')
    old = {f: A.rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}

    new, nlog = build(old)
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch', nlog, old)
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK: CHANGE_LOG +{nlog}. Scratch package: {SCRATCH}')
        return

    os.makedirs(backup)
    existing = [f for f in FILES if f in old]
    sums = []
    for f in existing:
        src, dst = os.path.join(CSVD, f), os.path.join(backup, f)
        shutil.copy2(src, dst)
        if A.sha(A.rb(dst)) != A.sha(old[f]):
            sys.exit(f'Backup of {f} does not match. Nothing in CSV/ was changed.')
        sums.append(f'{A.sha(old[f])}  {f}')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')

    def rollback():
        for f in existing:
            shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))
        for f in LOOKUPS:
            if os.path.exists(os.path.join(CSVD, f)):
                os.remove(os.path.join(CSVD, f))

    for f in FILES:
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(new[f])
    post_checks(CSVD, 'CSV/', nlog, old)
    if not ok:
        rollback()
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: R-032, CHANGE_LOG +{nlog}. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
