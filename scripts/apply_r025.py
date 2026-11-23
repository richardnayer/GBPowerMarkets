"""R-025 + R-031: apply the approved R-020 drafts to CSV/ and declare the new tables in the schema.

ONE-OFF SCRIPT. Human decisions 2026-11-23: R-020 D1-D12 approved, with two amendments:
  D5  Flexible Power is a platform operated by NGED (ORG-0014), not an organisation. ORG-0038 is not
      created; its 14 role rows and the LK_PLATFORM operator point to ORG-0014.
  D9  no Clearing Algorithm column or LK_CLEARING_ALGORITHM. EUPHEMIA stays in MARKET_INFO Notes for
      MEC-0064/0065 until R-026 sources it.
Recorded under "Human decisions" in research/proposals/2026-11-23-R-020-remaining-lookups-and-org-roles.md.

Steps:
  1. Add 9 tables to CSV/: 8 lookups and MECHANISM_ORG_ROLE. Append ORG-0036/0037 to ORGANISATIONS,
     SRC-0046..0060 to SOURCES and platform_provider to LK_ORG_TYPE. Apply the two note updates in
     EXISTING_ROW_UPDATES.
  2. Convert MARKET_INFO Pricing Structure, Auction Type, Market Structure and Market Objective,
     DISPATCH Dispatcher and PARTICIPANTS Aggregation to codes, using the R-020 VALUE_MAPPING.
  3. Drop KEY_DATA Market Operator and MARKET_INFO Market Platform (D3). Every value they held is
     first checked to be present as a role row.
  4. R-031: update CSV/datapackage.json (new resources, converted fields, dropped fields), keeping its
     formatting.
  5. Back up first, log every change in research/change_log.csv, then run scripts/validate.py.

Run:  python scripts/apply_r025.py --dry-run   (writes to a scratch copy and validates it there)
      python scripts/apply_r025.py             (apply)
Re-running after it has been applied stops at the first check, before any write.
"""
import argparse, copy, csv, datetime, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
CSVD = os.path.join(ROOT, 'CSV')
DRAFT = os.path.join(ROOT, 'research', 'drafts', 'R-020')
LOG = os.path.join(ROOT, 'research', 'change_log.csv')
PKG = os.path.join(CSVD, 'datapackage.json')
PROP = 'research/proposals/2026-11-23-R-020-remaining-lookups-and-org-roles.md'
ITEM = 'R-025'
APPROVAL = ('R-020 decisions D1-D12 approved 2026-11-23 (D5 amended: Flexible Power is a platform '
            'operated by NGED, not an organisation; D9 amended: EUPHEMIA kept in Notes until R-026)')
OLD_FILES = ['KEY_DATA', 'MARKET_INFO', 'TECHNICAL', 'DISPATCH', 'PARTICIPANTS', 'DESCRIPTION']
APPEND = {'ORGANISATIONS': 'ORGANISATIONS_additions', 'SOURCES': 'SOURCES_additions',
          'LK_ORG_TYPE': 'LK_ORG_TYPE_additions'}
NEW_LOOKUPS = ['LK_AGGREGATION_LEVEL', 'LK_AUCTION_TYPE', 'LK_DISPATCHER', 'LK_MARKET_OBJECTIVE',
               'LK_MARKET_STRUCTURE', 'LK_ORG_ROLE', 'LK_PLATFORM', 'LK_PRICING_RULE']
NEW_FILES = NEW_LOOKUPS + ['MECHANISM_ORG_ROLE']
FP_OLD, FP_NEW = 'ORG-0038', 'ORG-0014'
FP_NOTE = (' Operated by NGED (ORG-0014), which owns the Flexible Power trademark (SRC-0057). It is a '
           'joint initiative of NGED, Northern Powergrid, SSEN and SP Energy Networks, not a company, so '
           'it is not recorded as an organisation (R-020 D5, as amended by the human).')
