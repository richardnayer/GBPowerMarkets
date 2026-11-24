"""R-057: apply R-001 Phase 3 (per the R-056 design) to CSV/.

ONE-OFF SCRIPT. The design is research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md;
decisions J1-J10 were taken by the main session under the human's delegation on 2026-11-24.

It does not re-implement the migration: it imports the build stage of research/drafts/R-056/
migrate_r056.py (the reference build, driven by the mapping files in that folder), builds the Phase 3
package in a scratch folder, checks it, and only then changes CSV/.

Steps
  1. Refuse to run if Phase 3 was already applied (CSV/MECHANISM.csv exists, KEY_DATA.csv is gone, the
     backup folder exists or CHANGE_LOG already has R-057 rows). Nothing is written in that case.
  2. Build the Phase 3 package in build/scratch_r057/ (the reference build also writes Phase 4 there;
     it is ignored). Check it: validator (0 errors), row counts against EXPECTED_ROW_COUNTS.csv
     (after_phase3), losslessness (every non-blank value of the six old mechanism files is still
     present, as the same value or its mapped value, plus count checks for the reshaped columns), the
     old CHANGE_LOG rows unchanged, the files that must not change byte-identical.
  3. --dry-run stops here.
  4. Back up every file that will change or be removed to research/backups/<date>-pre-r057/, confirmed by
     SHA-256 (copy read back and compared), with a SHA256SUMS.txt manifest.
  5. Write the new and changed files (UTF-8 BOM, CRLF for CSV; datapackage.json as before: LF, the repo
     formatter), then remove the files Phase 3 replaces (KEY_DATA, DISPATCH, PARTICIPANTS), only after
     the backup is confirmed.
  6. Re-read and re-check CSV/ (validator, row counts, lossless against the backup). On failure the
     backup is restored and the script stops.
  CHANGE_LOG rows (CHG-001379 onward: 1,295 rows, with the change types rename_table, drop_table,
  move_value, merge_record and drop_record) are produced by the reference build.

Run:  python scripts/apply_r057.py --dry-run
      python scripts/apply_r057.py
"""
import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import re
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CSVD = os.path.join(ROOT, 'CSV')
SPEC = os.path.join(ROOT, 'research', 'drafts', 'R-056')
SCRATCH = os.path.join(ROOT, 'build', 'scratch_r057')
sys.path.insert(0, HERE)
sys.path.insert(0, SPEC)
import validate as V          # noqa: E402
import migrate_r056 as M      # noqa: E402

OLD_MECH = ['KEY_DATA', 'MARKET_INFO', 'TECHNICAL', 'DISPATCH', 'PARTICIPANTS', 'DESCRIPTION']
REPLACED = ['KEY_DATA.csv', 'DISPATCH.csv', 'PARTICIPANTS.csv']          # old files Phase 3 removes
MAY_CHANGE = {'MARKET_INFO.csv', 'TECHNICAL.csv', 'DESCRIPTION.csv', 'MECHANISM_ORG_ROLE.csv', 'CITATIONS.csv',
              'CHANGE_LOG.csv', 'LK_CHANGE_TYPE.csv', 'LK_CONTRACT_LENGTH_BAND.csv', 'datapackage.json'}
EXPECTED_CITATION_CELLS = 321      # spec section 3 step 10
EXPECTED_ROLE_DEPRECATED = 81      # spec section 3 step 9


class Tree(V.WorkingTree):
    """The validator's file source for an arbitrary folder."""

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
    """The repository's datapackage.json formatter (as in apply_r025.py / apply_r055.py)."""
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


def expected_counts():
    _, rows = M.spec('EXPECTED_ROW_COUNTS.csv')
    return {r['file']: r for r in rows}


def check_counts(folder, label):
    exp = expected_counts()
    present = {f for f in os.listdir(folder) if f.endswith('.csv')}
    want = {f for f, r in exp.items() if r['after_phase3'] != ''}
    check(present == want, f'{label}: file set = the {len(want)} Phase 3 files (extra {sorted(present - want)}, '
                           f'missing {sorted(want - present)})')
    bad = []
    for f in sorted(want & present):
        h, rows = parse(rb(os.path.join(folder, f)))
        r = exp[f]
        if len(rows) != int(r['after_phase3']):
            bad.append(f'{f}: {len(rows)} rows, expected {r["after_phase3"]}')
        if r['deprecated_after_phase3'] != '' and 'record_status' in h:
            d = sum(1 for x in rows if x[h.index('record_status')] == 'deprecated')
            if d != int(r['deprecated_after_phase3']):
                bad.append(f'{f}: {d} deprecated, expected {r["deprecated_after_phase3"]}')
    check(not bad, f'{label}: row counts (and deprecated counts) match EXPECTED_ROW_COUNTS after_phase3 {bad}')


