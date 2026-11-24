"""R-055: apply the approved R-023 drafts (Phase 2 completion) to CSV/.

ONE-OFF SCRIPT. Decisions D1-D11 of the R-023 proposal (research/proposals/2026-11-23-R-023-governance-
tables-and-citations.md, "Decisions") were decided by the main session under the human's delegation on
2026-11-23; D5: the reviewer is shown in published data as the role label `project owner`.

Steps (the drafts are in research/drafts/R-023/):
  1. Add 7 tables to CSV/: LK_RECORD_STATUS, LK_CONFIDENCE, LK_CITATION_SUPPORT, LK_CHANGE_STATUS,
     LK_CHANGE_TYPE, CITATIONS (201 seeded rows) and CHANGE_LOG (the 407 old log rows exploded to 1,339,
     plus the rows for this apply).
  2. Append SRC-0061 to SOURCES.
  3. Append record_status, last_verified_date and last_verified_by to the 8 curated tables.
  4. Clear the 6 PARTICIPANTS Notes cells listed in NOTES_CLEARED.csv (their content is now in CITATIONS
     CIT-000196..000201 and in CHANGE_LOG).
  5. Merge datapackage_fragment.json into CSV/datapackage.json, keeping its formatting (the formatter of
     scripts/apply_r025.py). 27 resources become 34.
  6. Log this apply as CHG-001340 onward in CSV/CHANGE_LOG.csv. research/change_log.csv is frozen (an
     archive): this script checks it is not touched.
  7. Back up what it changes to research/backups/<date>-pre-r055/ (SHA-256 confirmed), write, re-read
     the files, check that no cell outside the intended changes moved, and run scripts/validate.py.

Run:  python scripts/apply_r055.py --dry-run   (writes to a scratch copy and validates it there)
      python scripts/apply_r055.py             (apply)
Re-running after it has been applied stops at the first check, before any write.
"""
import argparse, copy, csv, datetime, hashlib, io, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
CSVD = os.path.join(ROOT, 'CSV')
DRAFT = os.path.join(ROOT, 'research', 'drafts', 'R-023')
OLDLOG = os.path.join(ROOT, 'research', 'change_log.csv')
PKG = os.path.join(CSVD, 'datapackage.json')
PROP = 'research/proposals/2026-11-23-R-023-governance-tables-and-citations.md'
ITEM = 'R-055'
DECIDED = '2026-11-23'
APPROVAL = ('R-023 decisions D1-D11 approved 2026-11-23 (decided by the main session under the human\'s '
            'delegation; D5: reviewer shown as the role label "project owner")')
REVIEWER = 'project owner'
TABLES8 = {'key_data': 'KEY_DATA', 'market_info': 'MARKET_INFO', 'technical': 'TECHNICAL',
           'dispatch': 'DISPATCH', 'participants': 'PARTICIPANTS', 'description': 'DESCRIPTION',
           'organisations': 'ORGANISATIONS', 'mechanism_org_role': 'MECHANISM_ORG_ROLE'}
NEW_LOOKUPS = ['LK_RECORD_STATUS', 'LK_CONFIDENCE', 'LK_CITATION_SUPPORT', 'LK_CHANGE_STATUS', 'LK_CHANGE_TYPE']
NEW_FILES = NEW_LOOKUPS + ['CITATIONS', 'CHANGE_LOG']
RECORD_COLS = ['record_status', 'last_verified_date', 'last_verified_by']
LOG_HEADER = ['change_id', 'backlog_item', 'proposal_file', 'table_name', 'record_key', 'field_name',
              'change_type', 'old_value', 'new_value', 'source_id', 'reason', 'status', 'reviewer',
              'decided_date', 'applied_date', 'legacy_log_row']
SRC_NEW = 'SRC-0061'


def read_bytes(p):
    with open(p, 'rb') as fh:
        return fh.read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def parse(b):
    return list(csv.reader(io.StringIO(b.decode('utf-8-sig'), newline='')))


def serialise(rows):
    out = io.StringIO(newline='')
    csv.writer(out, lineterminator='\r\n').writerows(rows)
    return ('﻿' + out.getvalue()).encode('utf-8')


