"""Build the R-024 drafts (ICE UK electricity contracts MEC-0035..0039: INSTRUMENT_INFO, clearing house).
Writes to research/drafts/R-024/ (apply_research.py format). Reads CSV/ only; never writes there.
Run: python research/drafts/R-024/build_r024.py
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')

def read(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))
def write(path, hdr, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n'); w.writerow(hdr)
        for r in rows: w.writerow([r.get(h, '') for h in hdr])
    print('wrote', os.path.relpath(path, ROOT), len(rows))

READ = '2026-12-15'
SPEC = {'MEC-0035': 'SRC-0850', 'MEC-0036': 'SRC-0010', 'MEC-0037': 'SRC-0226', 'MEC-0038': 'SRC-0225', 'MEC-0039': 'SRC-0227'}
MECS = list(SPEC)
MECH = {r['mechanism_id']: r for r in read('MECHANISM')}

# ---- SOURCES
S = [
 dict(source_id='SRC-0850', title='UK Base Electricity 1x Season Options, product 83049566', publisher='ORG-0013',
  url='https://www.ice.com/products/83049566/UK-Base-Electricity-1x-Season-Options', source_type='primary', doc_type='contract_spec',
  accessed_date=READ,
  notes='ICE Futures Europe contract UBS: single expiry option on UK Base Electricity Futures (Gregorian); expires equally into the six monthly futures of the season; up to 26 consecutive seasons; 1 MW per lot; tick GBP 0.01/MWh; GBP 1.00 strikes; European style, futures-style premium; clearing venue ICEU. Product page and ICE spec PDF (https://www.ice.com/api/productguide/spec/83049566/pdf, generated 15 December 2026) both read.',
  reuse_terms='Terms not checked in this run (R-019).'),
 dict(source_id='SRC-0851', title='ICE Clear Europe EMIR Disclosure Statement, version 1.8 (August 2026)', publisher='ORG-0075',
  url='https://www.ice.com/publicdocs/clear_europe/ICEU_EMIR_Disclosure_Statement.pdf', source_type='primary', doc_type='other',
  version_or_date='2026-08 (version 1.8)', accessed_date=READ,
  notes='Para 1.1 names ICE Clear Europe Limited as "the Clearing House"; para 9.1: it is an authorised CCP under UK EMIR supervised by the Bank of England; para 9.2: a recognised clearing house and authorised central counterparty under the Companies Act 1989 and UK EMIR. The file name uses ICEU, the clearing venue code on the ICE product pages.',
  reuse_terms='Public document with no reuse statement read; facts and links only.'),
]
write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), S)

# ---- ORGANISATIONS
O = [dict(org_id='ORG-0075', name='ICE Clear Europe Limited', short_name='ICE Clear Europe', org_type='clearing_house',
  url='https://www.ice.com/clear-europe', registry_id='GB-COH-06219884', source_id='SRC-0851',
  notes='Central counterparty for ICE Futures Europe contracts. Authorised CCP under UK EMIR, supervised by the Bank of England (SRC-0851, paras 9.1-9.2). Private limited company incorporated 19 April 2007 (Companies House 06219884, SRC-0002). Parent not stated in the sources read.',
  record_status='proposed')]
write(os.path.join(HERE, 'ORGANISATIONS.csv'), header('ORGANISATIONS'), O)

# ---- LK codes (new)
write(os.path.join(HERE, 'LK_INSTRUMENT_TYPE.csv'), header('LK_INSTRUMENT_TYPE'), [dict(code='spread', label='Spread contract',
  definition='A listed contract that trades the price difference between two underlying futures. A trade becomes one position in each underlying leg, so the contract settles through its legs (for the ICE UK Spark Spread, a gas future against the UK Base Electricity future).',
  source_id='SRC-0227')])
write(os.path.join(HERE, 'LK_PARAMETER.csv'), header('LK_PARAMETER'), [dict(code='min_trade_size', label='Minimum trade size',
  definition='The smallest quantity the exchange accepts for one trade or block trade in a contract (for the ICE UK electricity futures, expressed in MW because one lot is 1 MW).',
  source_id='SRC-0215')])

# ---- INSTRUMENT_INFO
def inst(m, **kw):
    d = dict(mechanism_id=m, record_status='proposed'); d.update(kw); return d
II = [
 inst('MEC-0035', instrument_type='option', exercise_style='european', load_shape='baseload', contract_code='UBS', contract_size='1', contract_size_unit='mw',
  tick_size='0.01', tick_size_unit='gbp_per_mwh', currency='GBP',
  last_trading_rule='Trading ceases when the intraday settlement price of the underlying futures is set, five calendar days before the start of the contract month; if that is not a UK business day, the nearest prior business day (the one before that if it is the underlying futures expiry).',
  notes='Single expiry option on UBL: one lot of 1 MW; the contract covers 1 MW x days in the season x 23, 24 or 25 hours and at expiry exercises equally into the six monthly UBL futures of the season. Up to 26 consecutive seasons listed. At least 10 strikes in GBP 1.00 steps around the at-the-money strike. Futures-style premium; options one or more ticks in the money are exercised automatically unless abandoned (up to one hour after trading ends). Settlement type not stated for the option itself; the underlying future is physically delivered, so settlement_type is left blank.'),
 inst('MEC-0036', instrument_type='future', exercise_style='not_applicable', load_shape='baseload', contract_code='UBL', contract_size='1', contract_size_unit='mw',
  tick_size='0.01', tick_size_unit='gbp_per_mwh', currency='GBP', settlement_type='physical',
  last_trading_rule='Trading ceases at 17:00 London local time two business days before the start of the delivery period.',
  notes='One lot = 1 MW; the contract covers 1 MW x days in the delivery period x 23, 24 or 25 hours. Delivery 23:00 to 22:59 London local time, Monday to Sunday, by Energy Contract Volume Notifications. Up to 156 consecutive monthly contracts; quarter, season, calendar and other consecutive-month strips can be registered. Daily settlement price is the volume-weighted average of trades from 16:05 to 16:15 London time (quoted prices if liquidity is low). Minimum trade size 3 lots until 29 January 2026, 1 lot from 30 January 2026 (circular 25/144; PARAMETER_VALUES).'),
 inst('MEC-0037', instrument_type='option', exercise_style='european', load_shape='baseload', contract_code='UBL', contract_size='1', contract_size_unit='mw',
  tick_size='0.01', tick_size_unit='gbp_per_mwh', currency='GBP',
  last_trading_rule='Trading ceases when the intraday settlement price of the underlying futures is set, five calendar days before the start of the contract month; if that is not a UK business day, the nearest prior business day (the one before that if it is the underlying futures expiry).',
  notes='Option on UBL: one lot exercises into one lot of the matching monthly future. Up to 156 consecutive months; strips can be registered. At least 10 strikes in GBP 1.00 steps around the at-the-money strike. Futures-style premium; automatic exercise if one or more ticks in the money unless abandoned (members have up to one hour after trading ends). Settlement type not stated for the option itself; blank.'),
 inst('MEC-0038', instrument_type='future', exercise_style='not_applicable', load_shape='peakload', contract_code='UPL', contract_size='1', contract_size_unit='mw',
  tick_size='0.01', tick_size_unit='gbp_per_mwh', currency='GBP', settlement_type='physical',
  last_trading_rule='Trading ceases at 17:00 London local time two business days before the start of the delivery period.',
  notes='One lot = 1 MW; the contract covers 1 MW x weekdays in the delivery period x 12 hours. Delivery 07:00 to 19:00 London local time, Monday to Friday, by Energy Contract Volume Notifications. Up to 156 consecutive monthly contracts; strips can be registered. Daily settlement price as for UBL (16:05 to 16:15 volume-weighted average). Minimum trade size 3 lots until 29 January 2026, 1 lot from 30 January 2026 (circular 25/144; PARAMETER_VALUES).'),
 inst('MEC-0039', instrument_type='spread', exercise_style='not_applicable', contract_code='UBL / M', currency='GBP',
  last_trading_rule='Trading ceases at the close of business two business days before the first calendar day of the delivery period of the underlying UK natural gas and UK Base Electricity futures.',
  notes='Gas leg (ICE UK Natural Gas Futures, 5 lots per 3 lots) against the UK Base Electricity (Gregorian) leg; minimum 3 lots and trades in 3-lot increments; unit of trading 1 MWh per hour per day. Assumes a 49.13% heat rate. A trade becomes a position in each underlying future and each leg settles at the expiry of its own future (settlement_type left blank: neither physical nor financial fits). Up to 6 consecutive months, quarters and seasons. Contract size and tick left blank: the page gives the tick as "0.01 pence/MWh" and the price as "Sterling and pence per MW", which are inconsistent. Trade facility discontinued 12 December 2025 (MIL-000035).'),
]
write(os.path.join(HERE, 'INSTRUMENT_INFO.csv'), header('INSTRUMENT_INFO'), II)

# ---- DESCRIPTION edit (MEC-0035: near-verbatim copy of the ICE text)
old = {r['mechanism_id']: r for r in read('DESCRIPTION')}['MEC-0035']['summary_paragraph']
new = ('The UK Base Electricity 1x Season Options (contract code UBS) are European-style options on the UK Base Electricity Future (Gregorian), listed by ICE Futures Europe and cleared through ICE Clear Europe. '
       'Each option covers a whole season, April to September or October to March, and at expiry it exercises in equal parts into the six monthly futures that make up that season. '
       'One lot is 1 MW; the premium is quoted in sterling per MWh, futures-style, with a one-penny minimum move, and ICE lists at least ten strikes in GBP 1.00 steps around the at-the-money strike. '
       'Up to 26 consecutive seasons can be listed. Trading stops when the underlying future\'s intraday settlement price is set, five calendar days before the start of the contract month, and options one or more ticks in the money are exercised automatically unless abandoned.')
write(os.path.join(HERE, 'DESCRIPTION_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [dict(mechanism_id='MEC-0035', field='summary_paragraph', old_value=old, new_value=new)])

# ---- MECHANISM edits: status_as_of for the two rows with no date
write(os.path.join(HERE, 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [dict(mechanism_id=m, field='status_as_of', old_value=MECH[m]['status_as_of'], new_value=READ) for m in ('MEC-0035', 'MEC-0037')])

# ---- ORG ROLE: clearing_house
MOR = []
for i, m in enumerate(MECS):
    MOR.append(dict(role_id='MOR-%06d' % (850 + i), mechanism_id=m, org_id='ORG-0075', role='clearing_house', source_id=SPEC[m],
      notes='Product page lists clearing venue ICEU; ICE Clear Europe publishes its disclosure statement under the file name ICEU_EMIR_Disclosure_Statement (SRC-0851).' if m != 'MEC-0036' and m != 'MEC-0038' else
            'Contract specification names ICE Clear Europe Clearing Rules for Clearing Members; clearing venue ICEU.',
      record_status='proposed'))
write(os.path.join(HERE, 'MECHANISM_ORG_ROLE.csv'), header('MECHANISM_ORG_ROLE'), MOR)

# ---- RELATIONSHIPS: confirm two, add one
rel = {r['relationship_id']: r for r in read('MECHANISM_RELATIONSHIP')}
RE = []
for rid, src_, note in [('REL-0031', 'SRC-0850', 'The ICE page for the season option describes a single expiry option on UK Base Electricity Futures (Gregorian) that expires equally into the six monthly futures of the season.'),
                        ('REL-0032', 'SRC-0226', 'The ICE page for the options says one lot of UK Base Electricity Options exercises into one lot of UK Base Electricity Futures (Gregorian).')]:
    RE.append(dict(relationship_id=rid, field='source_id', old_value=rel[rid]['source_id'], new_value=src_))
    RE.append(dict(relationship_id=rid, field='notes', old_value=rel[rid]['notes'], new_value=note))
write(os.path.join(HERE, 'MECHANISM_RELATIONSHIP_edits.csv'), ['relationship_id', 'field', 'old_value', 'new_value'], RE)
write(os.path.join(HERE, 'MECHANISM_RELATIONSHIP.csv'), header('MECHANISM_RELATIONSHIP'), [dict(relationship_id='REL-0280', from_mechanism_id='MEC-0039', to_mechanism_id='MEC-0036',
  relationship_type='has_underlying', source_id='SRC-0227', record_status='proposed',
  notes='The spark spread is a gas future against the UK Base Electricity (Gregorian) future; each leg settles at the expiry of its own future. The gas leg (ICE UK Natural Gas Futures) is not a mechanism in this database.')])

# ---- PARAMETER_VALUES: minimum trade size
def par(n, m, v, vf, vt, asof, src_, notes, q=''):
    return dict(parameter_value_id='PAR-%06d' % n, mechanism_id=m, parameter='min_trade_size', qualifier=q, value=v, unit='mw',
                valid_from=vf, valid_to=vt, as_of_date=asof, value_status='final', source_id=src_, notes=notes, record_status='proposed')
PV = [
 par(850, 'MEC-0036', '3', '', '2026-01-29', '2025-12-01', 'SRC-0215', 'Minimum futures trade size of 3 lots (1 lot = 1 MW) before the change; end date is the day before the new size starts.'),
 par(851, 'MEC-0036', '1', '2026-01-30', '', '2025-12-01', 'SRC-0215', 'Circular 25/144: from 30 January 2026, subject to regulatory processes; the product page read on 15 December 2026 shows 1 lot.'),
 par(852, 'MEC-0038', '3', '', '2026-01-29', '2025-12-01', 'SRC-0215', 'As MEC-0036: 3 lots before the change.'),
 par(853, 'MEC-0038', '1', '2026-01-30', '', '2025-12-01', 'SRC-0215', 'As MEC-0036: 1 lot from 30 January 2026.'),
 par(854, 'MEC-0037', '1', '', '', READ, 'SRC-0226', 'Options: 1 lot = 1 MW (also EFP, EFS and block orders). No change history read.'),
 par(855, 'MEC-0035', '1', '', '', READ, 'SRC-0850', 'Options: 1 lot = 1 MW (also EFP, EFS and block orders). No change history read.'),
 par(856, 'MEC-0039', '3', '', '', READ, 'SRC-0227', 'Minimum 3 lots, traded in 3-lot increments; the 3 lots are of UK Base Electricity futures paired with 5 lots of UK natural gas futures. Page still live after the facility was discontinued (SRC-0215).', q='electricity leg; 5 lots on the gas leg'),
]
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), header('PARAMETER_VALUES'), PV)

# ---- CITATIONS
C = []; n = [7500]
def cit(table, key, field, src_, loc, sup, conf, note):
    C.append(dict(citation_id='CIT-%06d' % n[0], table_name=table, record_key=key, field_name=field, source_id=src_, locator=loc, support=sup, confidence=conf, quote_or_note=note)); n[0] += 1
LOC = 'Contract specification (product page and spec PDF read 15 Dec 2026)'
F = {  # field -> (note per mechanism)
 'MEC-0035': dict(instrument_type='Option on the UBL future (single expiry).', exercise_style='European style.', load_shape='Underlying is the UK Base Electricity future (all hours).', contract_code='Symbol UBS.',
   contract_size='Unit of trading and 1 lot are 1 MW.', contract_size_unit='MW.', tick_size='One pence per MWh.', tick_size_unit='Pence per MWh = GBP 0.01/MWh.', currency='Price in pounds and pence per MWh.',
   last_trading_rule='Expiration date text.'),
 'MEC-0036': dict(instrument_type='Futures contract (physical delivery).', exercise_style='Not an option.', load_shape='Continuous baseload delivery, 23:00-22:59 LLT Monday to Sunday.', contract_code='Symbol UBL.',
   contract_size='Unit of trading 1 MW; 1 lot = 1 MW.', contract_size_unit='MW.', tick_size='One pence (GBP 0.01) per MWh.', tick_size_unit='GBP 0.01/MWh.', currency='Pence and pounds per MWh.',
   settlement_type='Settlement method: physical delivery (sic, "Pysical").', last_trading_rule='Trading ceases at 17:00 LLT two business days before delivery starts.'),
 'MEC-0037': dict(instrument_type='Option; one lot exercises into one lot of the future.', exercise_style='European style.', load_shape='Underlying is the UK Base Electricity future (all hours).', contract_code='Symbol UBL.',
   contract_size='Unit of trading and 1 lot are 1 MW.', contract_size_unit='MW.', tick_size='One pence per MWh.', tick_size_unit='GBP 0.01/MWh.', currency='Price in pounds and pence per MWh.',
   last_trading_rule='Expiration/last trading day text.'),
 'MEC-0038': dict(instrument_type='Futures contract (physical delivery).', exercise_style='Not an option.', load_shape='Continuous peakload basis, 07:00-19:00 LLT Monday to Friday.', contract_code='Symbol UPL.',
   contract_size='Unit of trading 1 MW; 1 lot = 1 MW.', contract_size_unit='MW.', tick_size='1 pence per MWh.', tick_size_unit='GBP 0.01/MWh.', currency='Pence per MWh.',
   settlement_type='Settlement method: physical delivery (sic, "Pysical").', last_trading_rule='Trading ceases at 17:00 LLT two business days before delivery starts.'),
 'MEC-0039': dict(instrument_type='Spread: a trade gives a position in each of two futures legs.', exercise_style='No exercise: not an option.', contract_code='Contract symbol "UBL / M".', currency='Pound Sterling and pence.',
   last_trading_rule='Close of business two business days before the delivery period of the underlying legs.'),
}
HI = {'instrument_type', 'exercise_style', 'contract_code', 'contract_size', 'contract_size_unit', 'tick_size', 'tick_size_unit', 'last_trading_rule', 'settlement_type'}
for m in MECS:
    for f, note in F[m].items():
        conf = 'high' if f in HI else 'medium'
        if m in ('MEC-0035', 'MEC-0037') and f == 'load_shape': conf = 'medium'
        cit('instrument_info', m, f, SPEC[m], LOC, 'supports', conf, note)
    if m in ('MEC-0035', 'MEC-0037', 'MEC-0039'):
        cit('instrument_info', m, 'settlement_type', SPEC[m], LOC, 'context', 'medium',
            'Specification states no settlement method for the %s; field left blank.' % ('option' if m != 'MEC-0039' else 'spread (settles into its legs)'))
    cit('mechanism', m, 'name', SPEC[m], 'Product page title', 'supports', 'high', 'ICE product name matches.')
    cit('mechanism', m, 'mechanism_class', SPEC[m], LOC, 'supports', 'medium', 'Exchange-listed ICE Futures Europe product (MIC IFEU) cleared through ICE Clear Europe.')
# mechanism status_as_of and description
for m in ('MEC-0035', 'MEC-0037'):
    cit('mechanism', m, 'status_as_of', SPEC[m], 'Product page, generated 15 Dec 2026', 'supports', 'medium', 'Date the product page was read; it is in ICE\'s live product guide with expiry details. The page states no status.')
cit('description', 'MEC-0035', 'summary_paragraph', 'SRC-0850', LOC, 'supports', 'high', 'Single expiry season option on UBL, six monthly futures, 26 seasons, strikes GBP 1.00, automatic exercise, expiry five calendar days before the contract month.')
# org
cit('organisations', 'ORG-0075', 'name', 'SRC-0851', 'Para 1.1', 'supports', 'high', 'Names ICE Clear Europe Limited as the Clearing House.')
cit('organisations', 'ORG-0075', 'org_type', 'SRC-0851', 'Paras 9.1-9.2', 'supports', 'high', 'Authorised CCP under UK EMIR and a recognised clearing house, supervised by the Bank of England; SRC-0123 defines a CCP.')
cit('organisations', 'ORG-0075', 'registry_id', 'SRC-0002', 'Company 06219884', 'supports', 'high', 'Companies House: ICE CLEAR EUROPE LIMITED, 06219884, active private limited company incorporated 19 April 2007 (read 2026-12-15).')
# roles
for i, m in enumerate(MECS):
    rid = 'MOR-%06d' % (850 + i)
    cit('mechanism_org_role', rid, '*', SPEC[m], LOC + ': clearing venue ICEU', 'supports', 'high' if m in ('MEC-0036', 'MEC-0038') else 'medium',
        'ICE Clear Europe clears the contract.' if m in ('MEC-0036', 'MEC-0038') else 'Clearing venue ICEU is read as ICE Clear Europe (SRC-0851 file name); the page itself does not spell it out.')
    cit('mechanism_org_role', rid, 'role', 'SRC-0851', 'Paras 1.1, 9.1', 'context', 'medium', 'ICE Clear Europe is a central counterparty (clearing_house role per SRC-0123).')
# relationships
for rid, s in [('REL-0031', 'SRC-0850'), ('REL-0032', 'SRC-0226')]:
    cit('mechanism_relationship', rid, '*', s, 'Description / exercise procedure', 'supports', 'high', 'Option expires into the UK Base Electricity Future (Gregorian): has_underlying confirmed.')
cit('mechanism_relationship', 'REL-0280', '*', 'SRC-0227', 'Description and settlement', 'supports', 'high', 'Spark spread results in a short or long position in UK Base Electricity (Gregorian) futures; settles at each leg\'s expiry.')
# parameters
for p in PV:
    sup = 'supports'; conf = 'high' if p['source_id'] == 'SRC-0215' else 'medium'
    cit('parameter_values', p['parameter_value_id'], 'value', p['source_id'], 'Circular 25/144 table' if p['source_id'] == 'SRC-0215' else LOC, sup, conf, 'Minimum trade size in lots (1 lot = 1 MW).')
for p in PV[:4]:
    cit('parameter_values', p['parameter_value_id'], 'valid_from' if p['valid_from'] else 'valid_to', 'SRC-0215', 'Circular 25/144 table', 'supports', 'high', 'Change takes effect 30 January 2026.')
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), C)

# ---- optional: direction both
write(os.path.join(HERE, 'optional', 'direction_both', 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [dict(mechanism_id=m, field='direction', old_value=MECH[m]['direction'], new_value='both') for m in MECS])
