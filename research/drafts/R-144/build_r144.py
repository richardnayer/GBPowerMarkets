"""Build the R-144 / R-220 drafts (CfD allocation round budgets, applications value, round dates on MEC-0031).
Reads CSV/ for old values and research/drafts/R-144/source_data/ (tables read from the GOV.UK results documents);
never writes to CSV/.
Run: python research/drafts/R-144/build_r144.py
approved/ = main drafts; optional/ = overflow parameter rows (placeholder ids, see renumber_optional.py) and extras.
"""
import csv
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
APP = os.path.join(HERE, 'approved')
OPT = os.path.join(HERE, 'optional')
os.makedirs(APP, exist_ok=True)
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-16'
OGL = ('GOV.UK footer says content is available under the Open Government Licence v3.0 except where otherwise '
       'stated (Crown copyright).')
NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in '
              'site content; copies for own use only. Facts and links only; definitions are paraphrased.')
MEC = 'MEC-0031'
AR = {1: 'SUB-000200', 2: 'SUB-000201', 3: 'SUB-000202', 4: 'SUB-000203', 5: 'SUB-000204', 6: 'SUB-000205',
      7: 'SUB-000066', '7a': 'SUB-000067', 8: 'SUB-000068'}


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


# ---------------------------------------------------------------- tables read from sources (see source_data)
SD = json.load(open(os.path.join(HERE, 'source_data', 'tables.json'), encoding='utf-8'))

# ---------------------------------------------------------------- sources
SRC = []


def src(i, title, pub, url, doc_type, vd, notes, terms=OGL, stype='primary'):
    SRC.append({'source_id': f'SRC-{i}', 'title': title, 'publisher': pub, 'url': url, 'source_type': stype,
                'doc_type': doc_type, 'version_or_date': vd, 'accessed_date': TODAY, 'notes': notes,
                'reuse_terms': terms})
    return f'SRC-{i}'


S_AR7RES = src(1700, 'Contracts for Difference Allocation Round 7 results (14 January 2026, PDF)', 'ORG-0007',
               'https://assets.publishing.service.gov.uk/media/6966861de8c04eb2919f773a/contracts-for-difference-allocation-round-7-results-.pdf',
               'dataset', '2026-01-14',
               'Results of AR7 (Pots 3 and 4: offshore wind and floating offshore wind). Section (B) estimated actual monetary budget impact (2024 prices), (C) value of all applications at the administrative strike price (2012 and 2024 prices), (D) outcome by technology and clearing price, (E) saving on administrative strike price. The PDF table text is jumbled in places; sections B and C read cleanly. Publication page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-7-results')
S_AR7ARES = src(1701, 'Contracts for Difference Allocation Round 7a results (10 February 2026, PDF)', 'ORG-0007',
                'https://assets.publishing.service.gov.uk/media/698a0dc06da2dee8230a9c3a/contracts-for-difference-AR7a.pdf',
                'dataset', '2026-02-10',
                'Results of AR7a (Pots 1 and 2: all technologies except offshore wind). Section (B) estimated notional budget impact, (C) estimated actual budget impact (both 2024 prices), (D) value of all applications at the administrative strike price (2012 and 2024 prices). Read from the PDF text layer; the tables of section (E) are jumbled and not used.')
S_AR7BN = src(1702, 'CfD Allocation Round 7: Contract Budget Notice (27 October 2025)', 'ORG-0007',
              'https://assets.publishing.service.gov.uk/media/68ff773ea50917eae8b48371/cfd-ar7-contract-budget-notice.pdf',
              'decision', '2025-10-27',
              'Regulation 11 notice for AR7 (Pots 3 and 4): overall and pot budgets by delivery and valuation year (GBP million, 2024 prices; delivery years shaded in the table key), two 30 GW maxima on offshore wind, administrative strike prices 113 and 271. Table colours read from the rendered page.')
S_AR7BNOTE = src(1703, 'CfD Allocation Round 7: Contract Budget Notice accompanying note (27 October 2025)', 'ORG-0007',
                 'https://assets.publishing.service.gov.uk/media/68ff786649d08dd781b4836c/cfd-ar7-contract-budget-notice-accompanying-note.pdf',
                 'other', '2025-10-27',
                 'Explains the AR7 budget: Pot 3 GBP 900m (delivery years 2028/29 to 2030/31) and Pot 4 GBP 180m (2028/29, 2029/30), no capacity caps, support for 20 years, maxima definition of Scotland (tariff zones 1 to 12, licence areas 17 and 18).')
S_AR7REV = src(1704, 'CfD Allocation Round 7: Contract Budget Revision Notice (19 December 2025)', 'ORG-0007',
               'https://assets.publishing.service.gov.uk/media/696689cb2d61bd31479f7740/cfd-budget-revision-notice-allocation-round-7.pdf',
               'decision', '2025-12-19',
               'Regulation 12 notice raising the AR7 Pot 3 budget to GBP 1,790m (overall GBP 1,970m) with effect from 23 December 2025; Pot 4 unchanged; maxima unchanged.')
S_AR7ABN = src(1705, 'CfD Allocation Round 7a: Contract Budget Notice (8 December 2025)', 'ORG-0007',
               'https://assets.publishing.service.gov.uk/media/6936af01a6fc97b81e57434b/cfd-ar7-second-contract-budget-notice.pdf',
               'decision', '2025-12-08',
               'Regulation 11 notice for AR7a (Pots 1 and 2): pot budgets by year (GBP million, 2024 prices), a GBP 160m minimum for onshore and remote island wind, a GBP 295m maximum for solar PV, administrative strike prices. Table colours read from the rendered page.')
S_AR7ANOTE = src(1706, 'CfD Allocation Round 7a: Contract Budget Notice accompanying note (8 December 2025)', 'ORG-0007',
                 'https://assets.publishing.service.gov.uk/media/6936af1070840a535475d3fd/cfd-ar7-second-contract-budget-notice-accompanying-note.pdf',
                 'other', '2025-12-08',
                 'Explains the AR7a budget: Pot 1 GBP 295m (delivery years 2027/28, 2028/29), Pot 2 GBP 15m (2028/29, 2029/30), no capacity caps; support for 15 years except onshore wind, remote island wind and solar PV (20 years).')
