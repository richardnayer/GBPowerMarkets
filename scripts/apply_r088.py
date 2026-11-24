"""R-088: rename MARKET_INFO min/max_market_period_minutes to min/max_trading_period_minutes (human decision 2026-11-24).

ONE-OFF SCRIPT, on the pattern of apply_hmt_drop.py. The column means the traded block (the delivery block bid,
offered and cleared as one product), not the settlement period. Values are not changed (R-087 corrects them).

What it does
  1. Renames the two headers in MARKET_INFO.csv (data rows untouched).
  2. Renames the two fields in datapackage.json and rewrites their descriptions (exact text replacement, so the
     file's layout is kept).
  3. Writes CHANGE_LOG rows: 2 rename_column, 1 schema_change.

Run:  python scripts/apply_r088.py --dry-run
      python scripts/apply_r088.py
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
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r088')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (parse, ser, sha, rb, Tree)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-11-24-R-088-trading-period.md'
ITEM = 'R-088'
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
TODAY = datetime.date.today().isoformat()
RENAME = [('min_market_period_minutes', 'min_trading_period_minutes'),
          ('max_market_period_minutes', 'max_trading_period_minutes')]
OLD_DESC = [
    '"Shortest delivery period traded, in minutes. Equal to the maximum when the market has one period length."',
    '"Longest delivery period traded, in minutes."']
NEW_DESC = [
    '"Shortest trading period, in minutes: the length of the delivery block that is bid, offered and cleared as one '
    'product (for example 240 for a four-hour EFA block, 30 for a half-hourly spot product). Not the settlement '
    'period, which has its own columns. Equal to the maximum when the market has one trading period length."',
    '"Longest trading period, in minutes (see min_trading_period_minutes)."']
REASON = ('Human decision 2026-11-24 (R-088): the column means the traded block, not the settlement period; '
          'named trading_period. Values unchanged; R-087 corrects them.')
FILES = ['MARKET_INFO.csv', 'datapackage.json', 'CHANGE_LOG.csv']
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build(old):
    new = {}
    mi = old['MARKET_INFO.csv']
    nl = mi.index(b'\r\n')
    head, rest = mi[:nl], mi[nl:]
    for o, n in RENAME:
        check(head.count(o.encode()) == 1, f'MARKET_INFO header has {o} once')
        head = head.replace(o.encode(), n.encode())
    new['MARKET_INFO.csv'] = head + rest

    dp = old['datapackage.json']
    for (o, n), od, nd in zip(RENAME, OLD_DESC, NEW_DESC):
        so, sn = f'"name": "{o}"'.encode(), f'"name": "{n}"'.encode()
        check(dp.count(so) == 1, f'datapackage.json names {o} once')
        dp = dp.replace(so, sn)
        do, dn = f'"description": {od}'.encode(), f'"description": {nd}'.encode()
        check(dp.count(do) == 1, f'datapackage.json has the old description of {o} once')
        dp = dp.replace(do, dn)
    new['datapackage.json'] = dp

    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = []
    for o, nn in RENAME:
        log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, 'market_info', '', o, 'rename_column', o, nn, '', REASON,
                    'applied', REVIEWER, DECIDED, TODAY, ''])
        n += 1
    log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, 'market_info', '', '*', 'schema_change',
                'descriptions: delivery period traded', 'descriptions: trading period = traded block', '', REASON,
                'applied', REVIEWER, DECIDED, TODAY, ''])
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
    check(orows == nrows, f'{label}: MARKET_INFO data rows unchanged ({len(nrows)})')
    check([c for c in nh if 'trading_period' in c] == [n for _, n in RENAME], f'{label}: new headers present')
    check(not [c for c in nh if 'market_period' in c], f'{label}: old headers gone')
    got = len(A.parse(A.rb(os.path.join(folder, 'CHANGE_LOG.csv')))[1])
    want = len(A.parse(old['CHANGE_LOG.csv'])[1]) + nlog
    check(got == want, f'{label}: CHANGE_LOG has {got} rows ({want} expected)')


def main():
    ap = argparse.ArgumentParser(description='Apply R-088 (trading period rename).')
    ap.add_argument('--dry-run', action='store_true', help='build and check in the scratch folder only')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r088')

    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM for r in chg):
        sys.exit('CHANGE_LOG already has R-088 rows: already applied. Nothing written.')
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
    print(f'APPLIED: R-088. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
