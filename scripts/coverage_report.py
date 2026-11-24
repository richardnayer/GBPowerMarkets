#!/usr/bin/env python3
"""Coverage and gap report for CSV/ (backlog item R-066).

Python standard library only. Reads CSV/ through CSV/datapackage.json, reusing the reader in
scripts/validate.py. Read-only: it never writes to CSV/.

Usage
  python scripts/coverage_report.py                 text summary + build/coverage/*.csv
  python scripts/coverage_report.py --no-columns    leave out the per-column listing
  python scripts/coverage_report.py --package PATH  read another datapackage.json
  python scripts/coverage_report.py --out DIR       output folder (default build/coverage)

Scope: only non-deprecated mechanisms, and rows of other tables that belong to them and are not
deprecated. ORGANISATIONS and SOURCES are counted whole. Lookup tables (LK_*), CITATIONS and
CHANGE_LOG are not profiled.

Cell states (per column)
  filled          a value other than blank, 'not_applicable' or 'unknown'
  blank           empty cell: "not yet researched" (the project's meaning of blank)
  not_applicable  the code not_applicable (researched; does not apply)
  unknown         the code unknown (researched; the source does not say)
  cited           of the filled cells, those with a `supports` CITATIONS row for that field (or for
                  the whole record, field *), or whose row has a record-level source_id
  Confidence is the best confidence among the field's supports citations (high > medium > low);
  a cell covered only by a record-level source_id is counted as 'record source'.

Outputs (build/coverage/)
  gaps.csv        one row per gap: priority (1 = most useful to fill), gap_type, mechanism_id, name,
                  class, table, column, detail, suggested_item (a backlog item that covers it)
  columns.csv     the per-column counts
  mechanisms.csv  one completeness line per non-deprecated mechanism
"""
import argparse
import csv
import os
import sys
from collections import Counter, OrderedDict, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import ROOT, DEFAULT_PACKAGE, WorkingTree, load_package, read_table, pk_fields  # noqa: E402

RECORD_COLUMNS = ('record_status', 'last_verified_date', 'last_verified_by')
CODES = ('not_applicable', 'unknown')
RANK = {'high': 3, 'medium': 2, 'low': 1}
SUBTYPES = ['market_info', 'technical', 'instrument_info', 'scheme_info', 'charge_info']
# Columns where blank is normal (not a research gap) and columns that are keys or housekeeping.
OPTIONAL = {'notes', 'useful_references', 'external_code', 'legacy_mechanism_id', 'acronym',
            'merged_into_mechanism_id', 'closed_to_new_entrants_from', 'valid_from', 'valid_to',
            'sub_market_id', 'order_type_id', 'platform_code', 'qualifier', 'as_of_date',
            'delivery_start_date', 'delivery_end_date', 'standard_variant',
            # R-089 columns that apply only to some rows (R-090)
            'technology', 'zone', 'direction', 'clearing_algorithm', 'exercise_style',
            'utilisation_payment_unit', 'milestone_id'}
# Tables with a mechanism_id column (or its equivalent) that scope them to a mechanism.
MECH_COLUMN = {'mechanism': 'mechanism_id', 'sub_market': 'mechanism_id', 'market_info': 'mechanism_id',
               'technical': 'mechanism_id', 'description': 'mechanism_id',
               'instrument_info': 'mechanism_id', 'scheme_info': 'mechanism_id',
               'charge_info': 'mechanism_id', 'eligibility': 'mechanism_id',
               'order_types': 'mechanism_id', 'parameter_values': 'mechanism_id',
               'mechanism_relationship': 'from_mechanism_id', 'mechanism_org_role': 'mechanism_id',
               'milestone': 'mechanism_id'}
WHOLE_TABLES = ['organisations', 'sources']
# Classes that should carry dated values / sub-markets, for the "expected rows" gaps.
PARAM_CLASSES = {'revenue_support_scheme', 'capacity_mechanism', 'network_charge', 'system_charge',
                 'policy_levy', 'tax', 'emissions_trading', 'certificate_scheme'}
