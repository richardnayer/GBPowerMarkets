"""R-058: apply R-001 Phase 4 (per the R-056 design) to CSV/.

ONE-OFF SCRIPT. The design is research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md
(section 5; decisions J1-J10 were taken by the main session under the human's delegation on 2026-11-24).
It starts from the Phase 3 CSV/ written by R-057 (apply_r057.py) and reads only the seed and lookup files
in research/drafts/R-056/ (RELATIONSHIP_SEED.csv, lookups/, datapackage.json = the end-state data dictionary).

What it does (spec section 5)
  1. 10 new lookups: LK_JURISDICTION (gb, gb_sem, uk) and LK_RELATIONSHIP_TYPE (7 types) seeded; 8 header only.
  2. LK_MECHANISM_CLASS gains has_market_info / has_technical / has_instrument_info / has_scheme_info /
     has_charge_info.
  3. MECHANISM gains jurisdiction (gb for 110 rows, gb_sem for MEC-0064/0065, with 2 citations to SRC-0060),
     status_as_of and closed_to_new_entrants_from (both blank).
  4. INSTRUMENT_INFO, SCHEME_INFO, CHARGE_INFO: header only.
  5. MECHANISM_RELATIONSHIP: 32 `proposed` rows from RELATIONSHIP_SEED.csv.
  6. The 8 MARKET_INFO notes that the relationships replace are cleared.
  7. datapackage.json: the 59-resource end state.  CHANGE_LOG: 177 rows (CHG-002674..002850).

Steps: refuse to run twice; build in build/scratch_r058/ and check; --dry-run stops there; back up the 6
changed files to research/backups/<date>-pre-r058/ (SHA-256 confirmed); write; re-check CSV/; on any failure
restore the backup and remove the new files.

Run:  python scripts/apply_r058.py --dry-run
      python scripts/apply_r058.py
"""
import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
SPEC = os.path.join(ROOT, 'research', 'drafts', 'R-056')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r058')
sys.path.insert(0, HERE)
import validate as V          # noqa: E402

PROPOSAL = 'research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md'
ITEM = 'R-058'
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
R4 = "R-001 Phase 4 per R-056 (main-session approval under the human's delegation)"
NEW_LOOKUPS = ['LK_JURISDICTION', 'LK_RELATIONSHIP_TYPE', 'LK_INSTRUMENT_TYPE', 'LK_LOAD_SHAPE',
               'LK_SETTLEMENT_TYPE', 'LK_ALLOCATION_METHOD', 'LK_PRICE_BASIS', 'LK_INDEXATION',
               'LK_INDUSTRY_CODE', 'LK_TARIFF_PERIOD']
SUBTYPE_COLS = ['has_market_info', 'has_technical', 'has_instrument_info', 'has_scheme_info', 'has_charge_info']
NEW_TABLES = ['INSTRUMENT_INFO', 'SCHEME_INFO', 'CHARGE_INFO', 'MECHANISM_RELATIONSHIP']
CHANGED = ['LK_MECHANISM_CLASS.csv', 'MECHANISM.csv', 'CITATIONS.csv', 'MARKET_INFO.csv', 'CHANGE_LOG.csv',
           'datapackage.json']
CO_OPT = ['MEC-0001', 'MEC-0002', 'MEC-0003', 'MEC-0004', 'MEC-0005', 'MEC-0006', 'MEC-0010', 'MEC-0011']
BM_NOTE = ['MEC-0010', 'MEC-0011']
GB_SEM = ['MEC-0064', 'MEC-0065']
EXPECTED_LOG_ROWS = 177
TODAY = datetime.date.today().isoformat()
OLD_VIEW = os.path.join(ROOT, 'build', 'scratch_r058_old')


class Tree(V.WorkingTree):
    def __init__(self, root):
        self.root, self.label = root, f'folder {root}'

    def read(self, relpath):
        p = os.path.join(self.root, relpath)
        if not os.path.isfile(p):
            return None
        with open(p, 'rb') as fh:
            return fh.read()

    def list_dir(self, reldir):
        p = os.path.join(self.root, reldir)
        return sorted(os.listdir(p)) if os.path.isdir(p) else []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rb(p):
    with open(p, 'rb') as fh:
        return fh.read()