def load(path):
    b = read_bytes(path)
    rows = parse(b)
    assert serialise(rows) == b, f'{path} would not round-trip byte-for-byte (BOM / CRLF / quoting)'
    return rows


def dumps(o, ind=0, width=110):
    """R-010's formatter (as in apply_r025.py): keep short objects and arrays on one line."""
    flat = json.dumps(o, ensure_ascii=False)
    if not isinstance(o, (dict, list)) or len(flat) + ind <= width:
        return flat
    pad, pad1 = ' ' * ind, ' ' * (ind + 2)
    if isinstance(o, dict):
        items = [f'{pad1}{json.dumps(k)}: {dumps(v, ind + 2, width)}' for k, v in o.items()]
        return '{\n' + ',\n'.join(items) + '\n' + pad + '}'
    items = [pad1 + dumps(v, ind + 2, width) for v in o]
    return '[\n' + ',\n'.join(items) + '\n' + pad + ']'


ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)


def merge_schema(pkg, frag):
    """The fragment merged into the package; new tables are placed like the earlier applies did: content
    tables first (CITATIONS and CHANGE_LOG after mechanism_org_role), then the lookups A-Z."""
    pkg = copy.deepcopy(pkg)
    by = {r['name']: r for r in pkg['resources']}
    for name, fields in frag['added_fields'].items():
        by[name]['schema']['fields'].extend(copy.deepcopy(fields))
    for name, fks in frag['added_foreign_keys'].items():
        by[name]['schema'].setdefault('foreignKeys', []).extend(copy.deepcopy(fks))
    for name, desc in frag['description_updates'].items():
        by[name]['description'] = desc
    new = copy.deepcopy(frag['new_resources'])
    content = [r for r in pkg['resources'] if not r['name'].startswith('lk_')]
    i = [r['name'] for r in content].index('mechanism_org_role') + 1
    content = content[:i] + [r for r in new if not r['name'].startswith('lk_')] + content[i:]
    lks = sorted([r for r in pkg['resources'] if r['name'].startswith('lk_')]
                 + [r for r in new if r['name'].startswith('lk_')], key=lambda r: r['name'])
    pkg['resources'] = content + lks
    return pkg


