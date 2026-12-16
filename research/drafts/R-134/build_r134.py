"""Build the R-134 / R-135 drafts: sub-markets, contract lengths, delivery windows, dates, values and follow-ups for
the NESO stability (Y-1, Y-4), Demand for Constraints and restoration tenders. Reads CSV/ for old values; never writes
to CSV/.   Run: python research/drafts/R-134/build_r134.py
approved/ = main drafts; optional/ = alternative: the SOURCES duplicate clean-up (re-pointed citations and notes)."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
APP = os.path.join(HERE, 'approved')
OPT = os.path.join(HERE, 'optional')
os.makedirs(APP, exist_ok=True)
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-16'
NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in '
              'site content; copies for own use only. Facts and links only; definitions are paraphrased.')


def rd(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def hdr(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(folder, n, h, rows):
    with open(os.path.join(folder, n + '.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(h)
        for r in rows:
            w.writerow([r.get(c, '') for c in h])
    print('wrote', os.path.relpath(os.path.join(folder, n + '.csv'), ROOT), len(rows))


def edits(folder, n, key, rows):
    with open(os.path.join(folder, n + '_edits.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow([key, 'field', 'old_value', 'new_value'])
        for r in rows:
            w.writerow(r)
    print('wrote', n + '_edits.csv', len(rows))


# ---------------------------------------------------------------- sources SRC-1600..
SRCS = []
S = {}


def src(key, title, url, doc_type, ver, notes):
    sid = 'SRC-%04d' % (1600 + len(SRCS))
    SRCS.append(dict(source_id=sid, title=title, publisher='ORG-0001', url=url, source_type='primary',
                     doc_type=doc_type, version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes,
                     reuse_terms=NESO_TERMS))
    S[key] = sid


D = 'https://www.neso.energy/document/%s/download'
src('r1itt', 'Mid-Term (Y-1) Stability Market, Instructions to Tenderers (ITT stage), Round 1, delivery year 2025/26 (ITT v5)',
    D % '299646', 'other', '2023-12-21 (ITT v5)',
    'PDF p.6 and p.8: bidders can bid for and be contracted on one delivery year only (2025 to 2026); service delivery period 1 October 2025 to 30 September 2026; award about one year before the delivery year.')
src('r2itt', 'Mid-Term (Y-1) Stability Market, Instructions to Tenderers (ITT stage), Round 2, delivery year 2026/27',
    D % '355656', 'other', '2025-01-17 (Round 2 ITT launch date)',
    'PDF p.6: service delivery 1 October 2026 to 30 September 2027; each round is focused on one delivery year; award about one year before the delivery year.')
src('r3res', 'Mid-Term (Y-1) Stability Market, Round 3 results table (Excel)', D % '390716', 'dataset',
    '2026-11-27',
    'Results workbook for Round 3: one row per solution with technology, inertia in MVA.s, start date 1 October 2027 (Excel serial 46661) and the overall outcome (option selected or not).')
src('r3faq', 'Mid-Term (Y-1) Stability Market, Round 3 Results FAQ', D % '390711', 'other', '2026-11-30',
    'PDF p.1-2: 18.1 GVA.s procured against a 15 GVA.s target; no 2026/27 contracts rolled over; bids were submitted for one-year and two-year terms but the economic optimisation awarded only one-year contracts; Round 4 for 2028/29 is live on Ivalua.')
src('r4itt', 'Mid-Term (Y-1) Stability Market, Instructions to Tenderers (EOI stage), Round 4, potential delivery 1 October 2028 to 30 September 2030 (EOI V2)',
    D % '390756', 'other', '2026-12-11 (EOI V2)',
    'PDF p.8: one-year option 1 October 2028 to 30 September 2029 and two-year option to 30 September 2030, awards may mix both; target 15 GVA.s for 2028/29. PDF p.12: indicative timeline (EOI deadline 29 January 2027, ITT launch w/c 14 February 2027, ITT deadline 26 May 2027, contract award October 2027).')
src('windres', 'Electricity System Restoration nationwide wind tender results (NESO letter, 27 March 2024)',
    D % '315541', 'decision', '2024-03-27',
    'One-page letter: after the one-off nationwide wind tender NESO decided not to award any contract because the solutions were not judged economic and efficient.')
src('northitt', 'ESR Northern Tender: Invitation to Tender Part 2 (zip of tender documents)', D % '285631', 'other',
    '2023-09-26 (page date; ITT Part 2 launch 2023-05-22)',
    'The invitation PDF inside the zip: restoration requirement for the Northern region (North East and North West England, Wales, Scotland) for services commencing on 1 November 2025, five-year contract (PDF p.1); ITT Part 2 deadline 2 February 2024, contract award May 2024 (planned).')
src('seitt', 'ESR South East Tender: Invitation to Tender Part 2 (zip of tender documents)', D % '280516', 'other',
    '2023-08-23 (page date)',
    'The invitation PDF inside the zip: South East requirement for services commencing 1 July 2025, five-year contract (PDF p.1), service to run until July 2030 (PDF p.2); ITT Part 2 deadline 31 August 2023, contract award December 2023 (planned).')
src('windtitt', 'ESR Wind Tender: Invitation to Tender Part 2 (zip of tender documents)', D % '285626', 'other',
    '2023-08-09 (page date; document dated 2023-03-17)',
    'The invitation PDF inside the zip: one-off nationwide wind tender for service starting by December 2026 for up to 6.5 years, or by December 2028 for 5 years (PDF p.1); ITT Part 2 deadline 1 December 2023.')
src('swmitt', 'ESR South West and Midlands Tender 2024: Invitation to Tender Part 2 (zip of tender documents)',
    D % '322536', 'other', '2024-08-09 (page date)',
    'The invitation PDF inside the zip: South West and Midlands requirement for service from August 2027 (or earlier at NESO discretion), five-year contract (PDF p.1); expiry July 2032 (PDF p.9); ITT Part 2 deadline 19 May 2025, contract award November 2025 (planned).')
src('northres', 'Results of the Electricity System Restoration Tender for the Northern Region 2022-25 (NESO letter, 4 May 2021)',
    D % '191171', 'decision', '2021-05-04',
    'One-page letter: service term 1 April 2022 to 31 March 2025, 24/7 year round, availability-only payment per settlement period, time to synchronise 2 hours; eight providers selected at a total cost of 53.8 million GBP for three years.')
src('swmres', 'Results of the Black Start Tender for the South West and Midlands 2022-27 (NESO letter, 9 November 2020)',
    D % '179711', 'decision', '2020-11-09',
    'One-page letter: service term 1 July 2022 to 30 June 2027, 24/7 year round, availability-only payment per settlement period, time to synchronise 2 hours; six providers selected at a total cost of 84.2 million GBP for five years.')
src('foi', 'NESO response to information request FOI/25/169 (11 December 2025)', D % '375156', 'other', '2025-12-11',
    'PDF p.3: restoration services are procured by open tender wherever possible since 2019; the typical contract period is five years; the Restoration Standard must be met by 31 December 2026; 27 generators were then contracted; technologies include synchronous plant, batteries, wind and HVDC interconnectors.')
# existing sources used
Y1PAGE, Y4PAGE, ITT_R3, ITT_LT, DFC, RESTPAGE, ESRS = 'SRC-0163', 'SRC-0164', 'SRC-0310', 'SRC-0311', 'SRC-0309', 'SRC-0172', 'SRC-0034'
DESIGN = 'SRC-0042'

# ---------------------------------------------------------------- citations
CITS = []


def cite(table, key, field, source, locator, support, conf, note):
    CITS.append(dict(table_name=table, record_key=key, field_name=field, source_id=source, locator=locator,
                     support=support, confidence=conf, quote_or_note=note))


# ---------------------------------------------------------------- lookups
LKU = [dict(code='gva_s', label='GVA.s',
            definition='Gigavolt-ampere-seconds: the unit in which NESO measures inertia (kinetic energy stored in rotating plant or provided by grid-forming equipment).',
            source_id=S['r3faq'])]
LKM = [dict(code='compliance_deadline', label='Compliance deadline',
            definition='A date by which a legal, licence or regulatory standard that shapes the mechanism must be met, for example the Electricity System Restoration Standard.',
            source_id=ESRS)]
LKC = [dict(code='innovation_project', label='Innovation project',
            definition='A time-limited research or demonstration project, for example one funded through the Ofgem Network Innovation Competition, that tests an arrangement or technology rather than procuring a service on a continuing basis. It has no market, technical or scheme tables.',
            source_id=DESIGN, has_market_info='no', has_technical='no', has_instrument_info='no', has_scheme_info='no',
            has_charge_info='no')]
LKP = [
    dict(code='awarded_contract_value', label='Awarded contract value',
         definition='The total value NESO states for the contracts it awarded in one tender round, usually an anticipated or estimated figure over the contract term. Unit gbp_million. Qualify by round and basis.',
         source_id=S['r3faq']),
    dict(code='contracts_awarded', label='Contracts awarded',
         definition='The number of contracts NESO states it awarded in one tender round. Unit count.',
         source_id=Y1PAGE),
    dict(code='providers_awarded', label='Providers awarded',
         definition='The number of providers that received a contract in one tender round, as NESO states it. Unit count.',
         source_id=Y1PAGE),
    dict(code='estimated_consumer_benefit', label='Estimated consumer benefit',
         definition='The benefit to consumers that NESO expects from a contracted portfolio, stated as an upper figure. Unit gbp_million.',
         source_id=Y1PAGE),
    dict(code='notice_period', label='Notice period',
         definition='The time between NESO issuing an instruction and the provider having to start to act on it, as the service design states it. The value stored is the longest notice the service allows. Qualify by instruction type.',
         source_id=DFC),
    dict(code='min_contract_size', label='Minimum contract size',
         definition='The smallest capacity the service will contract from one unit. Unit mw.', source_id=DFC),
    dict(code='stable_import_limit_min', label='Stable import limit, lower end',
         definition='The lower end of the range in which a unit\'s stable import limit (its lowest stable demand, a negative number for import) must fall to qualify for a demand-side service. Unit mw.',
         source_id=DFC),
    dict(code='stable_import_limit_max', label='Stable import limit, upper end',
         definition='The upper end of the range in which a unit\'s stable import limit must fall to qualify for a demand-side service. Unit mw.',
         source_id=DFC),
]

# ---------------------------------------------------------------- sub-markets SUB-001100..
SUBS = []
SM = {}


def sub(key, mech, name, lo, hi, lead, freq, start, end, status, notes, ext=''):
    sid = 'SUB-%06d' % (1100 + len(SUBS))
    SUBS.append(dict(sub_market_id=sid, mechanism_id=mech, sub_market_type='allocation_round', name=name,
                     external_code=ext, min_contract_length=lo, max_contract_length=hi, procurement_lead_time=lead,
                     procurement_frequency=freq, delivery_start_date=start, delivery_end_date=end, status=status,
                     status_as_of=TODAY if status else '', notes=notes, record_status='proposed'))
    SM[key] = sid
    return sid


# --- Y-1 rounds (MEC-0022)
r1 = sub('y1r1', 'MEC-0022', 'Round 1 (delivery year 2025/26)', 'P1Y', 'P1Y', 'P1Y', 'annual', '2025-10-01',
         '2026-09-30', 'closed',
         'First round: ITT launched 3 October 2023, tenders received 31 May 2024, awards announced 22 November 2024 (5 contracts, 5 providers, about 5 GVA.s, anticipated 25.4 million GBP). One delivery year only per bid. The delivery year ended on 30 September 2026. The lead time is the stated approximate gap between award and the delivery year.')
r2 = sub('y1r2', 'MEC-0022', 'Round 2 (delivery year 2026/27)', 'P1Y', 'P1Y', 'P1Y', 'annual', '2026-10-01',
         '2027-09-30', 'live',
         'Second round: ITT launched 17 January 2025 for 15 GVA.s; awards announced 24 February 2026 (5 contracts across 4 providers, 7.3 GVA.s, estimated 10.3 million GBP). Delivery runs 1 October 2026 to 30 September 2027.')
r3 = sub('y1r3', 'MEC-0022', 'Round 3 (delivery year 2027/28, option to 2028/29)', 'P1Y', 'P2Y', 'P1Y', 'annual',
         '2027-10-01', '2028-09-30', 'planned',
         'Third round: bidders priced a one-year term (1 October 2027 to 30 September 2028) and a two-year term (to 30 September 2029); NESO reserved the right to award either. Awards were published on 27 November 2026 (15 contracts, nine providers, 18.1 GVA.s, estimated 31.0 million GBP), and only one-year contracts were awarded, so delivery ends 30 September 2028. The stored range is the range offered.')
r4 = sub('y1r4', 'MEC-0022', 'Round 4 (delivery year 2028/29, option to 2029/30)', 'P1Y', 'P2Y', 'P1Y', 'annual',
         '2028-10-01', '', 'planned',
         'Fourth round, at expression-of-interest stage: NESO proposes a one-year contract (1 October 2028 to 30 September 2029) or a two-year contract (to 30 September 2030), with separate prices, and may award either or a mix. The proposal is being consulted on, so the range may change. Delivery end date left blank because it depends on the contract length awarded. Indicative target 15 GVA.s.')
# --- Y-4 (MEC-0023)
lt = sub('lt2029', 'MEC-0023', 'Long-term 2029 tender (stability, voltage and restoration)', '', 'P11Y', '', 'ad_hoc',
         '2029-04-01', '2040-03-31', 'planned',
         'First long-term (Y-4) tender, run as a bundled stability, voltage and restoration procurement. Services from 1 April 2029; version 5 of the Instructions to Tenderers moves the initial contract end to 31 March 2040 (earlier text, and a table still in V5, say 31 March 2039), with extension options in the contract. Bids with a later start up to a backstop of 31 March 2032 are accepted, so shorter contracts are possible and no minimum is stored. Tender deadline 1 June 2026 (V5); contract award planned July 2027.')
# --- DfC (MEC-0020)
dfc = sub('dfc', 'MEC-0020', 'Demand for Constraints tender 2027 (delivery 2028 to 2037)', '', 'P10Y', '', 'ad_hoc', '',
          '2037-12-31', 'planned',
          'Contracts of up to 10 years that must end by December 2037; service can start as early as 2028 (up to 150 MW in 2028, then up to 300 MW); a break clause is proposed from the end of 2032 so NESO can review value after 2032. Contracts are not to be extended. Planned: consultation March 2027, EOI and technical qualification June 2027, ITT October 2027, award April 2028. The start date is not stored because only the year is given.')
# --- restoration (MEC-0024)
north = sub('rnorth', 'MEC-0024', 'Northern tender (launched 2022; Scotland, North West and North East England, Wales)',
            'P5Y', 'P5Y', '', 'ad_hoc', '2025-11-01', '', '',
            'Five-year contract for service commencing 1 November 2025 or earlier at NESO discretion. ITT Part 2 deadline 2 February 2024, contract award planned May 2024. The page lists no results for this tender, so status is left blank. End date not stored (only the start and five-year length are stated).')
se = sub('rse', 'MEC-0024', 'South East tender (launched 2022)', 'P5Y', 'P5Y', '', 'ad_hoc', '2025-07-01', '', '',
         'Five-year contract for service commencing 1 July 2025 or earlier, to run until July 2030. ITT Part 2 deadline 31 August 2023, contract award planned December 2023. The first tender to use Distributed ReStart outputs. The page lists no results, so status is left blank.')
swm = sub('rswm', 'MEC-0024', 'South West and Midlands tender 2024', 'P5Y', 'P5Y', '', 'ad_hoc', '', '', '',
          'Five-year contract for service from August 2027 (or earlier at NESO discretion) with expiry July 2032. ITT Part 2 deadline 19 May 2025, contract award planned November 2025. Start and end dates are given by month only, so they are not stored. The page lists no results, so status is left blank.')
wind = sub('rwind', 'MEC-0024', 'Nationwide wind tender (one-off)', 'P5Y', 'P6Y6M', '', 'ad_hoc', '', '', 'closed',
           'One-off tender for wind farms: service starting by December 2026 for up to 6.5 years, or by December 2028 for 5 years (or earlier at NESO discretion). NESO announced on 27 March 2024 that no contract was awarded because the solutions were not judged economic and efficient.')
nrth20 = sub('rnorth20', 'MEC-0024',
             'Northern region tender, 2020 event (service 2022-25; North West, North East and Scotland)', 'P3Y', 'P3Y',
             '', 'ad_hoc', '2022-04-01', '2025-03-31', 'closed',
             'Earlier Northern event, results letter dated 4 May 2021: eight providers selected at a total of 53.8 million GBP over three years; 24/7 year round; availability-only payment per settlement period; time to synchronise two hours.')
swm19 = sub('rswm19', 'MEC-0024', 'South West and Midlands tender, 2019 event (service 2022-27)', 'P5Y', 'P5Y', '',
            'ad_hoc', '2022-07-01', '2027-06-30', 'live',
            'Earlier South West and Midlands event, results letter dated 9 November 2020: six providers selected at a total of 84.2 million GBP over five years, five of them new, connecting at transmission and distribution level; 24/7 year round; availability-only payment per settlement period; time to synchronise two hours.')

# ---- SUB_MARKET citations
P1 = 'PDF p.'
for key, ks, loc, note in [
    ('y1r1', 'r1itt', 'PDF p.6 and p.8', 'One delivery year, 1 October 2025 to 30 September 2026.'),
    ('y1r2', 'r2itt', 'PDF p.6', 'Service delivery 1 October 2026 to 30 September 2027.'),
]:
    sid = SM[key]
    for f in ('min_contract_length', 'max_contract_length', 'delivery_start_date', 'delivery_end_date'):
        cite('sub_market', sid, f, S[ks], loc, 'supports', 'high' if 'date' in f else 'medium',
             note + ' The contract covers one delivery year.' if 'length' in f else note)
    if key == 'y1r2':
        cite('sub_market', sid, 'status', Y1PAGE, 'Round 2 section, step 4 complete', 'supports', 'medium',
             'Awards announced; the delivery year 1 October 2026 to 30 September 2027 is running on 16 December 2026.')
for key, loc in (('y1r1', 'PDF p.7, section 1 (Round 3 ITT, same design)'), ('y1r2', 'PDF p.7, section 1 (Round 3 ITT, same design)')):
    cite('sub_market', SM[key], 'procurement_lead_time', ITT_R3, loc, 'supports', 'medium',
         'Award about one year before the delivery year, stated as the design of the market.')
    cite('sub_market', SM[key], 'procurement_frequency', ITT_R3, loc, 'supports', 'high',
         'The market runs annual tender rounds.')
cite('sub_market', r1, 'status', S['r1itt'], 'PDF p.8', 'supports', 'medium',
     'The delivery year 1 October 2025 to 30 September 2026 has ended on 16 December 2026; stored as closed.')
# round 3
cite('sub_market', r3, 'min_contract_length', ITT_R3, 'PDF p.7 (section 1) and p.8 (table 1)', 'supports', 'high',
     'One delivery year (2027 to 2028) is the base bid.')
cite('sub_market', r3, 'max_contract_length', ITT_R3, 'PDF p.7 (section 1) and p.8 (table 1)', 'supports', 'high',
     'Bidders were also asked to price a two-year delivery period to 30 September 2029.')
cite('sub_market', r3, 'delivery_start_date', S['r3res'], 'Results sheet, Start Date column', 'supports', 'high',
     'Every solution row shows a start date of 1 October 2027.')
cite('sub_market', r3, 'delivery_start_date', ITT_R3, 'PDF p.8, table 1', 'supports', 'high',
     'Service delivery period from 1 October 2027.')
cite('sub_market', r3, 'delivery_end_date', ITT_R3, 'PDF p.8, table 1', 'supports', 'medium',
     'One-year option ends 30 September 2028; the two-year option, not awarded, would have run to 30 September 2029.')
cite('sub_market', r3, 'delivery_end_date', S['r3faq'], 'PDF p.2', 'supports', 'high',
     'The optimisation awarded only one-year contracts, so the end date is the one-year end.')
cite('sub_market', r3, 'status', Y1PAGE, 'Round 3 section, step 4 complete', 'supports', 'medium',
     'Awarded; delivery has not started (from 1 October 2027).')
cite('sub_market', r3, 'procurement_lead_time', ITT_R3, 'PDF p.7', 'supports', 'medium', 'Award about one year before the delivery year.')
cite('sub_market', r3, 'procurement_frequency', ITT_R3, 'PDF p.7', 'supports', 'high', 'Annual tender rounds.')
# round 4
cite('sub_market', r4, 'min_contract_length', S['r4itt'], 'PDF p.8, table 1', 'supports', 'medium',
     'One-year option 1 October 2028 to 30 September 2029; proposed and under consultation.')
cite('sub_market', r4, 'max_contract_length', S['r4itt'], 'PDF p.8, table 1', 'supports', 'medium',
     'Two-year option to 30 September 2030; proposed and under consultation.')
cite('sub_market', r4, 'delivery_start_date', S['r4itt'], 'PDF p.8, table 1', 'supports', 'high', 'Both options start on 1 October 2028.')
cite('sub_market', r4, 'status', Y1PAGE, 'Round 4 section', 'supports', 'medium',
     'EOI stage in progress; ITT and award planned, so the round is planned.')
cite('sub_market', r4, 'procurement_lead_time', ITT_R3, 'PDF p.7', 'supports', 'medium',
     'Award about one year before the delivery year (market design wording; the Round 4 timeline gives award in October 2027 for delivery from October 2028).')
cite('sub_market', r4, 'procurement_frequency', ITT_R3, 'PDF p.7', 'supports', 'high', 'Annual tender rounds.')
# Y-4
cite('sub_market', lt, 'max_contract_length', ITT_LT, 'PDF p.6', 'supports', 'medium',
     '1 April 2029 to an initial contract end of 31 March 2040 (V5 extension) is 11 years.')
cite('sub_market', lt, 'max_contract_length', ITT_LT, 'PDF p.8, summary table', 'contradicts', 'medium',
     'The same document\'s summary table still reads service delivery 1 April 2029 to 31 March 2039 (10 years); it appears not to have been updated for V5.')
cite('sub_market', lt, 'delivery_start_date', ITT_LT, 'PDF p.6 and p.8', 'supports', 'high', 'Services from 1 April 2029; earlier starts may be offered and later starts accepted to a backstop of 31 March 2032.')
cite('sub_market', lt, 'delivery_end_date', ITT_LT, 'PDF p.6', 'supports', 'medium', 'Initial contract duration until 31 March 2040 (V5).')
cite('sub_market', lt, 'delivery_end_date', ITT_LT, 'PDF p.8, summary table', 'contradicts', 'medium', 'Table still says 31 March 2039.')
cite('sub_market', lt, 'status', Y4PAGE, 'Tender timeline, steps 5 and 6', 'supports', 'high',
     'Tender assessments ongoing; contract award planned (read 16 December 2026).')
cite('sub_market', lt, 'procurement_frequency', Y4PAGE, 'Page text', 'supports', 'low',
     'Described as the first long-term tender, with future ones possible; stored as ad hoc.')
# DfC
cite('sub_market', dfc, 'max_contract_length', DFC, 'PDF p.23', 'supports', 'medium',
     'Contracts can be up to 10 years and must end by December 2037; contract-length options statement to follow the consultation launch.')
cite('sub_market', dfc, 'delivery_end_date', DFC, 'PDF p.23 and p.7', 'supports', 'medium',
     'Must end by December 2037; delivery between 2028 and 2037.')
cite('sub_market', dfc, 'status', DFC, 'PDF p.26', 'supports', 'medium', 'Procurement planned: award April 2028 on the slide dates.')
cite('sub_market', dfc, 'procurement_frequency', DFC, 'PDF p.26', 'supports', 'low', 'A single procurement event is planned; stored as ad hoc.')
# restoration
for key, ks, loc, n in [
    ('rnorth', 'northitt', 'PDF p.1', 'Five-year contract for services commencing 1 November 2025.'),
    ('rse', 'seitt', 'PDF p.1-2', 'Five-year contract for services commencing 1 July 2025, until July 2030.'),
    ('rswm', 'swmitt', 'PDF p.1 and p.9', 'Five-year contract from August 2027, expiry July 2032.'),
]:
    for f in ('min_contract_length', 'max_contract_length'):
        cite('sub_market', SM[key], f, S[ks], loc, 'supports', 'high', n)
cite('sub_market', north, 'delivery_start_date', S['northitt'], 'PDF p.1', 'supports', 'medium',
     'Services commencing 1 November 2025 or earlier at NESO discretion; award not published so the date is the planned start.')
cite('sub_market', se, 'delivery_start_date', S['seitt'], 'PDF p.1', 'supports', 'medium',
     'Services commencing 1 July 2025 or earlier at NESO discretion; award not published so the date is the planned start.')
for key, ks in (('rnorth', 'northitt'), ('rse', 'seitt'), ('rswm', 'swmitt')):
    cite('sub_market', SM[key], 'procurement_frequency', RESTPAGE, 'Tender sections of the page', 'supports', 'low',
         'Regional one-off events; stored as ad hoc.')
for f, v in (('min_contract_length', 'five years at the low end'), ('max_contract_length', 'up to 6.5 years')):
    cite('sub_market', wind, f, S['windtitt'], 'PDF p.1', 'supports', 'high',
         'Service starting by December 2026 for up to 6.5 years, or by December 2028 for 5 years (' + v + ').')
cite('sub_market', wind, 'status', S['windres'], 'Letter p.1', 'supports', 'high', 'No contract awarded; tender completed 27 March 2024.')
cite('sub_market', wind, 'procurement_frequency', S['windtitt'], 'PDF p.1', 'supports', 'medium', 'Described as a one-off competitive procurement event.')
for f, v in (('min_contract_length', 'P3Y'), ('max_contract_length', 'P3Y'), ('delivery_start_date', '1 April 2022'),
             ('delivery_end_date', '31 March 2025')):
    cite('sub_market', nrth20, f, S['northres'], 'Letter p.1', 'supports', 'high', 'Service term 1 April 2022 to 31 March 2025 (three years).')
cite('sub_market', nrth20, 'status', S['northres'], 'Letter p.1', 'supports', 'medium', 'The service term ended on 31 March 2025.')
cite('sub_market', nrth20, 'procurement_frequency', RESTPAGE, 'Archive section', 'supports', 'low', 'A single procurement event.')
for f in ('min_contract_length', 'max_contract_length', 'delivery_start_date', 'delivery_end_date'):
    cite('sub_market', swm19, f, S['swmres'], 'Letter p.1', 'supports', 'high', 'Service term 1 July 2022 to 30 June 2027 (five years).')
cite('sub_market', swm19, 'status', S['swmres'], 'Letter p.1', 'supports', 'medium',
     'The service term runs to 30 June 2027, so it is in delivery on 16 December 2026.')
cite('sub_market', swm19, 'procurement_frequency', RESTPAGE, 'Archive section', 'supports', 'low', 'A single procurement event.')

# ---------------------------------------------------------------- parameter values PAR-001700..
PARS = []


def par(mech, subk, param, val, unit, status, source, loc, note, qual='', vf='', vt='', asof=TODAY):
    pid = 'PAR-%06d' % (1700 + len(PARS))
    PARS.append(dict(parameter_value_id=pid, mechanism_id=mech, sub_market_id=SM.get(subk, ''), parameter=param,
                     qualifier=qual, value=val, unit=unit, valid_from=vf, valid_to=vt, as_of_date=asof,
                     value_status=status, source_id=source, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', source, loc, 'supports', 'medium' if status == 'proposed' else 'high',
         note[:200] if note else qual)
    return pid


# Y-1
par('MEC-0022', 'y1r1', 'capacity_procured', '5', 'gva_s', 'final', Y1PAGE, 'Round 1 section', 'Inertia awarded for 2025/26 (about 5 GVA.s).', qual='inertia')
par('MEC-0022', 'y1r1', 'awarded_contract_value', '25.4', 'gbp_million', 'final', Y1PAGE, 'Round 1 section', 'Anticipated value of the contracts announced on 22 November 2024.', qual='anticipated value')
par('MEC-0022', 'y1r1', 'contracts_awarded', '5', 'count', 'final', Y1PAGE, 'Round 1 section', 'Five contracts to five providers (announcement of 22 November 2024).')
par('MEC-0022', 'y1r1', 'providers_awarded', '5', 'count', 'final', Y1PAGE, 'Round 1 section', 'Five providers (announcement of 22 November 2024).')
par('MEC-0022', 'y1r2', 'target_capacity', '15', 'gva_s', 'final', Y1PAGE, 'Round 2 section', 'The ITT sought 15 GVA.s of inertia for October 2026 to September 2027.', qual='inertia')
par('MEC-0022', 'y1r2', 'capacity_procured', '7.3', 'gva_s', 'final', Y1PAGE, 'Round 2 section', 'Inertia awarded on 24 February 2026.', qual='inertia')
par('MEC-0022', 'y1r2', 'awarded_contract_value', '10.3', 'gbp_million', 'final', Y1PAGE, 'Round 2 section', 'Estimated cost of the five contracts.', qual='estimated cost')
par('MEC-0022', 'y1r2', 'contracts_awarded', '5', 'count', 'final', Y1PAGE, 'Round 2 section', 'Five contracts across four providers.')
par('MEC-0022', 'y1r2', 'providers_awarded', '4', 'count', 'final', Y1PAGE, 'Round 2 section', 'Five contracts across four providers.')
par('MEC-0022', 'y1r3', 'target_capacity', '15', 'gva_s', 'final', ITT_R3, 'PDF p.8, table 1', 'Requirement of 15 GVA.s of inertia for 2027 to 2028, which NESO could exceed or fall short of by bids.', qual='inertia')
par('MEC-0022', 'y1r3', 'capacity_procured', '18.1', 'gva_s', 'final', S['r3faq'], 'PDF p.1', 'Procured against the 15 GVA.s target because an extra 3.1 GVA.s was economic.', qual='inertia')
par('MEC-0022', 'y1r3', 'awarded_contract_value', '31.0', 'gbp_million', 'final', Y1PAGE, 'Round 3 section, step 4', 'Estimated total contract cost.', qual='estimated total contract cost')
par('MEC-0022', 'y1r3', 'estimated_consumer_benefit', '112.6', 'gbp_million', 'final', Y1PAGE, 'Round 3 section, step 4', 'NESO expects consumer benefits of up to this amount from the contracted portfolio.', qual='up to')
par('MEC-0022', 'y1r3', 'contracts_awarded', '15', 'count', 'final', Y1PAGE, 'Round 3 section, step 4', 'Fifteen contracts across nine providers, including five grid-forming battery contracts.')
par('MEC-0022', 'y1r3', 'providers_awarded', '9', 'count', 'final', Y1PAGE, 'Round 3 section, step 4', 'Fifteen contracts across nine providers.')
par('MEC-0022', 'y1r4', 'target_capacity', '15', 'gva_s', 'proposed', S['r4itt'], 'PDF p.8, table 1', 'Current target for 1 October 2028 to 30 September 2029; the 2029/30 requirement is not yet set.', qual='inertia, 2028/29')
# restoration
par('MEC-0024', 'rnorth20', 'awarded_contract_value', '53.8', 'gbp_million', 'final', S['northres'], 'Letter p.1', 'Total cost of eight providers over the three-year term.', qual='three-year term')
par('MEC-0024', 'rnorth20', 'providers_awarded', '8', 'count', 'final', S['northres'], 'Letter p.1', 'Eight providers selected.')
par('MEC-0024', 'rswm19', 'awarded_contract_value', '84.2', 'gbp_million', 'final', S['swmres'], 'Letter p.1', 'Total cost of six providers over the five-year term.', qual='five-year term')
par('MEC-0024', 'rswm19', 'providers_awarded', '6', 'count', 'final', S['swmres'], 'Letter p.1', 'Six providers selected, five of them new.')
par('MEC-0024', 'rwind', 'contracts_awarded', '0', 'count', 'final', S['windres'], 'Letter p.1', 'No contracts were awarded in the one-off wind tender.')
# DfC
par('MEC-0020', 'dfc', 'capacity_limit', '150', 'mw', 'proposed', DFC, 'PDF p.23 and p.25', 'Up to 150 MW in 2028; NESO proposes to procure up to 300 MW in total.', qual='maximum contracted capacity', vf='2028-01-01', vt='2028-12-31')
par('MEC-0020', 'dfc', 'capacity_limit', '300', 'mw', 'proposed', DFC, 'PDF p.23 and p.25', 'Up to 300 MW thereafter, with contracts ending by December 2037.', qual='maximum contracted capacity', vf='2029-01-01', vt='2037-12-31')
par('MEC-0020', '', 'notice_period', '2', 'minute', 'proposed', DFC, 'PDF p.15', 'Final physical notification not zero: notice to offer or bid of 2 minutes or less.', qual='non-zero FPN (notice to offer/bid)')
par('MEC-0020', '', 'notice_period', '15', 'minute', 'proposed', DFC, 'PDF p.15 and p.9', 'Zero FPN: notice to deviate from zero of 15 minutes or less (set to 15 in the 20 October 2026 update).', qual='zero FPN (notice to deviate from zero)')
par('MEC-0020', '', 'min_activation_period', '1', 'minute', 'proposed', DFC, 'PDF p.15', 'Non-zero FPN: activation period of at least 1 minute (table wording: minimum 1 minute).', qual='non-zero FPN; lower bound as the slide states it')
par('MEC-0020', '', 'recovery_period', '1', 'minute', 'proposed', DFC, 'PDF p.15', 'Non-zero FPN: recovery period of at most 1 minute.', qual='non-zero FPN; upper limit')
par('MEC-0020', '', 'min_activation_period', '480', 'minute', 'proposed', DFC, 'PDF p.15', 'Zero FPN: minimum non-zero time of 0 to 8 hours (longest declaration 8 hours).', qual='zero FPN; upper limit on the declaration (MNZT)')
par('MEC-0020', '', 'recovery_period', '240', 'minute', 'proposed', DFC, 'PDF p.15', 'Zero FPN: minimum zero time of 0 to 4 hours (longest declaration 4 hours).', qual='zero FPN; upper limit on the declaration (MZT)')
par('MEC-0020', '', 'min_contract_size', '1', 'mw', 'proposed', DFC, 'PDF p.15', 'Non-zero FPN: minimum contract size 1 MW.', qual='non-zero FPN')
par('MEC-0020', '', 'stable_import_limit_min', '-25', 'mw', 'proposed', DFC, 'PDF p.15', 'Zero FPN: minimum contract size is set by the stable import limit, which must lie between -25 MW and 0 MW.', qual='zero FPN')
par('MEC-0020', '', 'stable_import_limit_max', '0', 'mw', 'proposed', DFC, 'PDF p.15', 'Zero FPN: stable import limit must lie between -25 MW and 0 MW.', qual='zero FPN')

# ---------------------------------------------------------------- milestones MIL-000600..
MILS = []


def mil(mech, subk, mtype, date, prec, status, source, loc, note):
    mid = 'MIL-%06d' % (600 + len(MILS))
    MILS.append(dict(milestone_id=mid, mechanism_id=mech, sub_market_id=SM.get(subk, ''), milestone_type=mtype,
                     milestone_date=date, date_precision=prec, date_status=status, source_id=source, notes=note,
                     record_status='proposed'))
    cite('milestone', mid, 'milestone_date', source, loc, 'supports', 'high' if status == 'actual' else 'medium', note[:160])
    return mid


mil('MEC-0022', 'y1r4', 'launched', '2027-02-01', 'month', 'planned', S['r4itt'], 'PDF p.12 timeline', 'Round 4 invitation to tender, planned for the week commencing 14 February 2027 (indicative).')
mil('MEC-0022', 'y1r4', 'application_window_closed', '2027-05-26', 'day', 'planned', S['r4itt'], 'PDF p.12 timeline', 'Round 4 tender submission deadline (indicative).')
mil('MEC-0022', 'y1r4', 'results_published', '2027-10-01', 'month', 'planned', S['r4itt'], 'PDF p.12 timeline', 'Round 4 contract award, planned for October 2027 (indicative).')
mil('MEC-0023', 'lt2029', 'application_window_closed', '2026-06-01', 'day', 'actual', ITT_LT, 'PDF p.11 (V5)', 'Tender submission deadline after NESO extended it twice (V4: 1 May 2026, V5: 1 June 2026, 12:00); the page shows the ITT stage complete.')
mil('MEC-0023', 'lt2029', 'results_published', '2027-07-01', 'month', 'planned', ITT_LT, 'PDF p.11 (V5)', 'Contract award planned for July 2027 in the V5 timeline; the page still shows the award as planned.')
mil('MEC-0020', 'dfc', 'application_window_opened', '2027-06-01', 'month', 'planned', DFC, 'PDF p.26', 'EOI and technical qualification launch, planned June 2027.')
mil('MEC-0020', 'dfc', 'application_window_opened', '2027-10-01', 'month', 'planned', DFC, 'PDF p.26', 'Invitation to tender launch, planned October 2027.')
mil('MEC-0020', 'dfc', 'results_published', '2028-04-01', 'month', 'planned', DFC, 'PDF p.26', 'Contract award, planned April 2028 after tender assessment in January and February 2028.')
mil('MEC-0020', 'dfc', 'first_delivery', '2028-01-01', 'year', 'planned', DFC, 'PDF p.23', 'Service delivery can start as early as 2028 (up to 150 MW in 2028).')
mil('MEC-0024', '', 'compliance_deadline', '2026-12-31', 'day', 'planned', ESRS, 'Page text', 'Deadline by which NESO must be able to meet the Electricity System Restoration Standard (restore 100% of demand within five days, 60% of regional demand within 24 hours).')
mil('MEC-0024', 'rwind', 'results_published', '2024-03-27', 'day', 'actual', S['windres'], 'Letter p.1', 'Results letter: no contract awarded in the one-off nationwide wind tender.')
mil('MEC-0024', 'rnorth20', 'results_published', '2021-05-04', 'day', 'actual', S['northres'], 'Letter p.1', 'Results letter for the Northern region 2022-25 event: eight providers, 53.8 million GBP.')
mil('MEC-0024', 'rswm19', 'results_published', '2020-11-09', 'day', 'actual', S['swmres'], 'Letter p.1', 'Results letter for the South West and Midlands 2022-27 event: six providers, 84.2 million GBP.')
cite('lk_milestone_type', 'compliance_deadline', 'definition', ESRS, 'Page text', 'supports', 'medium',
     'The Restoration Standard compliance date is the example event.')
cite('lk_unit', 'gva_s', 'definition', S['r3faq'], 'PDF p.1', 'supports', 'high', 'Inertia is procured and reported in GVA.s.')
cite('lk_mechanism_class', 'innovation_project', 'definition', DESIGN, '', 'context', 'medium', 'Internal vocabulary decision (R-134).')

# ---------------------------------------------------------------- delivery windows DWN-000700..
DWS = []


def dwin(mech, subk, name, start, end, source, loc, note):
    wid = 'DWN-%06d' % (700 + len(DWS))
    DWS.append(dict(window_id=wid, mechanism_id=mech, sub_market_id=SM[subk], window_name=name, start_time=start,
                    end_time=end, end_offset_days='', days_applicable='', valid_from='', valid_to='', source_id=source,
                    notes=note, record_status='proposed'))
    cite('delivery_window', wid, '*', source, loc, 'supports', 'high', note[:160])


dwin('MEC-0024', 'rnorth20', 'All day, year round', '00:00', '24:00', S['northres'], 'Letter p.1',
     'Service period stated as 24/7 year round (service term 1 April 2022 to 31 March 2025).')
dwin('MEC-0024', 'rswm19', 'All day, year round', '00:00', '24:00', S['swmres'], 'Letter p.1',
     'Service period stated as 24/7 year round (service term 1 July 2022 to 30 June 2027).')

# ---------------------------------------------------------------- relationship REL-0510
RELS = [dict(relationship_id='REL-0510', from_mechanism_id='MEC-0023', to_mechanism_id='MEC-0024',
             relationship_type='coupled_with', valid_from='', valid_to='', source_id=ITT_LT,
             notes='The Long-term 2029 tender buys stability, voltage and restoration services in one bundled procurement; the restoration part seeks anchor (primary) and top-up services from 1 April 2029.',
             record_status='proposed')]
cite('mechanism_relationship', 'REL-0510', '*', ITT_LT, 'PDF p.6', 'supports', 'high',
     'The tender is a simultaneous procurement of stability, voltage and restoration services.')

# ---------------------------------------------------------------- edits
mech = {r['mechanism_id']: r for r in rd('MECHANISM')}
desc = {r['mechanism_id']: r for r in rd('DESCRIPTION')}
tech = {r['mechanism_id']: r for r in rd('TECHNICAL')}
srcrows = {r['source_id']: r for r in rd('SOURCES')}

MEC_E = []
for m in ('MEC-0022', 'MEC-0023', 'MEC-0024'):
    MEC_E.append((m, 'status_as_of', mech[m]['status_as_of'], TODAY))
    cite('mechanism', m, 'status_as_of', {'MEC-0022': Y1PAGE, 'MEC-0023': Y4PAGE, 'MEC-0024': RESTPAGE}[m],
         'Page re-read 16 December 2026', 'supports', 'medium',
         'Status re-checked on 16 December 2026: ' + {
             'MEC-0022': 'Round 3 awarded, Round 4 at EOI.',
             'MEC-0023': 'tender assessments ongoing, contract award still planned.',
             'MEC-0024': 'regional tenders listed, ESR Standard deadline 31 December 2026.'}[m])
MEC_E.append(('MEC-0025', 'mechanism_class', mech['MEC-0025']['mechanism_class'], 'innovation_project'))
cite('mechanism', 'MEC-0025', 'mechanism_class', 'SRC-0171', 'Project page', 'supports', 'high',
     'An innovation project that ran January 2019 to October 2023 and closed; not a service NESO buys.')
cite('mechanism', 'MEC-0025', 'mechanism_class', 'SRC-0191', 'Project page', 'supports', 'high',
     'Funded through the Ofgem Network Innovation Competition; a project with workstreams and a closedown report.')

DESC_E = []
d22 = ("The mid-term (Y-1) stability market is NESO's tender route for buying stability services, measured as inertia in GVA.s (gigavolt-ampere-seconds), about a year ahead of delivery. "
       "Providers register interest first and are then invited to tender for a delivery year running October to September. "
       "Round 1 awarded five contracts for 5 GVA.s on 22 November 2024 for October 2025 to September 2026, and round 2 awarded 7.3 GVA.s to four providers on 24 February 2026 for October 2026 to September 2027. "
       "Round 3, for 2027/28, has been awarded: 15 contracts to nine providers for 18.1 GVA.s, with a results table published on 27 November 2026 and delivery from 1 October 2027; bids could be priced for one or two delivery years, but every award was a one-year contract. "
       "Round 4, for 2028/29, is at its expression-of-interest stage (deadline 29 January 2027); NESO proposes one-year contracts to 30 September 2029 or two-year contracts to 30 September 2030, or a mix of the two.")
d23 = ("The long-term (Y-4) stability market is NESO's route for buying stability services years ahead; its first tender is for services from 2029. "
       "The tender is run as a simultaneous procurement that bundles stability, voltage and restoration needs, and is the first long-term tender under both the stability and reactive power markets. "
       "After the expression of interest stage (deadline 28 April 2025) and an invitation to tender launch notice on 18 July 2025, tenders closed on 1 June 2026 once NESO had extended the deadline. "
       "NESO's assessment of tenders is under way: the latest published timeline plans the contract award for July 2027, and the page still shows the award as planned. "
       "Services start from 1 April 2029 with an initial contract end of 31 March 2040 under the latest tender instructions.")
d24 = ("Restoration Services (formerly Black Start) are what NESO contracts so that electricity can be restored in an orderly way after a total or partial shutdown of the national transmission system. "
       "Providers are power generating modules or HVDC systems able to restart without external supplies; in a shutdown they restart, energise sections of the transmission and distribution networks and restore enough demand to create a stable power island, under the control room's instruction and a site-specific restoration plan. "
       "Since 2019 NESO has bought the service by open tender wherever it can, normally on five-year contracts, through regional events (Northern, South East, South West and Midlands) and a one-off nationwide wind tender that closed in March 2024 with no contract awarded. "
       "Providers receive an availability payment per settlement period, may be offered contribution sums towards capital works at new or refurbishing plant, and have delivery tested at least every three years. "
       "NESO must be able to meet the Electricity System Restoration Standard by 31 December 2026.")
for m, new in (('MEC-0022', d22), ('MEC-0023', d23), ('MEC-0024', d24)):
    DESC_E.append((m, 'summary_paragraph', desc[m]['summary_paragraph'], new))
for m, ks, loc, n in [
    ('MEC-0022', S['r3faq'], 'PDF p.2', 'Round 3 awards were all one-year contracts although two-year bids were invited.'),
    ('MEC-0022', S['r4itt'], 'PDF p.8, p.12', 'Round 4 one-year and two-year options and the indicative timeline.'),
    ('MEC-0023', ITT_LT, 'PDF p.6, p.11', 'Tender deadline 1 June 2026, award planned July 2027, contract end 31 March 2040 (V5).'),
    ('MEC-0023', Y4PAGE, 'Tender timeline', 'Award still shown as planned on 16 December 2026.'),
    ('MEC-0024', S['windres'], 'Letter p.1', 'No contract awarded in the nationwide wind tender.'),
    ('MEC-0024', S['foi'], 'PDF p.3', 'Open tender since 2019, five-year typical contract period, Restoration Standard to be met by 31 December 2026.'),
    ('MEC-0024', ESRS, 'Page text', 'Compliance deadline 31 December 2026.'),
]:
    cite('description', m, 'summary_paragraph', ks, loc, 'supports', 'high', n)

TECH_E = [('MEC-0020', 'max_time_to_full_delivery_s', tech['MEC-0020']['max_time_to_full_delivery_s'], '1800'),
          ('MEC-0020', 'notes', tech['MEC-0020']['notes'],
           'All units are BM registered and dispatched via Bid-Offer Acceptances. The 20 October 2026 slides set a time to full delivery of 30 minutes or less (relaxed from 10 minutes). Other design parameters (notice, activation and recovery periods, minimum contract size) differ for units with a zero and a non-zero final physical notification and are in PARAMETER_VALUES.')]
cite('technical', 'MEC-0020', 'max_time_to_full_delivery_s', DFC, 'PDF p.15 and p.9', 'supports', 'high',
     'Time to full delivery 30 minutes or less (the earlier 10 minutes was struck out and replaced); a design proposal ahead of the consultation.')
cite('technical', 'MEC-0020', 'notes', DFC, 'PDF p.15 (rendered slide image)', 'supports', 'high', 'Slide 15 table read from the page image; the text layer loses the columns.')

SRC_E = [('SRC-0309', 'notes', srcrows['SRC-0309']['notes'],
          srcrows['SRC-0309']['notes'].replace(
              'The technical-parameter table on p.15 lost its column layout in text extraction and is not used.',
              'The technical-parameter table on p.15 was read from the rendered slide: notice 2 minutes (non-zero FPN) or 15 minutes (zero FPN), time to full delivery 30 minutes, activation and recovery periods, minimum contract size 1 MW or a stable import limit between -25 MW and 0 MW. PDF p.23: contracts up to 10 years, ending by December 2037; PDF p.25: up to 300 MW (150 MW in 2028); PDF p.26: planned dates.')),
         ('SRC-0163', 'accessed_date', srcrows['SRC-0163']['accessed_date'], TODAY),
         ('SRC-0164', 'accessed_date', srcrows['SRC-0164']['accessed_date'], TODAY),
         ('SRC-0172', 'accessed_date', srcrows['SRC-0172']['accessed_date'], TODAY)]
assert SRC_E[0][2] != SRC_E[0][3]

# ---------------------------------------------------------------- write main drafts
write(APP, 'SOURCES', hdr('SOURCES'), SRCS)
write(APP, 'LK_UNIT', hdr('LK_UNIT'), LKU)
write(APP, 'LK_MILESTONE_TYPE', hdr('LK_MILESTONE_TYPE'), LKM)
write(APP, 'LK_MECHANISM_CLASS', hdr('LK_MECHANISM_CLASS'), LKC)
write(APP, 'LK_PARAMETER', hdr('LK_PARAMETER'), LKP)
write(APP, 'SUB_MARKET', hdr('SUB_MARKET'), SUBS)
write(APP, 'PARAMETER_VALUES', hdr('PARAMETER_VALUES'), PARS)
write(APP, 'MILESTONE', hdr('MILESTONE'), MILS)
write(APP, 'DELIVERY_WINDOW', hdr('DELIVERY_WINDOW'), DWS)
write(APP, 'MECHANISM_RELATIONSHIP', hdr('MECHANISM_RELATIONSHIP'), RELS)
edits(APP, 'MECHANISM', 'mechanism_id', MEC_E)
edits(APP, 'DESCRIPTION', 'mechanism_id', DESC_E)
edits(APP, 'TECHNICAL', 'mechanism_id', TECH_E)
edits(APP, 'SOURCES', 'source_id', SRC_E)

# ---------------------------------------------------------------- optional: duplicate-source clean-up
cits = rd('CITATIONS')
OPT_C = []
for c in cits:
    if c['source_id'] == 'SRC-0191':
        OPT_C.append((c['citation_id'], 'source_id', 'SRC-0191', 'SRC-0171'))
    if c['source_id'] == 'SRC-0190':
        OPT_C.append((c['citation_id'], 'source_id', 'SRC-0190', 'SRC-0172'))
OPT_C = [x for x in OPT_C if True]
SRC_O = []
for dup, keep in (('SRC-0191', 'SRC-0171'), ('SRC-0190', 'SRC-0172')):
    SRC_O.append((dup, 'notes', srcrows[dup]['notes'],
                  'Duplicate of ' + keep + ' (same NESO page, read the same day). Cite ' + keep + ' from now on; kept only because older rows still point here. ' + srcrows[dup]['notes']))
edits(OPT, 'CITATIONS', 'citation_id', OPT_C)
edits(OPT, 'SOURCES', 'source_id', SRC_O)
for n in ('SOURCES', 'LK_UNIT', 'LK_MILESTONE_TYPE', 'LK_MECHANISM_CLASS', 'LK_PARAMETER', 'SUB_MARKET',
          'PARAMETER_VALUES', 'MILESTONE', 'DELIVERY_WINDOW', 'MECHANISM_RELATIONSHIP'):
    pass

# ---------------------------------------------------------------- citations (written last)
CIT_ROWS = []
for i, c in enumerate(CITS):
    c['citation_id'] = 'CIT-%06d' % (15000 + i)
    CIT_ROWS.append(c)
assert len(CIT_ROWS) < 500, len(CIT_ROWS)
write(APP, 'CITATIONS', hdr('CITATIONS'), CIT_ROWS)
print('sources', len(SRCS), 'subs', len(SUBS), 'pars', len(PARS), 'mils', len(MILS), 'citations', len(CIT_ROWS))
