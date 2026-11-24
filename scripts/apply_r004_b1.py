"""Apply R-004 batch 1: DESCRIPTION summaries for MEC-0001..0009 (human approval 2026-11-24).

ONE-OFF SCRIPT, on the pattern of apply_hmt_drop.py. Appends the drafts in research/drafts/R-004/batch1/
(DESCRIPTION 9 rows, SOURCES SRC-0120/0121, CITATIONS CIT-000715..000731) to CSV/ unchanged, and writes one
CHANGE_LOG add_record row per added row (reviewer `project owner`). Record status stays `proposed`.

Steps: refuse to run twice; build in build/scratch_r004_b1_apply/ and validate; --dry-run stops there; back up the
changed files to research/backups/<date>-pre-r004-b1/ (SHA-256 confirmed); write; re-check CSV/; on failure restore.

Run:  python scripts/apply_r004_b1.py --dry-run
      python scripts/apply_r004_b1.py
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
DRAFTS = os.path.join(ROOT, 'research', 'drafts', 'R-004', 'batch1')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r004_b1_apply')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (parse, ser, sha, rb, Tree)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-11-24-R-004-description-batch1.md'
ITEM = 'R-004'
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
TODAY = datetime.date.today().isoformat()
TABLES = [('DESCRIPTION.csv', 'description'), ('SOURCES.csv', 'sources'), ('CITATIONS.csv', 'citations')]
FILES = [f for f, _ in TABLES] + ['CHANGE_LOG.csv']
REASON = 'R-004 batch 1 approved by the human 2026-11-24; summary drafted from primary sources, cited.'
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build(old):
    new, added = {}, {}
    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = []
    for f, table in TABLES:
        h, rows = A.parse(old[f])
        dh, drows = A.parse(A.rb(os.path.join(DRAFTS, f)))
        check(dh == h, f'{f}: draft header matches CSV/')
        clash = {r[0] for r in rows} & {r[0] for r in drows}
        check(not clash, f'{f}: no key clash {sorted(clash)}')
        for r in drows:
            log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, table, r[0], '*', 'add_record', '', '', '', REASON,
                        'applied', REVIEWER, DECIDED, TODAY, ''])
            n += 1
        new[f] = A.ser(h, rows + drows)
        added[f] = len(drows)
    new['CHANGE_LOG.csv'] = A.ser(ch, chrows + log)
    added['CHANGE_LOG.csv'] = len(log)
    return new, added


def post_checks(folder, label, old_counts, added):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=20)
    nerr = rep.count('ERROR')
    if nerr:
        print(rep.render([f'Validation of {folder}']))
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')
    for f in FILES:
        got = len(A.parse(A.rb(os.path.join(folder, f)))[1])
        check(got == old_counts[f] + added[f], f'{label}: {f} has {got} rows ({old_counts[f] + added[f]} expected)')
    bad = [f for f in sorted(os.listdir(folder)) if f.endswith('.csv') and not (
        A.rb(os.path.join(folder, f)).startswith(b'\xef\xbb\xbf')
        and A.rb(os.path.join(folder, f)).count(b'\n') == A.rb(os.path.join(folder, f)).count(b'\r\n'))]
    check(not bad, f'{label}: BOM and CRLF kept in every CSV {bad}')


def main():
    ap = argparse.ArgumentParser(description='Apply R-004 batch 1.')
    ap.add_argument('--dry-run', action='store_true', help='build and check in the scratch folder only')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r004-b1')

    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM and r[6] == 'add_record' and r[2] == PROPOSAL for r in chg):
        sys.exit('CHANGE_LOG already has the batch 1 rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists: refusing to overwrite a backup. Nothing written.')
    old = {f: A.rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}
    old_counts = {f: len(A.parse(old[f])[1]) for f in FILES}

    new, added = build(old)
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch', old_counts, added)
    print('rows added: ' + ', '.join(f'{f} +{k}' for f, k in added.items()))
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
    post_checks(CSVD, 'CSV/', old_counts, added)
    if not ok:
        rollback()
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: R-004 batch 1. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