SUBMARKET_CLASSES = {'dso_flexibility', 'capacity_mechanism'}
# Backlog items that would fill each kind of gap (R-numbers as of 2026-11-24; edit with the backlog).
ITEM = {'description': 'R-004', 'status_date': 'R-006', 'operator': 'R-051/R-050/R-054 (by class)',
        'citations': 'R-074..R-077 (NESO, exchanges); R-068..R-073 (DSO)',
        'dso_variant': 'R-068..R-073', 'dso_details': 'R-015', 'subtype': 'R-015/R-024/R-078/R-079',
        'sub_market': 'R-065/R-067/R-068..R-073/R-080', 'parameters': 'R-052/R-067/R-065/R-080',
        'eligibility': 'R-074..R-077', 'blank_cells': 'R-074..R-077', 'contract_length': 'R-068..R-073/R-080'}


def load(package_relpath):
    src = WorkingTree()
    pkg = load_package(src, package_relpath)
    tables = OrderedDict()
    for res in pkg['resources']:
        name = res['name']
        if name == 'change_log' or (name.startswith('lk_') and name != 'lk_mechanism_class'):
            continue
        tables[name] = read_table(src, pkg, res)       # no report: problems are validate.py's job
    return pkg, tables


def build_scope(tables):
    """Return (live mechanism ids, record keys in scope per table, record -> mechanism map)."""
    mech = tables['mechanism']
    live = {r['mechanism_id'] for r in mech.records if r.get('record_status') != 'deprecated'}
    scope, rec2mech = {}, {}
    for name, t in tables.items():
        pk = pk_fields(t.resource)
        keep = []
        for i, r in enumerate(t.records):
            if r.get('record_status') == 'deprecated':
                continue
            col = MECH_COLUMN.get(name)
            if col:
                m = r.get(col, '')
                if m not in live:
                    continue
                rec2mech[(name, t.key_of(i))] = m
            elif name not in WHOLE_TABLES:
                continue
            keep.append(i)
        scope[name] = keep
    return live, scope, rec2mech


def citation_index(tables):
    """(table, record, field) -> best supports confidence rank; plus records with any citation."""
    best = {}
    any_cit = set()
    if 'citations' in tables:
        for r in tables['citations'].records:
            any_cit.add((r['table_name'], r['record_key']))
            if r.get('support') != 'supports':
                continue
            k = (r['table_name'], r['record_key'], r['field_name'])
            best[k] = max(best.get(k, 0), RANK.get(r.get('confidence', ''), 0))
    return best, any_cit


def profile_columns(tables, scope, best):
    rows = []
    for name, idx in scope.items():
        t = tables[name]
        if name == 'citations' or name == 'lk_mechanism_class' or not t.ok or not idx:
            continue
        pk = set(pk_fields(t.resource))
        has_src = 'source_id' in t.header
        skip = pk | set(RECORD_COLUMNS)
        for col in t.header:
            if col in skip or (has_src and col == 'source_id'):
                continue
            c = Counter()
            for i in idx:
                r = t.records[i]
                key = t.key_of(i)
                v = r.get(col, '')
                if v == '':
                    c['blank'] += 1
                elif v in CODES:
                    c[v] += 1
                else:
                    c['filled'] += 1
                    rank = max(best.get((name, key, col), 0), best.get((name, key, '*'), 0))
                    if rank:
                        c['cited'] += 1
                        c[{3: 'high', 2: 'medium', 1: 'low'}[rank]] += 1
                    elif has_src and r.get('source_id'):
                        c['cited'] += 1
                        c['record_source'] += 1
            rows.append(dict(table=name, column=col, rows=len(idx), **{k: c[k] for k in (
                'filled', 'blank', 'not_applicable', 'unknown', 'cited', 'high', 'medium', 'low', 'record_source')}))
    return rows