def dumps(o, ind=0, width=110):
    """The repository's datapackage.json formatter (as in apply_r055.py / apply_r057.py)."""
    flat = json.dumps(o, ensure_ascii=False)
    if not isinstance(o, (dict, list)) or len(flat) + ind <= width:
        return flat
    pad, pad1 = ' ' * ind, ' ' * (ind + 2)
    if isinstance(o, dict):
        items = [f'{pad1}{json.dumps(k)}: {dumps(v, ind + 2, width)}' for k, v in o.items()]
        return '{\n' + ',\n'.join(items) + '\n' + pad + '}'
    items = [pad1 + dumps(v, ind + 2, width) for v in o]
    return '[\n' + ',\n'.join(items) + '\n' + pad + ']'


def parse(b):
    rows = list(csv.reader(io.StringIO(b.decode('utf-8-sig'), newline='')))
    return rows[0], rows[1:]


def ser(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    w.writerows(rows)
    return b'\xef\xbb\xbf' + buf.getvalue().encode('utf-8')


ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)
    return bool(cond)


def validate_dir(folder):
    report, pkg, tables = V.validate(Tree(folder), 'datapackage.json', max_shown=20)
    n = report.count('ERROR')
    if n:
        print(report.render([f'Validation of {folder}']))
    return n, report.count('WARN'), pkg


def spec_csv(rel):
    return parse(rb(os.path.join(SPEC, rel)))


def build(old):
    """Return the bytes of the 6 changed and 14 new files, built from the Phase 3 bytes."""
    new = {}
    pkg = json.loads(rb(os.path.join(SPEC, 'datapackage.json')).decode('utf-8'))
    pkg_old = json.loads(old['datapackage.json'].decode('utf-8'))
    check(dumps(pkg_old) + '\n' == old['datapackage.json'].decode('utf-8'),
          'CSV/datapackage.json round-trips through the formatter')
    fields = {r['name']: [f['name'] for f in r['schema']['fields']] for r in pkg['resources']}
    paths = {r['name']: r['path'] for r in pkg['resources']}

    chg_h, chg = parse(old['CHANGE_LOG.csv'])
    check(ser(chg_h, chg) == old['CHANGE_LOG.csv'], 'CHANGE_LOG.csv round-trips byte for byte')
    n = int(chg[-1][0][4:]) + 1
    log = []

    def add(table, key, field, ctype, o, nv, reason, source=''):
        nonlocal n
        row = {'change_id': f'CHG-{n:06d}', 'backlog_item': ITEM, 'proposal_file': PROPOSAL, 'table_name': table,
               'record_key': key, 'field_name': field, 'change_type': ctype, 'old_value': o, 'new_value': nv,
               'source_id': source, 'reason': reason, 'status': 'applied', 'reviewer': REVIEWER,
               'decided_date': DECIDED, 'applied_date': TODAY, 'legacy_log_row': ''}
        log.append([row[c] for c in chg_h])
        n += 1

    # 1. lookups
    for name in NEW_LOOKUPS:
        h, rows = spec_csv(f'lookups/{name}.csv')
        new[name + '.csv'] = ser(h, rows)
        add(name.lower(), '', '', 'add_table', '', name + '.csv', R4)
    # 2. LK_MECHANISM_CLASS has_* columns
    h, rows = parse(old['LK_MECHANISM_CLASS.csv'])
    check(ser(h, rows) == old['LK_MECHANISM_CLASS.csv'], 'LK_MECHANISM_CLASS.csv round-trips byte for byte')
    sh, srows = spec_csv('lookups/LK_MECHANISM_CLASS_subtype_columns.csv')
    sub = {r[0]: dict(zip(sh, r)) for r in srows}
    check(set(sub) == {r[0] for r in rows}, 'subtype map covers exactly the LK_MECHANISM_CLASS codes')
    new['LK_MECHANISM_CLASS.csv'] = ser(h + SUBTYPE_COLS, [r + [sub[r[0]][c] for c in SUBTYPE_COLS] for r in rows])
    for c in SUBTYPE_COLS:
        add('lk_mechanism_class', '', c, 'add_column', '', c, R4 + ' (Change 13: the class decides the subtype)')
    # 3. MECHANISM
    h, rows = parse(old['MECHANISM.csv'])
    check(ser(h, rows) == old['MECHANISM.csv'], 'MECHANISM.csv round-trips byte for byte')
    nh = fields['mechanism']
    check([c for c in nh if c in h] == h, 'MECHANISM: the end-state header keeps every existing column in order')
    out = []
    for r in rows:
        d = dict(zip(h, r))
        d['jurisdiction'] = 'gb_sem' if d['mechanism_id'] in GB_SEM else 'gb'
        d['status_as_of'] = d['closed_to_new_entrants_from'] = ''
        out.append([d[c] for c in nh])
        add('mechanism', d['mechanism_id'], 'jurisdiction', 'set_value', '', d['jurisdiction'], R4 + ' (Question 7)')
    new['MECHANISM.csv'] = ser(nh, out)
    for c in ('jurisdiction', 'status_as_of', 'closed_to_new_entrants_from'):
        add('mechanism', '', c, 'add_column', '', c, R4)
    # citations for gb_sem
    ch, cits = parse(old['CITATIONS.csv'])
    check(ser(ch, cits) == old['CITATIONS.csv'], 'CITATIONS.csv round-trips byte for byte')
    k = int(cits[-1][0][4:])
    for mid in GB_SEM:
        k += 1
        cid = f'CIT-{k:06d}'
        d = {'citation_id': cid, 'table_name': 'mechanism', 'record_key': mid, 'field_name': 'jurisdiction',
             'source_id': 'SRC-0060', 'locator': '', 'support': 'supports', 'confidence': 'high',
             'quote_or_note': 'Nord Pool describes the SEM-GB intraday auctions as coupling the GB and Irish (SEM) markets.'}
        cits.append([d[c] for c in ch])
        add('citations', cid, '*', 'add_record', '', f'mechanism {mid} jurisdiction', R4, 'SRC-0060')
    new['CITATIONS.csv'] = ser(ch, cits)
    # 4. subtype tables, header only
    for rn in ('instrument_info', 'scheme_info', 'charge_info'):
        new[paths[rn]] = ser(fields[rn], [])
        add(rn, '', '', 'add_table', '', paths[rn], R4 + ' (Change 13; rows from R-059/R-024)')
    # 5. relationships
    rh = fields['mechanism_relationship']
    seed_h, seed = spec_csv('RELATIONSHIP_SEED.csv')
    rel = []
    for s in seed:
        d = dict(zip(seed_h, s))
        row = {c: '' for c in rh}
        row.update(d)
        row['record_status'] = 'proposed'
        rel.append([row[c] for c in rh])
        add('mechanism_relationship', d['relationship_id'], '*', 'add_record', '',
            f'{d["from_mechanism_id"]} {d["relationship_type"]} {d["to_mechanism_id"]}', R4 + ' (R-041)', d['source_id'])
    new['MECHANISM_RELATIONSHIP.csv'] = ser(rh, rel)
    add('mechanism_relationship', '', '', 'add_table', '', 'MECHANISM_RELATIONSHIP.csv', R4 + ' (Change 13)')
    # 6. clear the 8 notes held as relationships
    h, rows = parse(old['MARKET_INFO.csv'])
    check(ser(h, rows) == old['MARKET_INFO.csv'], 'MARKET_INFO.csv round-trips byte for byte')
    ni, mi = h.index('notes'), h.index('mechanism_id')
    for r in rows:
        if r[mi] in CO_OPT and r[ni]:
            add('market_info', r[mi], 'notes', 'set_value', r[ni], '',
                R4 + ': the qualifier is now MECHANISM_RELATIONSHIP rows (R-041)')
            r[ni] = ''
    new['MARKET_INFO.csv'] = ser(h, rows)
    # 7. schema, change log
    add('datapackage', '', '', 'schema_change', f'{len(pkg_old["resources"])} resources',
        f'{len(pkg["resources"])} resources (R-001 Phase 4 per R-056)', R4)
    new['CHANGE_LOG.csv'] = ser(chg_h, chg + log)
    new['datapackage.json'] = (dumps(pkg) + '\n').encode('utf-8')
    return new, pkg, pkg_old, len(log)