S_AR7WIN = src(1707, 'CfD Allocation Rounds 7 and 7a: Application Window Notice (24 July 2025)', 'ORG-0007',
               'https://assets.publishing.service.gov.uk/media/6881f6d8f47abf78ca1d35cc/ar7-application-window-notice.pdf',
               'decision', '2025-07-24',
               'Regulation 4A notice: AR7 (established 12 November 2024) and AR7a (established 23 July 2025) both open for applications on 7 August 2025 and close on 27 August 2025; delivery and valuation years by pot.')
S_AR7AROUND = src(1708, 'CfD Allocation Round 7a: Allocation Round Notice (23 July 2025)', 'ORG-0007',
                  'https://assets.publishing.service.gov.uk/media/687a605d9b1337e9a7726bb6/ar7a-allocation-round-notice.pdf',
                  'decision', '2025-07-23',
                  'Regulation 4 notice establishing AR7a for all eligible technologies apart from offshore wind and floating offshore wind.')
S_AR1BN = src(1710, 'Budget Notice for CFD Allocation Round 1 (2 October 2014)', 'ORG-0105',
              'https://assets.publishing.service.gov.uk/media/5a7ee0c4ed915d74e33f2fb4/CFD_Budget_Notice.pdf',
              'decision', '2014-10-02',
              'Regulation 11 notice for the first round: budget release by delivery year 2015/16 to 2020/21 for Pot 1 (established technologies), Pot 2 (less established) in GBP million 2011/12 prices, Pot 3 (biomass conversion) listed without a budget, a 10 MW minimum for wave and tidal stream, inflator 1.0195. The strike-price table text is jumbled and not used. Publication page: https://www.gov.uk/government/publications/cfd-budget-notice')
S_AR1REV = src(1711, 'Budget Revision Notice for CFD Allocation Round 1 (27 January 2015)', 'ORG-0105',
               'https://assets.publishing.service.gov.uk/media/5a7ef7a4ed915d74e62279c3/150127_Budget_Revision_Notice_for_CfD_Round_One.pdf',
               'decision', '2015-01-27',
               'Regulation 12 notice: Pot 2 budget and overall budget raised by GBP 25m in each delivery year after 2016/17 (scanned PDF without a text layer; the schedule 1 table was read from the rendered page).')
S_TIMETABLE = src(1712, 'Allocation Round 8: indicative timeline scenarios for all technologies (CfD allocation round resource portal)', 'ORG-0001',
                  'https://assets.www.cfdallocationround.uk/documents/Indicative_CfD_AR8_Timetable.pdf',
                  'other', '2026-05-27 (PDF creation date)',
                  'Five scenarios (shortest to longest) for the AR8 timeline after the application window, depending on qualification reviews and appeals: dates for the notice of auction, sealed bid window, audit, budget setting, results notification and contracts. Read from the rendered pages. The publisher is taken to be NESO as the delivery body that runs the portal (the NESO guidance refers to the published timeline on it); not stated in the document. The microsite pages themselves return HTTP 403.',
                  terms='No licence or copyright statement in the document; the microsite terms were not read (the site returns HTTP 403 to automated requests).')
S_NQR = src(1713, 'CfD Allocation Round 8: Non-Qualification Review (Tier 1) Submission Guidance v2.1 (July 2026)', 'ORG-0001',
            'https://www.neso.energy/document/383346/download', 'other', '2026-07',
            'NESO guidance with the AR8 indicative key dates: qualification outcome 16 September 2026, review window 17 to 23 September, review notices 7 October 2026.',
            terms=NESO_TERMS)
S_SEALED = src(1714, 'EMR Portal Sealed Bid Submission Guidance, CfD Allocation Round 8 (version 4.0, November 2026)', 'ORG-0001',
               'https://www.neso.energy/document/383351/download', 'other', '2026-11 (v4.0 amendments dated 27 November 2026)',
               'Sealed bids go in during a five working day window set out in the Notice of Auction; the published AR8 timeline gives the window; an application with no bid by the closing date is withdrawn. Gives no dates for the window itself.',
               terms=NESO_TERMS)
S_UPDATE = src(1715, 'Contracts for Difference and Capacity Market scheme update 2026 (DESNZ, 7 December 2026)', 'ORG-0007',
               'https://assets.publishing.service.gov.uk/media/6b19801103ce23c9c0f8b2c9/cfd-cm-scheme-2026-web-optimised-version.pdf',
               'other', '2026-12-07',
               'Annual update. States that AR8 closed for applications in August 2026, the Contract Budget Notice came in November 2026, the sealed bid window and auction follow the appeals process and results come in 2027; AR8 had not concluded when written. Publication page: https://www.gov.uk/government/publications/contracts-for-difference-and-capacity-market-scheme-update-2026')

S_R = {1: 'SRC-0500', 2: 'SRC-0501', 3: 'SRC-0502', 4: 'SRC-0503', 5: 'SRC-0504', 6: 'SRC-0505'}
RES_DATE = {1: '2015-02-26', 2: '2017-09-11', 3: '2019-09-20', 4: '2022-07-07', 5: '2023-09-08', 6: '2024-09-03',
            7: '2026-01-14', '7a': '2026-02-10'}