def find_gaps(tables, live, scope, rec2mech, best, any_cit):
    mech = tables['mechanism']
    info = {r['mechanism_id']: r for r in mech.records}
    gaps = []

    def add(pri, gtype, m, table='', column='', detail='', item=''):
        r = info.get(m, {})
        gaps.append(dict(priority=pri, gap_type=gtype, mechanism_id=m, name=r.get('name', ''),
                         mechanism_class=r.get('mechanism_class', ''), table=table, column=column,
                         detail=detail, suggested_item=item))

    # per-mechanism row sets
    by_table = defaultdict(lambda: defaultdict(list))        # table -> mechanism -> [record index]
    for name, idx in scope.items():
        col = MECH_COLUMN.get(name)
        if not col:
            continue
        for i in idx:
            by_table[name][tables[name].records[i][col]].append(i)

    def recs(table, m):
        return [tables[table].records[i] for i in by_table[table].get(m, [])]

    roles = recs  # alias for readability
    for m in sorted(live):
        r = info[m]
        c = r['mechanism_class']
        # identity and status
        if not r['status']:
            add(1, 'blank_status', m, 'mechanism', 'status', 'status not recorded', ITEM['status_date'])
        elif not r['status_as_of']:
            add(2, 'no_status_date', m, 'mechanism', 'status_as_of', f'status {r["status"]!r} has no date read',
                ITEM['status_date'])
        # description
        d = recs('description', m)
        if not d or not any(x.get('summary_paragraph') for x in d):
            add(1, 'no_description', m, 'description', 'summary_paragraph', 'no summary paragraph',
                ITEM['description'])
        # operator (same rule as validator X13: operator or delivery_body; OTC exempt)
        if c != 'otc_bilateral' and not any(x['role'] in ('operator', 'delivery_body')
                                            for x in roles('mechanism_org_role', m)):
            add(2, 'no_operator', m, 'mechanism_org_role', 'role', 'no operator or delivery_body role',
                ITEM['operator'])
        # subtype rows allowed by the class but missing
        for sub in SUBTYPES:
            if class_allows(tables, c, sub) and not by_table[sub].get(m):
                add(2, 'missing_subtype_row', m, sub, '', f'class {c} allows {sub} but no row exists',
                    ITEM['subtype'])
        # blank non-optional cells in existing subtype rows
        for sub in SUBTYPES + ['description']:
            for rec in recs(sub, m):
                blanks = [h for h in tables[sub].header
                          if h not in OPTIONAL and h not in RECORD_COLUMNS and h not in pk_fields(tables[sub].resource)
                          and h != 'source_id' and rec.get(h, '') == '']
                if blanks and sub != 'description':
                    add(3, 'blank_cells', m, sub, ';'.join(blanks), f'{len(blanks)} blank cell(s)',
                        ITEM['blank_cells'])
        # DSO specifics
        if c == 'dso_flexibility':
            if not r['standard_variant']:
                add(1, 'dso_no_variant', m, 'mechanism', 'standard_variant',
                    'DSO family without a standard_variant', ITEM['dso_variant'])
            if not by_table['market_info'].get(m) and not by_table['technical'].get(m):
                add(1, 'dso_no_variant_details', m, 'market_info/technical', '',
                    'no payment or response-time details (FMR-PD Table 3)', ITEM['dso_details'])
        # sub-markets and parameters
        subs = recs('sub_market', m)
        if c in SUBMARKET_CLASSES and not subs:
            add(2, 'no_sub_market', m, 'sub_market', '', f'{c} family with no sub-market rows', ITEM['sub_market'])
        for s in subs:
            if not s['min_contract_length'] and not s['max_contract_length']:
                add(3, 'no_contract_length', m, 'sub_market', 'min/max_contract_length',
                    f'{s["sub_market_id"]} {s["name"]}: no contract length', ITEM['contract_length'])
        if c in PARAM_CLASSES and not by_table['parameter_values'].get(m):
            add(2, 'no_parameter_values', m, 'parameter_values', '', f'{c} with no dated values', ITEM['parameters'])
        # eligibility
        if not by_table['eligibility'].get(m):
            add(3, 'no_eligibility', m, 'eligibility', '', 'no eligibility rows', ITEM['eligibility'])
        else:
            unk = [e for e in recs('eligibility', m) if e['applies'] == 'unknown']
            if unk:
                add(3, 'eligibility_unknown', m, 'eligibility', 'applies', f'{len(unk)} row(s) with applies = unknown',
                    ITEM['eligibility'])
        # citations: none at all, or uncited values
        mech_any = any(k for k in any_cit if rec2mech.get(k) == m)
        filled = cited = 0
        for name, idxs in by_table.items():
            if name in ('mechanism_org_role', 'mechanism_relationship'):
                continue
            t = tables[name]
            skip = set(pk_fields(t.resource)) | set(RECORD_COLUMNS) | {'source_id'}
            for i in idxs.get(m, []):
                rec, key = t.records[i], t.key_of(i)
                for col in t.header:
                    v = rec.get(col, '')
                    if col in skip or v == '' or v in CODES:
                        continue
                    filled += 1
                    if best.get((name, key, col)) or best.get((name, key, '*')) or \
                            ('source_id' in t.header and rec.get('source_id')):
                        cited += 1
        if not mech_any:
            add(1, 'no_citations_at_all', m, '', '', f'{filled} filled value(s), none cited, no citation rows',
                ITEM['citations'])
        elif filled - cited > 0:
            add(2 if cited * 2 < filled else 3, 'uncited_values', m, '', '',
                f'{filled - cited} of {filled} filled value(s) have no supports citation', ITEM['citations'])
    gaps.sort(key=lambda g: (g['priority'], g['gap_type'], g['mechanism_id']))
    return gaps