def lossless(old_dir, new_dir, label):
    """R-056's losslessness check (test_r056.py), against the Phase 3 package, plus count checks for the
    reshaped columns. old_dir holds the six old mechanism files."""
    def rd(d, f):
        h, rows = parse(rb(os.path.join(d, f + '.csv')))
        return h, rows
    new_vals = set()
    for f in os.listdir(new_dir):
        if f.endswith('.csv'):
            _, rows = rd(new_dir, f[:-4])
            for r in rows:
                for v in r:
                    new_vals.add(v)
                    new_vals.update(v.split(';'))
    mapped = {'N/A': 'not_applicable', 'GBP/MW/h': 'gbp_per_mw_h', 'Auto': 'automatic_frequency',
              'BOA/OBP': 'operator_instruction', 'Self': 'self_dispatch'}
    reshaped = {'Market Timing', 'Period Coverage', 'Market Period [mins]', 'Settlement Period [mins]',
                'Maximum Block Size', 'Parent-Child Orders', 'Block Orders', 'BMUs', 'Non-BMUs', 'Generation',
                'Demand', 'Storage', 'Suppliers'}
    missing, olds = [], {}
    for f in OLD_MECH:
        h, rows = rd(old_dir, f)
        olds[f] = (h, rows)
        for r in rows:
            for col, v in zip(h, r):
                if v and col not in reshaped and mapped.get(v, v) not in new_vals:
                    missing.append((f, r[0], col, v[:60]))
    check(not missing, f'{label}: every non-blank old value is present in the new package ({len(missing)} missing '
                       f'{missing[:5]})')

    # reshaped columns: counts and values
    def col(f, c):
        h, rows = olds[f]
        return {r[0]: r[h.index(c)] for r in rows if r[h.index(c)]}
    nh, el = rd(new_dir, 'ELIGIBILITY')
    n_old = sum(len(col('PARTICIPANTS', c)) for c in ('BMUs', 'Non-BMUs', 'Generation', 'Demand', 'Storage', 'Suppliers'))
    pt = {'BMUs': 'bmu', 'Non-BMUs': 'non_bmu', 'Generation': 'generation', 'Demand': 'demand',
          'Storage': 'storage', 'Suppliers': 'supplier'}
    have = {(r[nh.index('mechanism_id')], r[nh.index('participant_type')]): r[nh.index('applies')] for r in el}
    ok_el = all(have.get((i, pt[c])) == v for c in pt for i, v in col('PARTICIPANTS', c).items())
    check(len(el) == n_old and ok_el, f'{label}: ELIGIBILITY has one row per filled PARTICIPANTS cell ({n_old}) with the same value')
    oh, ot = rd(new_dir, 'ORDER_TYPES')
    n_ot = len(col('MARKET_INFO', 'Parent-Child Orders')) + len(col('MARKET_INFO', 'Block Orders'))
    have_ot = {(r[oh.index('mechanism_id')], r[oh.index('order_type')]): r[oh.index('supported')] for r in ot}
    ok_ot = (all(have_ot.get((i, 'parent_child')) == v for i, v in col('MARKET_INFO', 'Parent-Child Orders').items())
             and all(have_ot.get((i, 'block')) == v for i, v in col('MARKET_INFO', 'Block Orders').items()))
    check(len(ot) == n_ot and ok_ot, f'{label}: ORDER_TYPES has one row per filled order column ({n_ot}) with the same value')
    ph, pv = rd(new_dir, 'PARAMETER_VALUES')
    pcols = {'Max Parent-Child Generations': 'max_parent_child_generations', 'Max Children per Parent': 'max_children_per_parent',
             'Max Parents per Child': 'max_parents_per_child', 'Maximum Block Size': 'max_block_size'}
    have_pv = {(r[ph.index('mechanism_id')], r[ph.index('parameter')]): r[ph.index('value')] for r in pv}
    n_pv = sum(len(col('MARKET_INFO', c)) for c in pcols)
    ok_pv = all(have_pv.get((i, code)) == v.split()[0] for c, code in pcols.items() for i, v in col('MARKET_INFO', c).items())
    check(len(pv) == n_pv and ok_pv, f'{label}: PARAMETER_VALUES has one row per filled limit ({n_pv}) with the same number')
    mh, mi = rd(new_dir, 'MARKET_INFO')
    newmi = {r[0]: ' '.join(r) for r in mi}
    ok_tok = True
    for c in ('Market Timing', 'Period Coverage', 'Market Period [mins]', 'Settlement Period [mins]'):
        for i, v in col('MARKET_INFO', c).items():
            ok_tok &= all(t in newmi.get(i, '') for t in re.findall(r'\d+(?::\d+)?', v))
    check(ok_tok, f'{label}: timing, coverage and period values are present in the split MARKET_INFO columns')
    sh, sm = rd(new_dir, 'SUB_MARKET')
    sub_band = {r[sh.index('legacy_mechanism_id')]: r[sh.index('contract_length_band')] for r in sm}
    check(all(sub_band.get(i) == v for i, v in col('KEY_DATA', 'Contract Length Band').items()),
          f'{label}: every Contract Length Band value is on the SUB_MARKET row of its old mechanism')


