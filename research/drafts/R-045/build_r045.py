"""Build the R-045 drafts (CfD Allocation Round 8 on MEC-0031). Reads CSV/ for old values; never writes to CSV/.
Run: python research/drafts/R-045/build_r045.py
approved/ = main drafts; optional/ = main drafts plus the SCHEME_INFO allocation_method edit and its lookup."""
import csv
import os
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
NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site '
              'content; copies for own use only. Facts and links only; definitions are paraphrased.')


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


# ---------------- sources SRC-1450..
SRCS = []
S = {}
A = 'https://assets.publishing.service.gov.uk/media/'


def src(key, title, url, doc_type, ver, notes, pub='ORG-0007', terms=OGL):
    sid = 'SRC-%04d' % (1450 + len(SRCS))
    SRCS.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=doc_type,
                     version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=terms))
    S[key] = sid


src('caf', 'Contracts for Difference Allocation Round 8: Contract Allocation Framework',
    A + '6a4b8fde045e1108aaa5ebbd/ar8-contract-allocation-framework.pdf', 'rulebook', '2026-07-06',
    'Final allocation rules for AR8 (DESNZ, July 2026). Rules 4 (supplemental requirements), 13 (sealed and flexible bids), 14 (anonymised bid information), 19 to 23 (auction, separate clearing prices); Appendix 1 gives administrative strike prices by delivery year, Appendix 2 reference prices, Schedule 8 the technologies with bid visibility. Publication page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-8-allocation-framework')
src('win', 'CfD Allocation Round 8: Application Window Notice',
    A + '6a4b8cf0d200ca05e289e5c5/CfD-AR8-application-window-notice.pdf', 'decision', '2026-07-06',
    'Regulation 4A notice: application opening date 20 July 2026, closing date 7 August 2026, and the delivery and valuation years of each pot.')
src('pot', 'CfD Allocation Round 8: Pot and Price Notice',
    A + '6a4d265a024e48e52f26f492/CfD-AR8-pot-and-price-notice.pdf', 'decision', '2026-07-06',
    'Regulation 10A notice: five-pot structure, bid visibility extended to floating and other deepwater offshore wind, two clearing-price groups in Pot 3, administrative strike prices (2024 prices, kept at AR7 levels) and a CPI inflator of 1.0635 (May 2026).')
src('bud', 'CfD Allocation Round 8: Contract Budget Notice',
    A + '6afedc86d367b3459e423f77/CfD-allocation-round-8-contract-budget-notice.pdf', 'decision', '2026-11-19',
    'Regulation 11 notice dated 19 November 2026: pots, notional initial budgets (GBP 1 for pots 1 to 4, GBP 0 for pot 5, 2024 prices) by delivery and valuation year, no minima or maxima, separate clearing prices in Pot 3 only, administrative strike prices. The budget table was read from the rendered page because the text layer is scrambled.')
src('budnote', 'CfD Allocation Round 8: Contract Budget Notice accompanying note',
    A + '6afebf10f24e0dfc46aa8070/CfD-allocation-round-8-contract-budget-notice-accompanying-note.pdf', 'other', '2026-11-19',
    'DESNZ note explaining the budget notice: no capacity caps, final budgets for pots 1 to 4 published with the results, cheapest eligible projects first within the monetary budget profile, single clearing price.')
src('cibinit', 'CfD Allocation Round 8: Initial Clean Industry Bonus Budget Notice',
    A + '69f9fcfff3cc3464824ecb31/ar8-cib-initial-budget-notice.pdf.pdf', 'decision', '2026-05-05',
    'Regulation 13A notice dated 5 May 2026: initial Clean Industry Bonus budget GBP 200 million, which may be revised by the final notice.')
src('cibfinal', 'CfD Allocation Round 8: Clean Industry Bonus Final Budget Notice',
    A + '6a5dd7fa24d4d0ad06d946f1/AR8-final-budget-notice.pdf', 'decision', '2026-07-18',
    'Regulation 13A final budget notice dated 18 July 2026 (published 20 July 2026): total Clean Industry Bonus budget GBP 515 million with a ring-fenced sub-budget for floating offshore wind (amount not stated in the notice).')
