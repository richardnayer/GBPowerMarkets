"""R-064: apply the converted R-002 / R-003 drafts (built by R-059) to CSV/.

ONE-OFF SCRIPT, on the pattern of apply_r058.py. The drafts are in research/drafts/R-059/R-002/ and R-003/
(regenerate with research/drafts/R-059/build_r059.py). They already reflect the human's decisions of 2026-11-24
(proposal research/proposals/2026-11-24-R-059-convert-r002-r003-drafts.md, "Human decisions"): MEC-0032 planned
with commodity blank; the 5 placeholder, 6 DUoS and 1 CM supplier charge operator rows dropped; the AR8 values
sourced only from SRC-0066 held (SRC-0066 dropped); charge commodity not_applicable; the investment_support
definition widened; the tax_authority org type for HMRC; jurisdiction CCL uk, UK ETS gb, CPS gb; RO closure
2017-04-01 citing both sources; CPS live with no closure.

What it does
  1. Appends the draft rows of R-002, then R-003, to the existing tables (lookups, ORGANISATIONS, SOURCES, MECHANISM,
     SUB_MARKET, SCHEME_INFO, CHARGE_INFO, ELIGIBILITY, PARAMETER_VALUES, MECHANISM_ORG_ROLE,
     MECHANISM_RELATIONSHIP, CITATIONS) and applies each EDITS.csv (cell edits, old value checked).
  2. datapackage.json: the SUB_MARKET delivery_start_date / delivery_end_date columns already exist (R-056); only
     their descriptions change (decision 12: delivery period as dates, status derived in v_sub_market).
  3. CHANGE_LOG: one add_record row per new row, one set_value row per edit, one schema_change row; reviewer
     `project owner`, decided 2026-11-24.

Steps: refuse to run twice; build in build/scratch_r064/ and check (validator, row counts, every non-blank old
cell unchanged except the decided edits, BOM and CRLF); --dry-run stops there; back up the changed files to
research/backups/<date>-pre-r064/ (SHA-256 confirmed); write; re-check CSV/; on any failure restore the backup.

Run:  python scripts/apply_r064.py --dry-run
      python scripts/apply_r064.py
"""
import argparse
import csv
import datetime
import io
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
DRAFTS = os.path.join(ROOT, 'research', 'drafts', 'R-059')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r064')
OLD_VIEW = os.path.join(ROOT, 'build', 'scratch_r064_old')
sys.path.insert(0, HERE)
import apply_r058 as A        # noqa: E402  (dumps, parse, ser, sha, rb, Tree)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-11-24-R-059-convert-r002-r003-drafts.md'
ITEM = 'R-064'
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
TODAY = datetime.date.today().isoformat()
ORDER = ['LK_MECHANISM_CLASS', 'LK_CATEGORY', 'LK_COMMODITY', 'LK_ORG_TYPE', 'LK_ALLOCATION_METHOD', 'LK_INDEXATION',
         'LK_PRICE_BASIS', 'LK_INDUSTRY_CODE', 'LK_TARIFF_PERIOD', 'LK_PARTICIPANT_TYPE', 'LK_PARAMETER',
         'ORGANISATIONS', 'SOURCES', 'MECHANISM', 'SUB_MARKET', 'SCHEME_INFO', 'CHARGE_INFO', 'ELIGIBILITY',
         'PARAMETER_VALUES', 'MECHANISM_ORG_ROLE', 'MECHANISM_RELATIONSHIP', 'CITATIONS']
DELIVERY_DESC = {
    'delivery_start_date': ('First day of the delivery period this sub-market covers, for example the first day of '
                            'a delivery year or of a round\'s delivery window. Blank means not researched. '
                            'v_sub_market derives the delivery status (not started, ongoing, ended) from this and '
                            'delivery_end_date and today\'s date (R-064); the status is not stored.'),
    'delivery_end_date': ('Last day of the delivery period this sub-market covers. Blank means not researched or '
                          'open-ended. See delivery_start_date for the derived delivery status.')}

ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def rd_draft(path):
    return A.parse(A.rb(path))


