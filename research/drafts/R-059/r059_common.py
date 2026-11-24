#!/usr/bin/env python3
"""R-059 (common helpers): convert the pending R-002 and R-003 drafts to the final (Phase 3 + 4) structure.

Reads the old drafts in research/drafts/R-002 and R-003 (KEY_DATA-shaped files and PHASE4_FACTS.csv) and
the live CSV/ (only for next-free IDs and for the existing rows that R-002 corrects). Writes
research/drafts/R-059/R-002/ and R-059/R-003/. Nothing in CSV/ is touched.

Output files per folder:  <TABLE>.csv = rows to append;  <TABLE>_edits.csv = cell edits to existing rows.
Apply order: R-002, then R-003 (R-003 links to R-002 rows). ID maps are in ID_MAP.csv.
"""
import csv
import io
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
D2 = os.path.join(ROOT, 'research', 'drafts', 'R-002')
D3 = os.path.join(ROOT, 'research', 'drafts', 'R-003')
CSVD = os.path.join(ROOT, 'CSV')
OUT2 = os.path.join(HERE, 'R-002')
OUT3 = os.path.join(HERE, 'R-003')
TODAY_READ = '2026-11-23'      # date the sources were read (accessed_date) and statuses checked


def rd(path):
    with open(path, encoding='utf-8-sig', newline='') as fh:
        return list(csv.DictReader(fh))


def hdr(path):
    with open(path, encoding='utf-8-sig', newline='') as fh:
        return next(csv.reader(fh))