# ---------------------------------------------------------------- lookup codes
LK = [
    {'code': 'estimated_budget_impact', 'label': 'Estimated budget impact (actual)',
     'definition': 'The delivery body\'s estimate of the monetary budget that the contracts offered in a CfD allocation round use in one financial year, per pot, if every offer is accepted. From Allocation Round 3 the "actual" figure sets negative technology values to zero (strike price below reference price); the first two rounds publish a single estimate. Unit gbp or gbp_million; price base as stated.',
     'source_id': S_AR7RES},
    {'code': 'estimated_notional_budget_impact', 'label': 'Estimated notional budget impact',
     'definition': 'The delivery body\'s estimate of the budget impact of the contracts offered in a CfD allocation round per financial year and pot including negative values (technologies whose strike price is below the reference price). The actual figure (estimated_budget_impact) floors those at zero. Unit gbp; price base as stated.',
     'source_id': S_AR7ARES},
    {'code': 'applications_value_at_asp', 'label': 'Value of applications at administrative strike price',
     'definition': 'The total value, per financial year and pot, of every application a CfD allocation round received, valued at the administrative strike price as calculated by the delivery body, before any competition. Compare with the pot budget to see how oversubscribed a round was. Unit gbp; price base as stated.',
     'source_id': S_AR7ARES},
    {'code': 'budget_minimum', 'label': 'Budget minimum',
     'definition': 'Budget a CfD contract budget notice reserves for a description of applications within a pot (a minimum), per allocation round. A hard constraint when the notice says so. Unit gbp_million.',
     'source_id': S_AR7ABN},
    {'code': 'budget_maximum', 'label': 'Budget maximum',
     'definition': 'Upper limit on budget for a description of applications within a pot (a maximum) in a CfD contract budget notice. A maximum can be purely technical, set only so that the auction separates clearing prices. Unit gbp_million.',
     'source_id': S_AR7ABN},
]
LK_OPT = [
    {'code': 'contract_budget', 'label': 'Overall CfD budget',
     'definition': 'The overall budget a CfD budget notice makes available for a delivery or valuation year of an allocation round, summed over its pots. Unit gbp_million; price base as stated.',
     'source_id': S_AR7BN},
]

# ---------------------------------------------------------------- parameter rows
PH = ['parameter_value_id', 'mechanism_id', 'sub_market_id', 'order_type_id', 'parameter', 'qualifier', 'technology',
      'zone', 'value', 'unit', 'price_base_year', 'valid_from', 'valid_to', 'as_of_date', 'value_status', 'source_id',
      'notes', 'record_status', 'last_verified_date', 'last_verified_by']


def fy(y):
    """'2028/29' or '2028/2029' -> (valid_from, valid_to)."""
    a = int(y[:4])
    return f'{a}-04-01', f'{a + 1}-03-31'


def money(v):
    return f'{v:.2f}'


class Out:
    def __init__(self, prefix, start):
        self.prefix, self.n = prefix, start
        self.rows, self.cits = [], []

    def pid(self):
        i = f'PAR-{self.n:06d}'
        self.n += 1
        return i


MAIN = Out('PAR-', 1800)
OPTO = Out('PAR-', 9001)


def par(o, rnd, parameter, qual, value, unit, year, source, locator, note, tech='', pb='', status='final',
        as_of=None, cnote=None, conf='high'):
    v_from, v_to = fy(year) if year else ('', '')
    pid = o.pid()
    o.rows.append({'parameter_value_id': pid, 'mechanism_id': MEC, 'sub_market_id': AR[rnd], 'parameter': parameter,
                   'qualifier': qual, 'technology': tech, 'value': value, 'unit': unit, 'price_base_year': pb,
                   'valid_from': v_from, 'valid_to': v_to, 'as_of_date': as_of or RES_DATE[rnd],
                   'value_status': status, 'source_id': source, 'notes': note, 'record_status': 'proposed'})
    o.cits.append(('parameter_values', pid, 'value', source, locator, 'supports', conf, cnote or note))
    return pid


def tech_for(rnd, pot):
    if rnd == 7:
        return {'Pot 3': 'offshore_wind', 'Pot 4': 'floating_offshore_wind'}.get(pot, '')
    return ''


# ---- results sections B (notional / single estimate), C (actual), D (applications at ASP)
def results_rows(o, rnd, which, pb_override=None):
    """which: 'actual' | 'notional' | 'apps' | 'apps2012'. Reads SD['results'][str(rnd)]."""
    d = SD['results'][str(rnd)]
    src_id = {7: S_AR7RES, '7a': S_AR7ARES}.get(rnd, S_R.get(rnd if isinstance(rnd, int) else 0))
    sec = d['sections']
    if which == 'actual':
        key, param = sec['actual'], 'estimated_budget_impact'
    elif which == 'notional':
        key, param = sec['notional'], 'estimated_notional_budget_impact'
    elif which == 'apps':
        key, param = sec['apps'], 'applications_value_at_asp'
    else:
        key, param = sec['apps2012'], 'applications_value_at_asp'
    pb = d['price_base'] if which != 'apps2012' else '2012'
    label = {'actual': 'estimated actual budget impact', 'notional': 'estimated notional budget impact',
             'apps': 'total value of all applications at the administrative strike price',
             'apps2012': 'total value of all applications at the administrative strike price'}[which]
    letter = d['letters'][{'actual': 'actual', 'notional': 'notional', 'apps': 'apps', 'apps2012': 'apps2012'}[which]]
    for pot, yr, val in d['tables'][key]:
        if val is None:
            continue
        loc = f'Section ({letter}), {pot}, column {yr}'
        note = f'{label.capitalize()}, {pot}, financial year {yr}, {pb} prices'
        if d.get('note_extra'):
            note += '. ' + d['note_extra']
        note += '. Values presume every offered contract is accepted.' if which in ('actual', 'notional') else '.'
        par(o, rnd, param, pot, money(val), 'gbp', yr, src_id, loc, note, tech=tech_for(rnd, pot), pb=pb)


# ---------------------------------------------------------------- MAIN: budgets from notices (AR7, AR7a)
def notice_budget(o, rnd, src_id, as_of, rows, label, extra=''):
    """rows: list of (pot, year, value, kind, note)."""
    for pot, yr, val, kind, supersede in rows:
        q = f'{pot}; {kind} year' if kind else pot
        note = f'{label}; {pot}, financial year {yr}, GBP million in 2024 prices ({kind or "year type not shaded"}).'
        if supersede:
            note += ' ' + supersede
        par(o, rnd, 'pot_budget', q, val, 'gbp_million', yr, src_id, f'Table 1, {pot}, column {yr}', note,
            tech=tech_for(rnd, pot), pb='2024', as_of=as_of)


