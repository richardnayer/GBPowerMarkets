"""R-140: new table DELIVERY_WINDOW (several delivery windows per mechanism or sub-market).

ONE-OFF SCRIPT, on the pattern of apply_r131.py. Decided by the main session in autonomous build mode
(2026-12-15); listed in research/review_queue.md.

MARKET_INFO.delivery_window_start/end hold one daily window. Several markets define several fixed windows
(NGED SU: four 4-hour windows; NGED OU_15: three 8-hour windows; a NPg outage tender: two weekday windows;
Positive Slow Reserve under the Linking Notice: three linked blocks). DELIVERY_WINDOW holds one row per window.
The MARKET_INFO columns stay as the overall daily span where a source gives one.

What it does
  1. Creates CSV/DELIVERY_WINDOW.csv and its datapackage resource (after milestone).
  2. Back-fills 12 windows, each from a source already cited for it in notes, with a CITATIONS row (locator).
  3. Rewrites the MARKET_INFO notes of MEC-0072 and MEC-0082 that said the windows were not stored.
  4. CHANGE_LOG rows.

Run:  python scripts/apply_r140.py --dry-run
      python scripts/apply_r140.py
"""
import argparse
import datetime
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r140')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-12-15-R-140-delivery-window-table.md'
ITEM = 'R-140'
DECIDED = '2026-12-15'
REVIEWER = 'main session (autonomous build mode)'
TODAY = datetime.date.today().isoformat()
TABLE = 'DELIVERY_WINDOW.csv'
REC = 'proposed'

HEADER = ['window_id', 'mechanism_id', 'sub_market_id', 'window_name', 'start_time', 'end_time',
          'end_offset_days', 'days_applicable', 'valid_from', 'valid_to', 'source_id', 'notes',
          'record_status', 'last_verified_date', 'last_verified_by']

# (mechanism, sub_market, name, start, end, offset, days, valid_from, valid_to, source, locator, note)
WINDOWS = [
    ('MEC-0072', '', 'Night', '00:00', '04:00', '', '', '', '', 'SRC-0450', 'PDF p.12', ''),
    ('MEC-0072', '', 'Morning', '08:00', '12:00', '', '', '', '', 'SRC-0450', 'PDF p.12', ''),
    ('MEC-0072', '', 'Afternoon', '12:00', '16:00', '', '', '', '', 'SRC-0450', 'PDF p.12', ''),
    ('MEC-0072', '', 'Evening', '16:00', '20:00', '', '', '', '', 'SRC-0450', 'PDF p.12',
     'The source lists four fixed 4-hour windows; 04:00-08:00 and 20:00-24:00 are not among them.'),
    ('MEC-0068', '', 'Window 1', '00:00', '08:00', '', '', '', '', 'SRC-0450', 'PDF p.13', ''),
    ('MEC-0068', '', 'Window 2', '08:00', '16:00', '', '', '', '', 'SRC-0450', 'PDF p.13', ''),
    ('MEC-0068', '', 'Window 3', '16:00', '24:00', '', '', '', '', 'SRC-0450', 'PDF p.13', ''),
    ('MEC-0082', '', 'Midday (June 2026 tender NPg26308)', '11:00', '13:30', '', 'weekdays', '', '', 'SRC-0550',
     'Tender NPg26308 service windows', 'Windows of one planned-outage tender; other tenders set their own.'),
    ('MEC-0082', '', 'Evening (June 2026 tender NPg26308)', '16:30', '19:30', '', 'weekdays', '', '', 'SRC-0550',
     'Tender NPg26308 service windows', 'Windows of one planned-outage tender; other tenders set their own.'),
    ('MEC-0012', '', 'Linked block: morning', '06:00', '10:30', '', '', '2026-02-24', '', 'SRC-0301',
     'PDF p.1 (paragraph 1)', 'Positive SR Flexible Group under the Linking Notice (transitional; end to be '
     'notified by NESO). Also SRC-0292 PDF p.13.'),
    ('MEC-0012', '', 'Linked block: midday', '10:30', '15:00', '', '', '2026-02-24', '', 'SRC-0301',
     'PDF p.1 (paragraph 1)', 'As the morning block.'),
    ('MEC-0012', '', 'Linked block: evening', '15:00', '21:00', '', '', '2026-02-24', '', 'SRC-0301',
     'PDF p.1 (paragraph 1)', 'As the morning block.'),
]
NOTE_EDITS = {
    'MEC-0072': ('which do not fit one delivery window, so none is stored (R-140).',
                 'stored as DELIVERY_WINDOW rows (R-140).'),
    'MEC-0082': ('(not stored: several windows)', '(stored as DELIVERY_WINDOW rows, R-140)'),
}
FIRST_CIT = 3960

