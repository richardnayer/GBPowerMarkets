"""Build the R-070 drafts (DSO details for SP Energy Networks, MEC-0089..0092) in apply_research.py format.

Writes research/drafts/R-070/ and research/drafts/R-070/optional/. Reads CSV/ only for headers; never writes to CSV/.
Run:  python research/drafts/R-070/build_r070.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'
ST = 'SRC-0013'   # SPEN April 2026 Procurement Statement (PDF pages = spreads of the 21-page PDF)
PD = 'SRC-0026'


def header(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(hdr)])
    print('wrote', os.path.relpath(path, ROOT), len(rows))


CITS = []
_n = [5000]


def cite(t, k, f, s, loc, note, support='supports', conf='high', store=None):
    store = CITS if store is None else store
    cid = 'CIT-%06d' % _n[0]
    _n[0] += 1
    store.append(dict(citation_id=cid, table_name=t, record_key=k, field_name=f, source_id=s, locator=loc,
                      support=support, confidence=conf, quote_or_note=note))


FAM = ['MEC-0089', 'MEC-0091', 'MEC-0092']
SEC = {'MEC-0089': 'Operational Utilisation (OU)', 'MEC-0091': 'Operational Utilisation + Scheduled Availability',
       'MEC-0092': 'Scheduled Utilisation (SU)'}

# ------------------------------------------------------------------ MECHANISM edits
MECH_EDITS = [('MEC-0091', 'status_as_of', '', TODAY), ('MEC-0092', 'status_as_of', '', TODAY)]
cite('mechanism', 'MEC-0091', 'status', ST, 'PDF p.7 (section 2.6.1 and 2.6.2 tables)',
     'Operational Utilisation + Scheduled Availability is one of the two product types SPEN lists for 2026/27 (100 MW at 6 locations in SP Manweb).')
cite('mechanism', 'MEC-0092', 'status', ST, 'PDF p.7 (section 2.6.1 and 2.6.2 tables)',
     'Scheduled Utilisation is one of the two product types SPEN lists for 2026/27 (149 MW at 42 locations in SP Distribution, 223 MW at 40 locations in SP Manweb).')
cite('mechanism', 'MEC-0089', 'status', ST, 'PDF p.7-8 and p.11',
     'Operational Utilisation on its own is not in the 2026/27 product list (only SU and OU + Scheduled Availability). It is defined (p.8) and used where regulatory funding allows no availability payment, and operational flexibility is bought bilaterally (p.11), but the statement names no OU product or volume. `live` is therefore not confirmed and status_as_of is not set (proposal Q2).',
     support='context', conf='low')
for m in ('MEC-0089', 'MEC-0091', 'MEC-0092'):
    cite('mechanism', m, 'direction', ST, 'PDF p.4 and p.7-8',
         'The statement gives no direction for its products (it mentions Demand Turn-Up only for a planned B6 day-ahead service, p.4 and p.19). `both` is unsourced and is left as it is.',
         support='context', conf='low')

# ------------------------------------------------------------------ SUB_MARKET edits
SUB_EDITS = [
    ('SUB-000045', 'name', 'Scheduled Utilisation (SU)', 'Scheduled Utilisation (SU), month ahead'),
    ('SUB-000045', 'procurement_frequency', '', 'monthly'),
    ('SUB-000045', 'min_contract_length', '', 'P1M'),
    ('SUB-000045', 'status_as_of', '', TODAY),
    ('SUB-000045', 'notes', '', 'Monthly tender cycle since June 2024 (SRC-0013 PDF p.10): requirements published on the 1st, trade window opens on the 15th, trades accepted or rejected on the 22nd, award letter on the 30th-31st, dispatch scheduled from the 1st of the following month. Service windows are one calendar month; bids must cover whole windows, though a tender may run for more than one (PDF p.8, p.12). The statement also lists SU as procured day ahead (PDF p.7) but describes no day-ahead process and says day ahead is still being reviewed (PDF p.10), so no day-ahead sub-market is added.'),
    ('SUB-000046', 'notes', '', 'Existing band month_to_year comes from an older tender name. The April 2026 statement describes only one-month service windows (SRC-0013 PDF p.8) and says SPEN has moved away from the earlier 18-month to 5-year windows; it does not say whether SU still has contracts longer than a month. Contracts from the older long-term tenders (last held autumn 2023) still run to 2027/28 (PDF p.7), but the products they cover are not named.'),
    ('SUB-000044', 'notes', '', 'Existing band le_day and the day-ahead name come from an older tender name. The April 2026 statement lists the product as procured "day ahead, weekly and month ahead" (SRC-0013 PDF p.7) but describes only the monthly cycle with one-month service windows (PDF p.8, p.10); no day-ahead or weekly process is described.'),
    ('SUB-000042', 'notes', '', 'Existing band week_to_month comes from an older tender name; not supported by the April 2026 statement, which does not list OU as a product (SRC-0013 PDF p.7) and gives no response time.'),
    ('SUB-000043', 'notes', '', 'Existing band day_to_week comes from an older tender name; not supported by the April 2026 statement, which does not list OU as a product (SRC-0013 PDF p.7) and gives no response time.'),
]
cite('sub_market', 'SUB-000045', 'name', ST, 'PDF p.7', 'Scheduled Utilisation is procured month ahead (and day ahead) in monthly tender cycles from April 2026.')
cite('sub_market', 'SUB-000045', 'procurement_frequency', ST, 'PDF p.10 (section 3.3.1)', 'Month-ahead tender runs every month: requirements on the 1st, trade window from the 15th, acceptance on the 22nd.')
cite('sub_market', 'SUB-000045', 'min_contract_length', ST, 'PDF p.8 (section 2.6.4) and p.12 (section 3.7)',
     'Service windows are one month long and bids must be for whole service windows, so the shortest contract is one month. A tender may span more than one window, so no maximum is stored.', conf='medium')
cite('sub_market', 'SUB-000045', 'contract_length_band', ST, 'PDF p.8 (section 2.6.4)',
     'A one-month service window sits in the existing band week_to_month (more than a week, up to a month); band left as it is.', conf='medium')
cite('sub_market', 'SUB-000045', 'status_as_of', ST, 'PDF p.7 and p.10', 'The April 2026 statement describes SU monthly tenders for 2026/27.')
cite('sub_market', 'SUB-000045', 'notes', ST, 'PDF p.7, p.8, p.10, p.12', 'Monthly cycle dates, one-month service windows, whole-window bids, and day ahead listed but not described.')
cite('sub_market', 'SUB-000046', 'contract_length_band', ST, 'PDF p.7-8',
     'The statement does not support a longer-than-one-month SU contract for 2026/27; it describes one-month service windows and the retirement of long-term windows. Band not changed (proposal Q5).', support='contradicts', conf='low')
cite('sub_market', 'SUB-000046', 'notes', ST, 'PDF p.7-8', 'Legacy long-term tenders: last held autumn 2023; contracts run to 2027/28; products not named.')
cite('sub_market', 'SUB-000044', 'contract_length_band', ST, 'PDF p.7-8, p.10',
     'Product listed as procured day ahead, weekly and month ahead, but only the monthly cycle with one-month windows is described, so a one-day band is unsupported (proposal Q5).', support='contradicts', conf='low')
cite('sub_market', 'SUB-000044', 'notes', ST, 'PDF p.7-8, p.10', 'Day-ahead and weekly procurement are named but not described.')
for sid in ('SUB-000042', 'SUB-000043'):
    cite('sub_market', sid, 'contract_length_band', ST, 'PDF p.7',
         'OU alone is not in the 2026/27 product list, so this band has no support in the statement (proposal Q5).', support='context', conf='low')
    cite('sub_market', sid, 'notes', ST, 'PDF p.7', 'OU not in the 2026/27 list; no response time stated.', support='context', conf='low')

# ------------------------------------------------------------------ MARKET_INFO edits
MI_EDITS = []
PRICING = ('SPEN asks providers for their best price and pays as bid; it sets no fixed prices for any service, and calculates a ceiling price per constrained location (SRC-0013 PDF p.8).')
for m in FAM:
    MI_EDITS.append((m, 'market_structure', '', 'single_buyer'))
    MI_EDITS.append((m, 'pricing_rule', '', 'pay_as_bid'))
    cite('market_info', m, 'market_structure', ST, 'PDF p.8-9 and p.12',
         'SPEN (SP Distribution and SP Manweb) is the only buyer: it runs the tenders on ElectronConnect, assesses bids and awards contracts.', conf='medium')
    cite('market_info', m, 'pricing_rule', ST, 'PDF p.8 (section 2.6.3) and p.12 (section 3.7)',
         'SPEN requests best price and pays as bid; it does not set fixed prices for any service.' + ('' if m != 'MEC-0089' else ' The statement says this for all services, not only the two listed products.'),
         conf='high' if m != 'MEC-0089' else 'medium')
MONTHLY = ('Monthly tender cycle (SRC-0013 PDF p.10): requirements published on the 1st, trade window opens on the 15th, trades accepted or rejected on the 22nd, award letter on the 30th-31st, dispatch scheduled from the 1st of the following month, settlement within 30 days of dispatch. The close of the trade window is not stated, so no gate closure is stored (R-131). Service windows are one calendar month; bids must be for whole windows and may be split into volumes at different prices (PDF p.8, p.12). Bids and results go through ElectronConnect (PDF p.12). ')
MI_EDITS.append(('MEC-0092', 'notes', '', MONTHLY + 'The product table also names day ahead for SU (PDF p.7) but no day-ahead process is described and SPEN is still reviewing whether day ahead would suit providers (PDF p.10). 2026/27 requirement: 149 MW (42 locations) in SP Distribution and 223 MW (40 locations) in SP Manweb.'))
MI_EDITS.append(('MEC-0091', 'notes', '', MONTHLY + 'The product table names day ahead, weekly and month ahead for this product (PDF p.7) but only the monthly process is described. Availability is fixed when the contract is agreed and cannot be changed (PDF p.8). 2026/27 requirement: 100 MW (6 locations) in SP Manweb and none in SP Distribution.'))
MI_EDITS.append(('MEC-0089', 'notes', '', 'Operational Utilisation alone is not in SPEN\'s 2026/27 product list (SRC-0013 PDF p.7). SPEN defines it as agreed nearer to real time and dispatched against measured network conditions, used where funding allows no availability payment, for example customer interruptions (PDF p.8). SPEN does not state a response time, so the 15-minute variant name follows the FMR-PD definition. Operational flexibility for planned outages is bought bilaterally and dispatched by the SPEN control centre (PDF p.11); the statement does not say which product it uses. Monthly tender timings are as for SU (see MEC-0092).'))
for m in FAM:
    cite('market_info', m, 'notes', ST, 'PDF p.7, p.8, p.10, p.11, p.12', 'Monthly cycle, whole-window bids, split price/volume offers, day-ahead status, requirement MW.', conf='high' if m != 'MEC-0089' else 'medium')

# ------------------------------------------------------------------ TECHNICAL edits
TE_EDITS = []
for m in FAM:
    TE_EDITS.append((m, 'min_capacity_mw', '', '0'))
    cite('technical', m, 'min_capacity_mw', ST, 'PDF p.4 (section 1.2)',
         'The month-ahead design (June 2024) cut the minimum threshold from 0.5 MW to 0 MW so small generators and aggregators can take part. Stored as 0.', conf='medium')
for m in ('MEC-0089', 'MEC-0091'):
    TE_EDITS.append((m, 'dispatcher', '', 'operator'))
    TE_EDITS.append((m, 'dispatch_method', '', 'operator_instruction'))
    cite('technical', m, 'dispatcher', ST, 'PDF p.8 (section 2.6.2)', 'Assets are dispatched by the network operator for the level of service needed, based on measured network data.', conf='medium')
    cite('technical', m, 'dispatch_method', ST, 'PDF p.8-9 (sections 2.6.2, 2.7)', 'Utilisation is called by the operator against network conditions; ElectronConnect carries scheduling, dispatch and settlement. How instructions are sent is not detailed.', conf='medium')
TE_EDITS.append(('MEC-0092', 'notes', '', 'Delivery time is pre-agreed with the provider, so dispatcher and dispatch_method are left blank (SRC-0013 PDF p.8). Dispatch is scheduled on trade acceptance for the following month (PDF p.10). min_capacity_mw 0 records that SPEN sets no minimum threshold in the month-ahead market (PDF p.4).'))
TE_EDITS.append(('MEC-0091', 'notes', '', 'Procures ahead of time the ability to deliver an agreed change following a network abnormality; availability is set at procurement; the operator dispatches against measured network need and pays utilisation only for what it uses (SRC-0013 PDF p.8). No response time is stated, so the FMR-PD SA OU-DA mapping rests on day-ahead timing only. min_capacity_mw 0 records that SPEN sets no minimum threshold in the month-ahead market (PDF p.4).'))
TE_EDITS.append(('MEC-0089', 'notes', '', 'No response time is stated by SPEN; max_time_to_full_delivery_s 900 follows the FMR-PD OU-15 definition (SRC-0026). Dispatch against measured network conditions (SRC-0013 PDF p.8). min_capacity_mw 0 records that SPEN sets no minimum threshold in the month-ahead market (PDF p.4).'))
for m in FAM:
    cite('technical', m, 'notes', ST, 'PDF p.4, p.8, p.10', 'Delivery and dispatch wording and the 0 MW threshold.', conf='high' if m != 'MEC-0089' else 'medium')

# ------------------------------------------------------------------ ELIGIBILITY
EL = []
_e = [400]
for m in FAM:
    cond = ('Assets must be operational (assets in development can be registered and qualify once in commercial operation), prequalified on the Dynamic Purchasing System and under a signed Flexibility Services Agreement (SRC-0013 PDF p.10-11). No minimum capacity (PDF p.4).')
    for ptype, note in (('generation', 'The 0 MW threshold was introduced so smaller generators and aggregators can participate; StormFlex works with generation assets (PDF p.4, p.19).'),
                        ('demand', 'SPEN targets industrial and commercial customers and local authorities, and works with demand assets in StormFlex and Demand Turn-Up trials (PDF p.4, p.14, p.19).')):
        eid = 'ELG-%06d' % _e[0]
        _e[0] += 1
        EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role='provider', applies='yes',
                       conditions=cond, notes='', record_status='proposed'))
        cite('eligibility', eid, 'applies', ST, 'PDF p.4, p.10-11, p.14, p.19', note, conf='medium')

# ------------------------------------------------------------------ PARAMETER_VALUES
PV = []
_p = [400]


def pv(m, sub, qual, value, note):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sub, parameter='target_capacity', qualifier=qual, value=value,
                   unit='mw', valid_from='2026-04-01', valid_to='2027-03-31', as_of_date='2026-04-01', value_status='forecast',
                   source_id=ST, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', ST, 'PDF p.7 (section 2.6.1 table)', note)


NOTE_T = 'SPEN says tender requirements are updated on its Open Data Portal, which takes precedence (PDF p.7, p.20).'
pv('MEC-0092', 'SUB-000045', 'SP Distribution, 42 locations; 2026/27 requirement for the month-ahead tenders', '149',
   'Scheduled Utilisation requirement for the SP Distribution area, 149 MW at 42 locations. ' + NOTE_T)
pv('MEC-0092', 'SUB-000045', 'SP Manweb, 40 locations; 2026/27 requirement for the month-ahead tenders', '223',
   'Scheduled Utilisation requirement for the SP Manweb area, 223 MW at 40 locations. ' + NOTE_T)
pv('MEC-0091', '', 'SP Manweb, 6 locations; 2026/27 requirement for the month-ahead tenders', '100',
   'Operational Utilisation + Scheduled Availability requirement for the SP Manweb area, 100 MW at 6 locations; SP Distribution shows a dash (none). ' + NOTE_T)

# ------------------------------------------------------------------ MILESTONES
MS = []
cite('milestone', 'MIL-000180', '*', ST, 'PDF p.4 (section 1.2) and p.10 (section 3.1)',
     'The month-ahead market was launched in June 2024 and SPEN has operated month-ahead tenders since then (first day of the month stored). The statement does not say which products were in the first monthly round.', conf='medium')
MS.append(dict(milestone_id='MIL-000180', mechanism_id='MEC-0092', sub_market_id='SUB-000045', milestone_type='launched',
               milestone_date='2024-06-01', date_precision='month', date_status='actual', source_id=ST,
               notes='SPEN month-ahead tendering model launched June 2024; SU is a month-ahead product in 2026/27 but whether it was in the first round is not stated.',
               record_status='proposed'))

# ------------------------------------------------------------------ ROLES (confirmations only)
for rid, what in (('MOR-000178', 'ElectronConnect as market platform from April 2026'), ('MOR-000179', 'ElectronConnect as dispatch platform (scheduling, dispatch and settlement)'),
                  ('MOR-000184', 'ElectronConnect as market platform from April 2026'), ('MOR-000185', 'ElectronConnect as dispatch platform'),
                  ('MOR-000187', 'ElectronConnect as market platform from April 2026'), ('MOR-000188', 'ElectronConnect as dispatch platform')):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.9-10 and p.12 (sections 2.7, 3.2, 3.6)', 'April 2026 statement confirms: ' + what + '; the Piclo contract ended at the end of Q1 2026. No change.')
for rid in ('MOR-000177', 'MOR-000183', 'MOR-000186'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.3-4', 'SP Energy Networks, for SP Distribution and SP Manweb, runs the flexibility procurement. No change.')

# ------------------------------------------------------------------ write main drafts
def mk(table, rows):
    write(os.path.join(HERE, table + '.csv'), header(table), rows)


def mke(name, keyname, rows):
    write(os.path.join(HERE, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


mk('CITATIONS', CITS)
mk('ELIGIBILITY', EL)
mk('PARAMETER_VALUES', PV)
mk('MILESTONE', MS)
mke('MECHANISM', 'mechanism_id', MECH_EDITS)
mke('SUB_MARKET', 'sub_market_id', SUB_EDITS)
mke('MARKET_INFO', 'mechanism_id', MI_EDITS)
mke('TECHNICAL', 'mechanism_id', TE_EDITS)
print('CIT last', CITS[-1]['citation_id'], 'ELG', _e[0] - 1, 'PAR', _p[0] - 1)

# ------------------------------------------------------------------ optional/
_n[0] = 5450
OPTCITS = {}


def opt(name, files, cits):
    os.makedirs(os.path.join(OPT, name), exist_ok=True)
    for fn, (hdr, rows) in files.items():
        write(os.path.join(OPT, name, fn + '.csv'), hdr, rows)
    write(os.path.join(OPT, name, 'CITATIONS.csv'), header('CITATIONS'), cits)


EH = ['sub_market_id', 'field', 'old_value', 'new_value']
c1 = []
cite('sub_market', 'SUB-000046', 'status', ST, 'PDF p.8 (section 2.6.4) and p.10 (section 3.1)',
     'SPEN replaced its long-term tenders (5-year to 18-month windows) with month-ahead tenders in June 2024. The sub-market is still delivering under legacy contracts, and the statement does not say these were SU contracts, so `closed` (no new procurement) is medium confidence.', conf='medium', store=c1)
opt('su_longterm_closed', {'SUB_MARKET_edits': (EH, [('SUB-000046', 'status', 'live', 'closed'), ('SUB-000046', 'status_as_of', '', TODAY)])}, c1)

c2 = []
for sid, band in (('SUB-000042', 'week_to_month'), ('SUB-000043', 'day_to_week'), ('SUB-000044', 'le_day'), ('SUB-000046', 'month_to_year')):
    cite('sub_market', sid, 'contract_length_band', ST, 'PDF p.7-8',
         'Unsupported band removed under the standing preference to store only what a primary source supports; the old value came from an older tender name.', support='context', conf='low', store=c2)
opt('blank_unsupported_bands', {'SUB_MARKET_edits': (EH, [('SUB-000042', 'contract_length_band', 'week_to_month', ''), ('SUB-000043', 'contract_length_band', 'day_to_week', ''),
                                                          ('SUB-000044', 'contract_length_band', 'le_day', ''), ('SUB-000046', 'contract_length_band', 'month_to_year', '')])}, c2)

c3 = []
b6 = dict(sub_market_id='SUB-000300', mechanism_id='MEC-0092', sub_market_type='dso_sub_market',
          name='B6 boundary day-ahead Demand Turn Up (planned)', direction='down', status='planned', status_as_of=TODAY,
          notes='SPEN plans a day-ahead Demand Turn-Up service around the B6 boundary (Scotland to England), with procurement zones and day-ahead tenders, to complement NESO Local Constraint Management; a February 2026 trial was successful and rollout is planned for 2026/27 (SRC-0013 PDF p.4, p.19). The statement does not name the product variant; placing it under SU is a stop-gap until a family row exists (R-152). Direction `down` follows this database convention that Demand Turn Up is the down direction.',
          record_status='proposed')
for f, loc, note in (('*', 'PDF p.4 (section 1.2) and p.19 (section 6.1.2)', 'Planned day-ahead DTU product for the B6 boundary: procurement zones, day-ahead tenders, trial in February 2026, rollout in the 2026/27 regulatory period.'),
                     ('direction', 'PDF p.19 (section 6.1.2)', 'Demand Turn-Up service, which this database records as the down direction.'),
                     ('status', 'PDF p.19 (section 6.1.2)', 'Described as to launch "in the new year" after a successful trial; not yet live when the statement was written.')):
    cite('sub_market', 'SUB-000300', f, ST, loc, note, conf='high' if f != 'direction' else 'medium', store=c3)
opt('b6_dtu_sub_market', {'SUB_MARKET': (header('SUB_MARKET'), [b6])}, c3)
print('opt CIT last', _n[0] - 1)