AR7_ORIG = [('Pot 3', y, '900', k) for y, k in
            [('2028/29', 'delivery'), ('2029/30', 'delivery'), ('2030/31', 'delivery'), ('2031/32', 'valuation'),
             ('2032/33', 'valuation')]]
AR7_P4 = [('Pot 4', y, '180', k) for y, k in
          [('2028/29', 'delivery'), ('2029/30', 'delivery'), ('2030/31', 'valuation'), ('2031/32', 'valuation')]]
AR7_REV = [('Pot 3', y, '1790', k) for _, y, _, k in AR7_ORIG]
AR7A_P1 = [('Pot 1', y, '295', k) for y, k in
           [('2027/28', 'delivery'), ('2028/29', 'delivery'), ('2029/30', 'valuation'), ('2030/31', 'valuation')]]
AR7A_P2 = [('Pot 2', y, '15', k) for y, k in
           [('2028/29', 'delivery'), ('2029/30', 'delivery'), ('2030/31', 'valuation'), ('2031/32', 'valuation')]]

notice_budget(MAIN, 7, S_AR7BN, '2025-10-27', [(p, y, v, k, 'Raised by the budget revision notice of 19 December 2025 (see the row for Pot 3 revised).' if p == 'Pot 3' else '') for p, y, v, k in AR7_ORIG + AR7_P4], 'AR7 Contract Budget Notice of 27 October 2025')
notice_budget(MAIN, 7, S_AR7REV, '2025-12-19', [(p, y, v, k, 'Revised budget, effective from 23 December 2025; replaces the Pot 3 figure of GBP 900m per year in the notice of 27 October 2025. Pot 4 is unchanged.') for p, y, v, k in AR7_REV], 'AR7 Contract Budget Revision Notice of 19 December 2025')
notice_budget(MAIN, '7a', S_AR7ABN, '2025-12-08', [(p, y, v, k, '') for p, y, v, k in AR7A_P1 + AR7A_P2], 'AR7a Contract Budget Notice of 8 December 2025')

# limits (maxima and minima) in the notices
par(MAIN, 7, 'capacity_limit', 'Offshore Wind Scotland maximum (Pot 3; GW, hard constraint)', '30', 'gw', None, S_AR7BN,
    'Use of Maxima', 'Maximum on offshore wind projects in the Scotland group (tariff zones 1 to 12 or licence areas 17 and 18). Purely technical: it lets the auction clear Scotland at a separate price while keeping merit order; no relation to expected capacity. Unchanged by the revision notice of 19 December 2025.',
    tech='offshore_wind', as_of='2025-10-27')
par(MAIN, 7, 'capacity_limit', 'Offshore Wind maximum, rest of Great Britain (Pot 3; GW, hard constraint)', '30', 'gw', None, S_AR7BN,
    'Use of Maxima', 'Second maximum, on offshore wind projects outside the Scotland group (tariff zones 13 to 27, licence areas 10 to 16 and 19 to 23). Purely technical, as for the Scotland maximum.',
    tech='offshore_wind', as_of='2025-10-27')
par(MAIN, '7a', 'budget_minimum', 'Onshore wind and remote island wind minimum (Pot 1; hard constraint)', '160', 'gbp_million', None, S_AR7ABN,
    'Use of Minima and Maxima in Pot 1', 'Ring-fenced budget giving onshore and remote island wind first access within the GBP 295m Pot 1 budget, protected from competition by other technologies; unused amounts return to the general Pot 1 auction (accompanying note para 11). 2024 prices.',
    pb='2024', as_of='2025-12-08')
par(MAIN, '7a', 'budget_maximum', 'Solar PV maximum (Pot 1; hard constraint)', '295', 'gbp_million', None, S_AR7ABN,
    'Use of Minima and Maxima in Pot 1', 'Maximum on solar PV at the level of the whole Pot 1 budget, purely technical so that solar can clear at its own price. The accompanying note (para 9) calls it a non-constraining maximum while the notice calls it a hard constraint. 2024 prices.',
    tech='solar_pv', pb='2024', as_of='2025-12-08')

# ---------------------------------------------------------------- MAIN: results sections (AR7, AR7a, AR6)
results_rows(MAIN, 7, 'actual')
results_rows(MAIN, 7, 'apps')
results_rows(MAIN, '7a', 'actual')
results_rows(MAIN, '7a', 'notional')
results_rows(MAIN, '7a', 'apps')
results_rows(MAIN, 6, 'actual')
results_rows(MAIN, 6, 'apps')

# ---------------------------------------------------------------- OPTIONAL: other rounds and extras
for r in (7, '7a'):
    results_rows(OPTO, r, 'apps2012')
results_rows(OPTO, 6, 'notional')
for r in (5, 4):
    results_rows(OPTO, r, 'actual')
    results_rows(OPTO, r, 'notional')
    results_rows(OPTO, r, 'apps')
results_rows(OPTO, 3, 'actual')
results_rows(OPTO, 3, 'notional')
results_rows(OPTO, 3, 'apps')
results_rows(OPTO, 2, 'actual')
results_rows(OPTO, 2, 'apps')
results_rows(OPTO, 1, 'actual')

# AR1 total value of applications (single figure) and the AR1 budget release
par(OPTO, 1, 'applications_value_at_asp', 'All pots, valued in the 2020/21 delivery year', '1176300000', 'gbp', '2020/21', S_R[1],
    'Section (C)', 'Total value of all applications received, valued at the strike price in the 2020/21 delivery year, as calculated by National Grid (stated as GBP 1,176.3 million in 2012 prices). The first round publishes one figure, not one per year or pot.',
    pb='2012')