def build(old):
    """Return (new file bytes, expected added row counts, edit set)."""
    new, added = {}, {}
    pkg_old = json.loads(old['datapackage.json'].decode('utf-8'))
    check(A.dumps(pkg_old) + '\n' == old['datapackage.json'].decode('utf-8'),
          'CSV/datapackage.json round-trips through the formatter')
    pk = {r['name']: r['schema']['primaryKey'] for r in pkg_old['resources']}
    pk = {k: (v if isinstance(v, str) else v[0]) for k, v in pk.items()}
    tables = {}
    for f, b in old.items():
        if f.endswith('.csv'):
            h, rows = A.parse(b)
            check(A.ser(h, rows) == b, f'{f} round-trips byte for byte') if f in (
                [t + '.csv' for t in ORDER] + ['CHANGE_LOG.csv']) else None
            tables[f[:-4]] = (h, [dict(zip(h, r)) for r in rows])
    chg_h, chg = tables['CHANGE_LOG']
    n = max(int(r['change_id'].split('-')[1]) for r in chg) + 1
    log = []

    def logrow(table, key, field, ctype, o, nv, src, reason):
        nonlocal n
        log.append({'change_id': f'CHG-{n:06d}', 'backlog_item': ITEM, 'proposal_file': PROPOSAL, 'table_name': table,
                    'record_key': key, 'field_name': field, 'change_type': ctype, 'old_value': o, 'new_value': nv,
                    'source_id': src, 'reason': reason, 'status': 'applied', 'reviewer': REVIEWER,
                    'decided_date': DECIDED, 'applied_date': TODAY, 'legacy_log_row': ''})
        n += 1

    edits_all = []
    for draft in ('R-002', 'R-003'):
        folder = os.path.join(DRAFTS, draft)
        for name in ORDER:
            p = os.path.join(folder, name + '.csv')
            if not os.path.exists(p):
                continue
            dh, drows = rd_draft(p)
            th, trows = tables[name]
            if dh != th:
                sys.exit(f'{draft}/{name}.csv: header differs from CSV/{name}.csv')
            key = pk[name.lower()]
            have = {r[key] for r in trows}
            for r in drows:
                d = dict(zip(dh, r))
                if d[key] in have:
                    sys.exit(f'{draft}/{name}.csv: key {d[key]} already exists')
                have.add(d[key])
                trows.append(d)
                logrow(name.lower(), d[key], '*', 'add_record', '',
                       d.get('name') or d.get('code') or d.get('title') or d[key],
                       d.get('source_id', '') if name != 'SOURCES' else '', f'{draft} draft converted by R-059')
            added[name] = added.get(name, 0) + len(drows)
        pe = os.path.join(folder, 'EDITS.csv')
        if os.path.exists(pe):
            eh, erows = rd_draft(pe)
            for r in erows:
                e = dict(zip(eh, r))
                name = e['table_name'].upper()
                th, trows = tables[name]
                row = [x for x in trows if x[pk[name.lower()]] == e['record_key']]
                if len(row) != 1:
                    sys.exit(f'edit: {name} {e["record_key"]} not found')
                if row[0][e['column']] != e['old_value']:
                    sys.exit(f'edit: {name} {e["record_key"]}.{e["column"]} is {row[0][e["column"]]!r}, '
                             f'expected {e["old_value"]!r}')
                row[0][e['column']] = e['new_value']
                edits_all.append((name, e['record_key'], e['column'], e['old_value']))
                logrow(e['table_name'], e['record_key'], e['column'], 'set_value', e['old_value'], e['new_value'],
                       e['source_id'], e['reason'])
    # datapackage: descriptions of the two delivery columns
    pkg = json.loads(old['datapackage.json'].decode('utf-8'))
    for res in pkg['resources']:
        if res['name'] == 'sub_market':
            for f in res['schema']['fields']:
                if f['name'] in DELIVERY_DESC:
                    f['description'] = DELIVERY_DESC[f['name']]
    logrow('datapackage', 'sub_market', 'delivery_start_date, delivery_end_date', 'schema_change',
           'existing descriptions', 'descriptions state the derived delivery status',
           '', 'Decision 12: delivery period as dates on SUB_MARKET; status derived in v_sub_market (R-064).')
    tables['CHANGE_LOG'] = (chg_h, chg + log)
    for name in ORDER + ['CHANGE_LOG']:
        h, rows = tables[name]
        new[name + '.csv'] = A.ser(h, [[r.get(c, '') for c in h] for r in rows])
    new['datapackage.json'] = (A.dumps(pkg) + '\n').encode('utf-8')
    return new, added, edits_all, len(log)


def validate_dir(folder):
    report, pkg, tables = V.validate(A.Tree(folder), 'datapackage.json', max_shown=20)
    n = report.count('ERROR')
    if n:
        print(report.render([f'Validation of {folder}']))
    return n, report.count('WARN')