def build_scratch():
    if os.path.isdir(SCRATCH):
        shutil.rmtree(SCRATCH)
    M.APPLY_DATE = datetime.date.today().isoformat()
    print(f'Building the Phase 3 package with research/drafts/R-056/migrate_r056.py -> {SCRATCH}')
    M.stage_build(SCRATCH)
    p3 = os.path.join(SCRATCH, 'phase3')
    # datapackage.json: the repository's formatter (LF), not the reference build's indent=1
    pkg = json.loads(rb(os.path.join(p3, 'datapackage.json')).decode('utf-8'))
    with open(os.path.join(p3, 'datapackage.json'), 'w', encoding='utf-8', newline='') as fh:
        fh.write(dumps(pkg) + '\n')
    return p3, pkg


def main():
    ap = argparse.ArgumentParser(description='Apply R-057: R-001 Phase 3 (tables restructured per R-056).')
    ap.add_argument('--dry-run', action='store_true',
                    help='build and check in build/scratch_r057/, change nothing in the repository')
    a = ap.parse_args()
    today = datetime.date.today().isoformat()
    backup = os.path.join(ROOT, 'research', 'backups', f'{today}-pre-r057')

    # ---------- 1. refuse to run twice ----------
    if os.path.exists(os.path.join(CSVD, 'MECHANISM.csv')) or not os.path.exists(os.path.join(CSVD, 'KEY_DATA.csv')):
        sys.exit('CSV/MECHANISM.csv exists or CSV/KEY_DATA.csv is missing: Phase 3 was already applied. Nothing written.')
    _, chg = parse(rb(os.path.join(CSVD, 'CHANGE_LOG.csv')))
    if any(r[1] == 'R-057' for r in chg):
        sys.exit('CHANGE_LOG already has R-057 rows: already applied. Nothing written.')
    if not a.dry_run and os.path.exists(backup):
        sys.exit(f'{backup} already exists: refusing to overwrite a backup. Nothing written.')
    old_files = {f: rb(os.path.join(CSVD, f)) for f in os.listdir(CSVD) if f.endswith('.csv') or f == 'datapackage.json'}

    # ---------- 2. build and check the scratch package ----------
    p3, pkg = build_scratch()
    new_files = {f: rb(os.path.join(p3, f)) for f in os.listdir(p3) if f.endswith('.csv') or f == 'datapackage.json'}
    n_err, n_warn, _ = validate_dir(p3)
    check(n_err == 0, f'validator on the scratch package: {n_err} error(s), {n_warn} warning(s)')
    check(len(pkg['resources']) == 45, f'45 resources ({len(pkg["resources"])})')
    check_counts(p3, 'scratch')
    lossless(CSVD, p3, 'scratch')
    removed = sorted(f for f in old_files if f.endswith('.csv') and f not in new_files)
    check(removed == sorted(REPLACED), f'files removed by Phase 3: {removed}')
    changed = sorted(f for f in new_files if f in old_files and new_files[f] != old_files[f])
    created = sorted(f for f in new_files if f not in old_files)
    check(set(changed) <= MAY_CHANGE, f'changed existing files are only the expected ones: {changed}')
    # old CHANGE_LOG rows, ORGANISATIONS, SOURCES and every other file byte-identical (those not in `changed`)
    oh, orows = parse(old_files['CHANGE_LOG.csv'])
    nh, nrows = parse(new_files['CHANGE_LOG.csv'])
    check(nh == oh and nrows[:len(orows)] == orows and len(nrows) == len(orows) + 1295,
          f'CHANGE_LOG: the {len(orows)} old rows are unchanged, {len(nrows) - len(orows)} rows appended (1,295 expected)')
    ch, crow = parse(old_files['CITATIONS.csv'])
    nh2, ncrow = parse(new_files['CITATIONS.csv'])
    cells = sum(1 for x, y in zip(crow, ncrow) for p, q in zip(x, y) if p != q)
    check(len(crow) == len(ncrow) and [r[0] for r in crow] == [r[0] for r in ncrow]
          and cells == EXPECTED_CITATION_CELLS and all(x[4:] == y[4:] for x, y in zip(crow, ncrow)),
          f'CITATIONS: same rows and IDs; {cells} target cells re-pointed ({EXPECTED_CITATION_CELLS} expected); '
          'source, locator, support, confidence and note untouched')
    mh, mrows = parse(old_files['MECHANISM_ORG_ROLE.csv'])
    nmh, nmrows = parse(new_files['MECHANISM_ORG_ROLE.csv'])
    dep = sum(1 for r in nmrows if r[nmh.index('record_status')] == 'deprecated')
    same = all([c for k, c in zip(nmh, r) if k not in ('sub_market_id', 'record_status', 'notes')] ==
               [c for k, c in zip(mh, o) if k not in ('record_status', 'notes')] for r, o in zip(nmrows, mrows))
    check(len(nmrows) == len(mrows) and same and dep == EXPECTED_ROLE_DEPRECATED,
          f'MECHANISM_ORG_ROLE: 245 rows; only record_status/notes changed; {dep} deprecated ({EXPECTED_ROLE_DEPRECATED} expected)')
    print(f'Existing files changed: {len(changed)}; new files: {len(created)}; removed: {len(removed)}; '
          f'identical: {len(set(old_files) - set(changed) - set(removed))}')
    if not ok:
        sys.exit('Checks FAILED: nothing written to CSV/.')
    if a.dry_run:
        print(f'DRY RUN OK: nothing in CSV/ or research/ was changed. Scratch package: {p3}')
        return

    # ---------- 4. back up (changed + removed files), confirmed by SHA-256 ----------
    to_backup = sorted(set(changed) | set(removed))
    os.makedirs(backup)
    sums = []
    for f in to_backup:
        src, dst = os.path.join(CSVD, f), os.path.join(backup, f)
        shutil.copy2(src, dst)
        h1, h2 = sha(rb(src)), sha(rb(dst))
        if h1 != h2 or h1 != sha(old_files[f]):
            sys.exit(f'Backup of {f} does not match (SHA-256 {h1} vs {h2}). Nothing in CSV/ was changed.')
        sums.append(f'{h1}  {f}')
        print(f'backed up {f} (SHA-256 {h1[:16]}...)')
    with open(os.path.join(backup, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(sums) + '\n')
    print(f'Backup confirmed: {len(to_backup)} files in {os.path.relpath(backup, ROOT)}')

    # ---------- 5. write, then remove the replaced files ----------
    for f in sorted(set(changed) | set(created)):
        with open(os.path.join(CSVD, f), 'wb') as fh:
            fh.write(new_files[f])
    for f in sorted(set(changed) | set(created)):
        if sha(rb(os.path.join(CSVD, f))) != sha(new_files[f]):
            rollback(backup, to_backup, created)
            sys.exit(f'{f} was not written as planned. Backup restored.')
    for f in removed:
        if sha(rb(os.path.join(backup, f))) != sha(old_files[f]):
            rollback(backup, to_backup, created)
            sys.exit(f'Backup of {f} changed before removal. Backup restored.')
        os.remove(os.path.join(CSVD, f))

    # ---------- 6. re-check CSV/ ----------
    n_err, n_warn, _ = validate_dir(CSVD)
    check(n_err == 0, f'validator on CSV/: {n_err} error(s), {n_warn} warning(s)')
    check_counts(CSVD, 'CSV/')
    lossless(backup, CSVD, 'CSV/ vs backup')
    check(sorted(f for f in os.listdir(CSVD) if f.endswith('.csv')) == sorted(f for f in new_files if f.endswith('.csv')),
          'CSV/ holds exactly the Phase 3 files')
    for f in sorted(f for f in os.listdir(CSVD) if f.endswith('.csv')):
        b = rb(os.path.join(CSVD, f))
        if not (b.startswith(b'\xef\xbb\xbf') and b.count(b'\n') == b.count(b'\r\n')):
            check(False, f'{f}: BOM and CRLF kept')
    if not ok:
        rollback(backup, to_backup, created)
        sys.exit('Post-write checks FAILED: the backup was restored (new files removed).')
    shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f'APPLIED: Phase 3 is in CSV/. Backup: {os.path.relpath(backup, ROOT)}')


def rollback(backup, to_backup, created):
    for f in created:
        p = os.path.join(CSVD, f)
        if os.path.exists(p):
            os.remove(p)
    for f in to_backup:
        shutil.copy2(os.path.join(backup, f), os.path.join(CSVD, f))


if __name__ == '__main__':
    main()