# overall budgets AR7, AR7a (summed) and AR1 budget release
OV7 = [('2028/29', '1080', 'delivery'), ('2029/30', '1080', 'delivery'), ('2030/31', '1080', 'delivery'),
       ('2031/32', '1080', 'valuation'), ('2032/33', '900', 'valuation')]
for y, v, k in OV7:
    par(OPTO, 7, 'contract_budget', 'Overall Budget (Pots 3 and 4)', v, 'gbp_million', y, S_AR7BN, f'Table 1, Overall Budget, column {y}',
        f'Overall Budget for AR7 as first set on 27 October 2025, GBP million in 2024 prices; the sum of the pot rows. Superseded by the revision notice of 19 December 2025 (1,970 million per year to 2031/32, 1,790 million in 2032/33).',
        pb='2024', as_of='2025-10-27')
for y, v in [('2028/29', '1970'), ('2029/30', '1970'), ('2030/31', '1970'), ('2031/32', '1970'), ('2032/33', '1790')]:
    par(OPTO, 7, 'contract_budget', 'Overall Budget (Pots 3 and 4), revised', v, 'gbp_million', y, S_AR7REV, f'Schedule 1, Table 1, Overall Budget, column {y}',
        'Revised Overall Budget for AR7, effective from 23 December 2025, GBP million in 2024 prices.', pb='2024', as_of='2025-12-19')
for y, v in [('2027/28', '295'), ('2028/29', '310'), ('2029/30', '310'), ('2030/31', '310'), ('2031/32', '15')]:
    par(OPTO, '7a', 'contract_budget', 'Overall Budget (Pots 1 and 2)', v, 'gbp_million', y, S_AR7ABN, f'Table 1, Overall Budget, column {y}',
        'Overall Budget for AR7a, GBP million in 2024 prices; the sum of the pot rows.', pb='2024', as_of='2025-12-08')
AR1_P1 = [('2015/16', '50'), ('2016/17', '65'), ('2017/18', '65'), ('2018/19', '65'), ('2019/20', '65'), ('2020/21', '65')]
AR1_P2 = [('2016/17', '155'), ('2017/18', '235'), ('2018/19', '235'), ('2019/20', '235'), ('2020/21', '235')]
AR1_OV = [('2015/16', '50'), ('2016/17', '220'), ('2017/18', '300'), ('2018/19', '300'), ('2019/20', '300'), ('2020/21', '300')]
AR1_REV_P2 = [('2017/18', '260'), ('2018/19', '260'), ('2019/20', '260'), ('2020/21', '260')]
AR1_REV_OV = [('2017/18', '325'), ('2018/19', '325'), ('2019/20', '325'), ('2020/21', '325')]
base1 = 'GBP million in 2011/12 prices (the notice says budgets are inflated by 1.0195 to a 2012 price base before bids are valued)'
for pot, rows in (('Pot 1 (established technologies)', AR1_P1), ('Pot 2 (less established technologies)', AR1_P2)):
    for y, v in rows:
        par(OPTO, 1, 'pot_budget', pot, v, 'gbp_million', y, S_AR1BN, f'Table 1, {pot}, column {y.replace("/", "/ ")}',
            f'AR1 budget release, {pot}, delivery year {y}, {base1}. Pot 2 later raised by GBP 25m a year from 2017/18 (revision notice of 27 January 2015).' if pot.startswith('Pot 2') and y >= '2017/18' else f'AR1 budget release, {pot}, delivery year {y}, {base1}.',
            as_of='2014-10-02')
for y, v in AR1_OV:
    par(OPTO, 1, 'contract_budget', 'Overall CFD Budget (2014 release)', v, 'gbp_million', y, S_AR1BN, f'Table 1, CFD Budget, column {y.replace("/", "/ ")}',
        f'AR1 overall budget release, delivery year {y}, {base1}. Raised by GBP 25m a year from 2017/18 by the revision notice of 27 January 2015.' if y >= '2017/18' else f'AR1 overall budget release, delivery year {y}, {base1}.',
        as_of='2014-10-02')
for y, v in AR1_REV_P2:
    par(OPTO, 1, 'pot_budget', 'Pot 2 (less established technologies), revised', v, 'gbp_million', y, S_AR1REV, f'Schedule 1, Pot 2, column {y.replace("/", "/ ")}',
        f'Revised AR1 Pot 2 budget, delivery year {y}, GBP million in 2011/12 prices; effective 27 January 2015, replaces the 235 of the notice of 2 October 2014.', as_of='2015-01-27')
for y, v in AR1_REV_OV:
    par(OPTO, 1, 'contract_budget', 'Overall CFD Budget (2014 release), revised', v, 'gbp_million', y, S_AR1REV, f'Schedule 1, CFD Budget, column {y.replace("/", "/ ")}',
        f'Revised AR1 overall budget, delivery year {y}, GBP million in 2011/12 prices; effective 27 January 2015, replaces the 300 of the notice of 2 October 2014.', as_of='2015-01-27')
par(OPTO, 1, 'budget_minimum', 'Wave and tidal stream minimum', '10', 'mw', None, S_AR1BN, 'Use of Maxima or Minima',
    'One minimum of 10 MW for wave and tidal stream applies to AR1, out of the GBP 100m reserved for those technologies over the first Delivery Plan period; no maxima. Stated as capacity, not money (unit mw; the code budget_minimum is otherwise in GBP million).',
    as_of='2014-10-02')

# ---------------------------------------------------------------- milestones
MH = ['milestone_id', 'mechanism_id', 'sub_market_id', 'milestone_type', 'milestone_date', 'date_precision',
      'date_status', 'source_id', 'notes', 'record_status', 'last_verified_date', 'last_verified_by']
MIL, MIL_OPT = [], []
CIT_X = []  # non-parameter citations