def post_checks(folder, label, added, nlog, old_counts):
    n_err, n_warn = validate_dir(folder)
    check(n_err == 0, f'{label}: validator {n_err} error(s), {n_warn} warning(s)')
    for name in ORDER:
        h, rows = A.parse(A.rb(os.path.join(folder, name + '.csv')))
        want = old_counts[name] + added.get(name, 0)
        check(len(rows) == want, f'{label}: {name} has {len(rows)} rows ({want} expected)')
    h, rows = A.parse(A.rb(os.path.join(folder, 'CHANGE_LOG.csv')))
    mine = [r for r in rows if r[1] == ITEM]
    ids = [int(r[0][4:]) for r in mine]
    check(len(mine) == nlog and ids == list(range(ids[0], ids[0] + nlog)),
          f'{label}: {len(mine)} CHANGE_LOG rows, contiguous ({nlog} expected)')
    bad = [f for f in sorted(os.listdir(folder)) if f.endswith('.csv') and not (
        A.rb(os.path.join(folder, f)).startswith(b'\xef\xbb\xbf')
        and A.rb(os.path.join(folder, f)).count(b'\n') == A.rb(os.path.join(folder, f)).count(b'\r\n'))]
    check(not bad, f'{label}: BOM and CRLF kept in every CSV {bad}')
    # decisions
    mh, mrows = A.parse(A.rb(os.path.join(folder, 'MECHANISM.csv')))
    m = {r[0]: dict(zip(mh, r)) for r in mrows}
    check(m['MEC-0032']['status'] == 'planned' and m['MEC-0032']['commodity'] == '', f'{label}: MEC-0032 planned, commodity blank')
    check([m[k]['jurisdiction'] for k in ('MEC-0135', 'MEC-0136', 'MEC-0137')] == ['uk', 'gb', 'gb'],
          f'{label}: jurisdiction CCL uk, CPS gb, UK ETS gb')
    check(m['MEC-0116']['closed_to_new_entrants_from'] == '2017-04-01' and m['MEC-0136']['status'] == 'live'
          and m['MEC-0136']['closed_to_new_entrants_from'] == '', f'{label}: RO closure 2017-04-01; CPS live, no closure')
    check(all(m[f'MEC-{i:04d}']['commodity'] == 'not_applicable' for i in range(123, 137)),
          f'{label}: charges, levies and taxes (MEC-0123..0136) have commodity not_applicable')
    rh, rrows = A.parse(A.rb(os.path.join(folder, 'MECHANISM_ORG_ROLE.csv')))
    ids_ = {r[0] for r in rrows}
    drop = ['MOR-000248', 'MOR-000251', 'MOR-000255', 'MOR-000265', 'MOR-000267', 'MOR-000271', 'MOR-000272',
            'MOR-000273', 'MOR-000274', 'MOR-000275', 'MOR-000276', 'MOR-000285']
    check(not (ids_ & set(drop)), f'{label}: the 12 dropped operator rows are absent')
    sh, srows = A.parse(A.rb(os.path.join(folder, 'SOURCES.csv')))
    check('SRC-0066' not in {r[0] for r in srows}, f'{label}: SRC-0066 absent')
    oh, orows = A.parse(A.rb(os.path.join(folder, 'ORGANISATIONS.csv')))
    check({r[0]: r[oh.index('org_type')] for r in orows}['ORG-0038'] == 'tax_authority', f'{label}: HMRC is tax_authority')
    ch, crows = A.parse(A.rb(os.path.join(folder, 'CITATIONS.csv')))
    check(not any(r[ch.index('source_id')] == 'SRC-0066' for r in crows), f'{label}: no citation of SRC-0066')