EUPHEMIA_NOTE = ('Clearing algorithm: EUPHEMIA (was part of Market Platform "Nord Pool / EUPHEMIA"). Not '
                 'yet confirmed by a primary source (R-026); EUPHEMIA is described in SRC-0054.')
CONVERT = {('MARKET_INFO', 'Pricing Structure'): 'LK_PRICING_RULE',
           ('MARKET_INFO', 'Auction Type'): 'LK_AUCTION_TYPE',
           ('MARKET_INFO', 'Market Structure'): 'LK_MARKET_STRUCTURE',
           ('MARKET_INFO', 'Market Objective'): 'LK_MARKET_OBJECTIVE',
           ('DISPATCH', 'Dispatcher'): 'LK_DISPATCHER',
           ('PARTICIPANTS', 'Aggregation'): 'LK_AGGREGATION_LEVEL'}
ALLOWED_TO_BLANK = {('MARKET_INFO', 'Market Objective', 'Nor')}  # truncated value, D8
DROP = [('KEY_DATA', 'Market Operator'), ('MARKET_INFO', 'Market Platform')]
PLATFORM_TEXT_ORG = {'NESO Enduring Auction Capability (EAC) & Single Market Platform (SMP)': 'ORG-0001',
                     'EPEX Spot': 'ORG-0010', 'Nord Pool': 'ORG-0011', 'Nord Pool / EUPHEMIA': 'ORG-0011'}
CODE, ORG, SRC, MEC = '[a-z][a-z0-9_]*', 'ORG-[0-9]{4}', 'SRC-[0-9]{4}', 'MEC-[0-9]{4}'
FIELD_DESC = {
    'Pricing Structure': 'How the price paid to accepted participants is set. Code from LK_PRICING_RULE.',
    'Auction Type': 'Auction format. Code from LK_AUCTION_TYPE.',
    'Market Structure': 'Who trades with whom. Code from LK_MARKET_STRUCTURE.',
    'Market Objective': 'What the clearing process optimises. Code from LK_MARKET_OBJECTIVE.',
    'Dispatcher': ('Who instructs the provider: the mechanism\'s operator (its operator row in '
                   'MECHANISM_ORG_ROLE), the provider itself, or not applicable. Code from LK_DISPATCHER.'),
    'Aggregation': 'Level at which units may be aggregated. Code from LK_AGGREGATION_LEVEL.',
}
LK_NOTE = (' Lookup table (R-001 Change 6): columns code, label, definition, source_id. To add a value, '
           'add a row with a sourced definition.')
LK_DESC = {
    'lk_aggregation_level': ('Lookup: aggregation level', 'Levels at which units may be aggregated; used by '
                             'participants Aggregation.'),
    'lk_auction_type': ('Lookup: auction type', 'Auction formats; used by market_info Auction Type.'),
    'lk_dispatcher': ('Lookup: dispatcher', 'Who instructs a provider; used by dispatch Dispatcher. operator '
                      'means the organisation holding the operator role in mechanism_org_role.'),
    'lk_market_objective': ('Lookup: market objective', 'What a market clearing process optimises; used by '
                            'market_info Market Objective.'),
    'lk_market_structure': ('Lookup: market structure', 'Who trades with whom; used by market_info Market '
                            'Structure.'),
    'lk_org_role': ('Lookup: organisation role', 'Roles an organisation can hold for a mechanism; used by '
                    'mechanism_org_role role.'),
    'lk_platform': ('Lookup: platform', 'Named trading and dispatch systems; used by mechanism_org_role '
                    'platform_code. operator_org_id is the organisation that runs the system.'),
    'lk_pricing_rule': ('Lookup: pricing rule', 'Rules that set the price paid; used by market_info Pricing '
                        'Structure.'),
}


def read_bytes(p):
    with open(p, 'rb') as fh:
        return fh.read()


def parse(b):
    return list(csv.reader(io.StringIO(b.decode('utf-8-sig'), newline='')))


