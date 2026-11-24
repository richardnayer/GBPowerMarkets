#!/usr/bin/env python3
"""R-059: build the converted R-002 and R-003 drafts (final structure, final IDs).

Run:  python research/drafts/R-059/build_r059.py
Writes research/drafts/R-059/R-002/*.csv and R-059/R-003/*.csv (+ ID_MAP.csv, FACT_PLACEMENT.csv).
Nothing in CSV/ is changed. Test and (later) apply: apply_r059_test.py.
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r059_common import *   # noqa: F401,F403,E402
import r059_r002 as r2       # noqa: E402
import r059_r002b as r2b     # noqa: E402
import r059_r003 as r3       # noqa: E402

LK_NAMES = {'LK_MECHANISM_CLASS': LKMC_COLS}
# lookup tables whose old draft already carried definition citations
OLD_CITED = {'LK_MECHANISM_CLASS', 'LK_CATEGORY', 'LK_COMMODITY', 'LK_ORG_TYPE'}


def lookup_citations(cit, lk):
    for name, rows in lk.items():
        if name in OLD_CITED:
            continue
        for r in rows:
            if r['source_id'] == 'SRC-0042':
                continue
            cit.add(name.lower(), r['code'], 'definition', src=r['source_id'], loc='see source', conf='medium',
                    note='Definition paraphrased from the cited source; code chosen for this project.')


def assign_ids(cit_list, start):
    n = start
    for c in cit_list:
        c['citation_id'] = f'CIT-{n:06d}'
        n += 1
    return n


def write_all(folder, tables):
    for name, (cols, rows) in tables.items():
        if rows:
            wr(os.path.join(folder, f'{name}.csv'), cols, rows)


NOT_PLACED = {   # fact id -> (status, where / why)
    'P4F-016': ('not placed', 'gap: TNUoS 2025/26 and earlier tariffs; charge_info.notes and backlog R-052'),
    'P4F-022': ('not placed', 'gap: DUoS rates; charge_info.notes and backlog R-051'),
    'P4F-040': ('not placed', 'gap: BSC specified charges; charge_info.notes and backlog R-052'),
    'P4F-087': ('not placed', 'gap: FiT levelisation totals; charge_info.notes and backlog R-052'),
    'P4F-127': ('not placed', 'UK ETS regulators not confirmed; backlog R-050 (no role row without a source)'),
    'P4F-128': ('not placed', 'UK ETS allowance and reserve price not collected; backlog R-050'),
    'P4F-122': ('note', 'mechanism.notes of Carbon Price Support; no closure recorded until the statement is read (R-054, R-003 D7)'),
    'P4F-046': ('note', 'charge_info.notes: CfD levy exemptions not collected'),
    'P4F-021': ('note', 'charge_info.notes of DUoS: reform paused'),
    'P4F-101': ('note', 'charge_info.notes of AAHEDC: it funds lower distribution charges in the north of Scotland (not a mechanism row)'),
    'F-037': ('note', 'mechanism.notes of Nuclear RAB (final investment decision 22 July 2025); a dated milestone (R-062)'),
    'F-043': ('note', 'mechanism.notes of DPA (first contract 10 December 2024); a dated milestone (R-062)'),
    'F-048': ('placed', 'mechanism.closed_to_new_entrants_from = 2017-04-01 (Ofgem date; DESNZ words it 31 March 2017)'),
    'F-055': ('placed', 'mechanism.closed_to_new_entrants_from = 2019-04-01'),
    'F-049': ('note', 'scheme_info.notes of the Renewables Obligation (generators leave 2027 to 2037)'),
    'F-051': ('note', 'mechanism.notes of the Renewables Obligation (fixed price certificates consultation); no row (R-002 D7)'),
    'F-059': ('note', 'scheme_info.notes of SEG: no levy (inferred, medium)'),
    'F-065': ('note', 'scheme_info.notes of the interconnector regime (review frequency)'),
    'F-066': ('note', 'scheme_info.notes of the interconnector regime (funding route unread, low); no relationship until R-003/R-047 reads it'),
    'F-076': ('note', 'scheme_info.notes of H2P: a supplier levy is only possible, so no funded_by row'),
    'F-003': ('held', 'AR8 allocation method (sealed bid): only source is a law-firm summary; held until R-045 (decision 2026-11-24)'),
    'F-013': ('held', 'AR8 administrative strike prices: only source is a law-firm summary; held until R-045 (decision 2026-11-24)'),
    'F-014': ('held', 'CfD indexation and the AR8 base-year rule: only source is a law-firm summary; held until R-045 (decision 2026-11-24)'),
    'F-015': ('held', 'AR8 Clean Industry Bonus budget: only source is a law-firm summary; held until R-045 (decision 2026-11-24)'),
    'F-080': ('note', 'scheme_info.notes of WCfD (first round late 2027, contracts from 2028)'),
    'F-045': ('placed', 'parameter_values on the RO supplier obligation (MEC-0131), once, not on the scheme (R-056 fit)'),
    'F-046': ('placed', 'parameter_values on the RO supplier obligation (MEC-0131), once, not on the scheme (R-056 fit)'),
    'F-016': ('placed', 'role rows (counterparty LCCC, delivery body NESO) already in MECHANISM_ORG_ROLE'),
    'F-033': ('placed', 'MECHANISM_ORG_ROLE counterparty row; scheme_info.allocation_method = ministerial_direction'),
    'F-035': ('placed', 'MECHANISM_ORG_ROLE counterparty row'),
    'F-041': ('placed', 'MECHANISM_ORG_ROLE counterparty row'),
}


def fact_placement():
    fit = rd(os.path.join(ROOT, 'research', 'drafts', 'R-056', 'PHASE4_FACTS_FIT.csv'))
    out = []
    for r in fit:
        fid = r['fact_id']
        mid = MEC3.get(r['mechanism_id'], r['mechanism_id'])
        status, where = NOT_PLACED.get(fid, ('placed', f"{r['target_table']} ({r['target_column_or_parameter']})"))
        out.append({'draft': r['draft'], 'fact_id': fid, 'final_mechanism_id': mid, 'attribute': r['attribute'],
                    'status': status, 'where_in_final_structure': where})
    wr(os.path.join(HERE, 'FACT_PLACEMENT.csv'),
       ['draft', 'fact_id', 'final_mechanism_id', 'attribute', 'status', 'where_in_final_structure'], out)
    from collections import Counter
    print('fact placement:', dict(Counter(r['status'] for r in out)))


def main():
    # ----------------------------------------------------------------------------------------- R-002
    c2 = Cits()
    lk2 = r2.lookups_r002()
    M2 = r2.mechanisms_r002(c2)
    E2 = r2.edits_r002(c2)
    S2 = r2b.sub_markets_r002(c2)
    SI2 = r2b.scheme_info_r002(c2)
    P2 = r2b.parameter_values_r002(c2)
    MOR_2 = r2b.roles_r002()
    SRC_2 = r2b.sources_r002()
    lookup_citations(c2, lk2)
    # ----------------------------------------------------------------------------------------- R-003
    c3 = Cits()
    lk3 = r3.lookups_r003()
    M3 = r3.mechanisms_r003(c3)
    CI3 = r3.charge_info_r003(c3)
    EL3 = r3.eligibility_r003(c3)
    P3 = r3.parameter_values_r003(c3)
    REL3 = r3.relationships_r003()
    MOR_3 = r3.roles_r003()
    ORG3_ = r3.organisations_r003()
    SRC_3 = r3.sources_r003()
    lookup_citations(c3, lk3)
    c3.add('lk_org_type', 'tax_authority', 'definition', src=remap3('SRC-0109'), loc='HMRC guidance page',
           conf='medium', note='HMRC publishes the rates and guidance for the levy it collects; the type was added by '
           'a project owner decision of 2026-11-24.')
    c3.add('organisations', 'ORG-0038', 'org_type', src=remap3('SRC-0109'), loc='HMRC guidance page', conf='medium',
           note='Project owner decision 2026-11-24: HMRC is typed tax_authority.')
    # the decisions of 2026-11-24 drop some role rows: drop their citations too
    for c in (c2, c3):
        c.rows = [x for x in c.rows if not (x['table_name'] == 'mechanism_org_role' and x['record_key'] in DROP_MOR)]
    # parameter value IDs: R-002 first, then R-003
    n = PAR0
    for p in P2 + P3:
        p['parameter_value_id'] = f'PAR-{n:06d}'
        n += 1
    # citation IDs: R-002 first, then R-003
    nxt = assign_ids(c2.rows, CIT0)
    nxt = assign_ids(c3.rows, nxt)

    # ----------------------------------------------------------------------------------------- write
    for folder in (OUT2, OUT3):
        os.makedirs(folder, exist_ok=True)
        for f in os.listdir(folder):
            if f.endswith('.csv'):
                os.remove(os.path.join(folder, f))
    t2 = {name: (LK_NAMES.get(name, LK_COLS), rows) for name, rows in lk2.items()}
    t2.update({'MECHANISM': (MECH_COLS, M2), 'EDITS': (r2.EDIT_COLS, E2), 'SUB_MARKET': (SUB_COLS, S2),
               'SCHEME_INFO': (SCHEME_COLS, SI2), 'PARAMETER_VALUES': (PAR_COLS, P2),
               'MECHANISM_ORG_ROLE': (MOR_COLS, MOR_2), 'SOURCES': (SRC_COLS, SRC_2),
               'CITATIONS': (CIT_COLS, c2.rows)})
    write_all(OUT2, t2)
    t3 = {name: (LK_NAMES.get(name, LK_COLS), rows) for name, rows in lk3.items()}
    t3.update({'MECHANISM': (MECH_COLS, M3), 'CHARGE_INFO': (CHARGE_COLS, CI3), 'ELIGIBILITY': (ELG_COLS, EL3),
               'PARAMETER_VALUES': (PAR_COLS, P3), 'MECHANISM_RELATIONSHIP': (REL_COLS, REL3),
               'MECHANISM_ORG_ROLE': (MOR_COLS, MOR_3), 'ORGANISATIONS': (ORG_COLS, ORG3_),
               'SOURCES': (SRC_COLS, SRC_3), 'CITATIONS': (CIT_COLS, c3.rows)})
    write_all(OUT3, t3)
    wr(os.path.join(HERE, 'ID_MAP.csv'), ['draft', 'table', 'provisional_id', 'final_id'], id_map_rows() + [
        {'draft': 'R-002', 'table': 'mechanism_org_role', 'provisional_id': f'MOR-{500}..{522}', 'final_id': f'MOR-{MOR0:06d}..{MOR0 + 22:06d}'},
        {'draft': 'R-003', 'table': 'mechanism_org_role', 'provisional_id': 'MOR-000246..000278', 'final_id': f'MOR-{MOR0 + 23:06d}..{MOR0 + 55:06d}'},
        {'draft': 'R-002', 'table': 'citations', 'provisional_id': '(none)', 'final_id': f'CIT-{CIT0:06d}..{CIT0 + len(c2.rows) - 1:06d}'},
        {'draft': 'R-003', 'table': 'citations', 'provisional_id': '(none)', 'final_id': f'CIT-{CIT0 + len(c2.rows):06d}..{nxt - 1:06d}'},
    ])
    fact_placement()
    print('R-002:', {k: len(v[1]) for k, v in t2.items()})
    print('R-003:', {k: len(v[1]) for k, v in t3.items()})
    print('next free after both: CIT', nxt, 'SRC', SRC_NEXT, 'MEC', 138, 'PAR', n,
          'SUB', SUB0 + len(S2), 'ELG', ELG0 + len(EL3), 'REL', REL0 + len(REL3), 'MOR', MOR0 + 23 + 33, 'ORG', 41)


if __name__ == '__main__':
    main()