def lossless(old_dir, new_dir, edits, label):
    """Every non-blank cell of every existing table is unchanged in the same row and column, except the decided edits."""
    pkg = json.loads(A.rb(os.path.join(new_dir, 'datapackage.json')).decode('utf-8'))
    pk = {r['name']: r['schema']['primaryKey'] for r in pkg['resources']}
    pk = {k: (v if isinstance(v, str) else v[0]) for k, v in pk.items()}
    allowed = {(t.lower(), k, c) for t, k, c, _ in edits}
    problems, changed = [], []
    for f in sorted(os.listdir(old_dir)):
        if not f.endswith('.csv'):
            continue
        oh, orows = A.parse(A.rb(os.path.join(old_dir, f)))
        nh, nrows = A.parse(A.rb(os.path.join(new_dir, f)))
        if oh != nh:
            problems.append(f'{f}: header changed')
            continue
        if [r[0] for r in nrows[:len(orows)]] != [r[0] for r in orows]:
            problems.append(f'{f}: existing rows changed or reordered')
            continue
        key = pk.get(f[:-4].lower())
        ki = oh.index(key) if key in oh else 0
        for o, nw in zip(orows, nrows):
            for i, (c, v, w) in enumerate(zip(oh, o, nw)):
                if v != w:
                    changed.append((f[:-4].lower(), o[ki], c))
                    if v and (f[:-4].lower(), o[ki], c) not in allowed:
                        problems.append(f'{f} {o[ki]} {c}: {v[:40]!r} -> {w[:40]!r}')
    check(not problems, f'{label}: no existing non-blank value changed except the decided edits {problems[:5]}')
    extra = set(changed) - allowed
    check(not extra, f'{label}: every changed existing cell is a decided edit {sorted(extra)[:5]}')


def rollback(backup, changed):
    for f in changed:
        shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))


def main():
    ap = argparse.ArgumentParser(description='Apply R-064: the converted R-002/R-003 drafts.')
    ap.add_argument('--dry-run', action='store_true', help='build and check in build/scratch_r064/ only')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r064')

    # ---------- 1. refuse to run twice / on the wrong state ----------
    _, chg = A.parse(A.rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM for r in chg):
        sys.exit('CHANGE_LOG already has R-064 rows: already applied. Nothing written.')
    mh, mrows = A.parse(A.rb(os.path.join(CSVD, 'MECHANISM.csv')))
    if any(r[0] == 'MEC-0113' for r in mrows):
        sys.exit('MEC-0113 already exists: the drafts were already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists: refusing to overwrite a backup. Nothing written.')
    old = {f: A.rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}
    old_counts = {name: len(A.parse(old[name + '.csv'])[1]) for name in ORDER}

    # ---------- 2. build and check the scratch package ----------
    new, added, edits, nlog = build(old)
    changed_files = sorted(f for f in new if new[f] != old.get(f))
    check(set(new) <= set(old), 'no new files are created (all targets exist)')
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch', added, nlog, old_counts)
    lossless(CSVD, SCRATCH, edits, 'scratch')
    print('rows added:', {k: v for k, v in added.items()}, f'| edits: {len(edits)} | CHANGE_LOG +{nlog}')
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK: nothing in CSV/ or research/ was changed. Scratch package: {SCRATCH}')
        return

    # ---------- 3. back up the changed files, confirmed by SHA-256 ----------
    os.makedirs(backup)
    sums = []
    for f in changed_files:
        src, dst = os.path.join(CSVD, f), os.path.join(backup, f)
        shutil.copy2(src, dst)
        h1, h2 = A.sha(A.rb(src)), A.sha(A.rb(dst))
        if h1 != h2 or h1 != A.sha(old[f]):
            sys.exit(f'Backup of {f} does not match (SHA-256 {h1} vs {h2}). Nothing in CSV/ was changed.')
        sums.append(f'{h1}  {f}')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')
    print(f'Backup confirmed: {len(changed_files)} files in {os.path.relpath(backup, ROOT)}')

    # ---------- 4. write ----------
    for f in changed_files:
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(new[f])
    for f in changed_files:
        if A.sha(A.rb(os.path.join(CSVD, f))) != A.sha(new[f]):
            rollback(backup, changed_files)
            sys.exit(f'{f} was not written as planned. Backup restored.')

    # ---------- 5. re-check CSV/ against the backup ----------
    post_checks(CSVD, 'CSV/', added, nlog, old_counts)
    shutil.rmtree(OLD_VIEW, ignore_errors=True)
    os.makedirs(OLD_VIEW)
    for f, b in old.items():
        src = os.path.join(backup, f)
        with open(os.path.join(OLD_VIEW, f), 'wb') as fh:
            fh.write(A.rb(src) if os.path.isfile(src) else b)
    lossless(OLD_VIEW, CSVD, edits, 'CSV/ vs backup')
    if not ok:
        rollback(backup, changed_files)
        sys.exit('Post-write checks FAILED: the backup was restored.')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    shutil.rmtree(OLD_VIEW, ignore_errors=True)
    print(f'APPLIED: R-002/R-003 drafts are in CSV/. Backup: {os.path.relpath(backup, ROOT)}')


if __name__ == '__main__':
    main()
