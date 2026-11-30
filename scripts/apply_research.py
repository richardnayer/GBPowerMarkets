"""Apply an approved research batch to CSV/ (generic apply step for Part B research items).

Input: a folder holding the drafts AS APPROVED by the human (copy the agent's drafts and adjust them to the
decisions first, so the folder is the record of what was applied):
  <TABLE>.csv         rows to append to CSV/<TABLE>.csv (same header; keys must be new)
  <TABLE>_edits.csv   cell edits: columns key, field, old_value, new_value (the first column may be named after
                      the key, e.g. mechanism_id). The old value must match CSV/ exactly. An edited row with a
                      record_status column is set to `proposed` (unless it is deprecated, which is refused),
                      except when the edit itself sets record_status (e.g. a deprecation the human decided).
Every change gets a CHANGE_LOG row (add_record / set_value; reviewer `project owner`).

Steps: refuse a second run of the same --proposal for the same folder; build in build/scratch_apply/ and validate;
--dry-run stops there; back up the changed files to research/backups/<date>-pre-<tag>/ (SHA-256); write;
re-validate CSV/; restore the backup on failure.

Run:  python scripts/apply_research.py --item R-006 --tag r006-b1 \
          --proposal research/proposals/2026-11-24-R-006-status-batch1.md \
          --drafts research/drafts/R-006/batch1/approved [--decided 2026-11-24] [--dry-run]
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
SCRATCH = os.path.join(ROOT, 'build', 'scratch_apply')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (parse, ser, sha, rb, Tree)
import validate as V          # noqa: E402

TODAY = datetime.date.today().isoformat()
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def build(old, drafts, item, proposal, decided, reason):
    new = {}
    ch, chrows = A.parse(old['CHANGE_LOG.csv'])
    n = max(int(r[0].split('-')[1]) for r in chrows) + 1
    log = []
    counts = {}

    def add(table, key, field, ctype, o='', nv='', src=''):
        nonlocal n
        log.append([f'CHG-{n:06d}', item, proposal, table, key, field, ctype, o, nv, src, reason, 'applied',
                    'project owner', decided, TODAY, ''])
        n += 1

    def current(f):
        return A.parse(new[f]) if f in new else A.parse(old[f])

    names = sorted(os.listdir(drafts))
    appends = [f for f in names if f.endswith('.csv') and not f.endswith('_edits.csv')]
    edits = [f for f in names if f.endswith('_edits.csv')]
    # SOURCES and lookups first (others cite them); order does not matter for the result, only for readability
    appends.sort(key=lambda f: (f != 'SOURCES.csv', not f.startswith('LK_'), f))
    for f in appends:
        if not check(f in old, f'{f} is a table in CSV/'):
            continue
        h, rows = current(f)
        dh, drows = A.parse(A.rb(os.path.join(drafts, f)))
        check(dh == h, f'{f}: draft header matches CSV/')
        clash = {r[0] for r in rows} & {r[0] for r in drows}
        check(not clash, f'{f}: no key clash {sorted(clash)}')
        table = f[:-4].lower()
        si = dh.index('source_id') if 'source_id' in dh else None
        for r in drows:
            add(table, r[0], '*', 'add_record', '', '', r[si] if si is not None and table != 'sources' else '')
        new[f] = A.ser(h, rows + drows)
        counts[f] = f'+{len(drows)}'
    for f in edits:
        target = f[:-len('_edits.csv')] + '.csv'
        if not check(target in old, f'{target} (for {f}) is a table in CSV/'):
            continue
        h, rows = current(target)
        eh, erows = A.parse(A.rb(os.path.join(drafts, f)))
        check(eh[1:] == ['field', 'old_value', 'new_value'], f'{f}: columns key, field, old_value, new_value')
        byid = {r[0]: r for r in rows}
        table = target[:-4].lower()
        touched = set()
        status_edited = {e[0] for e in erows if e[1] == 'record_status'}   # e.g. a decided deprecation
        for e in erows:
            key, field, ov, nv = e[:4]
            r = byid.get(key)
            if not check(r is not None and field in h, f'{f}: {key}.{field} exists'):
                continue
            check(r[h.index(field)] == ov, f'{f}: {key}.{field} was {ov!r} (found {r[h.index(field)]!r})')
            r[h.index(field)] = nv
            add(table, key, field, 'set_value', ov, nv)
            touched.add(key)
        if 'record_status' in h:
            ri = h.index('record_status')
            for key in sorted(touched - status_edited):
                r = byid[key]
                check(r[ri] != 'deprecated', f'{f}: {key} is not deprecated')
                if r[ri] != 'proposed':
                    add(table, key, 'record_status', 'set_value', r[ri], 'proposed')
                    r[ri] = 'proposed'
        new[target] = A.ser(h, rows)
        counts[f] = f'{len(erows)} edits on {len(touched)} rows'
    new['CHANGE_LOG.csv'] = A.ser(ch, chrows + log)
    counts['CHANGE_LOG.csv'] = f'+{len(log)}'
    return new, counts


def post_checks(folder, label):
    rep, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=30)
    nerr = rep.count('ERROR')
    if nerr:
        print(rep.render([f'Validation of {folder}']))
    check(nerr == 0, f'{label}: validator {nerr} error(s), {rep.count("WARN")} warning(s)')
    bad = [f for f in sorted(os.listdir(folder)) if f.endswith('.csv') and not (
        A.rb(os.path.join(folder, f)).startswith(b'\xef\xbb\xbf')
        and A.rb(os.path.join(folder, f)).count(b'\n') == A.rb(os.path.join(folder, f)).count(b'\r\n'))]
    check(not bad, f'{label}: BOM and CRLF kept in every CSV {bad}')


def main():
    ap = argparse.ArgumentParser(description='Apply an approved research batch.')
    ap.add_argument('--item', required=True, help='backlog item, e.g. R-006')
    ap.add_argument('--tag', required=True, help='backup folder tag, e.g. r006-b1')
    ap.add_argument('--proposal', required=True, help='proposal path, relative to the repository root')
    ap.add_argument('--drafts', required=True, help='folder of approved drafts')
    ap.add_argument('--decided', default=TODAY)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    drafts = os.path.join(ROOT, a.drafts)
    reason = f'{a.item} approved by the human {a.decided}; drafts as approved in {a.drafts}.'
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-{a.tag}')

    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == a.item and r[2] == a.proposal and a.drafts in r[10] for r in chg):
        sys.exit('CHANGE_LOG already has rows for this proposal and folder: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists. Nothing written.')
    old = {f: A.rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}

    new, counts = build(old, drafts, a.item, a.proposal, a.decided, reason)
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch')
    print('changes: ' + ', '.join(f'{k} {v}' for k, v in counts.items()))
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK: nothing in CSV/ was changed. Scratch package: {SCRATCH}')
        return

    os.makedirs(backup)
    sums = []
    for f in new:
        shutil.copy2(os.path.join(CSVD, f), os.path.join(backup, f))
        if A.sha(A.rb(os.path.join(backup, f))) != A.sha(old[f]):
            sys.exit(f'Backup of {f} does not match. Nothing in CSV/ was changed.')
        sums.append(f'{A.sha(old[f])}  {f}')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')

    for f, b in new.items():
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(b)
    post_checks(CSVD, 'CSV/')
    if not ok:
        for f in new:
            shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: {a.item} from {a.drafts}. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