def mil(lst, n, rnd, typ, date, status, srcid, note, cnote, loc=''):
    mid = f'MIL-{n:06d}'
    lst.append({'milestone_id': mid, 'mechanism_id': MEC, 'sub_market_id': AR[rnd], 'milestone_type': typ,
                'milestone_date': date, 'date_precision': 'day', 'date_status': status, 'source_id': srcid,
                'notes': note, 'record_status': 'proposed'})
    CIT_X.append(('milestone', mid, '*', srcid, loc, 'supports', 'high' if status == 'actual' else 'medium', cnote))


mil(MIL, 640, 7, 'launched', '2024-11-12', 'actual', S_AR7WIN, 'AR7 (offshore wind and floating offshore wind) established by the Secretary of State; the date is stated in the application window notice.', 'Window notice says AR7 was established on 12 November 2024.', 'Opening paragraph')
mil(MIL, 641, 7, 'application_window_opened', '2025-08-07', 'actual', S_AR7WIN, 'Application opening date for AR7 and AR7a.', 'Window notice states the opening date 7 August 2025; the budget notices confirm AR7 opened on it.', 'Bullet list')
mil(MIL, 642, 7, 'application_window_closed', '2025-08-27', 'actual', S_AR7WIN, 'Application closing date for AR7 and AR7a.', 'Window notice states the closing date 27 August 2025.', 'Bullet list')
mil(MIL, 643, 7, 'announced', '2025-10-27', 'actual', S_AR7BN, 'Contract Budget Notice for AR7 given to NESO: Pot 3 GBP 900m a year, Pot 4 GBP 180m a year (2024 prices).', 'Budget notice dated 27 October 2025.', 'Date line')
mil(MIL, 644, 7, 'announced', '2025-12-19', 'actual', S_AR7REV, 'Budget Revision Notice: Pot 3 raised to GBP 1,790m, overall budget GBP 1,970m, effective 23 December 2025.', 'Revision notice dated 19 December 2025 with effect from 23 December.', 'Paragraph 1')
mil(MIL, 645, 7, 'results_published', '2026-01-14', 'actual', S_AR7RES, 'Results published when NESO notified applicants; 8,437.5 MW offered across Pots 3 and 4 (section F total).', 'Results document is dated 14 January 2026.', 'Opening paragraph')
mil(MIL, 646, '7a', 'launched', '2025-07-23', 'actual', S_AR7AROUND, 'AR7a established for all eligible technologies except offshore wind and floating offshore wind.', 'Round notice dated 23 July 2025.', 'Notice text')
mil(MIL, 647, '7a', 'application_window_opened', '2025-08-07', 'actual', S_AR7WIN, 'Application opening date for AR7a (shared with AR7).', 'Window notice states 7 August 2025 for both rounds.', 'Bullet list')
mil(MIL, 648, '7a', 'application_window_closed', '2025-08-27', 'actual', S_AR7WIN, 'Application closing date for AR7a (shared with AR7).', 'Window notice states 27 August 2025 for both rounds.', 'Bullet list')
mil(MIL, 649, '7a', 'announced', '2025-12-08', 'actual', S_AR7ABN, 'Contract Budget Notice for AR7a given to NESO: Pot 1 GBP 295m, Pot 2 GBP 15m a year (2024 prices).', 'Budget notice dated 8 December 2025.', 'Date line')
mil(MIL, 650, '7a', 'results_published', '2026-02-10', 'actual', S_AR7ARES, 'Results published when NESO notified applicants; 6,232.09 MW offered across Pots 1 and 2 (section G total).', 'Results document is dated 10 February 2026.', 'Opening paragraph')
TT_NOTE = ('Indicative timeline scenario 5 (longest, after Tier 2 appeals): the only scenario whose Contract Budget Notice date '
           '(19 November 2026) matches the budget notice actually published on that date (SRC-1453). The dates are from the indicative '
           'timeline; no source read confirms the event happened.')
mil(MIL, 651, 8, 'announced', '2026-11-19', 'planned', S_TIMETABLE, 'Delivery body issues the Notice of Auction, telling applicants an auction will be held and giving the sealed bid window. ' + TT_NOTE, 'Timeline scenario 5 row: Delivery Body issues Notice of Auction, 19 November 2026; the Contract Budget Notice was published the same day.', 'Page 2, row "Delivery Body issues a Notice of Auction", scenario 5')
mil(MIL, 652, 8, 'auction_held', '2026-12-03', 'planned', S_TIMETABLE, 'Sealed bid window 3 to 9 December 2026 (stored as its first day; five working days per NESO guidance). ' + TT_NOTE, 'Timeline scenario 5 row: Sealed bid window 3 to 9 December 2026; NESO sealed bid guidance says the window is five working days.', 'Page 3, row "Sealed bid window", scenario 5')
mil(MIL, 653, 8, 'results_published', '2027-02-15', 'planned', S_TIMETABLE, 'NESO notifies applicants of the results between 15 and 17 February 2027 (stored as the first day); DESNZ publishes the successful projects and the final pot budgets with the results. ' + TT_NOTE, 'Timeline scenario 5 row: NESO notifies applicants of the results, 15 to 17 February 2027. The DESNZ scheme update of 7 December 2026 says results follow in 2027.', 'Page 3, row "NESO notifies applicants of the results", scenario 5')
mil(MIL, 654, 8, 'announced', '2026-09-16', 'planned', S_NQR, 'Applicants notified of the outcome of the qualification assessment (indicative key date). The sealed bid and results dates followed the longest timeline because non-qualifying applicants took review and appeal steps.', 'NESO Tier 1 guidance lists 16 September 2026 as the indicative date applicants are notified of qualification outcomes; the timeline PDF gives the same date.', 'Section "AR8 Indicative Key Dates"')
mil(MIL_OPT, 655, 1, 'announced', '2014-10-02', 'actual', S_AR1BN, 'Budget Notice for AR1 given to National Grid before the round opened on 16 October 2014 (budget release for 2015/16 to 2020/21).', 'Budget notice dated 2 October 2014.', 'Date line')
mil(MIL_OPT, 656, 1, 'announced', '2015-01-27', 'actual', S_AR1REV, 'Budget Revision Notice for AR1: Pot 2 and overall budget raised by GBP 25m a year after 2016/17.', 'Revision notice dated 27 January 2015.', 'Paragraph 1')