src('round', 'CfD Allocation Round 8: Allocation Round Notice',
    A + '69e5e9f64a3d46e1b7e8445b/ar8-cib-allocation-round-notice.pdf', 'decision', '2026-04-23',
    'Regulation 4 notice of 23 April 2026 establishing Allocation Round 8; application dates to follow. The file name on GOV.UK contains cib but the content is the round notice.')
src('agr', 'CfD Allocation Round 8: CfD Agreement (Generic)',
    A + '6a44f21b1a04d4dae8b815c8/AR8-CfD-Agreement-Generic-May_2026.pdf', 'contract_spec', '2026-05',
    'Generic AR8 CfD agreement: Base Year 2024 (clause 9.1); specified expiry date is the 15th or the 20th anniversary of the earlier of the start date and the end of the target commissioning window (clause 3; 20 years for offshore, floating, other deepwater, onshore, remote island wind and solar PV).')
src('stc', 'CfD Allocation Round 8: Standard Terms and Conditions (version 8)',
    A + '6a44f788fa72f76532a4e4fb/AR8-CfD-STCs-May-2026.pdf', 'contract_spec', '2026-05',
    'Version 8 of the CfD standard terms. Definition of Base Year CPI: the CPI for October of the calendar year before the Base Year. Large file (about 30,000 text lines); only the definitions and indexation sections were read.')
src('resp', 'Government response to the proposed refinements for Allocation Round 8 and future allocation rounds (July 2026)',
    A + '6a44edbc6c5c6d8122b815bb/cfd-ar8-government-response-july-2026.pdf', 'consultation', '2026-07-06',
    'DESNZ response with the AR8 scheme changes: permanent bar on surrendered capacity, hybrid metering, floating offshore wind contract changes, new other deepwater offshore wind category, Gate 1 connection exclusion, sealed-bid visibility, separate clearing price rules. Chapters 8 and 9 were later revised (revision note of July 2026, not read).')
src('cibpage', 'CfD AR8: Clean Industry Bonus framework and guidance (GOV.UK page)',
    'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-8-clean-industry-bonus-framework-and-guidance',
    'webpage', '2026-09-07',
    'Change history (22 April 2026 entry) says the Clean Industry Bonus window opens 13 May 2026 and closes 21 May 2026. Read through the GOV.UK content API.')
src('neso', 'Contract Allocation Process Guidance, CfD Allocation Round 8 (NESO, July 2026)',
    'https://www.neso.energy/document/383361/download', 'other', '2026-07',
    'Delivery body guidance: Contract Budget Notice five working days after the final valuation, notice of auction, closed auction run on a pay-as-clear basis, results shared before 7am. Footer says copyright NESO 2026, all rights reserved.',
    pub='ORG-0001', terms=NESO_TERMS)
src('notices', 'CfD Allocation Round 8: statutory notices (GOV.UK page)',
    'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-8-statutory-notices',
    'webpage', '2026-11-19',
    'Lists the AR8 statutory notices with publication history: 23 Apr 2026 first published, 5 May initial CIB budget notice, 6 Jul framework-related notices, 20 Jul final CIB budget notice, 19 Nov 2026 contract budget notice. Read through the GOV.UK content API.')
src('cfn', 'CfD Allocation Round 8: Contract Framework Notice',
    A + '6a463763e50f952c9b89e357/AR8-contract-framework-notice.pdf', 'decision', '2026-07-06',
    'Regulation 7 notice dated 6 July 2026: the AR8 allocation framework applies to the round established on 23 April 2026.')