RESOURCE = {
    "name": "delivery_window",
    "path": TABLE,
    "type": "table",
    "title": "Delivery windows",
    "description": ("Fixed daily delivery or service windows of a mechanism or one of its sub-markets (R-140), one "
                    "row per window, for markets that define several windows a day (e.g. NGED SU's four 4-hour "
                    "windows). MARKET_INFO.delivery_window_start/end keep the overall daily span where a source "
                    "gives one. Windows that change per tender belong to the tender (days and validity dates)."),
    "format": "csv", "mediatype": "text/csv", "encoding": "utf-8",
    "dialect": {"delimiter": ",", "lineTerminator": "\r\n", "quoteChar": "\"", "doubleQuote": True, "header": True},
    "schema": {
        "fieldsMatch": "exact",
        "missingValues": [""],
        "fields": [
            {"name": "window_id", "type": "string", "description": "Permanent ID: DWN- plus 6 digits.",
             "constraints": {"required": True, "unique": True, "pattern": "DWN-[0-9]{6}"}},
            {"name": "mechanism_id", "type": "string", "description": "The mechanism (MEC- ID); never a deprecated one.",
             "constraints": {"required": True, "pattern": "MEC-[0-9]{4}"}},
            {"name": "sub_market_id", "type": "string",
             "description": "If the window belongs to one sub-market: that SUB_MARKET row, which must belong to "
                            "mechanism_id. Blank = the whole mechanism.",
             "constraints": {"pattern": "SUB-[0-9]{6}"}},
            {"name": "window_name", "type": "string",
             "description": "The window's name as the source gives it (e.g. Morning, Service Window 2), or a "
                            "plain label where the source numbers them.",
             "constraints": {"required": True}},
            {"name": "start_time", "type": "string", "description": "Start, HH:MM local (UK) time.",
             "constraints": {"required": True, "pattern": "([01][0-9]|2[0-3]):[0-5][0-9]"}},
            {"name": "end_time", "type": "string",
             "description": "End, HH:MM local time (24:00 = end of the start day). The day it falls on is given "
                            "by end_offset_days.",
             "constraints": {"required": True, "pattern": "([01][0-9]|2[0-3]):[0-5][0-9]|24:00"}},
            {"name": "end_offset_days", "type": "integer",
             "description": "0 or blank = ends the same day; 1 = ends the next day (as "
                            "market_info.delivery_window_end_offset_days; validator X30).",
             "constraints": {"minimum": 0, "maximum": 1}},
            {"name": "days_applicable", "type": "string",
             "description": "Days the window applies, as the source says (e.g. weekdays). Blank = every day."},
            {"name": "valid_from", "type": "date", "description": "First day the window applies, if the source dates it."},
            {"name": "valid_to", "type": "date", "description": "Last day the window applies, if the source dates it."},
            {"name": "source_id", "type": "string",
             "description": "Source for the window (SRC- ID). The locator is in a CITATIONS row.",
             "constraints": {"required": True, "pattern": "SRC-[0-9]{4}"}},
            {"name": "notes", "type": "string", "description": "Free text. Never the only home of a sourced fact."},
            {"name": "record_status", "type": "string",
             "description": "Review state: draft, proposed, verified, deprecated. Code from LK_RECORD_STATUS.",
             "constraints": {"required": True, "pattern": "[a-z][a-z0-9_]*"}},
            {"name": "last_verified_date", "type": "date", "description": "Date a human reviewer last checked the row."},
            {"name": "last_verified_by", "type": "string", "description": "Who last checked the row."},
        ],
        "primaryKey": ["window_id"],
        "foreignKeys": [
            {"fields": ["mechanism_id"], "reference": {"resource": "mechanism", "fields": ["mechanism_id"]}},
            {"fields": ["sub_market_id"], "reference": {"resource": "sub_market", "fields": ["sub_market_id"]}},
            {"fields": ["source_id"], "reference": {"resource": "sources", "fields": ["source_id"]}},
            {"fields": ["record_status"], "reference": {"resource": "lk_record_status", "fields": ["code"]}},
        ],
    },
}
REASON = ('R-140 (autonomous build mode, 2026-12-15): several delivery windows per mechanism had no home and '
          'were held only in notes; new DELIVERY_WINDOW table, back-filled from sources already cited.')
