"""Drop two provisional role rows (human decision 2026-11-24, backlog item R-054).

ONE-OFF SCRIPT, on the pattern of apply_r064.py. The human decided to drop MOR-000298 (HM Treasury as policy owner
of the Climate Change Levy, MEC-0135) and MOR-000300 (HM Treasury as policy owner of Carbon Price Support, MEC-0136).
Both are unsourced and provisional; the rule is to store only what a source supports and hold the rest for research
(R-054).

What it does
  1. Removes the two MECHANISM_ORG_ROLE rows and every CITATIONS row targeting them.
  2. Keeps ORGANISATIONS ORG-0039 (HM Treasury) and its own citation.
  3. Writes CHANGE_LOG rows (drop_record; reviewer `project owner`, decided 2026-11-24) for each removed row.

Steps: refuse to run twice; build in build/scratch_hmt_drop/ and validate; --dry-run stops there; back up the changed
files to research/backups/<date>-pre-hmt-drop/ (SHA-256 confirmed); write; re-check CSV/; on any failure restore.

Run:  python scripts/apply_hmt_drop.py --dry-run
      python scripts/apply_hmt_drop.py
"""
import argparse
import datetime
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_hmt_drop')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (parse, ser, sha, rb, Tree)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-11-24-R-059-convert-r002-r003-drafts.md'
ITEM = 'R-054'
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
TODAY = datetime.date.today().isoformat()
DROP = ['MOR-000298', 'MOR-000300']
REASON = ('Human decision 2026-11-24: drop the HM Treasury policy-owner role row; it is unsourced and provisional, '
          'and only what a source supports is stored. Held for research (R-054).')
FILES = ['MECHANISM_ORG_ROLE.csv', 'CITATIONS.csv', 'CHANGE_LOG.csv']
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build(old):
    new = {}
    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = []

    def logrow(table, key, o):
        nonlocal n
        log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, table, key, '*', 'drop_record', o, '', '', REASON, 'applied',
                    REVIEWER, DECIDED, TODAY, ''])
        n += 1

    rh, rrows = A.parse(old['MECHANISM_ORG_ROLE.csv'])
    gone = [r for r in rrows if r[0] in DROP]
    check(len(gone) == 2, 'both role rows exist')
    for r in gone:
        d = dict(zip(rh, r))
        logrow('mechanism_org_role', r[0], f"{d['mechanism_id']} {d['org_id']} {d['role']}")
    new['MECHANISM_ORG_ROLE.csv'] = A.ser(rh, [r for r in rrows if r[0] not in DROP])

    ih, irows = A.parse(old['CITATIONS.csv'])
    ti, ki = ih.index('table_name'), ih.index('record_key')
    cgone = [r for r in irows if r[ti] == 'mechanism_org_role' and r[ki] in DROP]
    for r in cgone:
        logrow('citations', r[0], f'{r[ti]} {r[ki]} {r[ih.index("field_name")]} {r[ih.index("source_id")]}')
    new['CITATIONS.csv'] = A.ser(ih, [r for r in irows if r not in cgone])
    new['CHANGE_LOG.csv'] = A.ser(ch, chrows + log)
    return new, len(cgone), len(log)


def post_checks(folder, label, old_counts, ncit, nlog):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=20)
    nerr = rep.count('ERROR')
    if nerr:
        print(rep.render([f'Validation of {folder}']))
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')
    for f, want in (('MECHANISM_ORG_ROLE.csv', old_counts['role'] - 2), ('CITATIONS.csv', old_counts['cit'] - ncit),
                    ('CHANGE_LOG.csv', old_counts['log'] + nlog)):
        got = len(A.parse(A.rb(os.path.join(folder, f)))[1])
        check(got == want, f'{label}: {f} has {got} rows ({want} expected)')
    _, rrows = A.parse(A.rb(os.path.join(folder, 'MECHANISM_ORG_ROLE.csv')))
    check(not {r[0] for r in rrows} & set(DROP), f'{label}: dropped role rows absent')
    ih, irows = A.parse(A.rb(os.path.join(folder, 'CITATIONS.csv')))
    check(not [r for r in irows if r[ih.index('table_name')] == 'mechanism_org_role'
               and r[ih.index('record_key')] in DROP], f'{label}: no citation targets the dropped rows')
    _, orows = A.parse(A.rb(os.path.join(folder, 'ORGANISATIONS.csv')))
    check('ORG-0039' in {r[0] for r in orows}, f'{label}: ORG-0039 kept')
    bad = [f for f in sorted(os.listdir(folder)) if f.endswith('.csv') and not (
        A.rb(os.path.join(folder, f)).startswith(b'\xef\xbb\xbf')
        and A.rb(os.path.join(folder, f)).count(b'\n') == A.rb(os.path.join(folder, f)).count(b'\r\n'))]
    check(not bad, f'{label}: BOM and CRLF kept in every CSV {bad}')


def main():
    ap = argparse.ArgumentParser(description='Drop MOR-000298 and MOR-000300.')
    ap.add_argument('--dry-run', action='store_true', help='build and check in build/scratch_hmt_drop/ only')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-hmt-drop')

    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM and r[6] == 'drop_record' and r[4] in DROP for r in chg):
        sys.exit('CHANGE_LOG already has the drop rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists: refusing to overwrite a backup. Nothing written.')
    old = {f: A.rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}
    old_counts = {'role': len(A.parse(old['MECHANISM_ORG_ROLE.csv'])[1]), 'cit': len(A.parse(old['CITATIONS.csv'])[1]),
                  'log': len(A.parse(old['CHANGE_LOG.csv'])[1])}

    new, ncit, nlog = build(old)
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch', old_counts, ncit, nlog)
    print(f'rows removed: 2 roles, {ncit} citations | CHANGE_LOG +{nlog}')
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK: nothing in CSV/ was changed. Scratch package: {SCRATCH}')
        return

    os.makedirs(backup)
    sums = []
    for f in FILES:
        src, dst = os.path.join(CSVD, f), os.path.join(backup, f)
        shutil.copy2(src, dst)
        h1, h2 = A.sha(A.rb(src)), A.sha(A.rb(dst))
        if h1 != h2 or h1 != A.sha(old[f]):
            sys.exit(f'Backup of {f} does not match. Nothing in CSV/ was changed.')
        sums.append(f'{h1}  {f}')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')
    print(f'Backup confirmed in {os.path.relpath(backup, ROOT)}')

    def rollback():
        for f in FILES:
            shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))

    for f in FILES:
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(new[f])
    if any(A.sha(A.rb(os.path.join(CSVD, f))) != A.sha(new[f]) for f in FILES):
        rollback()
        sys.exit('A file was not written as planned. Backup restored.')
    post_checks(CSVD, 'CSV/', old_counts, ncit, nlog)
    if not ok:
        rollback()
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: MOR-000298 and MOR-000300 dropped. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