def check_counts(folder, label):
    _, exp = spec_csv('EXPECTED_ROW_COUNTS.csv')
    eh = ['file', 'now', 'after_phase3', 'deprecated_after_phase3', 'after_phase4', 'deprecated_after_phase4']
    exp = [dict(zip(eh, r)) for r in exp]
    want = {r['file']: r for r in exp if r['after_phase4'] != ''}
    present = {f for f in os.listdir(folder) if f.endswith('.csv')}
    check(present == set(want), f'{label}: file set = the {len(want)} Phase 4 files '
                                f'(extra {sorted(present - set(want))}, missing {sorted(set(want) - present)})')
    bad = []
    for f in sorted(set(want) & present):
        h, rows = parse(rb(os.path.join(folder, f)))
        r = want[f]
        if len(rows) != int(r['after_phase4']):
            bad.append(f'{f}: {len(rows)} rows, expected {r["after_phase4"]}')
        if r['deprecated_after_phase4'] != '' and 'record_status' in h:
            d = sum(1 for x in rows if x[h.index('record_status')] == 'deprecated')
            if d != int(r['deprecated_after_phase4']):
                bad.append(f'{f}: {d} deprecated, expected {r["deprecated_after_phase4"]}')
    check(not bad, f'{label}: row counts (and deprecated counts) match EXPECTED_ROW_COUNTS after_phase4 {bad}')