# ---------------- lookups
lkp_h = hdr('LK_PARAMETER')
lkt_h = hdr('LK_TECHNOLOGY')
lka_h = hdr('LK_ALLOCATION_METHOD')
LKP = [
    dict(code='clean_industry_bonus_budget', label='Clean Industry Bonus budget',
         definition='The budget the Secretary of State sets for the Clean Industry Bonus (extra CfD support for offshore wind projects that commit to supply-chain standards) in one allocation round. Unit gbp_million.',
         source_id=S['cibfinal']),
    dict(code='pot_budget', label='Pot budget',
         definition='The monetary budget a CfD contract budget notice gives one pot of technologies, per delivery and valuation year, in the stated price base. Unit gbp. A notional initial budget is not a spending limit: the government sets final budgets after seeing anonymised bids.',
         source_id=S['bud']),
    dict(code='max_flexible_bids', label='Maximum flexible bids per application',
         definition='The most extra sealed bids (varying capacity or target dates) one application may submit in a CfD allocation round, where its technology has no bid visibility. Unit count.',
         source_id=S['caf']),
]
LKT = [dict(code='other_deepwater_offshore_wind', label='Other deepwater offshore wind (ODOW)',
            definition='Offshore wind in at least 50 m of water whose foundations are not a conventional monopile, large jacket or gravity base (floating, tension-leg and similar designs). A CfD technology type introduced for AR8 with its own pot (Pot 4) and administrative strike price.',
            source_id=S['caf'])]
LKA = [dict(code='sealed_bid_auction', label='Sealed-bid auction',
            definition='Each applicant submits sealed bids (strike prices); bids are ranked from lowest to highest and accepted while the pot and overall budgets allow, and successful bids are paid the clearing price (pay-as-clear), capped at the administrative strike price.',
            source_id=S['caf'])]

# ---------------- sub-market edit
sm = {r['sub_market_id']: r for r in rd('SUB_MARKET')}['SUB-000068']
NEW_NOTE = (
    'Eighth allocation round, established by notice on 23 April 2026. Applications opened 20 July and closed 7 August 2026; '
    'the Contract Budget Notice was given on 19 November 2026 after the applications were valued. The sealed-bid window, auction and results dates are not stated in any source read '
    '(the round timeline is on the cfdallocationround.uk microsite, which returns 403). Five pots: 1 solar PV (over 5 MW); 2 onshore and remote island wind (over 5 MW); '
    '3 offshore wind (fixed-bottom); 4 floating offshore wind and the new other deepwater offshore wind category; 5 emerging technologies (ACT, anaerobic digestion, biomass CHP, EfW CHP, geothermal, hydro, landfill gas, sewage gas, tidal stream, wave). '
    'Delivery years run 2028/29 to 2031/32 depending on pot, valuation years to 2033/34. Agreements run 20 years for offshore wind (all three types), onshore wind, remote island wind and solar PV and 15 years for the rest. '
    'Initial budgets are notional (GBP 1 in pots 1 to 4; GBP 0 and final in pot 5; 2024 prices): the government sees anonymised bids for pots 1 to 4 and sets real budgets afterwards, '
    'the first round with bid visibility across several technologies. Pot 3 has two clearing prices (transmission zones 1 to 12 and distribution areas 17 to 18, in practice Scotland, against the rest); no minima or maxima. '
    'Administrative strike prices are unchanged from AR7. Applications with Gate 1 connection offers are excluded unless they hold a Gate 1 capacity reservation. Clean Industry Bonus budget GBP 515m. '
    'Bids and strike prices use 2024 prices (Base Year 2024).')
SMEDIT = [
    ('SUB-000068', 'status', sm['status'], 'live'),
    ('SUB-000068', 'status_as_of', sm['status_as_of'], '2026-12-16'),
    ('SUB-000068', 'min_contract_length', sm['min_contract_length'], 'P15Y'),
    ('SUB-000068', 'max_contract_length', sm['max_contract_length'], 'P20Y'),
    ('SUB-000068', 'notes', sm['notes'], NEW_NOTE),
]
si = {r['mechanism_id']: r for r in rd('SCHEME_INFO')}['MEC-0031']
SI_NOTE_NEW = (
    'Annual rounds from AR5. Contract length 15 or 20 years by technology (AR7 and AR8). Indexation: the strike price is indexed to CPI from a base year '
    '(AR8 base year 2024; the base CPI is the October CPI of the year before). Funded by the CfD supplier obligation levy (relationship). '
    'AR8 round details are on its sub-market row.')
SI_EDITS = [('MEC-0031', 'notes', si['notes'], SI_NOTE_NEW)]
OPT_SI = [('MEC-0031', 'allocation_method', si['allocation_method'], 'sealed_bid_auction')]

# ---------------- parameters PAR-001550..
PH = hdr('PARAMETER_VALUES')
PAR = []


