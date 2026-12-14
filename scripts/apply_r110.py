"""R-110: add MARKET_INFO.delivery_window_end_offset_days (human decision 2026-12-14).

ONE-OFF SCRIPT, on the pattern of apply_r088.py. A daily delivery window can cross midnight (the NESO response
Service Day runs 23:00 to 23:00). The new integer column gives the number of days after the start day on which
the window ends: 0 or blank = same day, 1 = next day. Values are entered by R-074, not here.

What it does
  1. Inserts the empty column after delivery_window_end in MARKET_INFO.csv (every data row gets a blank cell).
  2. Adds the field to datapackage.json after delivery_window_end and rewrites the descriptions of the two window
     fields (exact text replacement, so the file's layout is kept).
  3. Writes CHANGE_LOG rows: 1 add_column, 1 schema_change.

Run:  python scripts/apply_r110.py --dry-run
      python scripts/apply_r110.py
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
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r110')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (parse, ser, sha, rb, Tree)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-12-14-R-110-delivery-window-end-offset.md'
ITEM = 'R-110'
DECIDED = '2026-12-14'
REVIEWER = 'project owner'
TODAY = datetime.date.today().isoformat()
AFTER = 'delivery_window_end'
NEW = 'delivery_window_end_offset_days'

OLD_START = '"Start of the daily delivery window covered, HH:MM local time."'
NEW_START = ('"Start of the daily delivery window covered, HH:MM local time. A window that crosses midnight '
             'ends on a later day: see delivery_window_end_offset_days."')
OLD_END = ('"End of the daily delivery window covered, HH:MM local time (24:00 = end of day).",\n'
           '            "constraints": {"pattern": "([01][0-9]|2[0-3]):[0-5][0-9]|24:00"}\n'
           '          },\n')
NEW_END = ('"End of the daily delivery window covered, HH:MM local time (24:00 = end of the start day). '
           'The day it falls on is given by delivery_window_end_offset_days.",\n'
           '            "constraints": {"pattern": "([01][0-9]|2[0-3]):[0-5][0-9]|24:00"}\n'
           '          },\n'
           '          {\n'
           f'            "name": "{NEW}",\n'
           '            "type": "integer",\n'
           '            "description": "Days after the start day on which the delivery window ends (R-110): 0 or '
           'blank = the same day, 1 = the next day. A 24-hour window from 23:00 is start 23:00, end 23:00, offset 1. '
           'With 0 or blank the end must be after the start; with 1 it must not be (validator X28).",\n'
           '            "constraints": {"minimum": 0, "maximum": 1}\n'
           '          },\n')
REASON = ('Human decision 2026-12-14 (R-110): record delivery windows that cross midnight (NESO response '
          'Service Day 23:00 to 23:00) rather than leave them blank. Column added empty; R-074 enters values.')
FILES = ['MARKET_INFO.csv', 'datapackage.json', 'CHANGE_LOG.csv']
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build(old):
    new = {}
    h, rows = A.parse(old['MARKET_INFO.csv'])
    check(NEW not in h, f'MARKET_INFO has no {NEW} yet')
    check(h.count(AFTER) == 1, f'MARKET_INFO header has {AFTER} once')
    i = h.index(AFTER) + 1
    h2 = h[:i] + [NEW] + h[i:]
    rows2 = [r[:i] + [''] + r[i:] for r in rows]
    new['MARKET_INFO.csv'] = A.ser(h2, rows2)

    dp = old['datapackage.json'].decode('utf-8')
    for o, n, label in ((OLD_START, NEW_START, 'start'), (OLD_END, NEW_END, 'end')):
        check(dp.count(o) == 1, f'datapackage.json has the old {label} description once')
        dp = dp.replace(o, n)
    new['datapackage.json'] = dp.encode('utf-8')

    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = [
        [f'CHG-{n:06d}', ITEM, PROPOSAL, 'market_info', '', NEW, 'add_column', '(absent)',
         f'{NEW} (integer 0 or 1, empty) after {AFTER}', '', REASON, 'applied', REVIEWER, DECIDED, TODAY, ''],
        [f'CHG-{n + 1:06d}', ITEM, PROPOSAL, 'market_info', '', '*', 'schema_change',
         'delivery window start/end: same-day only',
         f'{NEW} field added; start/end descriptions point to it; validator X28', '', REASON, 'applied',
         REVIEWER, DECIDED, TODAY, ''],
    ]
    check(len(log[0]) == len(ch), 'CHANGE_LOG row width matches the header')
    new['CHANGE_LOG.csv'] = A.ser(ch, chrows + log)
    return new, len(log)


def post_checks(folder, label, old, nlog):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=20)
    nerr = rep.count('ERROR')
    if nerr:
        print(rep.render([f'Validation of {folder}']))
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')
    oh, orows = A.parse(old['MARKET_INFO.csv'])
    nh, nrows = A.parse(A.rb(os.path.join(folder, 'MARKET_INFO.csv')))
    i = nh.index(NEW)
    check(nh[i - 1] == AFTER and nh[:i] + nh[i + 1:] == oh, f'{label}: header = old header + {NEW} after {AFTER}')
    check([r[:i] + r[i + 1:] for r in nrows] == orows and all(r[i] == '' for r in nrows),
          f'{label}: MARKET_INFO data unchanged, new column empty ({len(nrows)} rows)')
    got = len(A.parse(A.rb(os.path.join(folder, 'CHANGE_LOG.csv')))[1])
    want = len(A.parse(old['CHANGE_LOG.csv'])[1]) + nlog
    check(got == want, f'{label}: CHANGE_LOG has {got} rows ({want} expected)')


def main():
    ap = argparse.ArgumentParser(description='Apply R-110 (delivery window end offset column).')
    ap.add_argument('--dry-run', action='store_true', help='build and check in the scratch folder only')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r110')

    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM for r in chg):
        sys.exit('CHANGE_LOG already has R-110 rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists: refusing to overwrite a backup. Nothing written.')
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
    post_checks(SCRATCH, 'scratch', old, nlog)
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
    post_checks(CSVD, 'CSV/', old, nlog)
    if not ok:
        rollback()
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: R-110. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