def wr(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    for r in rows:
        w.writerow([r.get(h, '') for h in header])
    with open(path, 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


def next_num(rows, key, prefix):
    nums = [int(r[key].split('-')[1]) for r in rows if r[key].startswith(prefix)]
    return max(nums) + 1


# ---------------------------------------------------------------------------------------------------
# ID maps. R-002 keeps its IDs (they already start at the next free numbers). R-003's are shifted.
# ---------------------------------------------------------------------------------------------------
cur_mech = rd(os.path.join(CSVD, 'MECHANISM.csv'))
cur_src = rd(os.path.join(CSVD, 'SOURCES.csv'))
MEC0 = next_num(cur_mech, 'mechanism_id', 'MEC-')                      # 113
assert MEC0 == 113, MEC0
SRC0 = next_num(cur_src, 'source_id', 'SRC-')                          # 62
assert SRC0 == 62, SRC0
ORG0 = next_num(rd(os.path.join(CSVD, 'ORGANISATIONS.csv')), 'org_id', 'ORG-')      # 38
MOR0 = next_num(rd(os.path.join(CSVD, 'MECHANISM_ORG_ROLE.csv')), 'role_id', 'MOR-')  # 246
CIT0 = next_num(rd(os.path.join(CSVD, 'CITATIONS.csv')), 'citation_id', 'CIT-')       # 204
SUB0 = next_num(rd(os.path.join(CSVD, 'SUB_MARKET.csv')), 'sub_market_id', 'SUB-')    # 66
PAR0 = next_num(rd(os.path.join(CSVD, 'PARAMETER_VALUES.csv')), 'parameter_value_id', 'PAR-')  # 17
ELG0 = next_num(rd(os.path.join(CSVD, 'ELIGIBILITY.csv')), 'eligibility_id', 'ELG-')  # 46
REL0 = next_num(rd(os.path.join(CSVD, 'MECHANISM_RELATIONSHIP.csv')), 'relationship_id', 'REL-')  # 33

# R-002 provisional MEC-0113..0122 are already the next free numbers: unchanged.
MEC2 = {f'MEC-{n:04d}': f'MEC-{n:04d}' for n in range(113, 123)}
# R-003 MEC-0140..0154 -> MEC-0123..0137
MEC3 = {f'MEC-{140 + i:04d}': f'MEC-{123 + i:04d}' for i in range(15)}
# R-002 SRC-0062..0097 unchanged. R-003 SRC-0100..0123 -> 0098.. in order, except the two R-003 sources
# whose URL equals an R-002 source (merged): SRC-0113 -> SRC-0075, SRC-0114 -> SRC-0074.
SRC_MERGED = {'SRC-0113': 'SRC-0075', 'SRC-0114': 'SRC-0074'}
SRC3 = {}
_n = 98
for _i in range(100, 124):
    _o = f'SRC-{_i:04d}'
    if _o in SRC_MERGED:
        SRC3[_o] = SRC_MERGED[_o]
    else:
        SRC3[_o] = f'SRC-{_n:04d}'
        _n += 1
SRC_NEXT = _n                                                          # 120
ORG3 = {'ORG-0050': 'ORG-0038', 'ORG-0051': 'ORG-0039', 'ORG-0052': 'ORG-0040'}
TOKEN = re.compile(r'(SRC|MEC|ORG)-(\d{4})')


def remap3(s):
    """Replace R-003 provisional SRC/MEC/ORG IDs in free text (each token mapped once)."""
    def f(m):
        k = m.group(0)
        return SRC3.get(k) or MEC3.get(k) or ORG3.get(k) or k
    return TOKEN.sub(f, s)


def id_map_rows():
    rows = []
    for a, b in MEC3.items():
        rows.append({'draft': 'R-003', 'table': 'mechanism', 'provisional_id': a, 'final_id': b})
    for a, b in SRC3.items():
        rows.append({'draft': 'R-003', 'table': 'sources', 'provisional_id': a,
                     'final_id': b + (' (merged: same URL as an R-002 source)' if a in SRC_MERGED else '')})
    for a, b in ORG3.items():
        rows.append({'draft': 'R-003', 'table': 'organisations', 'provisional_id': a, 'final_id': b})
    return rows


# ---------------------------------------------------------------------------------------------------
# Facts (old PHASE4_FACTS) with final source IDs, and the citation / row builders.
# ---------------------------------------------------------------------------------------------------
FACTS = {}
for x in rd(os.path.join(D2, 'PHASE4_FACTS.csv')):
    FACTS[x['fact_id']] = dict(x, draft='R-002')
for x in rd(os.path.join(D3, 'PHASE4_FACTS.csv')):
    x = dict(x, draft='R-003')
    x['source_id'] = remap3(x['source_id'])
    x['locator'] = remap3(x['locator'])
    x['mechanism_id'] = MEC3.get(x['mechanism_id'], x['mechanism_id'])
    x['notes'] = remap3(x.get('notes', ''))
    FACTS[x['fact_id']] = x

RS = 'proposed'


class Cits:
    def __init__(self):
        self.rows = []

    def add(self, table, key, field, fid=None, src=None, loc=None, conf=None, note='', support='supports'):
        if fid:
            f = FACTS[fid]
            src = src or f['source_id']
            loc = loc if loc is not None else f['locator']
            conf = conf or f['confidence']
            if not note:
                note = f"Stated by the source: {f['attribute'].replace('_', ' ')}."
        assert src and conf, (table, key, field)
        self.rows.append({'table_name': table, 'record_key': key, 'field_name': field, 'source_id': src,
                          'locator': loc or '', 'support': support, 'confidence': conf, 'quote_or_note': note})


def fv(fid, key='value'):
    return FACTS[fid][key]


MECH_COLS = hdr(os.path.join(CSVD, 'MECHANISM.csv'))
SUB_COLS = hdr(os.path.join(CSVD, 'SUB_MARKET.csv'))
SCHEME_COLS = hdr(os.path.join(CSVD, 'SCHEME_INFO.csv'))
CHARGE_COLS = hdr(os.path.join(CSVD, 'CHARGE_INFO.csv'))
PAR_COLS = hdr(os.path.join(CSVD, 'PARAMETER_VALUES.csv'))
ELG_COLS = hdr(os.path.join(CSVD, 'ELIGIBILITY.csv'))
REL_COLS = hdr(os.path.join(CSVD, 'MECHANISM_RELATIONSHIP.csv'))
MOR_COLS = hdr(os.path.join(CSVD, 'MECHANISM_ORG_ROLE.csv'))
ORG_COLS = hdr(os.path.join(CSVD, 'ORGANISATIONS.csv'))
SRC_COLS = hdr(os.path.join(CSVD, 'SOURCES.csv'))
CIT_COLS = hdr(os.path.join(CSVD, 'CITATIONS.csv'))
LK_COLS = ['code', 'label', 'definition', 'source_id']
LKMC_COLS = hdr(os.path.join(CSVD, 'LK_MECHANISM_CLASS.csv'))


def mech_row(mid, name, acr, cls, cat, jur, status, commodity, direction, notes, closed=''):
    return {'mechanism_id': mid, 'name': name, 'acronym': acr, 'mechanism_class': cls, 'category': cat,
            'jurisdiction': jur, 'status': status, 'status_as_of': TODAY_READ,
            'closed_to_new_entrants_from': closed, 'commodity': commodity, 'direction': direction,
            'notes': notes, 'record_status': RS}


def old_citation_conf(note, src, field):
    n = note.lower()
    if 'inference' in n or 'provisional' in n or 'low confidence' in n or 'not confirmed' in n:
        return 'low'
    if field in ('mechanism_class', 'category'):
        return 'medium'
    if src == 'SRC-0066':
        return 'medium'
    return 'high'


FIELD_MAP = {'Market Name': 'name', 'Mechanism Class': 'mechanism_class', 'Category': 'category',
             'Status': 'status', 'Commodity': 'commodity', 'Direction': 'direction', 'Notes': 'notes'}


def convert_old_citations(path, mapper, skip_records=()):
    """Old R-001 Change 5 shape -> final shape. key_data -> mechanism, Title Case fields -> snake_case."""
    out = []
    for x in rd(path):
        t, k, f = x['table_name'], mapper(x['record_id']), x['field_name']
        if x['record_id'] in skip_records:
            continue
        if t == 'key_data':
            t = 'mechanism'
            f = FIELD_MAP[f]
        src = mapper(x['source_id'])
        note = mapper(x['quote_or_note'])
        out.append({'table_name': t, 'record_key': k, 'field_name': f, 'source_id': src,
                    'locator': mapper(x['locator']), 'support': 'supports',
                    'confidence': old_citation_conf(note, src, f), 'quote_or_note': note})
    return out

# MOR IDs: R-002's provisional MOR-000500..000522 -> 000246..000268; R-003's MOR-000246..000278 -> 000269..000301
MOR2 = {f'MOR-{500 + i:06d}': f'MOR-{MOR0 + i:06d}' for i in range(23)}
MOR3 = {f'MOR-{246 + i:06d}': f'MOR-{MOR0 + 23 + i:06d}' for i in range(33)}
# Role rows dropped by the human's decisions of 2026-11-24 (R-064): the 5 placeholder operator rows (LCCC for
# HPC, Nuclear RAB and DPA; DESNZ for H2P and WCfD), the 6 provisional DUoS operator rows (one per DNO group)
# and the inferred Capacity Market supplier charge operator (ESC). Not renumbered: gaps in MOR- IDs are fine.
DROP_MOR = {'MOR-000248', 'MOR-000251', 'MOR-000255', 'MOR-000265', 'MOR-000267',
            'MOR-000271', 'MOR-000272', 'MOR-000273', 'MOR-000274', 'MOR-000275', 'MOR-000276',
            'MOR-000285'}