def serialise(rows):
    out = io.StringIO(newline='')
    csv.writer(out, lineterminator='\r\n').writerows(rows)
    return ('﻿' + out.getvalue()).encode('utf-8')


def load(path):
    b = read_bytes(path)
    rows = parse(b)
    assert serialise(rows) == b, f'{path} would not round-trip byte-for-byte'
    return rows


def as_dicts(rows):
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def expand(ids):
    out = []
    for part in [p.strip() for p in ids.split(';') if p.strip()]:
        m = re.fullmatch(r'MEC-(\d{4})\.\.MEC-(\d{4})', part)
        out += [f'MEC-{i:04d}' for i in range(int(m.group(1)), int(m.group(2)) + 1)] if m else [part]
    return out


def dumps(o, ind=0, width=110):
    """R-010's formatter: keep short objects and arrays on one line."""
    flat = json.dumps(o, ensure_ascii=False)
    if not isinstance(o, (dict, list)) or len(flat) + ind <= width:
        return flat
    pad, pad1 = ' ' * ind, ' ' * (ind + 2)
    if isinstance(o, dict):
        items = [f'{pad1}{json.dumps(k)}: {dumps(v, ind + 2, width)}' for k, v in o.items()]
        return '{\n' + ',\n'.join(items) + '\n' + pad + '}'
    items = [pad1 + dumps(v, ind + 2, width) for v in o]
    return '[\n' + ',\n'.join(items) + '\n' + pad + ']'


def field(name, desc, type_='string', **constraints):
    f = {'name': name, 'type': type_, 'description': desc}
    if 'format' in constraints:
        f['format'] = constraints.pop('format')
    if constraints:
        f['constraints'] = constraints
    return f


def fk(col, resource, ref):
    return {'fields': [col], 'reference': {'resource': resource, 'fields': [ref]}}


ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok &= bool(cond)


