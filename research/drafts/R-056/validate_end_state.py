#!/usr/bin/env python3
"""R-056: the validator rules proposed for the Phase 3/4 structure, as a wrapper (draft).

It imports scripts/validate.py unchanged and replaces or adds rules in memory, so that the spec can
be tested before R-057 edits the real validator. Usage (from the repository root):

  python research/drafts/R-056/validate_end_state.py --package build/scratch_r056/phase4/datapackage.json

Changes against scripts/validate.py (to be made in scripts/validate.py by R-057/R-058):
  X1  rewritten: a row of a 1:1 subtype table (market_info, technical, instrument_info, scheme_info,
      charge_info) must belong to a mechanism whose class allows it (LK_MECHANISM_CLASS has_<table>;
      before Phase 4 a built-in map is used). A subtype row of a deprecated mechanism must itself be
      deprecated (warning).
  X2  retired (child tables no longer copy the mechanism name).
  X3  reads mechanism.standard_variant; the warning skips deprecated rows.
  X10 also knows SUB-, PAR-, ORD-, ELG- (6 digits) and REL- (4 digits).
  X11, X13 read mechanism; deprecated mechanisms and deprecated role rows are skipped.
  X18 rename_table, drop_table and move_value rows may leave record_key blank; table_name is
      followed through rename_table rows; rows about a dropped table, or about a record a later
      drop_record row removed, are counted as information instead of one warning each.
  X19 merge pointer: merged_into_mechanism_id is set only on a deprecated row and points at a
      different, non-deprecated mechanism (error); a deprecated row without a pointer is counted.
  X20 sub_market: its mechanism is not deprecated (unless the row is); legacy_mechanism_id is the
      family row itself or a row merged into it (error); min_contract_length <= max_contract_length
      and delivery_start_date <= delivery_end_date (error); min/max inside contract_length_band (warning).
  X21 parameter_values: sub_market_id and order_type_id belong to the same mechanism (error);
      valid_from <= valid_to (error).
  X22 mechanism_relationship: no self-link; symmetric types stored once with from < to; no duplicate
      (from, to, type) (error); a link to a deprecated mechanism (warning).
  X23 mechanism_org_role.sub_market_id belongs to the row's mechanism_id (error).
  X24 eligibility unique on (mechanism_id, participant_type, participation_role); order_types unique
      on (mechanism_id, order_type) (error).
"""
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import validate as V  # noqa: E402

V.NO_RECORD_KEY_OK = set(V.NO_RECORD_KEY_OK) | {'rename_table', 'drop_table', 'move_value'}
V.ID_TOKEN = re.compile(r'\b(?:(?:MEC|ORG|SRC|REL)-[0-9]{4}|(?:MOR|CIT|CHG|SUB|PAR|ORD|ELG)-[0-9]{6})\b')
V.MECHANISM_CHILDREN = []
SUBTYPES = ['market_info', 'technical', 'instrument_info', 'scheme_info', 'charge_info']
FALLBACK = {  # before Phase 4 adds the has_* columns to LK_MECHANISM_CLASS
    'market_info': {'exchange_auction', 'exchange_continuous', 'so_ancillary_service', 'balancing_mechanism',
                    'dso_flexibility'},
    'technical': {'exchange_auction', 'exchange_continuous', 'exchange_derivative', 'otc_bilateral',
                  'so_ancillary_service', 'balancing_mechanism', 'dso_flexibility'},
}
_orig_x14_x18 = V.rules_x14_x18
_orig_cross = V.cross_table_rules


def rules_x14_x18(tables, report, scope):
    """X14-X17 as before; X18 replaced."""
    hidden = tables.pop('change_log', None)
    try:
        _orig_x14_x18(tables, report, scope)
    finally:
        if hidden is not None:
            tables['change_log'] = hidden
    if hidden is None or not hidden.ok:
        return
    keys = {}
    for name, t in tables.items():
        pk = V.pk_fields(t.resource)
        if t.ok and len(pk) == 1:
            keys[name] = {r.get(pk[0], '') for r in t.records}
    rows = hidden.records
    renamed = {r['old_value']: r['new_value'] for r in rows if r['change_type'] == 'rename_table'}
    dropped_tables = {r['old_value'] for r in rows if r['change_type'] == 'drop_table'}
    dropped_recs = {(r['table_name'], r['record_key']) for r in rows if r['change_type'] == 'drop_record'}
    resolved_by_log = Counter()
    for r in rows:
        cid, ct, rk, tn = r['change_id'], r['change_type'], r.get('record_key', ''), r['table_name']
        if r['status'] == 'applied' and not r.get('applied_date'):
            report.error(scope, 'X18 change log', f'{cid}: status applied but applied_date is blank')
        if not rk and ct not in V.NO_RECORD_KEY_OK:
            report.error(scope, 'X18 change log', f'{cid}: record_key is blank on a {ct} row')
        if not (rk and ct in ('set_value', 'add_record')):
            continue
        cur, seen = tn, set()
        while cur in renamed and cur not in seen:
            seen.add(cur)
            cur = renamed[cur]
        if (tn, rk) in dropped_recs or (cur, rk) in dropped_recs:
            resolved_by_log['record dropped later (drop_record)'] += 1
        elif tn in dropped_tables:
            resolved_by_log[f'table {tn} dropped (drop_table)'] += 1
        elif cur in keys and rk in keys[cur]:
            if cur != tn:
                resolved_by_log[f'table {tn} renamed to {cur}'] += 1
        elif cur in keys:
            report.error(scope, 'X18 change log', f'{cid}: record_key {rk!r} is not a key of {cur}')
        else:
            report.warn(scope, 'X18 change log', f'{cid}: table {tn!r} is not in the package and has no '
                        'rename_table or drop_table row')
    for k, n in sorted(resolved_by_log.items()):
        report.infos.append(f'X18 change log: {n} historical rows resolved via the log ({k})')