def class_allows(tables, cls, sub):
    for r in tables['lk_mechanism_class'].records:
        if r['code'] == cls:
            return r.get('has_' + sub) == 'yes'
    return False


def mechanism_lines(tables, live, scope, rec2mech, best, any_cit):
    out = []
    info = {r['mechanism_id']: r for r in tables['mechanism'].records}
    have = defaultdict(lambda: defaultdict(int))
    for name, idx in scope.items():
        col = MECH_COLUMN.get(name)
        if col:
            for i in idx:
                have[name][tables[name].records[i][col]] += 1
    for m in sorted(live):
        r = info[m]
        d = [x for x in tables['description'].records if x['mechanism_id'] == m and x.get('summary_paragraph')]
        out.append(dict(
            mechanism_id=m, name=r['name'], mechanism_class=r['mechanism_class'], status=r['status'],
            status_date='yes' if r['status_as_of'] else 'no', summary='yes' if d else 'no',
            subtype_rows=sum(have[s][m] for s in SUBTYPES), sub_markets=have['sub_market'][m],
            parameter_rows=have['parameter_values'][m], eligibility_rows=have['eligibility'][m],
            role_rows=have['mechanism_org_role'][m],
            citation_rows=sum(1 for k in any_cit if rec2mech.get(k) == m)))
    return out


def write_csv(path, rows, fields):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def pct(a, b):
    return f'{100 * a // b:3d}%' if b else '  - '