FILES = [TABLE, 'MARKET_INFO.csv', 'CITATIONS.csv', 'datapackage.json', 'CHANGE_LOG.csv']
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build(old):
    new = {}
    check(TABLE not in old, f'{TABLE} does not exist yet')
    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = []

    def logrow(table, key, field, ctype, ov, nv, src=''):
        nonlocal n
        log.append([f'CHG-{n:06d}', ITEM, PROPOSAL, table, key, field, ctype, ov, nv, src, REASON,
                    'applied', REVIEWER, DECIDED, TODAY, ''])
        n += 1

    logrow('delivery_window', '', '*', 'add_table', '(absent)', 'delivery_window (15 columns)')
    rows, cits = [], []
    chh, crows = A.parse(old['CITATIONS.csv'])
    have = {r[0] for r in crows}
    for i, w in enumerate(WINDOWS, 1):
        mid, sub, name, st, en, off, days, vf, vt, src, loc, note = w
        wid = f'DWN-{i:06d}'
        rows.append([wid, mid, sub, name, st, en, off, days, vf, vt, src, note, REC, '', ''])
        logrow('delivery_window', wid, '*', 'add_record', '', f'{mid} {name} {st}-{en}', src)
        cid = f'CIT-{FIRST_CIT + i - 1:06d}'
        check(cid not in have, f'{cid} is free')
        cits.append([cid, 'delivery_window', wid, '*', src, loc, 'supports', 'high',
                     f'{name}: {st} to {en}' + (f' ({days})' if days else '') + '.'])
        logrow('citations', cid, '*', 'add_record', '', cid, src)
    new[TABLE] = A.ser(HEADER, rows)
    new['CITATIONS.csv'] = A.ser(chh, crows + cits)

    h, mrows = A.parse(old['MARKET_INFO.csv'])
    ni = h.index('notes')
    out = []
    for r in mrows:
        if r[0] in NOTE_EDITS:
            o, nv = NOTE_EDITS[r[0]]
            check(r[ni].count(o) == 1, f'{r[0]} note has the expected text once')
            new_note = r[ni].replace(o, nv)
            logrow('market_info', r[0], 'notes', 'set_value', r[ni], new_note)
            r = r[:ni] + [new_note] + r[ni + 1:]
        out.append(r)
    new['MARKET_INFO.csv'] = A.ser(h, out)

    dp_text = old['datapackage.json'].decode('utf-8')
    nl = '\r\n' if '\r\n' in dp_text else '\n'
    dp = json.loads(dp_text)
    names = [r['name'] for r in dp['resources']]
    check('delivery_window' not in names, 'datapackage has no delivery_window resource yet')
    check(names[-1] == 'milestone', 'milestone is the last resource')
    # Insert as text after the last resource, so the rest of the file keeps its layout.
    block = '\n'.join('    ' + ln for ln in json.dumps(RESOURCE, indent=2, ensure_ascii=False).split('\n'))
    t = dp_text.replace('\r\n', '\n')
    end = t.rstrip().rfind('\n  ]')
    check(t[:end].rstrip().endswith('}'), 'found the end of the resources list')
    t = t[:end].rstrip() + ',\n' + block + t[end:]
    json.loads(t)
    new['datapackage.json'] = t.replace('\n', nl).encode('utf-8')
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
    ap = argparse.ArgumentParser(description='Apply R-140 (DELIVERY_WINDOW table).')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r140')
    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM for r in chg):
        sys.exit('CHANGE_LOG already has R-140 rows: already applied.')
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
        if f in old:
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
            if f in old:
                shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))
            else:
                os.remove(os.path.join(CSVD, f))
        sys.exit('Post-write checks FAILED: backup restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: R-140 ({nlog} CHANGE_LOG rows). Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