def par(parameter, value, unit, src_, tech='', qual='', pby='', asof='', status='final', notes=''):
    PAR.append(dict(parameter_value_id='PAR-%06d' % (1550 + len(PAR)), mechanism_id='MEC-0031', sub_market_id='SUB-000068',
                    order_type_id='', parameter=parameter, qualifier=qual, technology=tech, zone='', value=value, unit=unit,
                    price_base_year=pby, valid_from='', valid_to='', as_of_date=asof, value_status=status, source_id=src_,
                    notes=notes, record_status='proposed', last_verified_date='', last_verified_by=''))


ASP = [('act', 307, '2029/30 and 2030/31'), ('anaerobic_digestion', 195, '2029/30 and 2030/31'),
       ('dedicated_biomass_chp', 238, '2029/30 and 2030/31'), ('energy_from_waste_chp', 287, '2029/30 and 2030/31'),
       ('floating_offshore_wind', 271, '2029/30 to 2031/32'), ('geothermal', 219, '2029/30 and 2030/31'),
       ('hydro', 168, '2029/30 and 2030/31'), ('landfill_gas', 94, '2029/30 and 2030/31'),
       ('offshore_wind', 113, '2029/30 to 2031/32'), ('onshore_wind', 92, '2028/29 to 2030/31'),
       ('other_deepwater_offshore_wind', 271, '2029/30 to 2031/32'), ('remote_island_wind', 92, '2028/29 to 2030/31'),
       ('sewage_gas', 228, '2029/30 and 2030/31'), ('solar_pv', 75, '2028/29 to 2030/31'),
       ('tidal_stream', 371, '2029/30 and 2030/31'), ('wave', 386, '2029/30 and 2030/31')]
for t, v, yrs in ASP:
    par('administrative_strike_price', v, 'gbp_per_mwh', S['bud'], tech=t, pby='2024', asof='2026-11-19',
        notes='Same value in every delivery year of the technology (%s). Unchanged from AR7; the Pot and Price Notice of 6 July 2026 and framework Appendix 1 give the same figure.' % yrs)
POTS = [('Pot 1: solar PV (over 5 MW)', 1, 'each delivery and valuation year 2028/29 to 2032/33'),
        ('Pot 2: onshore wind and remote island wind (over 5 MW)', 1, 'each delivery and valuation year 2028/29 to 2032/33'),
        ('Pot 3: offshore wind', 1, 'each delivery and valuation year 2029/30 to 2033/34'),
        ('Pot 4: floating offshore wind and other deepwater offshore wind', 1, 'each delivery and valuation year 2029/30 to 2033/34'),
        ('Pot 5: ACT, anaerobic digestion, biomass CHP, EfW CHP, geothermal, hydro, landfill gas, sewage gas, tidal stream, wave', 0,
         'each delivery and valuation year 2029/30 to 2032/33')]
for q, v, yrs in POTS:
    par('pot_budget', v, 'gbp', S['bud'], qual=q, pby='2024', asof='2026-11-19',
        notes=('Notional initial budget (%s). ' % yrs) + (
            'Final: no budget will be allocated to this pot.' if v == 0 else
            'Not a spending limit: no project clears at this level, all bids are viewed anonymously and final budgets are set with the results.'))
par('clean_industry_bonus_budget', 200, 'gbp_million', S['cibinit'], asof='2026-05-05', status='draft',
    notes='Initial budget; revised to GBP 515 million by the final budget notice of 18 July 2026.')
par('clean_industry_bonus_budget', 515, 'gbp_million', S['cibfinal'], asof='2026-07-18',
    notes='Final total budget; part is ring-fenced for floating offshore wind (amount not stated in the notice). Price base not stated.')
par('max_flexible_bids', 4, 'count', S['caf'], asof='2026-07-06',
    notes='Rule 13.7: up to four flexible bids per application for technologies without bid visibility, no more than two with the target commissioning window starting in the same delivery year. Not available for solar, onshore, remote island, offshore, floating or other deepwater wind.')
par('capacity_limit', 1500, 'mw', S['caf'], qual='Phased offshore wind CfD unit: total capacity after all phases', asof='2026-07-06',
    notes='Rule 4.1(a)(i); the first phase must be at least 25% of the total.')

