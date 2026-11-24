"""R-090: apply R-089 (structure completeness), all 16 decisions approved by the human on 2026-11-24.

ONE-OFF SCRIPT. Builds the end state in build/scratch_r090/ with the reviewed draft builder
research/drafts/R-089/apply_r089_test.py (it copies CSV/ and applies schema_r089.json, the lookups, MILESTONE, the
PARAMETER_VALUES technology edits, SOURCES and CITATIONS, logging each change), then:
  - sets the publisher of SRC-0123 and SRC-0127 to ORG-0042 (legislation.gov.uk; R-032 made publisher a foreign key)
    and leaves SRC-0129 (internal) blank, with CHANGE_LOG rows;
  - validates with scripts/validate.py (which must already carry validate_r089.patch: X25-X27).
Then backs up every file it changes or removes to research/backups/<date>-pre-r090/ (SHA-256), mirrors the scratch
folder into CSV/, re-validates, and restores the backup on failure.

Run:  python scripts/apply_r090.py --dry-run
      python scripts/apply_r090.py
"""
import argparse
import datetime
import importlib.util
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
SCRATCH_REL = os.path.join('build', 'scratch_r090')
SCRATCH = os.path.join(ROOT, SCRATCH_REL)
DRAFT = os.path.join(ROOT, 'research', 'drafts', 'R-089', 'apply_r089_test.py')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402
import validate as V          # noqa: E402

TODAY = datetime.date.today().isoformat()
REASON = 'R-089 decisions D1-D16 approved by the human 2026-11-24; applied by R-090.'
PUBLISHERS = {'SRC-0123': 'ORG-0042', 'SRC-0127': 'ORG-0042', 'SRC-0129': ''}
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build():
    spec = importlib.util.spec_from_file_location('apply_r089_test', DRAFT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.REASON = REASON
    argv = sys.argv
    sys.argv = [DRAFT, '--scratch', SCRATCH_REL, '--date', TODAY]
    try:
        m.main()
    finally:
        sys.argv = argv
    # publishers (R-032 rule)
    P = lambda f: os.path.join(SCRATCH, f)  # noqa: E731
    sh, srows = A.parse(A.rb(P('SOURCES.csv')))
    ch, crows = A.parse(A.rb(P('CHANGE_LOG.csv')))
    n = max(int(r[0].split('-')[1]) for r in crows) + 1
    pi = sh.index('publisher')
    for r in srows:
        if r[0] in PUBLISHERS:
            crows.append([f'CHG-{n:06d}', 'R-090', 'research/proposals/2026-11-24-R-089-structure-completeness.md',
                          'sources', r[0], 'publisher', 'set_value', r[pi], PUBLISHERS[r[0]], '',
                          'R-032 rule: publisher is an ORG- ID (blank for internal sources). ' + REASON, 'applied',
                          'project owner', '2026-11-24', TODAY, ''])
            n += 1
            r[pi] = PUBLISHERS[r[0]]
    with open(P('SOURCES.csv'), 'wb') as fh:
        fh.write(A.ser(sh, srows))
    with open(P('CHANGE_LOG.csv'), 'wb') as fh:
        fh.write(A.ser(ch, crows))


def files(folder):
    return {f for f in os.listdir(folder) if f.endswith('.csv') or f == 'datapackage.json'}


def post_checks(folder, label):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=30)
    nerr = rep.count('ERROR')
    if nerr:
        print(rep.render([f'Validation of {folder}']))
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')
    check(len(pkg['resources']) == 73, f'{label}: {len(pkg["resources"])} resources (73 expected)')
    bad = [f for f in sorted(files(folder)) if f.endswith('.csv') and not (
        A.rb(os.path.join(folder, f)).startswith(b'\xef\xbb\xbf')
        and A.rb(os.path.join(folder, f)).count(b'\n') == A.rb(os.path.join(folder, f)).count(b'\r\n'))]
    check(not bad, f'{label}: BOM and CRLF kept in every CSV {bad}')


def main():
    ap = argparse.ArgumentParser(description='Apply R-089 (R-090).')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r090')
    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == 'R-089' for r in chg):
        sys.exit('CHANGE_LOG already has R-089 rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists. Nothing written.')
    check(hasattr(V, 'check_milestone') or 'X25' in open(V.__file__, encoding='utf-8').read(),
          'scripts/validate.py carries the R-089 rules (X25-X27)')

    build()
    post_checks(SCRATCH, 'scratch')
    old, new = files(CSVD), files(SCRATCH)
    changed = sorted(f for f in old & new if A.rb(os.path.join(CSVD, f)) != A.rb(os.path.join(SCRATCH, f)))
    added, removed = sorted(new - old), sorted(old - new)
    print(f'changed {len(changed)}: {changed}\nadded {len(added)}: {added}\nremoved: {removed}')
    check(not removed, 'no file removed')
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK. Scratch package: {SCRATCH}')
        return

    os.makedirs(backup)
    sums = []
    for f in changed:
        shutil.copy2(os.path.join(CSVD, f), os.path.join(backup, f))
        if A.sha(A.rb(os.path.join(backup, f))) != A.sha(A.rb(os.path.join(CSVD, f))):
            sys.exit(f'Backup of {f} does not match. Nothing in CSV/ was changed.')
        sums.append(f'{A.sha(A.rb(os.path.join(CSVD, f)))}  {f}')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')

    def rollback():
        for f in changed:
            shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))
        for f in added:
            if os.path.exists(os.path.join(CSVD, f)):
                os.remove(os.path.join(CSVD, f))

    for f in changed + added:
        shutil.copy2(os.path.join(SCRATCH, f), os.path.join(CSVD, f))
    post_checks(CSVD, 'CSV/')
    if not ok:
        rollback()
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: R-089 via R-090. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