def lossless(old_dir, new_dir, label):
    """Every non-blank cell of every Phase 3 file is still present in the same file (same row, same column),
    except the 8 cleared MARKET_INFO notes, which must be covered by relationship rows."""
    problems, cleared = [], []
    for f in sorted(os.listdir(old_dir)):
        if not f.endswith('.csv'):
            continue
        oh, orows = parse(rb(os.path.join(old_dir, f)))
        nh, nrows = parse(rb(os.path.join(new_dir, f)))
        if len(nrows) < len(orows) or [r[0] for r in nrows[:len(orows)]] != [r[0] for r in orows]:
            problems.append(f'{f}: rows changed or reordered')
            continue
        for c in oh:
            if c not in nh:
                problems.append(f'{f}: column {c} gone')
        for o, nw in zip(orows, nrows):
            nd = dict(zip(nh, nw))
            for c, v in zip(oh, o):
                if v and nd.get(c) != v:
                    if (f, c) == ('MARKET_INFO.csv', 'notes') and nd.get(c) == '':
                        cleared.append(o[0])
                    else:
                        problems.append(f'{f} {o[0]} {c}: {v[:40]!r} -> {nd.get(c)!r}')
    check(not problems, f'{label}: every non-blank cell of the Phase 3 files is unchanged {problems[:5]}')
    check(sorted(cleared) == sorted(CO_OPT), f'{label}: exactly the 8 expected MARKET_INFO notes were cleared {cleared}')
    rh, rel = parse(rb(os.path.join(new_dir, 'MECHANISM_RELATIONSHIP.csv')))
    ri = {c: rh.index(c) for c in ('from_mechanism_id', 'to_mechanism_id', 'relationship_type')}
    co = {x for r in rel if r[ri['relationship_type']] == 'co_optimised_with'
          for x in (r[ri['from_mechanism_id']], r[ri['to_mechanism_id']])}
    bm = {r[ri['from_mechanism_id']] for r in rel
          if r[ri['relationship_type']] == 'settles_via' and r[ri['to_mechanism_id']] == 'MEC-0026'}
    check(set(CO_OPT) <= co, f'{label}: every cleared co-optimisation note is covered by co_optimised_with rows')
    check(set(BM_NOTE) <= bm, f'{label}: the two "via BM" notes are covered by settles_via rows to MEC-0026')


def post_checks(folder, label):
    pkg = json.loads(rb(os.path.join(folder, 'datapackage.json')).decode('utf-8'))
    n_err, n_warn, _ = validate_dir(folder)
    check(n_err == 0, f'{label}: validator {n_err} error(s), {n_warn} warning(s)')
    check(len(pkg['resources']) == 59, f'{label}: 59 resources ({len(pkg["resources"])})')
    check_counts(folder, label)
    h, rows = parse(rb(os.path.join(folder, 'MECHANISM.csv')))
    j = [r[h.index('jurisdiction')] for r in rows]
    check(len(rows) == 112 and j.count('gb') == 110
          and sorted(r[0] for r in rows if r[h.index('jurisdiction')] == 'gb_sem') == GB_SEM,
          f'{label}: jurisdiction on all 112 mechanisms (110 gb, MEC-0064/0065 gb_sem)')
    h, rows = parse(rb(os.path.join(folder, 'MECHANISM_RELATIONSHIP.csv')))
    check(len(rows) == 32 and all(r[h.index('record_status')] == 'proposed' for r in rows),
          f'{label}: 32 relationships, all proposed')
    h, rows = parse(rb(os.path.join(folder, 'CHANGE_LOG.csv')))
    mine = [r for r in rows if r[1] == ITEM]
    ids = [int(r[0][4:]) for r in mine]
    check(len(mine) == EXPECTED_LOG_ROWS and ids == list(range(2674, 2674 + EXPECTED_LOG_ROWS)),
          f'{label}: {len(mine)} CHANGE_LOG rows, CHG-002674..CHG-{ids[-1]:06d} ({EXPECTED_LOG_ROWS} expected)')
    for f in sorted(os.listdir(folder)):
        if f.endswith('.csv'):
            b = rb(os.path.join(folder, f))
            if not (b.startswith(b'\xef\xbb\xbf') and b.count(b'\n') == b.count(b'\r\n')):
                check(False, f'{f}: BOM and CRLF kept')