# ---------------- milestones MIL-000540..
MH = hdr('MILESTONE')
MIL = []


def mil(mt, d, st, s_, notes):
    MIL.append(dict(milestone_id='MIL-%06d' % (540 + len(MIL)), mechanism_id='MEC-0031', sub_market_id='SUB-000068',
                    milestone_type=mt, milestone_date=d, date_precision='day', date_status=st, source_id=s_, notes=notes,
                    record_status='proposed', last_verified_date='', last_verified_by=''))


mil('launched', '2026-04-23', 'actual', S['round'], 'Secretary of State established AR8 by allocation round notice (regulation 4).')
mil('announced', '2026-07-06', 'actual', S['cfn'], 'Final AR8 Contract Allocation Framework, standard terms and the application window and pot and price notices published.')
mil('application_window_opened', '2026-07-20', 'actual', S['win'], 'Application opening date set by the application window notice; the contract budget notice says the round opened on this date.')
mil('application_window_closed', '2026-08-07', 'actual', S['win'], 'Application closing date set by the application window notice.')
mil('announced', '2026-11-19', 'actual', S['bud'], 'Contract Budget Notice for AR8 given to NESO (notional initial budgets, administrative strike prices).')
mil('application_window_opened', '2026-05-13', 'planned', S['cibpage'], 'Clean Industry Bonus application window (separate from the CfD application window), as confirmed on GOV.UK on 22 April 2026; no source read confirms it ran.')
mil('application_window_closed', '2026-05-21', 'planned', S['cibpage'], 'Clean Industry Bonus application window close, as above.')

# ---------------- citations CIT-013500..
CH = hdr('CITATIONS')
CIT = []


def cit(table, key, field, s_, loc, conf, note, support='supports'):
    CIT.append(dict(citation_id='CIT-%06d' % (13500 + len(CIT)), table_name=table, record_key=key, field_name=field,
                    source_id=s_, locator=loc, support=support, confidence=conf, quote_or_note=note))


cit('sub_market', 'SUB-000068', 'status', S['bud'], 'opening paragraph', 'high', 'The budget notice of 19 Nov 2026 says AR8 opened to applications on 20 July 2026, so the round is under way (applications closed, auction not yet reported).')
cit('sub_market', 'SUB-000068', 'status', S['notices'], 'change history', 'medium', 'No results publication is listed on the statutory notices page up to 19 Nov 2026.', 'context')
cit('sub_market', 'SUB-000068', 'status_as_of', S['notices'], 'change history', 'medium', 'Latest AR8 item read is the budget notice of 19 Nov 2026; checked 2026-12-16.', 'context')
cit('sub_market', 'SUB-000068', 'min_contract_length', S['agr'], 'clause 3 and footnotes 4-5', 'high', 'Expiry is the 15th anniversary of the start date or end of the target commissioning window for most technologies.')
cit('sub_market', 'SUB-000068', 'max_contract_length', S['agr'], 'clause 3 and footnotes 4-5', 'high', 'Expiry is the 20th anniversary for offshore wind, floating, other deepwater, onshore, remote island wind and solar PV.')
for s_, loc, note in [
        (S['round'], 'whole notice', 'Round established 23 April 2026.'),
        (S['win'], 'Tables 1 and 2', 'Application dates, delivery years and valuation years by pot.'),
        (S['pot'], 'Table 1 and text', 'Pot structure, bid visibility across pots 1 to 4, two clearing prices in Pot 3, ASPs unchanged from AR7.'),
        (S['bud'], 'Table 1 (rendered page), text', 'Notional initial budgets, no minima or maxima, separate clearing prices in Pot 3 only.'),
        (S['budnote'], 'paras 3-9, 14-16', 'No capacity caps; Scottish offshore wind has its own clearing price; final budgets published with results.'),
        (S['cibfinal'], 'budget paragraph', 'Clean Industry Bonus total GBP 515m.'),
        (S['resp'], 'Summary of decisions; chapter 7 final policy', 'Gate 1 projects excluded (Gate 1 CPCR excepted) for AR8; new other deepwater offshore wind category; extended bid visibility.'),
        (S['neso'], 'section 6.3', 'Closed pay-as-clear auction after the sealed-bid closing date.'),
        (S['caf'], 'Schedule 8; Rules 13.1, 13.4', 'Bid visibility technologies; bids and valuation in 2024 prices.'),
        (S['agr'], 'clause 9.1', 'Base Year 2024.')]:
    cit('sub_market', 'SUB-000068', 'notes', s_, loc, 'high', note)