def update_schema(pkg, mor_required_source):
    R = {r['name']: r for r in pkg['resources']}
    # dropped fields (D3)
    for res, col in [('key_data', 'Market Operator'), ('market_info', 'Market Platform')]:
        s = R[res]['schema']
        assert any(f['name'] == col for f in s['fields']), (res, col)
        s['fields'] = [f for f in s['fields'] if f['name'] != col]
        s['foreignKeys'] = [k for k in s.get('foreignKeys', []) if k['fields'] != [col]]
    # converted fields
    for (f_, col), lk in CONVERT.items():
        s = R[f_.lower()]['schema']
        fd = next(f for f in s['fields'] if f['name'] == col)
        fd['description'] = FIELD_DESC[col]
        fd.setdefault('constraints', {})['pattern'] = CODE
        s.setdefault('foreignKeys', []).append(fk(col, lk.lower(), 'code'))
    # new lookups, from the lk_status template
    tmpl = R['lk_status']
    new = []
    for lk in NEW_LOOKUPS:
        r = copy.deepcopy(tmpl)
        name = lk.lower()
        r['name'], r['path'] = name, lk + '.csv'
        r['title'], desc = LK_DESC[name]
        r['description'] = desc + LK_NOTE
        if name == 'lk_platform':
            r['schema']['fields'] += [
                field('operator_org_id', 'Organisation that runs the system (ORG- ID).', required=True,
                      pattern=ORG),
                field('url', 'Official page for the system, if one was found.', format='uri'),
                field('notes', 'Free-text notes.')]
            r['schema']['foreignKeys'].append(fk('operator_org_id', 'organisations', 'org_id'))
        new.append(r)
    mor = {k: copy.deepcopy(v) for k, v in R['organisations'].items() if k != 'schema'}
    mor.update({
        'name': 'mechanism_org_role', 'path': 'MECHANISM_ORG_ROLE.csv',
        'title': 'Mechanism roles: who does what',
        'description': ('One row per role an organisation holds for a mechanism: operator, delivery body, '
                        'policy owner, counterparty, settlement agent, regulator, market platform or '
                        'dispatch platform (codes in lk_org_role). Replaces key_data Market Operator and '
                        'market_info Market Platform (R-020, R-025). A platform row names the system in '
                        'platform_code, and its org_id must be that system\'s operator (rule X12).'),
        'schema': {
            'fieldsMatch': 'exact', 'missingValues': [''],
            'fields': [
                field('role_id', 'Permanent ID (R-001 Change 1a): MOR- plus 6 digits.', required=True,
                      unique=True, pattern='MOR-[0-9]{6}'),
                field('mechanism_id', 'The mechanism (key_data ID).', required=True, pattern=MEC),
                field('org_id', 'The organisation (ORG- ID).', required=True, pattern=ORG),
                field('role', 'The role. Code from LK_ORG_ROLE.', required=True, pattern=CODE),
                field('platform_code', 'For platform roles: the system, a code from LK_PLATFORM. Blank '
                      'where the system has no sourced name (e.g. the exchanges\' own trading systems).',
                      pattern=CODE),
                field('valid_from', 'First day the role applied. Blank: before our records start, or not '
                      'yet researched.', 'date'),
                field('valid_to', 'Last day the role applied. Blank: still current.', 'date'),
                field('source_id', 'Source for the role (SRC- ID).', pattern=SRC,
                      **({'required': True} if mor_required_source else {})),
                field('notes', 'Free-text notes.')],
            'primaryKey': ['role_id'],
            'foreignKeys': [fk('mechanism_id', 'key_data', 'ID'), fk('org_id', 'organisations', 'org_id'),
                            fk('role', 'lk_org_role', 'code'), fk('platform_code', 'lk_platform', 'code'),
                            fk('source_id', 'sources', 'source_id')]}})
    # order: mechanism files, organisations, sources, mechanism_org_role, then lookups A-Z
    res = [r for r in pkg['resources'] if not r['name'].startswith('lk_')]
    i = [r['name'] for r in res].index('sources') + 1
    res = res[:i] + [mor] + res[i:]
    lks = sorted([r for r in pkg['resources'] if r['name'].startswith('lk_')] + new, key=lambda r: r['name'])
    pkg['resources'] = res + lks
    return pkg