# ---------------------------------------------------------------- SUB_MARKET edits
subs = {r['sub_market_id']: r for r in rd('SUB_MARKET')}
EDITS = []
CIT_SUB = []


def edit(sid, field, new, srcid, loc, cnote, conf='high', support='supports'):
    old = subs[sid][field]
    EDITS.append({'sub_market_id': sid, 'field': field, 'old_value': old, 'new_value': new})
    CIT_SUB.append(('sub_market', sid, field, srcid, loc, support, conf, cnote))


# AR7
edit('SUB-000066', 'min_contract_length', 'P20Y', S_AR7BNOTE, 'Paragraph 7', 'Successful AR7 projects (Pots 3 and 4) receive support for 20 years.')
edit('SUB-000066', 'max_contract_length', 'P20Y', S_AR7BNOTE, 'Paragraph 7', 'As above; no AR7 technology gets 15 years.')
n7 = subs['SUB-000066']['notes']
new7 = ('Offshore wind (Pot 3) and floating offshore wind (Pot 4); the round was established on 12 November 2024 and applications ran 7 to 27 August 2025, together with AR7a. '
        'Contract Budget Notice 27 October 2025 (Pot 3 GBP 900m, Pot 4 GBP 180m a year, 2024 prices), Pot 3 raised to GBP 1,790m by the notice of 19 December 2025. '
        'Delivery years 2028/29 to 2030/31 (Pot 3) and 2028/29 to 2029/30 (Pot 4); no capacity caps; two 30 GW maxima separate Scottish and other offshore wind. '
        'Results announced on 14 January 2026. Agreements run 20 years.')
edit('SUB-000066', 'notes', new7, S_AR7BNOTE, 'Paragraphs 4 to 9, with the window notice', 'Notes rebuilt from the AR7 budget notice, its accompanying note, the revision notice and the window notice.')
# AR7a
edit('SUB-000067', 'min_contract_length', 'P15Y', S_AR7ANOTE, 'Paragraph 7', 'Support for 15 years except onshore wind, remote island wind and solar PV (20 years).')
edit('SUB-000067', 'max_contract_length', 'P20Y', S_AR7ANOTE, 'Paragraph 7', 'Onshore wind, remote island wind and solar PV get 20 years.')
new7a = ('Onshore wind, solar, tidal stream and the other non-offshore-wind technologies; the round was established on 23 July 2025 and applications ran 7 to 27 August 2025 together with AR7. '
         'Contract Budget Notice 8 December 2025: Pot 1 GBP 295m (delivery years 2027/28 and 2028/29, with a GBP 160m minimum for onshore and remote island wind and a GBP 295m solar maximum) and Pot 2 GBP 15m (2028/29, 2029/30), 2024 prices. '
         'Results announced on 10 February 2026. Agreements run 15 years, except onshore wind, remote island wind and solar PV, which run 20 years.')
edit('SUB-000067', 'notes', new7a, S_AR7ANOTE, 'Paragraphs 4 to 11, with the window notice', 'Notes rebuilt from the AR7a budget notice, accompanying note and window notice.')
# AR8
n8 = subs['SUB-000068']['notes']
old_sent = ('The sealed-bid window, auction and results dates are not stated in any source read (the round timeline is on the '
            'cfdallocationround.uk microsite, which returns 403). ')
assert old_sent in n8, 'AR8 note sentence not found'
new_sent = ('Indicative timeline (longest scenario, because non-qualifying applicants used the review and appeal steps): qualification outcomes 16 September 2026, '
            'Contract Budget Notice and Notice of Auction 19 November 2026, sealed bid window 3 to 9 December 2026, audit 10 to 18 December, final budgets set from 21 December 2026 and the allocation run in early February 2027, '
            'results to applicants 15 to 17 February 2027, contracts signed 4 to 17 March 2027. These dates are planned: the microsite is not readable and no source read confirms the window ran. ')
edit('SUB-000068', 'notes', n8.replace(old_sent, new_sent), S_TIMETABLE, 'Pages 2 and 3, scenario 5 column', 'Dates read from the indicative timeline scenario table; the DESNZ update of 7 December 2026 (SRC-1715) confirms results follow in 2027.', conf='medium')
# AR1 pot structure
n1 = subs['SUB-000200']['notes']
add1 = (' Three pots: Pot 1 established technologies (onshore wind over 5 MW, solar PV over 5 MW, energy from waste with CHP, hydro 5 to 50 MW, landfill gas, sewage gas), '
        'Pot 2 less established technologies (offshore wind, wave, tidal stream, advanced conversion, anaerobic digestion, dedicated biomass with CHP, geothermal) and Pot 3 biomass conversion; '
        'budget release for delivery years 2015/16 to 2020/21 set by the notice of 2 October 2014 (revised 27 January 2015).')
edit('SUB-000200', 'notes', n1 + add1, S_AR1BN, 'Overall CFD Budget and Pots', 'Pot definitions and budget release years from the AR1 budget notice.')

CIT_X.append(('milestone', 'MIL-000652', '*', S_SEALED, 'Section 1.3', 'context', 'medium',
              'NESO sealed bid guidance (v4.0, 27 November 2026) says the window lasts five working days and is set out in the Notice of Auction; it names no dates.'))
CIT_X.append(('milestone', 'MIL-000653', '*', S_UPDATE, 'Paragraph 5', 'context', 'medium',
              'DESNZ scheme update of 7 December 2026 says the AR8 sealed bid window and auction follow the appeals process and results come in 2027; AR8 had not concluded.'))
CIT_X.append(('milestone', 'MIL-000651', '*', S_UPDATE, 'Scheme update table', 'context', 'medium',
              'The update lists the AR8 Budget Notice as achieved in November 2026; it does not mention the Notice of Auction.'))

