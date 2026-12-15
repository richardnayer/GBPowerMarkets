"""Build the R-076 drafts (cite and verify the NESO constraint, voltage, stability, restoration, BM, trading and DFS rows,
MEC-0019..0028).

Writes the drafts in research/drafts/R-076/ (apply_research.py format) and research/drafts/R-076/optional/.
Reads CSV/ only to take headers and old values; never writes to CSV/.
Run:  python research/drafts/R-076/build_r076.py
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)


def read(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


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


NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in '
              'site content; copies for own use only. Facts and links only; definitions are paraphrased.')
TODAY = '2026-12-14'
D = 'https://www.neso.energy/document/%s/download'
IDS = ['MEC-%04d' % i for i in range(19, 29)]
MECH = {r['mechanism_id']: r for r in read('MECHANISM')}

# ---------------------------------------------------------------- SOURCES
S = {}


def src(sid, title, url, doc_type, ver, notes, pub='ORG-0001', terms=NESO_TERMS):
    S[sid] = dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=doc_type,
                  version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=terms)


src('SRC-0302', 'Local Constraint Market (LCM) Service Terms, version 2.0 (effective 4 October 2024)', D % 277791,
    'service_terms', '2024-10-04 (v2.0, published 2024-11-25)',
    'PDF p.4: LCM is delivered as Generation Turn Down or Demand Turn Up; eligible assets must not be BM Units. PDF p.5: '
    'LCM Declaration by 17:00 day-ahead (Service Window 1) or 09:00 within day (Service Window 2), with a Service '
    'Utilisation Fee per Settlement Period. PDF p.6: Service Instruction by 21:00 on the day before Window 1 or 13:00 on '
    'the day of Window 2; Instructed Service Period not shorter than 30 minutes. PDF p.7: Service Payment = delivered '
    'volume x utilisation fee (GBP/MWh); no availability payment.')
src('SRC-0303', 'Local Constraint Market Guidance Document, version 1.0 (effective 23 January 2025)', D % 352126,
    'other', '2025-01-23 (v1.0)',
    'Guidance that sits with the Service Terms. PDF p.2: LCM is an option additional to the BM for thermal constraints, '
    'for non-BM assets north of the B6 boundary; assets sized at 1 kW or more, bids within one GSP area; delivered as '
    'generation export curtailment or demand increase; via PicloFlex. PDF p.3: assets must not be BM Units. PDF p.6: '
    'pay-as-bid, settled on a utilisation fee based on delivered volume. PDF p.8 (the 5 March 2025 update): procurement '
    'approach changed, and LCM offers are compared with BM prices.')
src('SRC-0304', 'Local Constraint Market Glossary of Terms and Rules of Interpretation', D % 277801, 'service_terms',
    '2026-12-14 (undated document, read)',
    'PDF p.13: Service Window 1 is 07:00 to 06:59 on a Day; Service Window 2 is 19:00 to 06:59 on a Day; the platform is '
    'PicloFlex, run by Open Utility Limited.')
src('SRC-0305', 'Demand Flexibility Service (DFS) Procurement Rules, version 5.0 (effective 18 May 2026)', D % 379391,
    'rulebook', '2026-05-18 (v5.0)',
    'PDF p.3: DFS Unit Registered Unit Capacity 0.1 to 100 MW unless NESO specifies otherwise. PDF p.4: a DFS Unit holds '
    'only Unit Meter Points in the same DFS Zone. PDF p.5-6: Unit Meter Points may be Domestic, Industrial and Commercial '
    'or Generation Asset consumer types; they must not form part of a BM Unit except a Supplier Base BM Unit. PDF p.11: a '
    'Service Requirement states Upwards or Downwards Flexibility and a DFS Submission Time. PDF p.12: Utilisation Price in '
    'GBP/MWh, one submission per Settlement Period. PDF p.14: submissions ranked by price, lowest first.')
src('SRC-0306', 'Demand Flexibility Service (DFS) Service Terms, version 4.0 (effective 9 April 2026)', D % 379396,
    'service_terms', '2026-04-09 (v4.0, published 2026-03-25)',
    'PDF p.4: a DFS Acceptance binds the provider to deliver and NESO to pay. PDF p.4-5: Downwards and Upwards Flexibility '
    'defined by the change against the DFS Operational Baseline. PDF p.14 (Schedule 1): utilisation payment per '
    'acceptance from the Utilisation Price in the DFS Bid (GBP/MWh) and the offered volume.')
src('SRC-0307', 'Demand Flexibility Service Participation Guidance Document, V.19 (1 December 2026)', D % 346011,
    'other', '2026-12-01 (v19)',
    'Guidance that defers to the Procurement Rules and Service Terms. PDF p.6: DFS began in winter 2022/23; from 27 '
    'November 2024 an in-merit margin tool; now bi-directional. PDF p.7: Positive Margin (demand turn down) and Negative '
    'Margin (demand turn up); procurement any time of day up to 24 hours ahead. PDF p.8: Great Britain divided into 12 '
    'zones. PDF p.9: DFS Unit threshold 0.1 MW, aggregated within a zone.')
src('SRC-0308', 'Demand-Side Flexibility: Routes to NESO markets review, Q3 2026 (NESO, September 2026)',
    'https://www.neso.energy/q3-2026-demand-side-flexibility-route-market-quarterly-update', 'other',
    '2026-09-28 (file date)',
    'Slide deck (the URL serves a PDF). PDF p.5: from 7 October 2026 NESO will begin procuring selected Scottish '
    'constraint management actions through DFS, the first phase of a move from the LCM; NESO will no longer procure '
    'constraint management actions through the LCM; further constraints to follow in a phased rollout. PDF p.7: Demand '
    'for Constraints is expected to go live from 2028. PDF p.28: LCM leaves the reporting from the Q4 2026 update. '
    'Written before 7 October, so still in the future tense.')
src('SRC-0309', 'Demand for Constraints: Progress to Implementation webinar slides (20 October 2026)', D % 388931,
    'other', '2026-10-20',
    'Slides of the Constraints Collaboration Project webinar. PDF p.7: Demand for Constraints is a contract for '
    'additional flexible final demand in Scottish constrained areas (boundaries B2, B4, B5, B6), to increase consumption '
    'during thermal constraints; availability payment plus utilisation payment in the BM; tender from 2026 for delivery '
    '2028 to 2037. PDF p.15: all units BM registered and dispatched via Bid-Offer Acceptances. The technical-parameter '
    'table on p.15 lost its column layout in text extraction and is not used.')
src('SRC-0310', 'Mid-Term (Y-1) Stability Market, Instructions to Tenderers (ITT stage), Round 3, 2027-2028/29 (ITT V1, 26 November 2026)',
    D % 390696, 'other', '2026-11-26 (ITT V1)',
    'PDF p.8: round 3 seeks about 15 GVA.s of inertia for 1 October 2027 to 30 September 2028 (option to 2029); solutions '
    'transmission connected or 132 kV embedded. PDF p.9: technology agnostic; at least 90 percent availability; paid on '
    'a pay-as-bid basis; grid-forming synchronous (GBGF-S) units get an availability fee per settlement period plus a '
    'utilisation payment, grid-forming inertia (GBGF-I) units a single availability fee.')
src('SRC-0311', 'Long-term 2029 Stability, Voltage and Restoration tender, Instructions to Tenderers (ITT stage)',
    D % 365156, 'other', '2025 (ITT pack, version V5 text)',
    'PDF p.6: seeks stability, voltage and restoration services from 1 April 2029, initial contract duration to 31 March '
    '2040 (V5 extension). PDF p.8: solutions must connect directly to the transmission system. PDF p.9: availability '
    'requirements 90 percent (stability, voltage) and 80 percent (restoration); paid an availability fee per settlement '
    'period; no payment for utilisation.')
src('SRC-0312', 'Gate Closure (Elexon BSC glossary)', 'https://www.elexon.co.uk/glossary/gate-closure/', 'webpage',
    '2026-12-14 (page read)',
    'Elexon glossary: each half hour is a Settlement Period; Gate Closure is one hour before the start of the Settlement '
    'Period (BSC definition); after it NESO uses the Balancing Mechanism.', pub='ORG-0003',
    terms='Elexon site terms not checked in this run (R-019).')
src('SRC-0313', 'Interconnector trading restrictions for NESO (market notice, 14 May 2026)',
    'https://api.neso.energy/dataset/fdcb1853-4279-4fc9-acb2-d603965eab12/resource/74b56acb-e1ea-4c40-9f8a-2f4226630b2a/download/neso-trade-restriction-market-notice-14may26.pdf',
    'other', '2026-05-14',
    'One-page notice, linked from the NESO Trading page. A limit applies from 20 May 2026 to within-day trading in the '
    'opposite direction to the day-ahead schedule: 1,500 MW in total across the continental interconnectors in any hour, '
    'at most 300 MW on any one. A short-term measure until the end of 2026.')

# ---------------------------------------------------------------- CITATIONS
existing_cits = read('CITATIONS')
next_cit = max(int(r['citation_id'].split('-')[1]) for r in existing_cits) + 1
assert next_cit == 2051, next_cit
CITS = []
existing_supports = {(r['table_name'], r['record_key'], r['field_name']) for r in existing_cits if r['support'] == 'supports'}


def cite(t, k, f, s, loc, note, support='supports', conf='high', force=False):
    global next_cit
    if not force and support == 'supports' and (t, k, f) in existing_supports and t == 'mechanism':
        return
    CITS.append(dict(citation_id='CIT-%06d' % next_cit, table_name=t, record_key=k, field_name=f, source_id=s,
                     locator=loc, support=support, confidence=conf, quote_or_note=note))
    next_cit += 1


# ---------------------------------------------------------------- LK additions
LK_UNIT = [dict(code='gbp_per_settlement_period', label='GBP per settlement period',
                definition='Pounds sterling per settlement period (half hour) for being available, as a fixed fee '
                           'per unit and not scaled by MW.', source_id='SRC-0172')]
LK_AGG = [dict(code='dfs_zone', label='Within one DFS zone',
               definition='Assets can be combined into one unit only if all are in the same zone. NESO divides Great '
                          'Britain into 12 zones for the Demand Flexibility Service, matching the most heavily loaded '
                          'transmission boundaries.', source_id='SRC-0305')]
LK_PAR = [dict(code='max_interconnector_reversal_total',
               label='Maximum within-day reversal trading, all continental interconnectors',
               definition='The most NESO may trade within day, in any hour, across all continental interconnectors in '
                          'the opposite direction to the day-ahead schedule.', source_id='SRC-0313'),
          dict(code='max_interconnector_reversal_per_link',
               label='Maximum within-day reversal trading, one interconnector',
               definition='The most NESO may trade within day, in any hour, on any one continental interconnector in '
                          'the opposite direction to the day-ahead schedule.', source_id='SRC-0313')]

# ================================================================ MECHANISM level citations and edits
MECH_EDITS = []   # (mechanism_id, field, old, new)


def edit(k, f, new):
    MECH_EDITS.append((k, f, MECH[k][f], new))


# ---- MEC-0019 LCM
k = 'MEC-0019'
cite('mechanism', k, 'name', 'SRC-0303', 'PDF p.2 (Overview)', 'NESO names the service the Local Constraint Market (LCM).')
cite('mechanism', k, 'acronym', 'SRC-0303', 'PDF p.2 (Overview)', 'The guidance uses LCM.')
cite('mechanism', k, 'mechanism_class', 'SRC-0303', 'PDF p.2 (Overview)', 'NESO buys LCM as an option additional to the BM; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0303', 'PDF p.2 (Overview)', 'LCM manages thermal constraints.')
cite('mechanism', k, 'jurisdiction', 'SRC-0303', 'PDF p.2 (north of the B6 boundary)', 'The service is for assets north of the B6 boundary in Scotland, run by the GB system operator.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0302', 'PDF p.4-5 (Generation Turn Down, Demand Turn Up, volumes in MW and MWh)', 'LCM delivers active power (export curtailment or demand increase).')
cite('mechanism', k, 'status', 'SRC-0036', 'Timeline (extension to January 2027)', 'The page reports LCM in service, extended with Piclo to January 2027 (17 July 2025); the replacement by DFS from 7 October 2026 is still in the future tense on the page read 2026-12-14.', conf='medium')
cite('mechanism', k, 'status', 'SRC-0308', 'PDF p.5 (LCM transition into DFS)', 'NESO will no longer procure constraint management actions through the LCM from 7 October 2026. Written before that date; no source read states it has happened. Contradicts live only if the plan was carried out (question 1).', support='contradicts', conf='medium')
edit(k, 'direction', 'down')
cite('mechanism', k, 'direction', 'SRC-0302', 'PDF p.4 (para 1.2: Generation Turn Down or Demand Turn Up)', 'Both delivery types reduce net export to the system (less generation, more demand): down.')

# ---- MEC-0020 DfC
k = 'MEC-0020'
edit(k, 'name', 'Demand for Constraints')
edit(k, 'acronym', 'DfC')
cite('mechanism', k, 'acronym', 'SRC-0309', 'PDF p.1 and p.7 (DfC)', 'NESO writes the acronym DfC (not DFC).')
cite('mechanism', k, 'name', 'SRC-0309', 'PDF p.1 and p.7 (title; high level design)', 'NESO names the service Demand for Constraints (DfC, plural).')
cite('mechanism', k, 'mechanism_class', 'SRC-0309', 'PDF p.7 (definition)', 'A NESO contract for demand flexibility in constrained areas; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0309', 'PDF p.7 (purpose: thermal constraints)', 'Increases consumption during periods of thermal constraint.')
cite('mechanism', k, 'jurisdiction', 'SRC-0309', 'PDF p.7 (eligibility: Scotland)', 'Eligible area is Scotland, so GB.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0309', 'PDF p.7 (increased electricity consumption)', 'Delivers extra demand: active power.')
cite('mechanism', k, 'status', 'SRC-0308', 'PDF p.7 (expected to go live from 2028)', 'Detailed design continues; expected to go live from 2028: planned.')
edit(k, 'direction', 'down')
cite('mechanism', k, 'direction', 'SRC-0309', 'PDF p.7 (definition and purpose)', 'The service enables increased electricity consumption during constraints (demand turn up): down.')

# ---- MEC-0021 short-term reactive
k = 'MEC-0021'
cite('mechanism', k, 'name', 'SRC-0162', 'Page title (Short-term day ahead (D-1))', 'NESO calls it the short-term day-ahead (D-1) reactive power market.', conf='medium')
cite('mechanism', k, 'mechanism_class', 'SRC-0161', 'Overview (three timescales of the Reactive Power Market)', 'A NESO market for reactive power; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0161', 'Overview', 'The Reactive Power Market is a voltage-support market.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0162', 'Page text (NESO assessment)', 'Assessment by the GB system operator.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0161', 'Page title (Reactive Power Market)', 'The market is for reactive power.')

# ---- MEC-0022 Y-1
k = 'MEC-0022'
cite('mechanism', k, 'name', 'SRC-0163', 'Page title', 'NESO names it the Mid-term (Y-1) Stability Market.')
cite('mechanism', k, 'mechanism_class', 'SRC-0163', 'Page text (tender rounds)', 'NESO buys inertia by tender; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0310', 'PDF p.8 (Great Britain inertia requirements)', 'The tender meets Great Britain inertia requirements.', conf='medium')

# ---- MEC-0023 Y-4
k = 'MEC-0023'
cite('mechanism', k, 'name', 'SRC-0164', 'Page text (first long-term (Y-4) tender under the Stability Market)', 'NESO calls it the long-term (Y-4) tender under the Stability Market.', conf='medium')
cite('mechanism', k, 'mechanism_class', 'SRC-0164', 'Page text', 'NESO buys stability by tender; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0311', 'PDF p.8 (transmission-connected solutions; GB locations)', 'Tender for GB transmission-connected solutions.', conf='medium')
cite('mechanism', k, 'status', 'SRC-0311', 'PDF p.6 (services from 1 April 2029)', 'First delivery is from 1 April 2029; contract award still planned on the page read 2026-12-14.', conf='medium')

# ---- MEC-0024 restoration
k = 'MEC-0024'
edit(k, 'name', 'Restoration Services')
edit(k, 'acronym', '')
edit(k, 'status_as_of', TODAY)
cite('mechanism', k, 'name', 'SRC-0172', 'Page title (Restoration Services)', 'NESO names the service Restoration Services (formerly Black Start). No NESO page uses "Electricity System Restoration Events".')
cite('mechanism', k, 'mechanism_class', 'SRC-0172', 'Page text', 'NESO buys restoration capability by tender; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0172', 'Page text (process to restore power after a shutdown)', 'Restoration after a total or partial shutdown.')
cite('mechanism', k, 'jurisdiction', 'SRC-0172', 'Page text (national electricity transmission system)', 'Service for the GB national transmission system.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0172', 'Page text (restart, energise, restore demand)', 'Providers restart and energise the system; active power.', conf='medium')
cite('mechanism', k, 'status', 'SRC-0172', 'Page text (service dispatch; tests every three years)', 'Providers are contracted and tested at least every three years; tenders and a 2026 information request listed: live.', conf='medium')
cite('mechanism', k, 'status_as_of', 'SRC-0172', 'Whole page', 'Date the page was read.')

# ---- MEC-0025 Distributed ReStart
k = 'MEC-0025'
cite('mechanism', k, 'name', 'SRC-0171', 'Page title', 'NESO names the project Distributed ReStart.')
cite('mechanism', k, 'mechanism_class', 'SRC-0171', 'Project summary', 'A NESO-led restoration innovation project; so_ancillary_service is the nearest class (question 6).', conf='low')
cite('mechanism', k, 'category', 'SRC-0171', 'Project summary', 'The project tests restoration from distributed energy resources.')
cite('mechanism', k, 'jurisdiction', 'SRC-0171', 'Project summary (NESO, SP Energy Networks)', 'Run by NESO with SP Energy Networks in Great Britain.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0171', 'Project summary (restart from wind, solar, hydro)', 'Generation restarts the system: active power.', conf='medium')

# ---- MEC-0026 Balancing Mechanism
k = 'MEC-0026'
edit(k, 'name', 'Balancing Mechanism')
edit(k, 'acronym', 'BM')
edit(k, 'direction', 'both')
cite('mechanism', k, 'name', 'SRC-0037', 'Page title (What is the Balancing Mechanism?)', 'NESO and Elexon call it the Balancing Mechanism (BM). "Bids & Offers" is not their name.')
cite('mechanism', k, 'acronym', 'SRC-0037', 'Page text', 'NESO uses BM.')
cite('mechanism', k, 'mechanism_class', 'SRC-0037', 'Page text (primary tool to balance supply and demand)', 'The BM is the balancing mechanism class itself.')
cite('mechanism', k, 'category', 'SRC-0037', 'Page text (balance supply and demand)', 'The BM trades energy to balance the system.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0037', 'Page text (GB network)', 'NESO balances the GB network.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0037', 'Page text (consume more or generate less)', 'Bids and offers change active power.')
cite('mechanism', k, 'direction', 'SRC-0037', 'Page text (bids and offers)', 'Bids consume more or generate less; offers consume less or generate more: both directions.')

# ---- MEC-0027 Trading
k = 'MEC-0027'
edit(k, 'direction', 'both')
cite('mechanism', k, 'name', 'SRC-0173', 'Page title', 'NESO names the activity Trading.')
cite('mechanism', k, 'mechanism_class', 'SRC-0173', 'Page text (trades ahead of the BM)', 'NESO trades to balance and secure the system; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0173', 'Page text (energy trades by half hour)', 'Trades are of energy.')
cite('mechanism', k, 'jurisdiction', 'SRC-0173', 'Page text (NESO trading, GB interconnectors)', 'Trading by the GB system operator.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0173', 'Page text (energy trades, volumes in MW)', 'Trades of energy to change output.')
cite('mechanism', k, 'direction', 'SRC-0173', 'Page text (Schedule 7A: increase or decrease output)', 'NESO may trade to either increase or decrease a unit\'s output.')

# ---- MEC-0028 DFS
k = 'MEC-0028'
edit(k, 'direction', 'both')
cite('mechanism', k, 'name', 'SRC-0160', 'Page title', 'NESO names the Demand Flexibility Service.')
cite('mechanism', k, 'acronym', 'SRC-0160', 'Page text', 'NESO uses DFS.')
cite('mechanism', k, 'mechanism_class', 'SRC-0307', 'PDF p.6 (NESO access to additional flexibility)', 'A NESO service to buy flexibility; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0305', 'PDF p.11 (Service Requirement: margin requirement)', 'Service Requirements state NESO\'s margin requirement; energy is the nearest category. Constraint actions are added from 7 October 2026 (question 8).', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0307', 'PDF p.8 (Great Britain divided into 12 zones)', 'DFS covers Great Britain.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0306', 'PDF p.14 (volumes in MW and MWh)', 'DFS pays for delivered active power in MWh.')
cite('mechanism', k, 'direction', 'SRC-0307', 'PDF p.7 (bi-directional service)', 'Positive Margin (demand turn down) and Negative Margin (demand turn up): both directions. NESO "Upwards" and "Downwards" Flexibility are named by the demand change, not by the database up/down.')
cite('mechanism', k, 'direction', 'SRC-0305', 'PDF p.11 (para 10.3.5: Upwards or Downwards Flexibility)', 'Each Service Requirement is for upwards or downwards flexibility.', conf='medium')

# ================================================================ MARKET_INFO
MI = header('MARKET_INFO')
mi_rows = []


def mi(k, **kw):
    r = {h: '' for h in MI}
    r['mechanism_id'] = k
    r.update(kw)
    r['record_status'] = 'proposed'
    mi_rows.append(r)


def mc(k, f, s, loc, note, **kw):
    cite('market_info', k, f, s, loc, note, **kw)


# ---- LCM
k = 'MEC-0019'
mi(k, market_structure='single_buyer', gate_closure_offset_days='-1', gate_closure_time='17:00',
   min_trading_period_minutes='30', min_settlement_period_minutes='30', max_settlement_period_minutes='30',
   delivery_window_start='07:00', delivery_window_end='07:00', delivery_window_end_offset_days='1',
   pricing_rule='pay_as_bid', availability_payment='no', utilisation_payment='yes',
   utilisation_payment_unit='gbp_per_mwh',
   notes='Gate closure is the LCM Declaration deadline for Service Window 1 (17:00 day-ahead); Service Window 2 '
         '(19:00 to 06:59) has a declaration deadline of 09:00 on the day. NESO instructs by 21:00 on the day '
         'before Window 1 or 13:00 on the day of Window 2. The Service Terms give the utilisation fee as GBP/MW/h in '
         'the declaration clause and GBP/MWh in the payment formula; the formula unit is stored.')
mc(k, 'market_structure', 'SRC-0303', 'PDF p.2 (additional option to the BM, instructed by NESO via PicloFlex)', 'NESO is the only buyer.', conf='medium')
mc(k, 'gate_closure_offset_days', 'SRC-0302', 'PDF p.5 (para 5.2: declaration by 17:00 day-ahead)', 'The declaration deadline is the day before the window.', conf='medium')
mc(k, 'gate_closure_time', 'SRC-0302', 'PDF p.5 (para 5.2: 17:00 day-ahead)', 'Declaration deadline 17:00 for Service Window 1.', conf='medium')
mc(k, 'min_trading_period_minutes', 'SRC-0302', 'PDF p.6 (para 6.2: Instructed Service Period not shorter than thirty minutes)', 'An instructed period is at least 30 minutes.')
mc(k, 'min_settlement_period_minutes', 'SRC-0312', 'Page text (each half hour is a Settlement Period)', 'The LCM declares and settles per Settlement Period (half hour).', conf='medium')
mc(k, 'max_settlement_period_minutes', 'SRC-0312', 'Page text (each half hour is a Settlement Period)', 'Settlement Period is a half hour.', conf='medium')
mc(k, 'delivery_window_start', 'SRC-0304', 'PDF p.13 (Service Window 1: 07:00 to 06:59)', 'Window 1 starts at 07:00.')
mc(k, 'delivery_window_end', 'SRC-0304', 'PDF p.13 (Service Window 1: 07:00 to 06:59)', 'Window 1 runs to 06:59 on the next day, stored as 07:00 with offset 1.', conf='medium')
mc(k, 'delivery_window_end_offset_days', 'SRC-0304', 'PDF p.13 (Service Window 1: 07:00 to 06:59)', 'The window ends the following morning.', conf='medium')
mc(k, 'pricing_rule', 'SRC-0303', 'PDF p.6 (Settlement: pay-as-bid)', 'The service is pay-as-bid.')
mc(k, 'availability_payment', 'SRC-0303', 'PDF p.6 (Settlement: utilisation-based service fee)', 'Settled only on a utilisation-based fee; no availability payment.')
mc(k, 'utilisation_payment', 'SRC-0302', 'PDF p.7 (para 7.1: Service Payment from delivered volume and utilisation fee)', 'Paid on delivered volume.')
mc(k, 'utilisation_payment_unit', 'SRC-0302', 'PDF p.7 (para 7.1: fee in GBP/MWh)', 'The payment formula uses a fee in GBP/MWh (para 5.2 and the guidance say GBP/MW/h).', conf='medium')
mc(k, 'notes', 'SRC-0302', 'PDF p.5-7', 'Declaration and instruction deadlines, and the unit wording.')

# ---- DfC
k = 'MEC-0020'
mi(k, market_structure='single_buyer', availability_payment='yes', utilisation_payment='yes',
   notes='Contracts are tendered, not dispatched through a day-ahead auction; delivery is planned for 2028 to 2037. '
         'The utilisation payment is made in the BM and is subject to a cap that the provider proposes at tender.')
mc(k, 'market_structure', 'SRC-0309', 'PDF p.7 (a contract NESO procures)', 'NESO procures the contract.', conf='medium')
mc(k, 'availability_payment', 'SRC-0309', 'PDF p.7 (availability payment plus utilisation payment)', 'An availability payment is made.')
mc(k, 'utilisation_payment', 'SRC-0309', 'PDF p.7 (utilisation payment in the BM, capped)', 'A utilisation payment is made through the BM.')
mc(k, 'notes', 'SRC-0309', 'PDF p.7', 'Tender from 2026 for delivery 2028 to 2037; utilisation cap proposed at tender.')

# ---- Y-1
k = 'MEC-0022'
mi(k, market_structure='single_buyer', pricing_rule='pay_as_bid', availability_payment='yes',
   utilisation_payment='yes', availability_payment_unit='gbp_per_settlement_period',
   notes='Round 3 terms. Grid-forming synchronous (GBGF-S) units are paid an availability fee and a utilisation '
         'payment; grid-forming inertia (GBGF-I) units a single availability fee with no utilisation payment. '
         'Providers must be at least 90 percent available. Fees are fixed for the delivery year, with no indexation.')
mc(k, 'market_structure', 'SRC-0310', 'PDF p.8-9 (NESO tender for inertia)', 'NESO tenders for the service.', conf='medium')
mc(k, 'pricing_rule', 'SRC-0310', 'PDF p.9 (paid on a pay-as-bid basis)', 'The contract is paid pay-as-bid.')
mc(k, 'availability_payment', 'SRC-0310', 'PDF p.9 (availability fee per settlement period)', 'An availability fee is paid.')
mc(k, 'utilisation_payment', 'SRC-0310', 'PDF p.9 (GBGF-S utilisation payment when instructed)', 'Paid to GBGF-S units; GBGF-I units have none.', conf='medium')
mc(k, 'availability_payment_unit', 'SRC-0310', 'PDF p.9 (availability fee on a GBP per settlement period basis)', 'The fee is per settlement period, not per MW (new unit code).')
mc(k, 'notes', 'SRC-0310', 'PDF p.9', 'Payment structure by technology and the 90 percent availability requirement.')

# ---- Y-4
k = 'MEC-0023'
mi(k, market_structure='single_buyer', availability_payment='yes', utilisation_payment='no',
   availability_payment_unit='gbp_per_settlement_period',
   notes='First long-term tender (stability, voltage and restoration bundled): services from 1 April 2029. Required '
         'availability is 90 percent for stability and voltage and 80 percent for restoration.')
mc(k, 'market_structure', 'SRC-0311', 'PDF p.6 (NESO tender)', 'NESO tenders for the services.', conf='medium')
mc(k, 'availability_payment', 'SRC-0311', 'PDF p.9 (paid an availability fee per settlement period)', 'An availability fee is paid.')
mc(k, 'utilisation_payment', 'SRC-0311', 'PDF p.9 (no payment for utilisation specifically)', 'No utilisation payment.')
mc(k, 'availability_payment_unit', 'SRC-0311', 'PDF p.9 (GBP per settlement period)', 'The fee is per settlement period (new unit code).')
mc(k, 'notes', 'SRC-0311', 'PDF p.6 and p.9', 'Start date and availability requirements.')

# ---- Restoration
k = 'MEC-0024'
mi(k, market_structure='single_buyer', availability_payment='yes', availability_payment_unit='gbp_per_settlement_period',
   notes='Contribution sums towards capital works are available to new or refurbishing plant only. No utilisation '
         'payment is described.')
mc(k, 'market_structure', 'SRC-0172', 'Page text (restoration tenders)', 'NESO procures through tenders.', conf='medium')
mc(k, 'availability_payment', 'SRC-0172', 'Page text (Getting paid: availability payment)', 'An availability payment is paid.')
mc(k, 'availability_payment_unit', 'SRC-0172', 'Page text (Availability payment in GBP per settlement period)', 'Stated in GBP per settlement period (new unit code).')
mc(k, 'notes', 'SRC-0172', 'Page text (contribution sums)', 'Contribution sums for new or refurbishing plant.')

# ---- BM
k = 'MEC-0026'
mi(k, market_structure='single_buyer', min_trading_period_minutes='30', max_trading_period_minutes='30',
   min_settlement_period_minutes='30', max_settlement_period_minutes='30',
   notes='Gate Closure is one hour before the start of each Settlement Period (BSC definition). The gate-closure '
         'columns hold a clock time, so the rolling one-hour rule is described here (structure item R-131).')
mc(k, 'market_structure', 'SRC-0037', 'Page text (we use the BM to buy the electricity required)', 'NESO is the buyer.', conf='medium')
mc(k, 'min_trading_period_minutes', 'SRC-0037', 'Page text (each trading period is 30 minutes long)', 'Trading period 30 minutes.')
mc(k, 'max_trading_period_minutes', 'SRC-0037', 'Page text (each trading period is 30 minutes long)', 'Trading period 30 minutes.')
mc(k, 'min_settlement_period_minutes', 'SRC-0312', 'Page text (each half hour is a Settlement Period)', 'Settlement Period is a half hour.')
mc(k, 'max_settlement_period_minutes', 'SRC-0312', 'Page text (each half hour is a Settlement Period)', 'Settlement Period is a half hour.')
mc(k, 'notes', 'SRC-0312', 'Page text (Gate Closure one hour before)', 'Rolling one-hour gate closure.')

# ---- Trading
k = 'MEC-0027'
mi(k, min_trading_period_minutes='30',
   notes='Bilateral trades under a Grid Trade Master Agreement, typically agreed between day ahead and one hour '
         'ahead. From 20 May 2026 a limit applies to within-day interconnector trades in the opposite direction to '
         'the day-ahead schedule (see PARAMETER_VALUES).')
mc(k, 'min_trading_period_minutes', 'SRC-0173', 'Page text (most granular tradable period is a half-hour block)', 'The smallest tradable period is a half hour.')
mc(k, 'notes', 'SRC-0173', 'Page text (forward bilateral trades; GTMA)', 'Trade timing and agreement.', conf='medium')
mc(k, 'notes', 'SRC-0313', 'PDF p.1', 'The 20 May 2026 within-day interconnector limit.')

# ---- DFS
k = 'MEC-0028'
mi(k, market_structure='single_buyer', min_trading_period_minutes='30', max_trading_period_minutes='30',
   min_settlement_period_minutes='30', max_settlement_period_minutes='30', pricing_rule='pay_as_bid',
   availability_payment='no', utilisation_payment='yes', utilisation_payment_unit='gbp_per_mwh',
   notes='No fixed gate closure: each Service Requirement carries its own DFS Submission Time, and DFS can be '
         'procured at any time up to 24 hours before the requirement window. Positive Margin is demand turn down; '
         'Negative Margin is demand turn up (bi-directional from 9 April 2026).')
mc(k, 'market_structure', 'SRC-0305', 'PDF p.11 (NESO notifies a Service Requirement)', 'NESO is the only buyer.', conf='medium')
mc(k, 'min_trading_period_minutes', 'SRC-0305', 'PDF p.12 (each submission relates to one Settlement Period)', 'Submissions are per half-hour Settlement Period.', conf='medium')
mc(k, 'max_trading_period_minutes', 'SRC-0305', 'PDF p.12 (each submission relates to one Settlement Period)', 'Submissions are per half-hour Settlement Period.', conf='medium')
mc(k, 'min_settlement_period_minutes', 'SRC-0312', 'Page text (each half hour is a Settlement Period)', 'Settlement Period is a half hour.', conf='medium')
mc(k, 'max_settlement_period_minutes', 'SRC-0312', 'Page text (each half hour is a Settlement Period)', 'Settlement Period is a half hour.', conf='medium')
mc(k, 'pricing_rule', 'SRC-0306', 'PDF p.14 (Schedule 1: payment from the Utilisation Price in the DFS Bid)', 'Each accepted submission is paid its own Utilisation Price: pay-as-bid.')
mc(k, 'availability_payment', 'SRC-0306', 'PDF p.14 (Schedule 1: utilisation payments only)', 'Only utilisation payments are defined.')
mc(k, 'utilisation_payment', 'SRC-0306', 'PDF p.14 (Schedule 1)', 'Utilisation payment per DFS Acceptance.')
mc(k, 'utilisation_payment_unit', 'SRC-0305', 'PDF p.12 (Utilisation Price in GBP/MWh)', 'Utilisation Price in GBP/MWh.')
mc(k, 'notes', 'SRC-0307', 'PDF p.7', 'Procurement up to 24 hours ahead; margin directions.')

# ================================================================ TECHNICAL
TE = header('TECHNICAL')
te_rows = []


def te(k, **kw):
    r = {h: '' for h in TE}
    r['mechanism_id'] = k
    r.update(kw)
    r['record_status'] = 'proposed'
    te_rows.append(r)


def tc(k, f, s, loc, note, **kw):
    cite('technical', k, f, s, loc, note, **kw)


k = 'MEC-0019'
te(k, min_capacity_mw='0.001', aggregation_level='gsp_group', dispatcher='operator', dispatch_method='operator_instruction',
   notes='Assets are sized at 1 kW or more, possibly aggregated behind one Grid Supply Point; each bid and delivery is '
         'within a single GSP area.')
tc(k, 'min_capacity_mw', 'SRC-0303', 'PDF p.2 (sized at 1 kW or more)', 'Minimum 1 kW (0.001 MW).')
tc(k, 'aggregation_level', 'SRC-0303', 'PDF p.2 (aggregation behind the same GSP; each bid within a single GSP area)', 'Aggregation is within one GSP, inside a GSP group.', conf='medium')
tc(k, 'dispatcher', 'SRC-0302', 'PDF p.6 (para 6.2: NESO Service Instruction)', 'NESO instructs the delivery.')
tc(k, 'dispatch_method', 'SRC-0302', 'PDF p.6 (para 6.2-6.3: Service Instruction and Cease Instruction)', 'Dispatch is by instruction sent through the platform.')
tc(k, 'notes', 'SRC-0303', 'PDF p.2', 'Minimum size and GSP rule.')

k = 'MEC-0020'
te(k, dispatcher='operator', dispatch_method='operator_instruction',
   notes='All units are BM registered and dispatched via Bid-Offer Acceptances. The slide technical-parameter table '
         '(notice, time to full delivery, recovery, minimum size) is not stored: its columns could not be read reliably.')
tc(k, 'dispatcher', 'SRC-0309', 'PDF p.15 (units dispatched via BOAs)', 'NESO dispatches through the BM.')
tc(k, 'dispatch_method', 'SRC-0309', 'PDF p.15 (units dispatched via BOAs)', 'Bid-Offer Acceptances are instructions.')
tc(k, 'notes', 'SRC-0309', 'PDF p.15', 'BM registration and BOA dispatch.')

k = 'MEC-0024'
te(k, dispatcher='operator', dispatch_method='operator_instruction')
tc(k, 'dispatcher', 'SRC-0172', 'Page text (How will providers be dispatched?)', 'Instructed by the system operator control room.')
tc(k, 'dispatch_method', 'SRC-0172', 'Page text (instructed with a site-specific restoration plan)', 'Dispatch is by instruction.')

k = 'MEC-0026'
te(k, dispatcher='operator', dispatch_method='operator_instruction')
tc(k, 'dispatcher', 'SRC-0037', 'Page text (we issue Bid Offer Acceptances)', 'NESO issues the acceptances.')
tc(k, 'dispatch_method', 'SRC-0037', 'Page text (a BOA is an instruction to change output)', 'Bid-Offer Acceptances are instructions.')

k = 'MEC-0028'
te(k, min_capacity_mw='0.1', max_capacity_mw='100', aggregation_level='dfs_zone', dispatcher='operator',
   dispatch_method='operator_instruction',
   notes='The 0.1 to 100 MW range is the Registered Unit Capacity of a DFS Unit; NESO may specify another limit.')
tc(k, 'min_capacity_mw', 'SRC-0305', 'PDF p.3 (para 4.2: from 0.1 MW)', 'Minimum Registered Unit Capacity 0.1 MW.')
tc(k, 'max_capacity_mw', 'SRC-0305', 'PDF p.3 (para 4.2: up to 100 MW unless NESO specifies otherwise)', 'Maximum 100 MW unless NESO specifies otherwise.')
tc(k, 'aggregation_level', 'SRC-0305', 'PDF p.4 (a DFS Unit holds only Unit Meter Points in the same DFS Zone)', 'Aggregation within one DFS Zone (new aggregation code).')
tc(k, 'dispatcher', 'SRC-0306', 'PDF p.4 (para 1.3: DFS Acceptance binds the provider)', 'NESO issues the acceptance.')
tc(k, 'dispatch_method', 'SRC-0306', 'PDF p.4 (DFS Acceptance and initiation measures)', 'Delivery follows an instruction (DFS Acceptance).')
tc(k, 'notes', 'SRC-0305', 'PDF p.3', 'Registered Unit Capacity range.')

# ================================================================ ELIGIBILITY
EL = header('ELIGIBILITY')
el_rows = []
next_elg = 86


def elg(k, ptype, applies, s, loc, note, conditions='', conf='high'):
    global next_elg
    eid = 'ELG-%06d' % next_elg
    next_elg += 1
    r = {h: '' for h in EL}
    r.update(eligibility_id=eid, mechanism_id=k, participant_type=ptype, participation_role='provider',
             applies=applies, conditions=conditions, record_status='proposed')
    el_rows.append(r)
    cite('eligibility', eid, 'applies', s, loc, note, conf=conf)


elg('MEC-0019', 'bmu', 'no', 'SRC-0302', 'PDF p.4 (para 1.3 vi)', 'An eligible asset must not be registered as a BM Unit or active in the BM.')
elg('MEC-0019', 'non_bmu', 'yes', 'SRC-0303', 'PDF p.2 (wider participation by non-BM assets)', 'LCM is for non-BM assets.')
elg('MEC-0019', 'generation', 'yes', 'SRC-0303', 'PDF p.2 (generating plant export curtailment)', 'Generation Turn Down is a delivery type.')
elg('MEC-0019', 'demand', 'yes', 'SRC-0303', 'PDF p.2 (site demand increase)', 'Demand Turn Up is a delivery type.')
elg('MEC-0020', 'bmu', 'yes', 'SRC-0309', 'PDF p.15 (all units BM registered)', 'All DfC units are BM registered.', conf='medium')
elg('MEC-0020', 'demand', 'yes', 'SRC-0309', 'PDF p.7 (eligibility: final demand)', 'The contract is for additional flexible final demand.')
elg('MEC-0022', 'generation', 'yes', 'SRC-0310', 'PDF p.9 (technology agnostic; synchronous and grid-forming solutions)', 'Synchronous and grid-forming plant that generate can take part.', conf='medium')
elg('MEC-0022', 'storage', 'yes', 'SRC-0163', 'Round 3 results text (five grid-forming battery contracts)', 'Grid-forming batteries won contracts in round 3.', conf='medium')
elg('MEC-0024', 'generation', 'yes', 'SRC-0172', 'Page text (Power Generating Modules or HVDC systems that can restart)', 'Procured from power generating modules and HVDC systems.', conf='medium')
elg('MEC-0026', 'bmu', 'yes', 'SRC-0193', 'Page body (BM Units are the units of trade)', 'Participation is by BM Unit.', conf='medium')
elg('MEC-0027', 'bmu', 'yes', 'SRC-0173', 'Page text (GTMA Schedule 7A: BM Unit Specific Transactions)', 'NESO trades with specific BM Units under Schedule 7A.',
    conditions='Counterparty must hold a Grid Trade Master Agreement.')
elg('MEC-0028', 'bmu', 'no', 'SRC-0305', 'PDF p.6 (para 4.7.6: must not form part of a BM Unit except a Supplier Base BM Unit)', 'Unit Meter Points may not form part of a BM Unit, apart from a Supplier Base BM Unit.',
    conditions='Except a Supplier Base BM Unit.', conf='medium')
elg('MEC-0028', 'non_bmu', 'yes', 'SRC-0305', 'PDF p.6 (para 4.7.6)', 'Unit Meter Points outside BM Units take part.', conf='medium')
elg('MEC-0028', 'generation', 'yes', 'SRC-0305', 'PDF p.6 (para 4.7: Consumer Type Generation Asset)', 'Generation Asset is a permitted Consumer Type.')
elg('MEC-0028', 'demand', 'yes', 'SRC-0305', 'PDF p.6 (para 4.7: Domestic and Industrial & Commercial Consumer Types)', 'Domestic and I&C demand are permitted Consumer Types.')
elg('MEC-0028', 'supplier', 'yes', 'SRC-0305', 'PDF p.5 (para 4.5: the Registered Service Provider may be the Relevant Supplier)', 'A supplier may manage the Unit Meter Points.', conf='medium')

# ================================================================ PARAMETER_VALUES
PV = header('PARAMETER_VALUES')
pv_rows = []
next_par = 100


def pv(k, parameter, qualifier, value, unit, vfrom, vto, s, notes):
    global next_par
    pid = 'PAR-%06d' % next_par
    next_par += 1
    r = {h: '' for h in PV}
    r.update(parameter_value_id=pid, mechanism_id=k, parameter=parameter, qualifier=qualifier, value=value, unit=unit,
             valid_from=vfrom, valid_to=vto, value_status='final', source_id=s, notes=notes, record_status='proposed')
    pv_rows.append(r)
    for f in ('value', 'valid_from', 'valid_to'):
        cite('parameter_values', pid, f, s, 'PDF p.1', notes, conf='high' if f == 'value' else 'medium')


Q = 'within-day trades in the opposite direction to the day-ahead schedule, any hour'
pv('MEC-0027', 'max_interconnector_reversal_total', Q, '1500', 'mw', '2026-05-20', '2026-12-31', 'SRC-0313',
   'Total across IFA, IFA2, ElecLink, Viking, BritNed and NEMO. The notice calls it a short-term measure until the end of 2026; the end date is that stated intention, not a confirmed repeal.')
pv('MEC-0027', 'max_interconnector_reversal_per_link', Q, '300', 'mw', '2026-05-20', '2026-12-31', 'SRC-0313',
   'Maximum on any one continental interconnector. Same end-date caveat.')

# ================================================================ MILESTONES
ML = header('MILESTONE')
ml_rows = []
next_mil = 48


def mil(k, mtype, date, prec, dstat, s, notes, loc):
    global next_mil
    mid = 'MIL-%06d' % next_mil
    next_mil += 1
    r = {h: '' for h in ML}
    r.update(milestone_id=mid, mechanism_id=k, milestone_type=mtype, milestone_date=date, date_precision=prec,
             date_status=dstat, source_id=s, notes=notes, record_status='proposed')
    ml_rows.append(r)
    cite('milestone', mid, 'milestone_date', s, loc, notes)
    return mid


mil('MEC-0022', 'results_published', '2026-11-27', 'day', 'actual', 'SRC-0163',
    'Round 3 results table published on the page (27 November 2026): 15 contracts, nine providers, 18.1 GVA.s, delivery from 1 October 2027. The award announcement date itself is not stated.',
    'Round 3 section and results documents table')
mil('MEC-0022', 'application_window_closed', '2027-01-29', 'day', 'planned', 'SRC-0163',
    'Round 4 (2028/29) expression-of-interest deadline, 12:00 on 29 January 2027; the page says dates are indicative.',
    'Round 4 key dates')
mil('MEC-0023', 'application_window_closed', '2025-04-28', 'day', 'actual', 'SRC-0164',
    'Expression-of-interest registration deadline for the long-term 2029 tender.', 'Tender timeline, step 2 key dates')

# ================================================================ existing-record citations
# Supporting citations for existing milestones and the relationship
cite('milestone', 'MIL-000007', 'milestone_date', 'SRC-0308', 'PDF p.5 (LCM transition into DFS)', 'Confirms the 7 October 2026 date for NESO to stop procuring constraint actions through the LCM; still future tense in the source, so date_status stays planned.', conf='medium')
cite('milestone', 'MIL-000007', 'date_status', 'SRC-0308', 'PDF p.5', 'Written before 7 October 2026; no later source read confirms the change happened.', conf='medium')
cite('mechanism_relationship', 'REL-0043', 'relationship_type', 'SRC-0308', 'PDF p.5 (first phase: selected Scottish constraint actions through DFS)', 'DFS takes over LCM constraint actions in phases, starting with selected Scottish actions.', conf='medium')
cite('mechanism_relationship', 'REL-0043', 'valid_from', 'SRC-0308', 'PDF p.5', 'Start date 7 October 2026 for the first phase.', conf='medium')
rel = {r['relationship_id']: r for r in read('MECHANISM_RELATIONSHIP')}
REL_EDITS = [('REL-0043', 'notes', rel['REL-0043']['notes'],
              'NESO page and Q3 2026 review: from 7 October 2026 NESO will begin procuring selected Scottish constraint '
              'management actions through DFS and will no longer procure them through the LCM; further constraints follow '
              'in a phased rollout. Same date caveat as the MEC-0019 closed milestone: both sources are in the future '
              'tense.')]
cite('mechanism_relationship', 'REL-0043', 'notes', 'SRC-0308', 'PDF p.5', 'Phased rollout wording.', conf='medium')

# Distributed ReStart funding and dates re-check (lead e)
cite('milestone', 'MIL-000017', 'milestone_date', 'SRC-0171', 'Project summary (January 2019 to October 2023)', 'Project start January 2019, re-read 2026-12-14.')
cite('milestone', 'MIL-000018', 'milestone_date', 'SRC-0171', 'Project summary (January 2019 to October 2023)', 'Project end October 2023, re-read 2026-12-14.')

# ================================================================ MECHANISM_ORG_ROLE
MR = header('MECHANISM_ORG_ROLE')
mr_rows = []
next_mor = 302


def mor(k, org, role, platform, s, loc, note, conf='high'):
    global next_mor
    rid = 'MOR-%06d' % next_mor
    next_mor += 1
    r = {h: '' for h in MR}
    r.update(role_id=rid, mechanism_id=k, org_id=org, role=role, platform_code=platform, source_id=s, notes=note,
             record_status='proposed')
    mr_rows.append(r)
    cite('mechanism_org_role', rid, 'role', s, loc, note, conf=conf)


mor('MEC-0019', 'ORG-0036', 'market_platform', 'piclo_flex', 'SRC-0303', 'PDF p.2 (participate through the PicloFlex platform)',
    'Providers register, bid and receive instructions through PicloFlex (Open Utility Limited, Piclo).')
mor('MEC-0028', 'ORG-0001', 'market_platform', 'neso_smp', 'SRC-0160', 'Page text (register on the Single Markets Platform)',
    'DFS providers register on the NESO Single Markets Platform, where the contract is also submitted.')

# ================================================================ unsupported existing values, recorded for the proposal
# (printed by the report at the end)

# ================================================================ write main drafts
write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), list(S.values()))
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), CITS)
write(os.path.join(HERE, 'MARKET_INFO.csv'), MI, mi_rows)
write(os.path.join(HERE, 'TECHNICAL.csv'), TE, te_rows)
write(os.path.join(HERE, 'ELIGIBILITY.csv'), EL, el_rows)
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), PV, pv_rows)
write(os.path.join(HERE, 'MILESTONE.csv'), ML, ml_rows)
write(os.path.join(HERE, 'MECHANISM_ORG_ROLE.csv'), MR, mr_rows)
write(os.path.join(HERE, 'LK_UNIT.csv'), header('LK_UNIT'), LK_UNIT)
write(os.path.join(HERE, 'LK_AGGREGATION_LEVEL.csv'), header('LK_AGGREGATION_LEVEL'), LK_AGG)
write(os.path.join(HERE, 'LK_PARAMETER.csv'), header('LK_PARAMETER'), LK_PAR)
write(os.path.join(HERE, 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], MECH_EDITS)
write(os.path.join(HERE, 'MECHANISM_RELATIONSHIP_edits.csv'), ['relationship_id', 'field', 'old_value', 'new_value'], REL_EDITS)

# ================================================================ optional (human decisions)
# Q1: close the LCM now
write(os.path.join(OPT, 'MECHANISM_lcm_closed_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [('MEC-0019', 'status', 'live', 'closed'), ('MEC-0019', 'status_as_of', '', TODAY)])
# Q5: Y-1 summary refresh
desc = {r['mechanism_id']: r for r in read('DESCRIPTION')}
old = desc['MEC-0022']['summary_paragraph']
new_tail = ('Round 3, for 2027/28, has been awarded: 15 contracts to nine providers for 18.1 GVA.s, with a results table '
            'published on 27 November 2026 and delivery from 1 October 2027. Round 4, for 2028/29, is at its '
            'expression-of-interest stage.')
assert old.endswith('A third round, for 2027/28, is in its tender stage.'), old
new = old.replace('A third round, for 2027/28, is in its tender stage.', new_tail)
write(os.path.join(OPT, 'DESCRIPTION_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [('MEC-0022', 'summary_paragraph', old, new)])
oc = []
oc.append(dict(citation_id='CIT-%06d' % next_cit, table_name='description', record_key='MEC-0022', field_name='summary_paragraph',
               source_id='SRC-0163', locator='Round 3 section (contract award) and results documents table',
               support='supports', confidence='high',
               quote_or_note='Round 3 awarded 15 contracts across nine providers for 18.1 GVA.s, delivering from 1 October 2027; results table published 27 November 2026; Round 4 EOI in progress.'))
next_cit += 1
write(os.path.join(OPT, 'CITATIONS.csv'), header('CITATIONS'), oc)
# Q7: duplicate DRS launch milestone
write(os.path.join(OPT, 'MILESTONE_edits.csv'), ['milestone_id', 'field', 'old_value', 'new_value'],
      [('MIL-000026', 'record_status', 'proposed', 'deprecated')])

# ================================================================ coverage report
cits_all = existing_cits + [dict(c) for c in CITS]
sup = {(c['table_name'], c['record_key'], c['field_name']) for c in cits_all if c['support'] == 'supports'}
skip = {'record_status', 'last_verified_date', 'last_verified_by', 'mechanism_id', 'eligibility_id', 'merged_into_mechanism_id'}
tot = 0
cited = 0
unsupported = []
edits = {(m, f): n for m, f, o, n in MECH_EDITS}
for m in IDS:
    for f, v in MECH[m].items():
        if f in skip or f == 'notes' and not v:
            continue
        v = edits.get((m, f), v)
        if v == '':
            continue
        tot += 1
        if ('mechanism', m, f) in sup:
            cited += 1
        else:
            unsupported.append(('mechanism', m, f, v))
    # direction edits where old blank
    if (m, 'direction') in edits and edits[(m, 'direction')] != '' and MECH[m]['direction'] == '':
        pass
newrows = [('market_info', mi_rows, 'mechanism_id'), ('technical', te_rows, 'mechanism_id'),
           ('eligibility', el_rows, 'eligibility_id')]
for t, rows, keyf in newrows:
    for r in rows:
        for f, v in r.items():
            if f in skip or f in ('participation_role', 'conditions', 'participant_type') or v == '' or f == keyf:
                continue
            tot += 1
            if (t, r[keyf], f) in sup:
                cited += 1
            else:
                unsupported.append((t, r[keyf], f, v))
before_tot = 0
before_cit = 0
ex_sup = {(c['table_name'], c['record_key'], c['field_name']) for c in existing_cits if c['support'] == 'supports'}
for m in IDS:
    for f, v in MECH[m].items():
        if f in skip or v == '':
            continue
        before_tot += 1
        before_cit += ('mechanism', m, f) in ex_sup
print('before: values', before_tot, 'cited', before_cit)
print('values in scope after drafts:', tot, 'cited:', cited)
for u in unsupported:
    print('UNSUPPORTED', u)
print('new citations', len(CITS), 'last', CITS[-1]['citation_id'], 'optional cit', oc[0]['citation_id'])
print('ELG', el_rows[0]['eligibility_id'], el_rows[-1]['eligibility_id'], 'PAR', next_par - 1, 'MIL', next_mil - 1, 'MOR', next_mor - 1)