def main(argv=None):
    ap = argparse.ArgumentParser(description='Coverage and gap report for CSV/ (R-066).')
    ap.add_argument('--package', default=DEFAULT_PACKAGE)
    ap.add_argument('--out', default=os.path.join('build', 'coverage'))
    ap.add_argument('--no-columns', action='store_true', help='leave out the per-column listing')
    args = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(errors='replace')
    except AttributeError:
        pass
    pkg, tables = load(args.package.replace(os.sep, '/'))
    live, scope, rec2mech = build_scope(tables)
    best, any_cit = citation_index(tables)
    cols = profile_columns(tables, scope, best)
    gaps = find_gaps(tables, live, scope, rec2mech, best, any_cit)
    lines = mechanism_lines(tables, live, scope, rec2mech, best, any_cit)
    outdir = os.path.join(ROOT, args.out)
    write_csv(os.path.join(outdir, 'gaps.csv'), gaps, ['priority', 'gap_type', 'mechanism_id', 'name',
              'mechanism_class', 'table', 'column', 'detail', 'suggested_item'])
    write_csv(os.path.join(outdir, 'columns.csv'), cols, ['table', 'column', 'rows', 'filled', 'blank',
              'not_applicable', 'unknown', 'cited', 'high', 'medium', 'low', 'record_source'])
    write_csv(os.path.join(outdir, 'mechanisms.csv'), lines, list(lines[0].keys()))

    P = print
    P('GB Power Markets: coverage and gap report (scripts/coverage_report.py, R-066)')
    P(f'Package: {args.package}; non-deprecated mechanisms only')
    P('')
    total_m = len(tables['mechanism'].records)
    P(f'Mechanisms: {len(live)} non-deprecated of {total_m} rows')
    for label, key in (('by class', 'mechanism_class'), ('by status', 'status')):
        c = Counter(r[key] or '(blank)' for r in tables['mechanism'].records if r['mechanism_id'] in live)
        P(f'  {label}: ' + ', '.join(f'{k} {v}' for k, v in c.most_common()))
    P('')
    P('Per table (rows in scope; filled / blank / not_applicable+unknown cells; cited share of filled)')
    P(f'  {"table":24s}{"rows":>6s}{"filled":>8s}{"blank":>8s}{"n/a+unk":>9s}{"cited":>8s}{"high":>6s}{"med":>6s}{"low":>6s}{"recsrc":>7s}')
    tot = Counter()
    for name in tables:
        cs = [c for c in cols if c['table'] == name]
        if not cs:
            continue
        s = Counter()
        for c in cs:
            for k in ('filled', 'blank', 'not_applicable', 'unknown', 'cited', 'high', 'medium', 'low', 'record_source'):
                s[k] += c[k]
        tot.update(s)
        P(f'  {name:24s}{cs[0]["rows"]:6d}{s["filled"]:8d}{s["blank"]:8d}{s["not_applicable"] + s["unknown"]:9d}'
          f'{pct(s["cited"], s["filled"]):>8s}{s["high"]:6d}{s["medium"]:6d}{s["low"]:6d}{s["record_source"]:7d}')
    P(f'  {"ALL":24s}{"":6s}{tot["filled"]:8d}{tot["blank"]:8d}{tot["not_applicable"] + tot["unknown"]:9d}'
      f'{pct(tot["cited"], tot["filled"]):>8s}{tot["high"]:6d}{tot["medium"]:6d}{tot["low"]:6d}{tot["record_source"]:7d}')
    P('  (citations and change_log are not profiled; blank = not yet researched; cited = supports citation or record source_id)')
    P('')
    if not args.no_columns:
        P('Per column (only columns with a filled or blank cell; f = filled, b = blank, na = not_applicable/unknown, cited of filled)')
        last = None
        for c in cols:
            if c['table'] != last:
                P(f'  [{c["table"]}] {c["rows"]} rows')
                last = c['table']
            P(f'    {c["column"]:36s} f{c["filled"]:4d} b{c["blank"]:4d} na{c["not_applicable"] + c["unknown"]:4d}'
              f'  cited {c["cited"]:4d} ({pct(c["cited"], c["filled"]).strip():>4s}; H{c["high"]} M{c["medium"]} L{c["low"]} rec{c["record_source"]})')
        P('')
    P('Gaps (full list in ' + os.path.join(args.out, 'gaps.csv').replace(os.sep, '/') + ')')
    types = Counter((g['priority'], g['gap_type']) for g in gaps)
    for (p, t), n in sorted(types.items()):
        P(f'  P{p}  {t:26s}{n:5d}   {ITEM.get({"no_description": "description", "blank_status": "status_date", "no_status_date": "status_date", "no_operator": "operator", "no_citations_at_all": "citations", "uncited_values": "citations", "dso_no_variant": "dso_variant", "dso_no_variant_details": "dso_details", "missing_subtype_row": "subtype", "no_sub_market": "sub_market", "no_parameter_values": "parameters", "no_eligibility": "eligibility", "eligibility_unknown": "eligibility", "blank_cells": "blank_cells", "no_contract_length": "contract_length"}.get(t, ""), "")}')
    P('')
    P('Priority-1 gaps (first rows of each type)')
    shown = Counter()
    for g in gaps:
        if g['priority'] != 1:
            continue
        shown[g['gap_type']] += 1
        if shown[g['gap_type']] <= 5:
            P(f'  {g["gap_type"]:24s}{g["mechanism_id"]} {g["name"][:44]:44s} {g["detail"]}')
    P('')
    nolines = sum(1 for l in lines if l['citation_rows'] == 0)
    P(f'Mechanisms with no citation row at all: {nolines} of {len(lines)}; with a summary: '
      f'{sum(1 for l in lines if l["summary"] == "yes")}; with a status date: '
      f'{sum(1 for l in lines if l["status_date"] == "yes")}')
    P('Files written: ' + args.out.replace(os.sep, '/') + '/gaps.csv, columns.csv, mechanisms.csv')
    return 0


if __name__ == '__main__':
    sys.exit(main())