cit('scheme_info', 'MEC-0031', 'notes', S['stc'], 'definition of Base Year CPI', 'high', 'Strike price indexed to CPI relative to the base-year CPI (October CPI of the year before the Base Year).')
cit('scheme_info', 'MEC-0031', 'notes', S['agr'], 'clause 9.1', 'high', 'AR8 Base Year is 2024.')
cit('scheme_info', 'MEC-0031', 'indexation', S['stc'], 'definition of Base Year CPI', 'high', 'CPI-based indexation of the strike price.')
LOC = {'administrative_strike_price': 'Table 2', 'pot_budget': 'Table 1 (rendered page)', 'clean_industry_bonus_budget': 'budget paragraph',
       'max_flexible_bids': 'Rule 13.7', 'capacity_limit': 'Rule 4.1(a)(i)'}
for p in PAR:
    cit('parameter_values', p['parameter_value_id'], 'value', p['source_id'], LOC[p['parameter']], 'high', 'Value stated in the notice or framework.')
    if p['parameter'] == 'administrative_strike_price':
        cit('parameter_values', p['parameter_value_id'], 'value', S['caf'], 'Appendix 1', 'high', 'Framework Appendix 1 lists the same value by delivery year.')
        cit('parameter_values', p['parameter_value_id'], 'value', S['pot'], 'Table 2', 'high', 'The Pot and Price Notice lists the same value.')
for m in MIL:
    cit('milestone', m['milestone_id'], '*', m['source_id'], '', 'high' if m['date_status'] == 'actual' else 'medium', m['notes'])
for l in LKP:
    cit('lk_parameter', l['code'], '*', l['source_id'], '', 'high', 'Code defined from the cited AR8 document.')
for l in LKT:
    cit('lk_technology', l['code'], '*', l['source_id'], 'Schedule 1, ODOW conditions', 'high', 'Conditions: not a conventional monopile, jacket or gravity base; water depth of at least 50 m.')
main_cit = list(CIT)
for l in LKA:
    cit('lk_allocation_method', l['code'], '*', l['source_id'], 'Rules 13 and 19', 'high', 'Sealed bids ranked by strike price and cleared at the clearing price capped at the administrative strike price.')
cit('scheme_info', 'MEC-0031', 'allocation_method', S['caf'], 'Rules 13 and 19', 'medium', 'AR8 framework: sealed bids ranked by strike price and cleared at a clearing price; read for AR8 only (earlier rounds: R-146).')
cit('scheme_info', 'MEC-0031', 'allocation_method', S['neso'], 'sections 4 and 6.3', 'medium', 'NESO describes the AR8 auction as closed and pay-as-clear.')

# ---------------- write
write(APP, 'SOURCES', hdr('SOURCES'), SRCS)
write(APP, 'LK_PARAMETER', lkp_h, LKP)
write(APP, 'LK_TECHNOLOGY', lkt_h, LKT)
write(APP, 'PARAMETER_VALUES', PH, PAR)
write(APP, 'MILESTONE', MH, MIL)
write(APP, 'CITATIONS', CH, main_cit)
edits(APP, 'SUB_MARKET', 'sub_market_id', SMEDIT)
edits(APP, 'SCHEME_INFO', 'mechanism_id', SI_EDITS)
for f in ['SOURCES.csv', 'LK_PARAMETER.csv', 'LK_TECHNOLOGY.csv', 'PARAMETER_VALUES.csv', 'MILESTONE.csv', 'SUB_MARKET_edits.csv']:
    shutil.copy(os.path.join(APP, f), os.path.join(OPT, f))
write(OPT, 'LK_ALLOCATION_METHOD', lka_h, LKA)
write(OPT, 'CITATIONS', CH, CIT)
edits(OPT, 'SCHEME_INFO', 'mechanism_id', SI_EDITS + OPT_SI)