def main():
    ap = argparse.ArgumentParser(description='Apply R-058: R-001 Phase 4 (subtypes, relationships, jurisdiction).')
    ap.add_argument('--dry-run', action='store_true',
                    help='build and check in build/scratch_r058/, change nothing in the repository')
    a = ap.parse_args()
    backup = os.path.join(ROOT, 'research', 'backups', f'{TODAY}-pre-r058')

    # ---------- 1. refuse to run twice / on the wrong state ----------
    if not os.path.exists(os.path.join(CSVD, 'MECHANISM.csv')):
        sys.exit('CSV/MECHANISM.csv is missing: Phase 3 (R-057) has not been applied. Nothing written.')
    if os.path.exists(os.path.join(CSVD, 'MECHANISM_RELATIONSHIP.csv')):
        sys.exit('CSV/MECHANISM_RELATIONSHIP.csv exists: Phase 4 was already applied. Nothing written.')
    _, chg = parse(rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == ITEM for r in chg):
        sys.exit('CHANGE_LOG already has R-058 rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists: refusing to overwrite a backup. Nothing written.')
    old = {f: rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}

    # ---------- 2. build and check the scratch package ----------
    new, pkg, pkg_old, nlog = build(old)
    check(nlog == EXPECTED_LOG_ROWS, f'{nlog} CHANGE_LOG rows built ({EXPECTED_LOG_ROWS} expected)')
    check(set(new) - set(old) == {f'{x}.csv' for x in NEW_LOOKUPS + NEW_TABLES}, 'created files = 10 lookups + 4 tables')
    check({f for f in new if f in old} == set(CHANGED), f'changed existing files = {CHANGED}')
    ro = {r['name']: r for r in pkg_old['resources']}
    diff = sorted(r['name'] for r in pkg['resources'] if r['name'] in ro and ro[r['name']] != r)
    check(diff == ['lk_mechanism_class', 'mechanism'],
          f'schema: only lk_mechanism_class and mechanism changed among the 45 old resources {diff}')
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    os.makedirs(SCRATCH)
    for d in (old, new):
        for f, b in d.items():
            with open(os.path.join(SCRATCH, f), 'wb') as fh:
                fh.write(b)
    post_checks(SCRATCH, 'scratch')
    lossless(CSVD, SCRATCH, 'scratch')
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK: nothing in CSV/ or research/ was changed. Scratch package: {SCRATCH}')
        return

    # ---------- 3. back up the changed files, confirmed by SHA-256 ----------
    os.makedirs(backup)
    sums = []
    for f in CHANGED:
        src, dst = os.path.join(CSVD, f), os.path.join(backup, f)
        shutil.copy2(src, dst)
        h1, h2 = sha(rb(src)), sha(rb(dst))
        if h1 != h2 or h1 != sha(old[f]):
            sys.exit(f'Backup of {f} does not match (SHA-256 {h1} vs {h2}). Nothing in CSV/ was changed.')
        sums.append(f'{h1}  {f}')
        print(f'backed up {f} (SHA-256 {h1[:16]}...)')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')
    print(f'Backup confirmed: {len(CHANGED)} files in {os.path.relpath(backup, ROOT)}')

    # ---------- 4. write ----------
    created = sorted(f for f in new if f not in old)
    for f in sorted(new):
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(new[f])
    for f in sorted(new):
        if sha(rb(os.path.join(CSVD, f))) != sha(new[f]):
            rollback(backup, created)
            sys.exit(f'{f} was not written as planned. Backup restored.')

    # ---------- 5. re-check CSV/ against the backup ----------
    post_checks(CSVD, 'CSV/')
    shutil.rmtree(OLD_VIEW, ignore_errors=True)
    os.makedirs(OLD_VIEW)
    for f, b in old.items():
        src = os.path.join(backup, f)
        with open(os.path.join(OLD_VIEW, f), 'wb') as fh:
            fh.write(rb(src) if os.path.isfile(src) else b)
    lossless(OLD_VIEW, CSVD, 'CSV/ vs backup')
    if not ok:
        rollback(backup, created)
        sys.exit('Post-write checks FAILED: the backup was restored (new files removed).')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    shutil.rmtree(OLD_VIEW, ignore_errors=True)
    print(f'APPLIED: Phase 4 is in CSV/. Backup: {os.path.relpath(backup, ROOT)}')


def rollback(backup, created):
    for f in created:
        p = os.path.join(CSVD, f)
        if os.path.exists(p):
            os.remove(p)
    for f in CHANGED:
        shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))


if __name__ == '__main__':
    main()