def main():
    ap = argparse.ArgumentParser(description='Apply R-020 (R-025) and its schema entries (R-031).')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    today = datetime.date.today().isoformat()

    # ---------- load and pre-checks ----------
    for n in NEW_FILES:
        assert not os.path.exists(os.path.join(CSVD, n + '.csv')), f'CSV/{n}.csv exists (already applied?)'
    old = {n: load(os.path.join(CSVD, n + '.csv')) for n in OLD_FILES + list(APPEND)}
    assert 'Market Operator' in old['KEY_DATA'][0] and 'Market Platform' in old['MARKET_INFO'][0], \
        'columns already dropped (already applied?)'
    dnames = NEW_FILES + list(APPEND.values()) + ['VALUE_MAPPING', 'EXISTING_ROW_UPDATES']
    draft = {n: load(os.path.join(DRAFT, n + '.csv')) for n in dnames}
    pkg_raw = read_bytes(PKG).decode('utf-8')
    nl = '\r\n' if '\r\n' in pkg_raw else '\n'
    pkg = json.loads(pkg_raw)
    assert dumps(pkg) + '\n' == pkg_raw.replace('\r\n', '\n'), 'datapackage.json formatting not reproducible'
    log_raw = read_bytes(LOG)
    log_rows = parse(log_raw)
    assert serialise(log_rows) == log_raw, 'change_log.csv would not round-trip'
    log_add = []

    def L(file, id_, col, ov, nv, reason):
        log_add.append([today, ITEM, file, id_, col, ov if ov else '(blank)', nv if nv else '(blank)', reason])

    # ---------- amendments D5 and D9 ----------
    new = {n: [list(r) for r in draft[n]] for n in NEW_FILES}
    lp = new['LK_PLATFORM']
    h = lp[0]
    fp = [r for r in lp[1:] if r[0] == 'flexible_power']
    assert len(fp) == 1 and fp[0][h.index('operator_org_id')] == FP_OLD
    fp[0][h.index('operator_org_id')] = FP_NEW
    fp[0][h.index('notes')] += FP_NOTE
    mor = new['MECHANISM_ORG_ROLE']
    mh = mor[0]
    oi = mh.index('org_id')
    moved = [r[0] for r in mor[1:] if r[oi] == FP_OLD]
    assert len(moved) == 14, len(moved)
    for r in mor[1:]:
        if r[oi] == FP_OLD:
            r[oi] = FP_NEW
    adds = {n: [list(r) for r in draft[d]] for n, d in APPEND.items()}
    adds['ORGANISATIONS'] = [r for r in adds['ORGANISATIONS'] if r[0] != FP_OLD]
    assert [r[0] for r in adds['ORGANISATIONS'][1:]] == ['ORG-0036', 'ORG-0037']
    sh = adds['SOURCES'][0]
    pub = [r for r in adds['SOURCES'][1:] if r[sh.index('publisher')] == FP_OLD]
    assert [r[0] for r in pub] == ['SRC-0057'], pub
    pub[0][sh.index('publisher')] = FP_NEW  # the Flexible Power website: NGED operates the platform (D5)
    # Schema (R-010) wants version_or_date to start with an ISO date; same meaning, date first.
    vi = sh.index('version_or_date')
    VERSION_FIX = {
        'SRC-0051': ('revised text, no outstanding effects shown on 2026-11-23',
                     '2026-11-23 (revised text as viewed; no outstanding effects shown)'),
        'SRC-0052': ('revised text; s.8(3) and s.27(6) substituted with effect from 2024-10-01',
                     '2026-11-23 (revised text as viewed; s.8(3) and s.27(6) substituted with effect from 2024-10-01)'),
        'SRC-0053': ('revised text, no outstanding effects shown on 2026-11-23',
                     '2026-11-23 (revised text as viewed; no outstanding effects shown)')}
    for r in adds['SOURCES'][1:]:
        if r[0] in VERSION_FIX:
            assert r[vi] == VERSION_FIX[r[0]][0], (r[0], r[vi])
            r[vi] = VERSION_FIX[r[0]][1]
    print(f'D5: flexible_power operator -> {FP_NEW}; {len(moved)} role rows moved; SRC-0057 publisher -> '
          f'{FP_NEW}; ORG-0038 not created')

    # ---------- 1. append rows and existing-row updates ----------
    tables = {}
    for n, rows in adds.items():
        assert rows[0] == old[n][0], f'{n}: additions header differs'
        have = {r[0] for r in old[n][1:]}
        assert not (have & {r[0] for r in rows[1:]}), f'{n}: an added key already exists'
        tables[n] = [list(r) for r in old[n]] + [list(r) for r in rows[1:]]
        extra = {'ORGANISATIONS': '; ORG-0038 Flexible Power not added (D5 amended)',
                 'SOURCES': '; SRC-0057 publisher set to ORG-0014 NGED, not ORG-0038 (D5 amended); '
                            'version_or_date of SRC-0051..0053 reworded date-first to fit the R-010 schema '
                            '(meaning unchanged)'}.get(n, '')
        L(n + '.csv', ';'.join(r[0] for r in rows[1:]), '(rows)', '(absent)',
          f'{len(rows) - 1} rows added from research/drafts/R-020/{APPEND[n]}.csv{extra}', f'{APPROVAL}; {PROP}')
    for u in as_dicts(draft['EXISTING_ROW_UPDATES']):
        n = u['file'][:-4]
        t = tables[n]
        ci = t[0].index(u['column'])
        row = next(r for r in t[1:] if r[0] == u['key'])
        before = row[ci]
        if u['current_value'] == '(append)':  # the draft's marker: append this sentence to the note
            assert u['proposed_value'] not in before, (n, u['key'], 'already appended')
            row[ci] = (before + ' ' if before else '') + u['proposed_value']
        else:
            assert before == u['current_value'], (n, u['key'], u['column'])
            row[ci] = u['proposed_value']
        L(u['file'], u['key'], u['column'], before, row[ci], f'{APPROVAL}; {u["reason"]}; {PROP}')
    for n in NEW_FILES:
        L(n + '.csv', '(new file)', '(all)', '(absent)',
          f'new table, {len(new[n]) - 1} rows, from research/drafts/R-020/{n}.csv'
          + ('; flexible_power operator set to ORG-0014 (D5 amended)' if n == 'LK_PLATFORM' else '')
          + (f'; {len(moved)} Flexible Power rows point to ORG-0014 (D5 amended)' if n == 'MECHANISM_ORG_ROLE' else ''),
          f'{APPROVAL}; {PROP}')

    everything = [c for t in list(new.values()) + list(tables.values()) for r in t for c in r]
    assert not any(FP_OLD in c for c in everything), 'ORG-0038 is still referenced'
    codes = {n: {r[0] for r in new[n][1:]} for n in NEW_LOOKUPS}

    # ---------- 2. conversions ----------
    vm = defaultdict(dict)
    for r in as_dicts(draft['VALUE_MAPPING']):
        for id_ in expand(r['mechanism_ids']):
            vm[(r['file'][:-4], r['column'])][(r['current_value'], id_)] = (
                r['proposed_code'], r['mapping_status'], r['note'])
    out = {n: [list(r) for r in old[n]] for n in OLD_FILES}
    groups = defaultdict(list)
    for (f_, col), lk in CONVERT.items():
        m = vm[(f_, col)]
        assert m, (f_, col)
        ci = out[f_][0].index(col)
        for r in out[f_][1:]:
            v = r[ci]
            key = ('(blank)' if v == '' else v, r[0])
            if key in m:
                code, status, note = m[key]
                assert status in ('clean', 'flag', 'fill', 'unmapped'), (f_, col, v, status)
                if status == 'unmapped':
                    assert code == '' and (f_, col, v) in ALLOWED_TO_BLANK, (f_, col, v)
                assert code == '' or code in codes[lk], (f_, col, code)
                if code != v:
                    groups[(f_, col, v, code, f'{APPROVAL}; VALUE_MAPPING {status}'
                            + (f': {note}' if note else '') + f'; {PROP}')].append(r[0])
                r[ci] = code
            else:
                assert v == '', f'no mapping for {f_}.{col} = {v!r} ({r[0]})'

    # ---------- 3. drop columns, after checking every value is held as a role row ----------
    md = as_dicts(mor)
    have = {(r['mechanism_id'], r['org_id'], r['role']) for r in md}
    kd = as_dicts(old['KEY_DATA'])
    lost = [(r['ID'], r['Market Operator']) for r in kd if r['Market Operator'] and not any(
        (r['ID'], r['Market Operator'], role) in have for role in ('operator', 'delivery_body'))]
    check(not lost, f'every KEY_DATA Market Operator value is an operator/delivery_body role row {lost[:3]}')
    mi = as_dicts(old['MARKET_INFO'])
    lost = [(r['ID'], r['Market Platform']) for r in mi if r['Market Platform'] and
            (r['ID'], PLATFORM_TEXT_ORG[r['Market Platform']], 'market_platform') not in have]
    check(not lost, f'every MARKET_INFO Market Platform value is a market_platform role row {lost[:3]}')
    plat_vals = defaultdict(list)
    for r in mi:
        if r['Market Platform']:
            plat_vals[r['Market Platform']].append(r['ID'])
    for f_, col in DROP:
        ci = out[f_][0].index(col)
        out[f_] = [r[:ci] + r[ci + 1:] for r in out[f_]]
        L(f_ + '.csv', '(header)', col, col, '(column removed; values now in MECHANISM_ORG_ROLE)',
          f'{APPROVAL} (D3); {PROP}')
    for v, ids in plat_vals.items():
        L('MARKET_INFO.csv', ';'.join(ids), 'Market Platform', v,
          f'(column removed) MECHANISM_ORG_ROLE market_platform row(s) for {PLATFORM_TEXT_ORG[v]}'
          + ('; EUPHEMIA moved to Notes (D9 amended)' if 'EUPHEMIA' in v else ''), f'{APPROVAL} (D3, D9); {PROP}')
    # D9: EUPHEMIA to Notes
    h = out['MARKET_INFO'][0]
    ni = h.index('Notes')
    for r in out['MARKET_INFO'][1:]:
        if plat_vals.get('Nord Pool / EUPHEMIA') and r[0] in plat_vals['Nord Pool / EUPHEMIA']:
            before = r[ni]
            r[ni] = (before + ' ' if before else '') + EUPHEMIA_NOTE
            groups[('MARKET_INFO', 'Notes', before, r[ni], f'{APPROVAL} (D9); {PROP}')].append(r[0])
    for (f_, col, ov, nv, reason), ids in sorted(groups.items()):
        L(f_ + '.csv', ';'.join(ids), col, ov, nv, reason)

    # ---------- 4. schema (R-031) ----------
    mor_src_ok = all(r['source_id'] for r in md)
    new_pkg = update_schema(copy.deepcopy(pkg), mor_src_ok)
    stale = [m for m in re.findall(r'[^.]*(?:Market Operator|Market Platform)[^.]*', dumps(new_pkg))
             if 'Replaces key_data Market Operator' not in m]
    print('schema text still naming a removed column:', stale[:5])
    pkg_text = (dumps(new_pkg) + '\n').replace('\n', nl)
    L('datapackage.json', '(schema)', '(resources)', f'{len(pkg["resources"])} resources',
      f'{len(new_pkg["resources"])} resources: added mechanism_org_role and {", ".join(x.lower() for x in NEW_LOOKUPS)}; '
      'removed fields key_data Market Operator, market_info Market Platform; foreign keys added for '
      + ', '.join(c for _, c in CONVERT), f'R-031 (with R-025); {APPROVAL}; {PROP}')

    all_out = {**{n: out[n] for n in OLD_FILES}, **tables, **new}
    print(f'change_log rows to append: {len(log_add)}')

    # ---------- checks on the planned result ----------
    print('\n=== Checks on the planned result ===')
    check_all(old, all_out)
    if not ok:
        sys.exit('\nOVERALL: FAIL - nothing written')

    def write_all(dest_csv, dest_log):
        for n, rows in all_out.items():
            with open(os.path.join(dest_csv, n + '.csv'), 'wb') as fh:
                fh.write(serialise(rows))
        with open(os.path.join(dest_csv, 'datapackage.json'), 'wb') as fh:
            fh.write(pkg_text.encode('utf-8'))
        with open(dest_log, 'wb') as fh:
            fh.write(serialise(log_rows + log_add))

    def run_validator(pkg_path):
        rel = os.path.relpath(pkg_path, ROOT).replace(os.sep, '/')
        p = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'validate.py'), '--package', rel],
                           cwd=ROOT, capture_output=True, text=True)
        print('\n'.join(l for l in p.stdout.splitlines() if 'WARN' in l or 'ERROR' in l or 'RESULT' in l
                        or 'Summary' in l))
        return p.returncode

    if a.dry_run:
        scratch = tempfile.mkdtemp(prefix='r025-', dir=os.environ.get('R025_SCRATCH') or None)
        dest = os.path.join(scratch, 'CSV')
        shutil.copytree(CSVD, dest)
        write_all(dest, os.path.join(scratch, 'change_log.csv'))
        print(f'\n=== Validator on the planned result (scratch copy {scratch}) ===')
        rc = run_validator(os.path.join(dest, 'datapackage.json'))
        check(rc == 0, 'scripts/validate.py passes on the planned result')
        print('\nDRY RUN:', 'all checks pass.' if ok else 'FAIL.', 'Nothing written to the repository.')
        sys.exit(0 if ok else 1)

    # ---------- backup, write, verify ----------
    bdir = os.path.join(ROOT, 'research', 'backups', f'{today}-pre-r025')
    if os.path.exists(bdir):
        sys.exit(f'Backup folder already exists, stopping: {bdir}')
    os.makedirs(bdir)
    for p in [os.path.join(CSVD, n + '.csv') for n in OLD_FILES + list(APPEND)] + [PKG, LOG]:
        dst = os.path.join(bdir, os.path.basename(p))
        shutil.copy2(p, dst)
        assert hashlib.sha256(read_bytes(dst)).digest() == hashlib.sha256(read_bytes(p)).digest(), dst
    print(f'\nBacked up {len(OLD_FILES) + len(APPEND) + 2} files to {os.path.relpath(bdir, ROOT)} (SHA-256 confirmed)')
    write_all(CSVD, LOG)
    print('\n=== Checks on the files as written ===')
    disk = {n: parse(read_bytes(os.path.join(CSVD, n + '.csv'))) for n in all_out}
    check_all(old, disk)
    check(parse(read_bytes(LOG)) == log_rows + log_add, f'change_log.csv: {len(log_add)} rows appended')
    check(run_validator(PKG) == 0, 'scripts/validate.py passes on CSV/')
    print('\nOVERALL:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


def check_all(old, out):
    touched = {(f, c) for f, c in CONVERT} | set(DROP)
    for n in OLD_FILES:
        o, w = as_dicts(old[n]), as_dicts(out[n])
        check([r['ID'] for r in o] == [r['ID'] for r in w], f'{n}: same {len(o)} IDs in the same order')
        diffs = [(a['ID'], c) for a, b in zip(o, w) for c in out[n][0]
                 if (n, c) not in touched and c != 'Notes' and a.get(c) != b.get(c)]
        check(not diffs, f'{n}: every cell outside the converted columns and Notes is unchanged {diffs[:3]}')
        if 'Notes' in out[n][0]:
            bad = [a['ID'] for a, b in zip(o, w) if not b['Notes'].startswith(a['Notes'])]
            check(not bad, f'{n}: Notes only appended to {bad[:3]}')
    for f_, c in DROP:
        check(c not in out[f_][0], f'{f_}: column {c!r} removed')
    for (f_, col), lk in CONVERT.items():
        codes = {r[0] for r in out[lk][1:]}
        bad = [(r['ID'], r[col]) for r in as_dicts(out[f_]) if r[col] and r[col] not in codes]
        check(not bad, f'{f_}.{col}: every non-blank value is a code in {lk} {bad[:3]}')
    for n in APPEND:
        check(out[n][:len(old[n])][0] == old[n][0] and len(out[n]) > len(old[n]),
              f'{n}: header unchanged, rows appended')
        changed = [o[0] for o, w in zip(old[n][1:], out[n][1:len(old[n])]) if o != w]
        check(set(changed) <= {'SRC-0002', 'ORG-0014'}, f'{n}: existing rows unchanged except the approved note updates {changed}')
        h = old[n][0]
        bad = [o[0] for o, w in zip(old[n][1:], out[n][1:len(old[n])]) if o != w and any(
            a != b and not (h[j] == 'notes' and b.startswith(a)) for j, (a, b) in enumerate(zip(o, w)))]
        check(not bad, f'{n}: those updates only append to notes {bad}')
    check(not any(FP_OLD in c for t in out.values() for r in t for c in r), 'ORG-0038 appears nowhere')


if __name__ == '__main__':
    main()
