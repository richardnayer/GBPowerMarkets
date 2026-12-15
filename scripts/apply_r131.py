"""R-131: add MARKET_INFO.gate_closure_lead_minutes (rolling gate closure).

ONE-OFF SCRIPT, on the pattern of apply_r110.py. Decided by the main session in autonomous build mode
(2026-12-15); listed in research/review_queue.md.

gate_closure_offset_days / gate_closure_time hold a daily clock time. Some markets close a rolling number of
minutes before each delivery period instead: the Balancing Mechanism's Gate Closure is one hour before each
Settlement Period, and continuous intraday trading ends a few minutes before each product's delivery. The new
integer column holds that lead. It cannot be combined with the clock-time columns (validator X29).

What it does
  1. Inserts the column after gate_closure_time_zone in MARKET_INFO.csv and datapackage.json.
  2. Fills three values, each from a source already cited for the rule:
       MEC-0026 Balancing Mechanism  60  SRC-0312 (Elexon glossary, BSC definition)
       MEC-0061 EPEX continuous      15  SRC-0194 (EPEX brochure, GB lead time for 30-minute contracts)
       MEC-0066 Nord Pool continuous 15  SRC-0403 (specification: half-hour product; others in the note)
  3. Rewrites the MEC-0026 note, which said the rule had no column.
  4. Adds 3 CITATIONS and the CHANGE_LOG rows.

Run:  python scripts/apply_r131.py --dry-run
      python scripts/apply_r131.py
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
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r131')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-12-15-R-131-gate-closure-lead.md'
ITEM = 'R-131'
DECIDED = '2026-12-15'
REVIEWER = 'main session (autonomous build mode)'
TODAY = datetime.date.today().isoformat()
AFTER = 'gate_closure_time_zone'
NEW = 'gate_closure_lead_minutes'

OLD_TZ = ('"description": "IANA time zone of gate_closure_time, e.g. Europe/London. GMT is kept where the source '
          'said GMT (R-005 to check). Blank if the source gave none.",\n'
          '            "constraints": {"pattern": "[A-Za-z_]+(/[A-Za-z0-9_+\\\\-]+)*"}\n'
          '          },\n')
NEW_TZ = OLD_TZ + (
    '          {\n'
    f'            "name": "{NEW}",\n'
    '            "type": "integer",\n'
    '            "description": "Rolling gate closure (R-131): minutes before the start of each delivery period at '
    'which gate closure falls, for markets that close relative to delivery rather than at a daily clock time '
    '(Balancing Mechanism: 60, one hour before each Settlement Period). Where products have different leads, the '
    'lead for the shortest product; the others go in notes. Not combined with gate_closure_offset_days or '
    'gate_closure_time (validator X29).",\n'
    '            "constraints": {"minimum": 1}\n'
    '          },\n')

VALUES = {'MEC-0026': '60', 'MEC-0061': '15', 'MEC-0066': '15'}
NOTE_0026_OLD = ('Gate Closure is one hour before the start of each Settlement Period (BSC definition). The '
                 'gate-closure columns hold a clock time, so the rolling one-hour rule is described here '
                 '(structure item R-131).')
NOTE_0026_NEW = ('Gate Closure is one hour before the start of each Settlement Period (BSC definition), stored as '
                 'gate_closure_lead_minutes 60.')
NOTE_0066_OLD = '(rolling gate closure, no column yet: R-131)'
NOTE_0066_NEW = '(rolling gate closure; gate_closure_lead_minutes holds the half-hour product\'s 15)'
CITES = [
    ['CIT-003950', 'market_info', 'MEC-0026', NEW, 'SRC-0312', 'Page text (Gate Closure one hour before)',
     'supports', 'high', 'Gate Closure is one hour before the start of each Settlement Period (BSC definition).'],
    ['CIT-003951', 'market_info', 'MEC-0061', NEW, 'SRC-0194', 'Intraday continuous section',
     'supports', 'medium', 'GB lead time 15 minutes for 30-minute contracts (read in R-004; the brochure could '
     'not be re-read in R-077, so medium).'],
    ['CIT-003952', 'market_info', 'MEC-0066', NEW, 'SRC-0403', 'PDF p.5-9 (2.1-2.4)',
     'supports', 'high', 'Trading ends 15 minutes before a half-hour product (16, 17 and 19 for longer products, '
     'in the note).'],
]
REASON = ('R-131 (autonomous build mode, 2026-12-15): record rolling gate closures (BM one hour before each '
          'Settlement Period; continuous intraday minutes before delivery) instead of leaving them in notes.')
FILES = ['MARKET_INFO.csv', 'CITATIONS.csv', 'datapackage.json', 'CHANGE_LOG.csv']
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
    i = h.index(AFTER) + 1
    gi, ti, ni = h.index('gate_closure_offset_days'), h.index('gate_closure_time'), h.index('notes')
    h2 = h[:i] + [NEW] + h[i:]
    rows2 = []
    log = []
    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1

    def logrow(key, field, ctype, ov, nv, src=''):
        nonlocal n
        log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, 'market_info', key, field, ctype, ov, nv, src, REASON,
                    'applied', REVIEWER, DECIDED, TODAY, ''])
        n += 1

    logrow('', NEW, 'add_column', '(absent)', f'{NEW} (integer, minimum 1) after {AFTER}')
    for r in rows:
        mid = r[0]
        val = VALUES.get(mid, '')
        if val:
            check(r[gi] == '' and r[ti] == '', f'{mid} has no clock-time gate closure')
            logrow(mid, NEW, 'set_value', '', val)
        if mid == 'MEC-0026':
            check(r[ni] == NOTE_0026_OLD, 'MEC-0026 note is the expected text')
            logrow(mid, 'notes', 'set_value', r[ni], NOTE_0026_NEW)
            r = r[:ni] + [NOTE_0026_NEW] + r[ni + 1:]
        if mid == 'MEC-0066':
            check(r[ni].count(NOTE_0066_OLD) == 1, 'MEC-0066 note has the R-131 pointer once')
            nv = r[ni].replace(NOTE_0066_OLD, NOTE_0066_NEW)
            logrow(mid, 'notes', 'set_value', r[ni], nv)
            r = r[:ni] + [nv] + r[ni + 1:]
        rows2.append(r[:i] + [val] + r[i:])
    check(sum(1 for r in rows2 if r[i]) == 3, 'three values filled')
    new['MARKET_INFO.csv'] = A.ser(h2, rows2)

    dp = old['datapackage.json'].decode('utf-8')
    nl = '\r\n' if '\r\n' in dp else '\n'   # keep the working copy's line endings
    o, nw = OLD_TZ.replace('\n', nl), NEW_TZ.replace('\n', nl)
    check(dp.count(o) == 1, 'datapackage.json has the time-zone field text once')
    new['datapackage.json'] = dp.replace(o, nw).encode('utf-8')

    chh, crows = A.parse(old['CITATIONS.csv'])
    have = {r[0] for r in crows}
    check(not any(c[0] in have for c in CITES), 'citation IDs are free')
    new['CITATIONS.csv'] = A.ser(chh, crows + CITES)
    for c in CITES:
        log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, 'citations', c[0], '*', 'add_record', '', c[0], c[4], REASON,
                    'applied', REVIEWER, DECIDED, TODAY, ''])
        n += 1
    check(all(len(x) == len(ch) for x in log), 'CHANGE_LOG row width matches the header')
    new['CHANGE_LOG.csv'] = A.ser(ch, chrows + log)
    return new, len(log)


def post_checks(folder, label):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=20)
    nerr = rep.count('ERROR')
    if nerr:
        print(rep.render([f'Validation of {folder}']))
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')


def main():
    ap = argparse.ArgumentParser(description='Apply R-131 (gate_closure_lead_minutes).')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r131')
    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM for r in chg):
        sys.exit('CHANGE_LOG already has R-131 rows: already applied.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists.')
    old = {f: A.rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}
    new, nlog = build(old)
    if not ok:
        sys.exit('Checks FAILED: nothing written.')
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch')
    if not ok:
        sys.exit('Checks FAILED: nothing written.')
    if a.dry_run:
        print(f'DRY RUN OK ({nlog} CHANGE_LOG rows). Scratch: {SCRATCH}')
        return
    os.makedirs(backup)
    sums = []
    for f in FILES:
        shutil.copy2(os.path.join(CSVD, f), os.path.join(backup, f))
        sums.append(f'{A.sha(old[f])}  {f}')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')
    for f in FILES:
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(new[f])
    post_checks(CSVD, 'CSV/')
    if not ok:
        for f in FILES:
            shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))
        sys.exit('Post-write checks FAILED: backup restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: R-131 ({nlog} CHANGE_LOG rows). Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