def end_state_rules(tables, report):
    _orig_cross(tables, report)
    scope = 'end-state rules (R-056)'

    def ok(n):
        return n in tables and tables[n].ok
    if not ok('mechanism'):
        report.error(scope, 'R-056', 'no mechanism table')
        return
    mech = {r['mechanism_id']: r for r in tables['mechanism'].records}
    dep = {k for k, r in mech.items() if r['record_status'] == 'deprecated'}
    cls = {k: r['mechanism_class'] for k, r in mech.items()}

    # X1 subtype rows allowed by class
    allowed = {}
    if ok('lk_mechanism_class') and 'has_market_info' in tables['lk_mechanism_class'].header:
        for st in SUBTYPES:
            allowed[st] = {r['code'] for r in tables['lk_mechanism_class'].records if r.get('has_' + st) == 'yes'}
    else:
        allowed = FALLBACK
    for st in SUBTYPES + ['description']:
        if not ok(st):
            continue
        for r in tables[st].records:
            m = r['mechanism_id']
            if st in allowed and cls.get(m) not in allowed[st]:
                report.error(scope, 'X1 subtype', f'{st} {m}: class {cls.get(m)!r} does not use {st}')
            if m in dep and r['record_status'] != 'deprecated':
                report.warn(scope, 'X1 subtype', f'{st} {m}: the mechanism is deprecated but this row is not')

    # X3
    for k, r in mech.items():
        if r['standard_variant'] and r['mechanism_class'] != 'dso_flexibility':
            report.error(scope, 'X3 standard variant', f'{k}: standard_variant on a {r["mechanism_class"]} row')
        elif r['mechanism_class'] == 'dso_flexibility' and not r['standard_variant'] and k not in dep:
            report.warn(scope, 'X3 standard variant', f'{k}: dso_flexibility row has no standard_variant')

    # X11, X13
    if ok('mechanism_org_role'):
        roles = [m for m in tables['mechanism_org_role'].records if m['record_status'] != 'deprecated']
        runs = {m['mechanism_id'] for m in roles if m['role'] in ('operator', 'delivery_body')}
        for k, r in mech.items():
            if k not in dep and k not in runs and r['mechanism_class'] != 'otc_bilateral':
                report.warn(scope, 'X13 no operator', f'{k}: no operator or delivery_body row')
        if ok('organisations'):
            ended = {o['org_id'] for o in tables['organisations'].records if o.get('valid_to')}
            for m in roles:
                if mech.get(m['mechanism_id'], {}).get('status') == 'live' and not m['valid_to'] and m['org_id'] in ended:
                    report.warn(scope, 'X11 former name', f'{m["role_id"]}: role held by former name {m["org_id"]}')
        # X23
        if ok('sub_market'):
            subm = {s['sub_market_id']: s['mechanism_id'] for s in tables['sub_market'].records}
            for m in tables['mechanism_org_role'].records:
                if m.get('sub_market_id') and subm.get(m['sub_market_id']) != m['mechanism_id']:
                    report.error(scope, 'X23 role sub-market', f'{m["role_id"]}: {m["sub_market_id"]} is not a '
                                 f'sub-market of {m["mechanism_id"]}')

    # X19 merge pointer
    nopointer = 0
    for k, r in mech.items():
        t = r.get('merged_into_mechanism_id', '')
        if t:
            if k not in dep:
                report.error(scope, 'X19 merge', f'{k}: merged_into set but record_status is {r["record_status"]!r}')
            if t == k or t in dep or t not in mech:
                report.error(scope, 'X19 merge', f'{k}: merged_into {t} is itself, deprecated or missing')
        elif k in dep:
            nopointer += 1
    report.infos.append(f'X19: {len(dep)} deprecated mechanisms, {nopointer} without a merge pointer')

    # X20 sub_market
    if ok('sub_market'):
        bands = {}
        if ok('lk_contract_length_band'):
            for b in tables['lk_contract_length_band'].records:
                bands[b['code']] = (b['min_duration_exclusive'], b['max_duration_inclusive'])
        for s in tables['sub_market'].records:
            sid, m, lg = s['sub_market_id'], s['mechanism_id'], s['legacy_mechanism_id']
            if m in dep and s['record_status'] != 'deprecated':
                report.error(scope, 'X20 sub-market', f'{sid}: belongs to deprecated {m}')
            if lg and lg != m and mech.get(lg, {}).get('merged_into_mechanism_id') != m:
                report.error(scope, 'X20 sub-market', f'{sid}: legacy {lg} was not merged into {m}')
            lo, hi = s['min_contract_length'], s['max_contract_length']
            if lo and hi and V.duration_seconds(lo) > V.duration_seconds(hi):
                report.error(scope, 'X20 sub-market', f'{sid}: min_contract_length {lo} > max {hi}')
            if s['delivery_start_date'] and s['delivery_end_date'] and s['delivery_start_date'] > s['delivery_end_date']:
                report.error(scope, 'X20 sub-market', f'{sid}: delivery dates out of order')
            b = bands.get(s['contract_length_band'])
            if b and lo and hi:
                bmin = V.duration_seconds(b[0])
                bmax = V.duration_seconds(b[1]) if b[1] else float('inf')
                if not (V.duration_seconds(lo) > bmin and V.duration_seconds(hi) <= bmax):
                    report.warn(scope, 'X20 sub-market', f'{sid}: {lo}..{hi} is outside band {s["contract_length_band"]}')

    # X21 parameter_values
    if ok('parameter_values'):
        subm = {s['sub_market_id']: s['mechanism_id'] for s in tables['sub_market'].records} if ok('sub_market') else {}
        ordm = {o['order_type_id']: o['mechanism_id'] for o in tables['order_types'].records} if ok('order_types') else {}
        for p in tables['parameter_values'].records:
            pid, m = p['parameter_value_id'], p['mechanism_id']
            if p['sub_market_id'] and subm.get(p['sub_market_id']) != m:
                report.error(scope, 'X21 parameter', f'{pid}: {p["sub_market_id"]} is not a sub-market of {m}')
            if p['order_type_id'] and ordm.get(p['order_type_id']) != m:
                report.error(scope, 'X21 parameter', f'{pid}: {p["order_type_id"]} is not an order type of {m}')
            if p['valid_from'] and p['valid_to'] and p['valid_from'] > p['valid_to']:
                report.error(scope, 'X21 parameter', f'{pid}: valid_from after valid_to')

    # X22 relationships
    if ok('mechanism_relationship'):
        sym = {r['code'] for r in tables['lk_relationship_type'].records if r.get('symmetric') == 'yes'} \
            if ok('lk_relationship_type') else set()
        seen = set()
        for r in tables['mechanism_relationship'].records:
            rid, a, b, t = r['relationship_id'], r['from_mechanism_id'], r['to_mechanism_id'], r['relationship_type']
            if a == b:
                report.error(scope, 'X22 relationship', f'{rid}: links {a} to itself')
            if t in sym and not a < b:
                report.error(scope, 'X22 relationship', f'{rid}: symmetric {t} must be stored with from < to')
            k = (a, b, t) if t not in sym else (min(a, b), max(a, b), t)
            if k in seen:
                report.error(scope, 'X22 relationship', f'{rid}: duplicate {k}')
            seen.add(k)
            if (a in dep or b in dep) and r['record_status'] != 'deprecated':
                report.warn(scope, 'X22 relationship', f'{rid}: links a deprecated mechanism')
            if r['valid_from'] and r['valid_to'] and r['valid_from'] > r['valid_to']:
                report.error(scope, 'X22 relationship', f'{rid}: valid_from after valid_to')

    # X24 uniqueness of long tables
    for name, cols in (('eligibility', ('mechanism_id', 'participant_type', 'participation_role')),
                       ('order_types', ('mechanism_id', 'order_type'))):
        if ok(name):
            c = Counter(tuple(r[x] for x in cols) for r in tables[name].records)
            for k, n in c.items():
                if n > 1:
                    report.error(scope, 'X24 unique', f'{name}: {k} appears {n} times')


V.rules_x14_x18 = rules_x14_x18
V.cross_table_rules = end_state_rules

if __name__ == '__main__':
    sys.exit(V.main())