# PAR edit: AR7 floating offshore wind strike price
pv = {r['parameter_value_id']: r for r in rd('PARAMETER_VALUES')}
PAR_EDITS = [{'parameter_value_id': 'PAR-000019', 'field': 'value', 'old_value': pv['PAR-000019']['value'], 'new_value': '216.49'},
             {'parameter_value_id': 'PAR-000019', 'field': 'price_base_year', 'old_value': pv['PAR-000019']['price_base_year'], 'new_value': '2024'},
             {'parameter_value_id': 'PAR-000019', 'field': 'notes', 'old_value': pv['PAR-000019']['notes'],
              'new_value': 'Floating offshore wind clearing price: 216.49 in 2024 prices (155.37 in 2012 prices) per the AR7 results document (section D); the GOV.UK news item of 14 January 2026 says 216.46. Both Pot 4 projects (Erebus and Pentland) take this price.'}]
LKP_EDITS = [{'code': 'pot_budget', 'field': 'definition',
              'old_value': [r for r in rd('LK_PARAMETER') if r['code'] == 'pot_budget'][0]['definition'],
              'new_value': 'The monetary budget a CfD contract budget notice gives one pot of technologies, per delivery and valuation year, in the stated price base. Unit gbp or gbp_million, as the notice states. A notional initial budget is not a spending limit: the government sets final budgets after seeing anonymised bids.'}]
CIT_X.append(('parameter_values', 'PAR-000019', 'value', S_AR7RES, 'Sections (A), (D) and (E), floating offshore wind', 'supports', 'high',
              'The results document gives 216.49 (2024 prices) for both Pot 4 projects, with the 2012-price figure 155.37 and a 20.11% saving on the 271 ceiling, which agree; the earlier news-item figure was 216.46.'))
CIT_X.append(('parameter_values', 'PAR-000019', 'value', 'SRC-0063', 'Floating offshore wind paragraph', 'contradicts', 'medium',
              'The GOV.UK news item of 14 January 2026 states GBP 216.46 per MWh, 0.03 below the results document.'))
CIT_X.append(('parameter_values', 'PAR-000019', 'price_base_year', S_AR7RES, 'Section (A) column headings', 'supports', 'high',
              'The results table labels the second strike price column "2024 prices".'))
for lk in LK:
    CIT_X.append(('lk_parameter', lk['code'], '*', lk['source_id'], 'Results document section heading', 'supports', 'high',
                  'Code introduced because the results documents publish this quantity per pot and financial year.'))
CIT_X.append(('lk_parameter', 'pot_budget', 'definition', S_AR7BN, 'Table 1 heading', 'supports', 'high',
              'Budget notices give pot budgets in GBP million (for AR7 and AR7a), so the unit is not only gbp.'))

# ---------------------------------------------------------------- write main
PV_HDR = hdr('PARAMETER_VALUES')
write(APP, 'PARAMETER_VALUES', PV_HDR, MAIN.rows)
write(APP, 'MILESTONE', MH, MIL)
write(APP, 'SOURCES', hdr('SOURCES'), [x for x in SRC if x['source_id'] != 'SRC-1711'])
write(OPT, 'SOURCES', hdr('SOURCES'), [x for x in SRC if x['source_id'] == 'SRC-1711'])
write(APP, 'LK_PARAMETER', ['code', 'label', 'definition', 'source_id'], LK)
write(APP, 'SUB_MARKET_edits', ['sub_market_id', 'field', 'old_value', 'new_value'], EDITS)
write(APP, 'PARAMETER_VALUES_edits', ['parameter_value_id', 'field', 'old_value', 'new_value'], PAR_EDITS)
write(APP, 'LK_PARAMETER_edits', ['code', 'field', 'old_value', 'new_value'], LKP_EDITS)

CH = ['citation_id', 'table_name', 'record_key', 'field_name', 'source_id', 'locator', 'support', 'confidence', 'quote_or_note']
cits = []
cn = 16000
for tup in MAIN.cits + [c for c in CIT_X] + CIT_SUB:
    tn, key, fld, s, loc, sup, conf, note = tup
    if tn == 'milestone' and key in {m['milestone_id'] for m in MIL_OPT}:
        continue
    cits.append({'citation_id': f'CIT-{cn:06d}', 'table_name': tn, 'record_key': key, 'field_name': fld, 'source_id': s,
                 'locator': loc, 'support': sup, 'confidence': conf, 'quote_or_note': note})
    cn += 1
write(APP, 'CITATIONS', CH, cits)
print('main citations end at', cn - 1)

# ---------------------------------------------------------------- write optional
write(OPT, 'PARAMETER_VALUES', PV_HDR, OPTO.rows)
write(OPT, 'MILESTONE', MH, MIL_OPT)
write(OPT, 'LK_PARAMETER', ['code', 'label', 'definition', 'source_id'], LK_OPT)
ocits = []
cn2 = 16200
for tup in OPTO.cits + [c for c in CIT_X if c[0] == 'milestone' and c[1] in {m['milestone_id'] for m in MIL_OPT}]:
    tn, key, fld, s, loc, sup, conf, note = tup
    ocits.append({'citation_id': f'CIT-{cn2:06d}', 'table_name': tn, 'record_key': key, 'field_name': fld, 'source_id': s,
                  'locator': loc, 'support': sup, 'confidence': conf, 'quote_or_note': note})
    cn2 += 1
for lk in LK_OPT:
    ocits.append({'citation_id': f'CIT-{cn2:06d}', 'table_name': 'lk_parameter', 'record_key': lk['code'], 'field_name': '*',
                  'source_id': lk['source_id'], 'locator': 'Table 1', 'support': 'supports', 'confidence': 'high',
                  'quote_or_note': 'Overall Budget row of the budget notice table.'})
    cn2 += 1
write(OPT, 'CITATIONS', CH, ocits)
print('optional citations end at', cn2 - 1, '; main PAR', MAIN.n - 1, 'optional PAR placeholders', OPTO.n - 1)