def main():
    ap = argparse.ArgumentParser(description='Apply R-023 (R-055): governance tables, citations, record status.')
    ap.add_argument('--dry-run', action='store_true',
                    help='write a scratch copy, run the validator there, change nothing in the repository')
    a = ap.parse_args()
    today = datetime.date.today().isoformat()

    # ---------- pre-checks: refuse to run twice ----------
    for n in NEW_FILES:
        if os.path.exists(os.path.join(CSVD, n + '.csv')):
            sys.exit(f'CSV/{n}.csv already exists: R-055 was already applied. Nothing written.')
    pkg_raw = read_bytes(PKG).decode('utf-8')
    nl = '\r\n' if '\r\n' in pkg_raw else '\n'
    pkg = json.loads(pkg_raw)
    if any(r['name'] in ('citations', 'change_log') for r in pkg['resources']):
        sys.exit('datapackage.json already declares citations/change_log: already applied. Nothing written.')
    assert dumps(pkg) + '\n' == pkg_raw.replace('\r\n', '\n'), 'datapackage.json formatting not reproducible'

    old = {n: load(os.path.join(CSVD, f + '.csv')) for n, f in TABLES8.items()}
    old['sources'] = load(os.path.join(CSVD, 'SOURCES.csv'))
    for n, rows in old.items():
        assert not set(RECORD_COLS) & set(rows[0]), f'{n} already has record columns'
    draft = {n: load(os.path.join(DRAFT, n + '.csv')) for n in NEW_FILES + ['NOTES_CLEARED', 'SOURCES_additions']}
    rec = {n: load(os.path.join(DRAFT, f'RECORD_COLUMNS_{f}.csv')) for n, f in TABLES8.items()}
    with open(os.path.join(DRAFT, 'datapackage_fragment.json'), encoding='utf-8') as fh:
        frag = json.load(fh)
    oldlog_bytes = read_bytes(OLDLOG)
    oldlog_rows = parse(oldlog_bytes)
    assert serialise(oldlog_rows) == oldlog_bytes, 'research/change_log.csv would not round-trip'
    csv_before = {f: sha(read_bytes(os.path.join(CSVD, f))) for f in os.listdir(CSVD)}

    # the drafts must still match the data they were built from
    legacy = [r for r in draft['CHANGE_LOG'][1:] if r[15]]
    assert draft['CHANGE_LOG'][0] == LOG_HEADER
    assert max(int(r[15]) for r in legacy) == len(oldlog_rows) - 1, \
        'research/change_log.csv has rows the CHANGE_LOG draft does not know: rebuild the draft'
    assert [r[0] for r in draft['CHANGE_LOG'][1:]] == [f'CHG-{i:06d}' for i in range(1, len(draft['CHANGE_LOG']))]
    n_old_log = len(draft['CHANGE_LOG']) - 1

    # ---------- 3 + 4. record columns and cleared notes ----------
    cleared = {(r[0], r[1], r[2]): r[3] for r in draft['NOTES_CLEARED'][1:]}
    assert all(r[4] == '' for r in draft['NOTES_CLEARED'][1:])
    out = {}
    seed = {}
    for n in TABLES8:
        h, rows = old[n][0], [list(r) for r in old[n][1:]]
        rh, rrows = rec[n][0], rec[n][1:]
        assert rh[1:] == RECORD_COLS, (n, rh)
        add = {r[0]: r[1:] for r in rrows}
        assert len(add) == len(rows) and [r[0] for r in rows] == [r[0] for r in rrows], \
            f'{n}: RECORD_COLUMNS draft keys differ from the table'
        seed[n] = {}
        for r in rows:
            for (tt, k, col), oldv in cleared.items():
                if tt == n and k == r[0]:
                    assert r[h.index(col)] == oldv, f'{n} {k} {col}: current text differs from NOTES_CLEARED'
                    r[h.index(col)] = ''
            r.extend(add[r[0]])
            seed[n][add[r[0]][0]] = seed[n].get(add[r[0]][0], 0) + 1
        out[TABLES8[n]] = [h + RECORD_COLS] + rows
    assert sum(1 for k in cleared) == 6 and all(k[0] == 'participants' for k in cleared)

    # ---------- 2. SOURCES ----------
    sh, srows = old['sources'][0], old['sources'][1:]
    ah, arows = draft['SOURCES_additions'][0], draft['SOURCES_additions'][1:]
    assert sh == ah and [r[0] for r in arows] == [SRC_NEW] and SRC_NEW not in {r[0] for r in srows}
    out['SOURCES'] = [sh] + [list(r) for r in srows] + [list(r) for r in arows]

    # ---------- 6. CHANGE_LOG rows for this apply ----------
    log_add = []

    def L(table, key, field, ctype, ov, nv, reason, source=''):
        cid = f'CHG-{n_old_log + len(log_add) + 1:06d}'
        log_add.append([cid, ITEM, PROP, table, key, field, ctype, ov, nv, source,
                        f'{reason}; {APPROVAL}', 'applied', REVIEWER, DECIDED, today, ''])
    n_log_total = n_old_log + 7 + 24 + 1 + 6 + 1
    for n in NEW_FILES:
        nrows = len(draft[n]) - 1
        if n == 'CHANGE_LOG':
            nrows = n_log_total
        extra = {'CITATIONS': '; seeded from provenance already held, no new research (CITATIONS_SEED_ORIGIN.csv)',
                 'CHANGE_LOG': (f'; research/change_log.csv (407 rows) exploded to {n_old_log} rows, plus the '
                                f'{n_log_total - n_old_log} rows of this apply. research/change_log.csv is now a frozen archive')
                 }.get(n, '')
        L(n.lower(), '', '', 'add_table', '(absent)', f'new table, {nrows} rows, from research/drafts/R-023/{n}.csv{extra}',
          'R-023 Phase 2 governance tables')
    for n in TABLES8:
        k = ', '.join(f'{c} {v}' for c, v in sorted(seed[n].items()))
        for col in RECORD_COLS:
            L(n, '', col, 'add_column', '(absent)',
              f'{col} added as a new last column' + (f' (seeded for all rows: {k})' if col == 'record_status' else ' (blank)'),
              'R-023 record-level status columns (R-001 Change 8)')
    L('sources', SRC_NEW, '', 'add_record', '(absent)',
      'new internal source: the original six-file dataset (research/backups/2026-11-23-pre-phase1/)',
      'R-023 D6', SRC_NEW)
    for (tt, k, col), v in sorted(cleared.items()):
        mv = next(r[5] for r in draft['NOTES_CLEARED'][1:] if r[1] == k)
        L(tt, k, col, 'set_value', v, '(blank)',
          f'R-023 section 5: the qualifier moved to CITATIONS ({mv}); the original value is in the R-021 rows of this log')
    L('datapackage', '', '', 'schema_change', f'{len(pkg["resources"])} resources',
      f'{len(pkg["resources"]) + len(frag["new_resources"])} resources: added {", ".join(r["name"] for r in frag["new_resources"])}; '
      f'record_status, last_verified_date, last_verified_by added to {", ".join(TABLES8)}; foreign keys '
      'record_status -> lk_record_status; sources description updated', 'R-023 schema fragment (R-031)')
    assert len(log_add) == n_log_total - n_old_log, (len(log_add), n_log_total - n_old_log)
    out['CHANGE_LOG'] = draft['CHANGE_LOG'] + log_add
    for n in NEW_FILES:
        if n != 'CHANGE_LOG':
            out[n] = draft[n]

    # ---------- 5. schema ----------
    new_pkg = merge_schema(pkg, frag)
    pkg_text = (dumps(new_pkg) + '\n').replace('\n', nl)
    print(f'planned: {len(out)} CSV files written or added, {len(pkg["resources"])} -> {len(new_pkg["resources"])} resources, '
          f'{len(log_add)} change_log rows appended (CHG-{n_old_log + 1:06d}..CHG-{n_log_total:06d})')

    print('\n=== Checks on the planned result ===')
    check_all(old, out, pkg, new_pkg, frag, cleared, draft)
    if not ok:
        sys.exit('\nOVERALL: FAIL - nothing written')

    def write_all(dest):
        for n, rows in out.items():
            with open(os.path.join(dest, n + '.csv'), 'wb') as fh:
                fh.write(serialise(rows))
        with open(os.path.join(dest, 'datapackage.json'), 'wb') as fh:
            fh.write(pkg_text.encode('utf-8'))

    def run_validator(pkg_path):
        rel = os.path.relpath(pkg_path, ROOT).replace(os.sep, '/')
        p = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'validate.py'), '--package', rel],
                           cwd=ROOT, capture_output=True, text=True)
        print('\n'.join(l for l in p.stdout.splitlines() if 'WARN' in l or 'ERROR' in l or 'RESULT' in l
                        or 'Summary' in l))
        return p.returncode

    if a.dry_run:
        scratch = tempfile.mkdtemp(prefix='r055-', dir=os.environ.get('R055_SCRATCH') or None)
        dest = os.path.join(scratch, 'CSV')
        shutil.copytree(CSVD, dest)
        write_all(dest)
        print(f'\n=== Validator on the planned result (scratch copy {scratch}) ===')
        rc = run_validator(os.path.join(dest, 'datapackage.json'))
        check(rc == 0, 'scripts/validate.py passes on the planned result')
        print('\nDRY RUN:', 'all checks pass.' if ok else 'FAIL.', 'Nothing written to the repository.')
        sys.exit(0 if ok else 1)

    # ---------- backup, write, verify ----------
    bdir = os.path.join(ROOT, 'research', 'backups', f'{today}-pre-r055')
    if os.path.exists(bdir):
        sys.exit(f'Backup folder already exists, stopping: {bdir}')
    os.makedirs(bdir)
    changed = [os.path.join(CSVD, f + '.csv') for f in list(TABLES8.values()) + ['SOURCES']] + [PKG]
    for p in changed:
        dst = os.path.join(bdir, os.path.basename(p))
        shutil.copy2(p, dst)
        assert sha(read_bytes(dst)) == sha(read_bytes(p)), dst
    print(f'\nBacked up {len(changed)} files to {os.path.relpath(bdir, ROOT)} (SHA-256 confirmed)')
    write_all(CSVD)
    print('\n=== Checks on the files as written ===')
    disk = {n: parse(read_bytes(os.path.join(CSVD, n + '.csv'))) for n in out}
    for n in out:
        b = read_bytes(os.path.join(CSVD, n + '.csv'))
        check(b.startswith(b'\xef\xbb\xbf') and b.count(b'\n') == b.count(b'\r\n'), f'{n}.csv: BOM and CRLF kept')
    check_all(old, disk, pkg, json.loads(read_bytes(PKG).decode('utf-8')), frag, cleared, draft)
    check(read_bytes(os.path.join(CSVD, 'datapackage.json')).decode('utf-8') == pkg_text, 'datapackage.json written as planned')
    untouched = [f for f, h in csv_before.items() if f not in {n + '.csv' for n in out} | {'datapackage.json'}
                 and sha(read_bytes(os.path.join(CSVD, f))) != h]
    check(not untouched, f'every other file in CSV/ is byte-identical {untouched}')
    check(read_bytes(OLDLOG) == oldlog_bytes, 'research/change_log.csv untouched (frozen archive)')
    check(run_validator(PKG) == 0, 'scripts/validate.py passes on CSV/')
    print('\nOVERALL:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


def check_all(old, out, pkg, new_pkg, frag, cleared, draft):
    for n, f in TABLES8.items():
        o, w = old[n], out[f]
        check(w[0] == o[0] + RECORD_COLS, f'{f}: header = old header + 3 record columns')
        check([r[0] for r in o[1:]] == [r[0] for r in w[1:]], f'{f}: same {len(o) - 1} keys in the same order')
        moved = []
        for ro, rw in zip(o[1:], w[1:]):
            for j, c in enumerate(o[0]):
                if rw[j] != ro[j] and not ((n, ro[0], c) in cleared and rw[j] == ''):
                    moved.append((ro[0], c))
        check(not moved, f'{f}: no cell moved outside the 6 cleared notes {moved[:3]}')
        check(all(len(r) == len(w[0]) for r in w), f'{f}: every row has {len(w[0])} cells')
    o, w = old['sources'], out['SOURCES']
    check(w[0] == o[0] and w[:len(o)] == o and len(w) == len(o) + 1, 'SOURCES: existing rows unchanged, one row added')
    check(w[-1][0] == SRC_NEW, f'SOURCES: new row is {SRC_NEW}')
    cleared_cells = [(r[0], r[o_i]) for r in out['PARTICIPANTS'][1:]
                     for o_i in [out['PARTICIPANTS'][0].index('Notes')] if r[0] in {k[1] for k in cleared}]
    check(all(v == '' for _, v in cleared_cells) and len(cleared_cells) == 6, 'PARTICIPANTS: the 6 Notes cells are blank')
    for n in NEW_FILES:
        check(out[n][0] == draft[n][0] and out[n][:len(draft[n])] == draft[n], f'{n}: draft rows kept exactly')
    ids = [r[0] for r in out['CHANGE_LOG'][1:]]
    check(ids == [f'CHG-{i:06d}' for i in range(1, len(ids) + 1)], f'CHANGE_LOG: {len(ids)} sequential IDs')
    # schema: nothing else in the descriptor moved
    ob = {r['name']: r for r in pkg['resources']}
    nb = {r['name']: r for r in new_pkg['resources']}
    check(set(nb) == set(ob) | {r['name'] for r in frag['new_resources']}, f'schema: {len(nb)} resources')
    drift = []
    for name, r in ob.items():
        exp = copy.deepcopy(r)
        if name in frag['added_fields']:
            exp['schema']['fields'] += frag['added_fields'][name]
            exp['schema'].setdefault('foreignKeys', []).extend(frag['added_foreign_keys'][name])
        if name in frag['description_updates']:
            exp['description'] = frag['description_updates'][name]
        if nb[name] != exp:
            drift.append(name)
    check(not drift, f'schema: existing resources changed only as the fragment says {drift}')
    check(all(nb[r['name']] == r for r in frag['new_resources']), 'schema: new resources equal the fragment')
    check({k: v for k, v in new_pkg.items() if k != 'resources'} == {k: v for k, v in pkg.items() if k != 'resources'},
          'schema: package-level fields unchanged')


if __name__ == '__main__':
    main()
