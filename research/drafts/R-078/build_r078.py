"""Build the R-078 drafts (EEX GB power futures: INSTRUMENT_INFO, clearing role, citations), MEC-0040/0047/0054.
Writes to research/drafts/R-078/ and optional/. Reads CSV/ only. Run: python -I research/drafts/R-078/build_r078.py
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')


def read(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') for h in hdr] if isinstance(r, dict) else r)
    print('wrote', os.path.relpath(path, ROOT), len(rows))


D = '2026-12-16'
SPEC = 'SRC-0228'     # EEX Contract Specifications release 0106a (existing row)
WEB = 'SRC-0009'      # EEX power futures web page (existing row)
MEC = {'MEC-0040': 'base', 'MEC-0047': 'peak', 'MEC-0054': 'tb2'}

# ---- SOURCES, ORGANISATIONS
S = [
 dict(source_id='SRC-0900', title='European Commodity Clearing AG: Company', publisher='ORG-0080',
      url='https://www.ecc.de/en/about-ecc/company', source_type='primary', doc_type='webpage',
      version_or_date='', accessed_date=D,
      notes='ECC company page: ECC operates a clearing house for European and Asian energy and commodity markets, is part of EEX Group, and acts as central counterparty for transactions on EEX Group trading venues and partner exchanges. Footer gives Augustusplatz 9, Leipzig.',
      reuse_terms='No reuse statement read on the page. Facts and links only; text paraphrased.'),
 dict(source_id='SRC-0901', title='EEX Rules and Regulations (page listing the current Contract Specifications)', publisher='ORG-0012',
      url='https://www.eex.com/en/markets/trading-ressources/rules-and-regulations', source_type='primary', doc_type='webpage',
      version_or_date='2026-12-16 (page read; release 0106a current)', accessed_date=D,
      notes='EEX page linking the current Contract Specifications: English release 0106a of 20 November 2026 (the document SRC-0228), with the history archive and the track-changes copy. Used only to show that release 0106a was the current release on 16 December 2026.',
      reuse_terms='No reuse statement read. Facts and links only.'),
]
write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), S)
ORGS = [dict(org_id='ORG-0080', name='European Commodity Clearing AG', short_name='ECC', org_type='clearing_house',
             parent_org_id='', url='https://www.ecc.de/', valid_from='', valid_to='', predecessor_org_id='', registry_id='',
             source_id='SRC-0900',
             notes='Clearing house of EEX Group, in Leipzig (page footer). Central counterparty for EEX Group trading venues and partner exchanges (SRC-0900); EEX power futures are cleared under its Clearing Conditions (SRC-0228, section D.1). Registry number and legal form not checked. The EEX Group is not an organisation row.',
             record_status='proposed', last_verified_date='', last_verified_by='')]
write(os.path.join(HERE, 'ORGANISATIONS.csv'), header('ORGANISATIONS'), ORGS)
write(os.path.join(HERE, 'SOURCES_edits.csv'), ['source_id', 'field', 'old_value', 'new_value'],
      [['SRC-0228', 'reuse_terms', 'Terms not checked in this run (R-019).',
        'Cover marked "Public"; no licence or reuse statement read. English text is for information, the German version binds. Facts and links only.']])

# ---- LK_PARAMETER
write(os.path.join(HERE, 'LK_PARAMETER.csv'), ['code', 'label', 'definition', 'source_id'],
      [['listed_maturities', 'Listed maturities',
        'How many maturities of one contract tenor an exchange lists for trading at the same time, counted forward from the current or next delivery period (the qualifier says which). Unit count.', SPEC]])

# ---- INSTRUMENT_INFO
HRS = {'base': 'Delivery 00:00 to 24:00 local time every day; 24 MWh per delivery day (23 or 25 on clock-change days).',
       'peak': 'Delivery 08:00 to 20:00 local time on peak delivery days (Monday to Friday for the GB peak tenors); 12 MWh per delivery day.',
       'tb2': 'Settles on a daily top-to-bottom index (SRC-0228 s1.1.4, 2.2.1.2): the day-ahead average of the two highest-priced 60-minute periods less the average of the two lowest, until GB day-ahead moves to 15-minute periods, then eight highest less eight lowest 15-minute periods; mean of the daily values over the delivery period; 2 MWh per delivery day.'}
COMMON = (' Lot is 1 MW constant output; minimum trade 1 contract or a multiple. Cash settlement the ECC business day after the final settlement price is set for day, weekend, week and month futures; quarter, season and year positions cascade into month futures on the third ECC business day before delivery starts (s2.1, 2.2.3.1). Exchange trading and trade registration run 08:00 to 18:00 CET (EEX web page, SRC-0009). EEX publishes exchange codes per maturity slot (for example FU01 to FU34 for the next 34 base days), so no single contract code is stored.')
LTR = {'base': 'Day: the day the spot auction(s) for the delivery day are held. Weekend: the Friday before delivery starts. Week: the Friday of the delivery week. Month: the day the spot auction(s) for the last delivery day are held. Quarter, season and year: the third exchange day before delivery starts, and not later than the third ECC business day before it. A date that is not an exchange day moves to the previous exchange day.',
       'peak': 'Week: the exchange day before the last peak delivery day of the delivery week. Month: the day the spot auction(s) for the last delivery day are held. Quarter, season and year: the third exchange day before delivery starts, and not later than the third ECC business day before it. A date that is not an exchange day moves to the previous exchange day.',
       'tb2': 'Month: the day the spot auction(s) for the last delivery day are held. Quarter and year: the third exchange day before delivery starts, and not later than the third ECC business day before it. A date that is not an exchange day moves to the previous exchange day.'}
II = []
for m, k in MEC.items():
    II.append(dict(mechanism_id=m, instrument_type='future', exercise_style='not_applicable',
                   load_shape={'base': 'baseload', 'peak': 'peakload', 'tb2': ''}[k],
                   contract_code='', contract_size='1', contract_size_unit='mw', tick_size='0.01',
                   tick_size_unit='gbp_per_mwh', currency='GBP', settlement_type='financial',
                   last_trading_rule=LTR[k], notes=HRS[k] + COMMON, record_status='proposed',
                   last_verified_date='', last_verified_by=''))
write(os.path.join(HERE, 'INSTRUMENT_INFO.csv'), header('INSTRUMENT_INFO'), II)

# ---- MECHANISM_ORG_ROLE (clearing house)
MOR = []
for i, m in enumerate(MEC):
    MOR.append(dict(role_id='MOR-%06d' % (900 + i), mechanism_id=m, sub_market_id='', org_id='ORG-0080', role='clearing_house',
                    platform_code='', valid_from='', valid_to='', source_id=SPEC,
                    notes='EEX power futures are cleared through European Commodity Clearing AG: billing and payment run between Clearing Members and ECC under its Clearing Conditions, which prevail over the specification (s D.1.1, D.1.3). ECC describes itself as central counterparty for EEX Group venues (SRC-0900).',
                    record_status='proposed', last_verified_date='', last_verified_by=''))
write(os.path.join(HERE, 'MECHANISM_ORG_ROLE.csv'), header('MECHANISM_ORG_ROLE'), MOR)

# ---- MECHANISM edits
M = {r['mechanism_id']: r for r in read('MECHANISM')}
write(os.path.join(HERE, 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [[m, 'status_as_of', M[m]['status_as_of'], D] for m in MEC])

# ---- SUB_MARKET: peak Day and Weekend not in the specification
SM = {r['sub_market_id']: r for r in read('SUB_MARKET')}
NOTE = ' Not in the EEX specification list of GB peak tenors (release 0106a s1.1.6.2: Week, Month, Quarter, Season, Year); no peak exchange code in the ISIN table either (R-078).'
dep = []
alt = []
for s in ('SUB-000010', 'SUB-000011'):
    dep.append([s, 'notes', SM[s]['notes'], SM[s]['notes'] + NOTE])
    dep.append([s, 'record_status', SM[s]['record_status'], 'deprecated'])
    alt.append([s, 'notes', SM[s]['notes'], SM[s]['notes'] + NOTE])
write(os.path.join(HERE, 'SUB_MARKET_edits.csv'), ['sub_market_id', 'field', 'old_value', 'new_value'], dep)
write(os.path.join(OPT, 'keep_peak_day_weekend', 'SUB_MARKET_edits.csv'), ['sub_market_id', 'field', 'old_value', 'new_value'], alt)

# ---- PARAMETER_VALUES: listed maturities
PV = []
n = 900
HOR = [  # sub-market, mechanism, qualifier, value, sections, page contradiction (web page value)
 ('SUB-000003', 'MEC-0040', 'next N days', 34, 'next 11 days'),
 ('SUB-000004', 'MEC-0040', 'next N weekends', 5, 'next 2 weekends'),
 ('SUB-000005', 'MEC-0040', 'current plus next N weeks', 4, ''),
 ('SUB-000006', 'MEC-0040', 'current plus next N months', 6, 'current plus next 3 months'),
 ('SUB-000007', 'MEC-0040', 'next N full quarters', 7, '4 quarters'),
 ('SUB-000008', 'MEC-0040', 'next N full seasons', 6, '4 seasons'),
 ('SUB-000009', 'MEC-0040', 'next N full calendar years', 10, '2 years'),
 ('SUB-000012', 'MEC-0047', 'current plus next N weeks', 4, ''),
 ('SUB-000013', 'MEC-0047', 'current plus next N months', 6, ''),
 ('SUB-000014', 'MEC-0047', 'next N full quarters', 7, ''),
 ('SUB-000015', 'MEC-0047', 'next N full seasons', 6, ''),
 ('SUB-000016', 'MEC-0047', 'next N full calendar years', 10, ''),
 ('SUB-000017', 'MEC-0054', 'current plus next N months', 9, ''),
 ('SUB-000018', 'MEC-0054', 'next N full quarters', 11, ''),
 ('SUB-000019', 'MEC-0054', 'next N full calendar years', 10, ''),
]
PARID = {}
for sm, m, q, v, pg in HOR:
    pid = 'PAR-%06d' % n
    n += 1
    PARID[sm] = pid
    note = 'EEX Contract Specifications release 0106a s1.1.8.1 (maximum maturities that can be traded; the Management Board sets the exact number).'
    if m == 'MEC-0054' and sm == 'SUB-000019':
        note += ' Read from the general "other Year Futures" rule; EEX\'s September 2026 webinar (SRC-0229) is noted as giving 6 years for the TB futures, not re-read: to check.'
    if m == 'MEC-0047' and sm == 'SUB-000015':
        note += ' The specification names "EEX GB Power Season Future" without a load shape; applied to peak as well.'
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sm, order_type_id='', parameter='listed_maturities',
                   qualifier=q, technology='', zone='', value=str(v), unit='count', price_base_year='', valid_from='', valid_to='',
                   as_of_date=D, value_status='final', source_id=SPEC, notes=note, record_status='proposed',
                   last_verified_date='', last_verified_by=''))
for m in MEC:
    pid = 'PAR-%06d' % n
    n += 1
    PARID[m] = pid
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id='', order_type_id='', parameter='min_trade_size', qualifier='order book',
                   technology='', zone='', value='1', unit='mw', price_base_year='', valid_from='', valid_to='', as_of_date=D,
                   value_status='final', source_id=SPEC, notes='Minimum lot size 1 contract or a multiple (s1.1.7); one contract is 1 MW constant output. Code min_trade_size added by R-024.',
                   record_status='proposed', last_verified_date='', last_verified_by=''))
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), header('PARAMETER_VALUES'), PV)

# ---- CITATIONS
C = []
cn = [8000]


def cit(table, key, field, src, loc, sup, conf, note):
    C.append(['CIT-%06d' % cn[0], table, key, field, src, loc, sup, conf, note])
    cn[0] += 1


for m, k in MEC.items():
    nm = {'base': 'EEX GB Power Base Day/Weekend/Week/Month/Quarter/Season/Year Futures', 'peak': 'EEX GB Power Peak Week/Month/Quarter/Season/Year Futures', 'tb2': 'EEX GB TB2 Power Month/Quarter/Year Future'}[k]
    cit('mechanism', m, 'name', SPEC, 's1.1.6.2 (p.9)', 'supports', 'high', 'The specification lists the product as "%s".' % nm)
    cit('mechanism', m, 'mechanism_class', SPEC, 's1.1 (p.6): Power Futures with financial fulfilment', 'supports', 'high', 'A standardised exchange-listed futures contract, cleared through ECC: an exchange-traded derivative.')
    cit('mechanism', m, 'category', SPEC, 's1.1 Power (financial and physical)', 'supports', 'medium', 'Power (energy) futures; the category is the database\'s own grouping.')
    cit('mechanism', m, 'jurisdiction', SPEC, 's1.1.2.2 (p.6): Great Britain (EEX GB Power Futures)', 'supports', 'high', 'The market area is Great Britain; the contract is GB-only.')
    cit('mechanism', m, 'commodity', SPEC, 's1.1.1.1 (p.6)', 'supports', 'high', 'The underlying is electricity delivered at a constant 1 MW (active power), settled financially.')
    cit('mechanism', m, 'direction', SPEC, 's1.1.2.2, s2.2.3 (p.6, 37)', 'supports', 'medium', 'Financially fulfilled by cash settlement, so there is no physical delivery direction.')
    cit('mechanism', m, 'status', SPEC, 's1.1.6.2 (p.9), release 0106a of 20 November 2026', 'supports', 'high', 'Still listed as tradable in the current specification release (SRC-0901 shows 0106a as current on 16 December 2026).')
    cit('mechanism', m, 'status_as_of', SPEC, 's1.1.6.2; SRC-0901 page read 2026-12-16', 'supports', 'high', 'Release 0106a, current on 16 December 2026, lists the product.')
    if m == 'MEC-0054':
        cit('mechanism', m, 'status', SPEC, 's1.1.6.2: "EEX GB TB2 Power Month/Quarter/Year Future"', 'context', 'medium',
            'The specification lists the contract but does not report that trading began; the launch milestone MIL-000036 stays planned (EEX notice, SRC-0216).')

I = {'instrument_type': ('s1.1.1.1, 1.1.6.2', 'Futures contracts on power.'),
     'exercise_style': ('s1.1.6.2', 'Futures have no exercise; not_applicable follows the database rule for futures.'),
     'contract_size': ('s1.1.1.1 (constant output of 1 MW) and s1.1.7', 'Lot is a constant 1 MW; minimum trade 1 contract.'),
     'contract_size_unit': ('s1.1.1.1', 'The unit of the lot is MW.'),
     'tick_size': ('s B.2 (GBP denominated products)', 'Minimum price move GBP 0.01 per MWh for EEX GB Power Futures.'),
     'tick_size_unit': ('s B.2', 'Quoted in GBP per MWh.'),
     'currency': ('s B.2', 'GBP denominated; priced to two decimals.'),
     'settlement_type': ('s1.1.2.1, 1.1.2.2, 2.2.3', 'Financial fulfilment only; "no physically fulfilled EEX Power Futures can be traded via the order book". Cash settlement of the difference to the final settlement price.'),
     'last_trading_rule': ('s C.1.1.2 (p.32)', 'Last trading day by tenor; paraphrased.'),
     'notes': ('s1.1.3, 1.1.4, 1.1.7, 2.1, 2.2.1.2, 2.2.3.1', 'Delivery hours, volume per day, cascade and settlement timing; trading hours from the EEX web page.')}
for m, k in MEC.items():
    for f, (loc, note) in I.items():
        if f == 'exercise_style':
            conf = 'medium'
        else:
            conf = 'high'
        cit('instrument_info', m, f, SPEC, loc, 'supports', conf, note)
    if k != 'tb2':
        cit('instrument_info', m, 'load_shape', SPEC, 's1.1.3.1 (base), 1.1.3.2 (peak)', 'supports', 'high',
            {'base': 'Base: 00:00 to 24:00 local time every day.', 'peak': 'Peak: 08:00 to 20:00 local time on peak delivery days (differs from the ICE 07:00 to 19:00 definition in LK_LOAD_SHAPE).'}[k])
    cit('instrument_info', m, 'settlement_type', WEB, 'GB Power Future row: Fulfilment "Cash settlement/ Physical fulfilment"', 'contradicts', 'medium',
        'The web page lists both fulfilments in one generic cell for all EEX power futures; the specification says no physical power future is tradable via the order book, so the specification is followed.')
    cit('instrument_info', m, 'tick_size', WEB, 'GB Power Future row, Tick size GBP 0.01 per MWh', 'supports', 'high', 'Agrees with the specification.')
    cit('instrument_info', m, 'contract_size', WEB, 'GB Power Future row, Delivery rate 1 MW', 'supports', 'high', 'Agrees with the specification.')
    cit('instrument_info', m, 'notes', WEB, 'Power Futures page: Exchange trading and Trade Registration 8:00 am to 6:00 pm (CET)', 'supports', 'medium', 'Trading hours are stated for the page\'s EEX power futures, including the GB row.')

for sm, mm, q, v, pg in HOR:
    pid = PARID[sm]
    cit('parameter_values', pid, 'value', SPEC, 's1.1.8.1 (p.11): ' + q.replace('N', str(v)), 'supports', 'high', 'Maximum maturities that can be traded; EEX\'s Management Board fixes the exact number.')
    if pg:
        cit('parameter_values', pid, 'value', WEB, 'GB Power Future row, Tradable Maturities', 'contradicts', 'medium', 'The web page gives a shorter horizon ("%s"); the dated specification is followed.' % pg)

for m in MEC:
    cit('parameter_values', PARID[m], 'value', SPEC, 's1.1.7 (p.11) Minimum lot size', 'supports', 'high', 'Minimum lot size is one contract or a multiple.')
    cit('mechanism', m, 'status_as_of', 'SRC-0901', 'EEX Rules and Regulations page, read 2026-12-16', 'context', 'medium', 'Shows release 0106a (20 November 2026) as the current specification, so the listing in it is current.')
for s, mm, nm in [('SUB-000003', 'MEC-0040', 'Day'), ('SUB-000004', 'MEC-0040', 'Weekend'), ('SUB-000005', 'MEC-0040', 'Week'), ('SUB-000006', 'MEC-0040', 'Month'),
                  ('SUB-000007', 'MEC-0040', 'Quarter'), ('SUB-000008', 'MEC-0040', 'Season'), ('SUB-000009', 'MEC-0040', 'Year'),
                  ('SUB-000012', 'MEC-0047', 'Week'), ('SUB-000013', 'MEC-0047', 'Month'), ('SUB-000014', 'MEC-0047', 'Quarter'),
                  ('SUB-000015', 'MEC-0047', 'Season'), ('SUB-000016', 'MEC-0047', 'Year'),
                  ('SUB-000017', 'MEC-0054', 'Month'), ('SUB-000018', 'MEC-0054', 'Quarter'), ('SUB-000019', 'MEC-0054', 'Year')]:
    r = SM[s]
    cit('sub_market', s, 'name', SPEC, 's1.1.6.2 (p.9), s1.1.5', 'supports', 'high', 'The %s tenor is listed for this contract.' % nm)
    cit('sub_market', s, 'min_contract_length', SPEC, 's1.1.5 (p.9) delivery periods', 'supports', 'high', 'Delivery period length %s (season = six months, year = calendar year; day and week as stated).' % r['min_contract_length'])
    cit('sub_market', s, 'max_contract_length', SPEC, 's1.1.5 (p.9) delivery periods', 'supports', 'high', 'Same as the minimum: a fixed-length delivery period.')
    cit('sub_market', s, 'status', SPEC, 's1.1.6.2 (p.9), release 0106a', 'supports', 'high', 'Listed as tradable in the current release.')
for s in ('SUB-000010', 'SUB-000011'):
    cit('sub_market', s, '*', SPEC, 's1.1.6.2 (p.9): "EEX GB Power Peak Week/Month/Quarter/Season/Year Futures"', 'contradicts', 'high',
        'The specification lists no peak day or weekend tenor for GB; the row came from the legacy dataset.')

for i, m in enumerate(MEC):
    rid = 'MOR-%06d' % (900 + i)
    cit('mechanism_org_role', rid, 'org_id', SPEC, 's D.1.1 (p.36): Clearing Members settle with ECC AG under the Clearing Conditions', 'supports', 'high', 'ECC AG is the clearing house for the contract.')
    cit('mechanism_org_role', rid, 'role', SRC := 'SRC-0900', 'Company page: ECC acts as central counterparty for EEX Group venues', 'supports', 'high', 'ECC\'s own description of its central-counterparty role.')
cit('organisations', 'ORG-0080', 'name', 'SRC-0900', 'Company page heading', 'supports', 'high', 'European Commodity Clearing AG (ECC).')
cit('organisations', 'ORG-0080', 'org_type', 'SRC-0900', 'Company page: operates a clearing house', 'supports', 'high', 'A clearing house.')
cit('sources', 'SRC-0228', 'reuse_terms', SPEC, 'Cover page: "Public"', 'context', 'low', 'The classification label is not a licence.')
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), C)

# ---- optional: TB2 load shape, and venue-neutral load-shape definitions
LK = read('LK_LOAD_SHAPE')
write(os.path.join(OPT, 'tb2_load_shape', 'LK_LOAD_SHAPE.csv'), header('LK_LOAD_SHAPE'),
      [['not_applicable', 'Not applicable', 'The contract settles on an index or spread (for example a daily top-to-bottom price spread) rather than on delivery of a flat or peak profile.', SPEC]])
write(os.path.join(OPT, 'tb2_load_shape', 'INSTRUMENT_INFO_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], [['MEC-0054', 'load_shape', '', 'not_applicable']])
write(os.path.join(OPT, 'tb2_load_shape', 'CITATIONS.csv'), header('CITATIONS'),
      [['CIT-008480', 'instrument_info', 'MEC-0054', 'load_shape', SPEC, 's1.1.4, 2.2.1.2', 'supports', 'medium', 'The contract settles on a daily top-to-bottom spread index, not a base or peak profile.']])
d = {r['code']: r for r in LK}
write(os.path.join(OPT, 'venue_neutral_load_shapes', 'LK_LOAD_SHAPE_edits.csv'), ['code', 'field', 'old_value', 'new_value'],
      [['baseload', 'definition', d['baseload']['definition'], 'Delivery at the same rate in every hour of the delivery period. The hours of the delivery day are set by the venue: for the ICE UK contracts every day from 23:00 to 22:59 UK local time; for the EEX GB power futures 00:00 to 24:00 local time.'],
       ['peakload', 'definition', d['peakload']['definition'], 'Delivery at the same rate in each peak hour of the delivery period, on the days the venue defines as peak. The hours are set by the venue: for the ICE UK peak contracts 07:00 to 19:00 UK local time, Monday to Friday; for the EEX GB power futures 08:00 to 20:00 local time on peak delivery days (Monday to Friday).']])
