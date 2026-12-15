"""Build the R-065 drafts (CfD allocation rounds AR1 to AR6 on MEC-0031).

Writes apply_research.py drafts to research/drafts/R-065/ and the not-yet-in-range rows to research/drafts/R-065/optional/.
Reads CSV/ only for headers and old values; never writes to CSV/.
Run:  python research/drafts/R-065/build_r065.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'
OGL = ('GOV.UK footer says content is available under the Open Government Licence v3.0 except where otherwise '
       'stated (Crown copyright).')


def header(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def read(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write(path, hdr, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') for h in hdr])
    print('wrote', os.path.relpath(path, ROOT), len(rows))


# ------------------------------------------------------------------ SOURCES (SRC-0500..)
SRCS = []
_s = [500]


def src(title, url, doc_type, ver, notes):
    sid = 'SRC-%04d' % _s[0]
    _s[0] += 1
    SRCS.append(dict(source_id=sid, title=title, publisher='ORG-0007', url=url, source_type='primary',
                     doc_type=doc_type, version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes,
                     reuse_terms=OGL))
    return sid


A = 'https://assets.publishing.service.gov.uk/media/'
RES = {}
RES[1] = src('Contracts for Difference (CFD) Allocation Round One Outcome (official statistics)',
             A + '5a7ffb0ee5274a2e8ab4d776/Contracts_for_Difference_-_Auction_Results_-_Official_Statistics.pdf',
             'dataset', '2015-02-26',
             'Results of the first allocation round, published by DECC (a predecessor of DESNZ) on 26 February 2015. '
             'Project table with MW, strike price (2012 prices) and delivery year; no technology totals. Publication page: '
             'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-one-outcome')
RES[2] = src('Contracts for Difference Second Allocation Round Results',
             A + '5a82efe7e5274a2e8ab5a1bb/CFD_allocation_round_2_outcome_FINAL.pdf', 'dataset', '2017-09-11',
             'Results of the second round published by BEIS (a predecessor of DESNZ) on 11 September 2017. Table (D) '
             'gives MW and clearing price by technology and delivery year; table (E) gives the administrative strike prices. '
             'Publication page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-second-allocation-round-results')
RES[3] = src('Contracts for Difference Allocation Round 3 Results (revised 11 October 2019)',
             A + '5f566aff8fa8f5107025c055/cfd-ar3-results-corrected-111019.pdf', 'dataset',
             '2019-09-20 (revised 2019-10-11)',
             'Results of the third round published by BEIS on 20 September 2019 and revised on 11 October 2019. Table (E) '
             'gives MW and clearing price by technology and delivery year; table (F) the administrative strike prices. '
             'Publication page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-3-results')
RES[4] = src('Contracts for Difference Allocation Round 4 results',
             A + '65b1463d160765000d18f834/contracts-for-difference-cfd-allocation-round-4-results.pdf', 'dataset',
             '2022-07-07',
             'Results of the fourth round published by BEIS on 7 July 2022. Table (E) gives MW and clearing price by '
             'technology; table (F) the administrative strike prices. The PDF table layout is scrambled when extracted, so '
             'the figures were read from the same tables on the accessible webpage: '
             'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-4-results/'
             'contracts-for-difference-cfd-allocation-round-4-results-accessible-webpage')
RES[5] = src('Contracts for Difference Allocation Round 5 results',
             A + '64fa0473fdc5d10014fce820/cfd-ar5-results.pdf', 'dataset', '2023-09-08',
             'Results of the fifth round published by DESNZ on 8 September 2023. Tables (E) and (F) give MW, clearing price '
             'and administrative strike price by technology. Figures read from the accessible webpage, which labels each '
             'table by technology: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-5-results/'
             'contracts-for-difference-cfd-allocation-round-5-results-accessible-webpage')
RES[6] = src('Contracts for Difference Allocation Round 6 results',
             A + '66d6ad7c6eb664e57141db4b/Contracts_for_Difference_Allocation_Round_6_results.pdf', 'dataset',
             '2024-09-03',
             'Results of the sixth round published by DESNZ on 3 September 2024. Tables (E) and (F) give MW, clearing price '
             'and administrative strike price by technology. Figures read from the accessible webpage: '
             'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-6-results/'
             'contracts-for-difference-cfd-allocation-round-6-results-accessible-webpage')
NOTICE = {}
NOTICE[1] = src('Contract for Difference: Final Allocation Framework for the October 2014 Allocation Round',
                A + '5a815dee40f0b62305b8e919/Contract_for_Difference_Final_Allocation_Framework_for_the_October_2014_Allocation_Round.pdf',
                'rulebook', '2014-10-02',
                'Rule 1.2: the Allocation Framework applies to the first Allocation Round, which opens for application on '
                '16 October 2014. The AR1 allocation round notice itself was not found on GOV.UK; the budget notice (SRC-0501) '
                'gives its date.')
BN1 = src('CFD Budget Notice for Allocation Round 1 (2 October 2014)',
          A + '5a7ee0c4ed915d74e33f2fb4/CFD_Budget_Notice.pdf', 'decision', '2014-10-02',
          'Budget notice from the Secretary of State to National Grid as EMR Delivery Body. States that the first allocation '
          'round was established by the allocation round notice of 29 August 2014; pots, budget and administrative strike '
          'prices in 2012 prices. Collection page: https://www.gov.uk/government/publications/cfd-budget-notice')
NOTICE[2] = src('Allocation Round Notice for the Second Allocation Round (13 March 2017)',
                A + '5a809ee9e5274a2e87dbadb2/ALLOCATION_ROUND_NOTICE.pdf', 'decision', '2017-03-13',
                'Commencement 3 April 2017, application closing 21 April 2017, round end 11 September 2017; delivery years '
                '2021/22 to 2022/23; given to National Grid Electricity Transmission plc and LCCC. Page: '
                'https://www.gov.uk/government/publications/second-cfd-allocation-round-statutory-notices')
NOTICE[3] = src('Allocation Round Notice for the Third Allocation Round (1 May 2019)',
                A + '5cc861e140f0b6767814d108/Allocation_Round_Notice_AR3.pdf', 'decision', '2019-05-01',
                'Commencement 29 May 2019, application closing 18 June 2019, round end 29 November 2019; delivery years 2023/24 '
                'and 2024/25; given to National Grid ESO and LCCC. Page: '
                'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-3-statutory-notices')
NOTICE[4] = src('Allocation Round Notice for the Fourth Allocation Round (25 November 2021)',
                A + '61a0aadee90e07044a559d14/cfd4-allocation-round-notice.pdf', 'decision', '2021-11-25',
                'Commencement 13 December 2021, application closing 14 January 2022; given to National Grid ESO as EMR '
                'Delivery Body and LCCC. Page: '
                'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-4-statutory-notices')
NOTICE[5] = src('Allocation Round Notice for the Fifth Allocation Round (16 March 2023)',
                A + '64109a07d3bf7f02f92f209a/ar5-allocation-round-notice.pdf', 'decision', '2023-03-16',
                'Commencement 30 March 2023, application closing 24 April 2023; given to National Grid ESO as EMR Delivery '
                'Body and LCCC. Page: '
                'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-5-statutory-notices')
NOTICE[6] = src('Allocation Round Notice for the Sixth Allocation Round (6 March 2024)',
                A + '65e85ebb62ff48001187b243/cfd-ar6-allocation-round-notice.pdf', 'decision', '2024-03-06',
                'Commencement 27 March 2024, application closing 19 April 2024; given to National Grid ESO as EMR Delivery '
                'Body and LCCC. Page: '
                'https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-6-statutory-notices')
AGR = {}
AGR[1] = src('CfD Agreement (generic) with footnotes, standard terms of 29 August 2014 (AR1)',
             A + '5a7df7f140f0b623026884e0/CfD_Agreement__w__Footnotes__521908890_53.pdf', 'contract_spec', '2014-08-29',
             'Part 3 Term: the Specified Expiry Date is the 15th anniversary of the earlier of the Start Date and the last '
             'day of the Target Commissioning Window (the bracketed alternative of 31 March 2027 is for a different case). '
             'Page: https://www.gov.uk/government/publications/contracts-for-difference-standard-terms-and-conditions')
AGR[2] = src('CfD Agreement (generic) with footnotes, version 2 of 13 March 2017 (AR2)',
             A + '5a74813940f0b604dd7ae755/FINAL_CfD_Agreement__Generic___with_footnotes__-_13_March_2017.pdf',
             'contract_spec', '2017-03-13',
             'Part 3 Term: 15th anniversary of the earlier of the Start Date and the last day of the Target Commissioning '
             'Window. Page: https://www.gov.uk/government/publications/contracts-for-difference-standard-terms-and-conditions-version-2-march-2017')
AGR[3] = src('AR3 CfD Agreement (generic)',
             A + '5cc982cf40f0b64c24ecfaf2/AR3-CfD-Agreement-Generic.PDF', 'contract_spec', '2019-05',
             'Part 3 Term: 15th anniversary of the earlier of the Start Date and the last day of the Target Commissioning '
             'Window. Page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-3-standard-terms-and-conditions')
AGR[4] = src('AR4 CfD Agreement (generic)',
             A + '619fd1a98fa8f5037cc5e04a/AR4_CfD_Agreement__Generic_.pdf', 'contract_spec', '2021-11',
             'Part 3 Term: 15th anniversary of the earlier of the Start Date and the last day of the Target Commissioning '
             'Window. Page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-4-standard-terms-and-conditions')
AGR[5] = src('AR5 CfD Agreement (generic)',
             A + '6412f9ea8fa8f5556db0a926/ar5-cfd-agreement-generic.pdf', 'contract_spec', '2023-03',
             'Part 3 Term: 15th anniversary of the earlier of the Start Date and the last day of the Target Commissioning '
             'Window. Page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-5-standard-terms-and-conditions')
AGR[6] = src('Contracts for Difference (CfD) AR6 generic agreement',
             A + '66e023bc9210ba34a3ebac40/contracts-for-difference-cfd-ar6-generic-agreement.pdf', 'contract_spec',
             '2024-09',
             'Part 3 Term: 15th anniversary of the earlier of the Start Date and the last day of the Target Commissioning '
             'Window. Page: https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-6-standard-terms-and-conditions')
TERMS1 = src('Investing in renewable technologies: CfD contract terms and strike prices (4 December 2013)',
             A + '5a7b9a5bed915d1311060521/Final_Document_-_Investing_in_renewable_technologies_-_CfD_contract_terms_and_strike_prices_UPDATED_6_DEC.pdf',
             'decision', '2013-12-04',
             'Government policy decision: standard CfD terms of a 15-year contract for renewable technologies with payments '
             'indexed to inflation (CPI). Page: '
             'https://www.gov.uk/government/publications/investing-in-renewable-technologies-cfd-contract-terms-and-strike-prices')

# ------------------------------------------------------------------ rounds
ROUNDS = {
    1: dict(sub='SUB-000200', name='Allocation Round 1', code='AR1', results='2015-02-26', delivery='2015-16 to 2018-19',
            note='First allocation round (the October 2014 round). Round notice dated 29 August 2014; applications opened '
                 'on 16 October 2014; results published on 26 February 2015. Awarded contracts have delivery years 2015-16 '
                 'to 2018-19. No biomass conversion project appears in the results table.'),
    2: dict(sub='SUB-000201', name='Allocation Round 2', code='AR2', results='2017-09-11', delivery='2021/22 to 2022/23',
            note='Second allocation round, for offshore wind and less established technologies only. Applications 3 to 21 '
                 'April 2017; round ended and results published on 11 September 2017. Delivery years 2021/22 and 2022/23.'),
    3: dict(sub='SUB-000202', name='Allocation Round 3', code='AR3', results='2019-09-20', delivery='2023/24 to 2024/25',
            note='Third allocation round, for less established technologies only. Applications 29 May to 18 June 2019; '
                 'results published on 20 September 2019 (revised 11 October 2019); round end date 29 November 2019. Delivery '
                 'years 2023/24 and 2024/25.'),
    4: dict(sub='SUB-000203', name='Allocation Round 4', code='AR4', results='2022-07-07', delivery='2023/24 to 2026/27',
            note='Fourth allocation round. Applications 13 December 2021 to 14 January 2022; results published on 7 July 2022. '
                 'Delivery years 2023/24 to 2024/25 for Pot 1 and 2025/26 to 2026/27 for Pots 2 and 3.'),
    5: dict(sub='SUB-000204', name='Allocation Round 5', code='AR5', results='2023-09-08', delivery='2025/26 to 2027/28',
            note='Fifth allocation round. Applications 30 March to 24 April 2023; results published on 8 September 2023. '
                 'Delivery years 2025/26 to 2027/28 for Pot 1 and 2026/27 to 2027/28 for Pot 2. No offshore wind appears in the '
                 'results table.'),
    6: dict(sub='SUB-000205', name='Allocation Round 6', code='AR6', results='2024-09-03', delivery='2026/27 to 2028/29',
            note='Sixth allocation round. Applications 27 March to 19 April 2024; results published on 3 September 2024. '
                 'Delivery years 2026/27 to 2027/28 for Pot 1 and 2027/28 to 2028/29 for Pots 2 and 3.'),
}

CIT = []
_c = [4000]


def cit(table, key, field, source, locator, support, conf, note):
    CIT.append(dict(citation_id='CIT-%06d' % _c[0], table_name=table, record_key=key, field_name=field, source_id=source,
                    locator=locator, support=support, confidence=conf, quote_or_note=note))
    _c[0] += 1


# ------------------------------------------------------------------ SUB_MARKET
subs = []
for n, r in ROUNDS.items():
    subs.append(dict(sub_market_id=r['sub'], mechanism_id='MEC-0031', sub_market_type='allocation_round', name=r['name'],
                     external_code=r['code'], min_contract_length='P15Y', max_contract_length='P15Y', status='closed',
                     status_as_of=TODAY, notes=r['note'], record_status='proposed'))
    cit('sub_market', r['sub'], 'name', RES[n], 'document title', 'supports', 'high',
        'The results document names the round (%s).' % r['name'])
    cit('sub_market', r['sub'], 'external_code', RES[n], 'document title', 'supports', 'medium',
        'Standard abbreviation of the round number; the source title names the round.')
    cit('sub_market', r['sub'], 'status', RES[n], 'opening paragraph', 'supports', 'medium',
        'Results were published on %s, so the allocation is complete; later contract signing is not tracked here.' % r['results'])
    for f in ('min_contract_length', 'max_contract_length'):
        cit('sub_market', r['sub'], f, AGR[n], 'Part 3 Term', 'supports', 'high',
            'The generic CfD Agreement for the round sets the Specified Expiry Date at the 15th anniversary of the start '
            'date or the end of the target commissioning window: 15 years for every technology.')
    cit('sub_market', r['sub'], 'notes', NOTICE[n] if n != 1 else NOTICE[1], 'notice or framework', 'supports', 'high',
        'Dates and delivery years in the note come from the round notice (or, for AR1, the allocation framework and budget '
        'notice) and the results document.')

cit('sub_market', 'SUB-000200', 'notes', BN1, 'paragraph 3', 'supports', 'high',
    'The budget notice says the first allocation round was established by the allocation round notice of 29 August 2014.')
for f in ('min_contract_length', 'max_contract_length'):
    cit('sub_market', 'SUB-000200', f, TERMS1, 'Key points on contract terms', 'supports', 'medium',
        'The December 2013 policy decision sets a 15-year contract for renewable technologies.')

# ------------------------------------------------------------------ MILESTONE (MIL-000140..)
mil = []
_m = [140]


def ms(n, mtype, date, status_src, note, loc, locnote=None, conf='high'):
    mid = 'MIL-%06d' % _m[0]
    _m[0] += 1
    mil.append(dict(milestone_id=mid, mechanism_id='MEC-0031', sub_market_id=ROUNDS[n]['sub'], milestone_type=mtype,
                    milestone_date=date, date_precision='day', date_status='actual', source_id=status_src, notes=note,
                    record_status='proposed'))
    cit('milestone', mid, 'milestone_date', status_src, loc, 'supports', conf, locnote or note)


ms(1, 'application_window_opened', '2014-10-16', NOTICE[1], 'AR1 opened for applications.', 'Rule 1.2')
ms(1, 'results_published', '2015-02-26', RES[1], 'AR1 outcome published by DECC at 7am.', 'opening paragraph')
for n, opened, closed_ in ((2, '2017-04-03', '2017-04-21'), (3, '2019-05-29', '2019-06-18'),
                           (4, '2021-12-13', '2022-01-14'), (5, '2023-03-30', '2023-04-24'),
                           (6, '2024-03-27', '2024-04-19')):
    ms(n, 'application_window_opened', opened, NOTICE[n], 'Commencement date of AR%d, as set by the allocation round notice.' % n,
       'bullet 1 (commencement date)')
    ms(n, 'application_window_closed', closed_, NOTICE[n], 'Application closing date of AR%d, as set by the allocation round notice.' % n,
       'bullet 2 (application closing date)')
    ms(n, 'results_published', ROUNDS[n]['results'], RES[n], 'AR%d results published.' % n, 'opening paragraph')
ms(2, 'closed', '2017-09-11', NOTICE[2], 'End date of the round as set by the allocation round notice (same day as the results).',
   'bullet 3 (end date of the round)')
ms(3, 'closed', '2019-11-29', NOTICE[3], 'End date of the round as set by the allocation round notice.',
   'bullet 3 (end date of the round)')

# ------------------------------------------------------------------ MECHANISM_ORG_ROLE (MOR-000500..)
mor = []
for i, n in enumerate((3, 4, 5, 6)):
    mid = 'MOR-%06d' % (500 + i)
    mor.append(dict(role_id=mid, mechanism_id='MEC-0031', sub_market_id=ROUNDS[n]['sub'], org_id='ORG-0002',
                    role='delivery_body', source_id=NOTICE[n],
                    notes='National Grid ESO (now NESO, ORG-0001, the same company renamed) was the EMR Delivery Body for this round.'
                    if n > 3 else
                    'The round notice is given under regulation 4 to National Grid ESO, the EMR Delivery Body; the AR3 notice does not use the title.',
                    record_status='proposed'))
    cit('mechanism_org_role', mid, 'org_id', NOTICE[n], 'addressee paragraph', 'supports', 'high' if n > 3 else 'medium',
        'The allocation round notice is addressed to National Grid ESO%s.' % (' as EMR Delivery Body' if n > 3 else ''))
    cit('mechanism_org_role', mid, 'role', NOTICE[n], 'addressee paragraph', 'supports', 'high' if n > 3 else 'medium',
        'Delivery body under regulation 4 of the Allocation Regulations.')

# ------------------------------------------------------------------ PARAMETER_VALUES
PARHDR = header('PARAMETER_VALUES')
pars_main, pars_opt = [], []
_p = [300]
_po = [9001]   # placeholder numbers in optional/ (renumber on apply)
asp_rows = []


def par(n, parameter, tech, value, unit, qualifier='', note='', base=None, opt=False, loc='', conf='high', asp=False):
    if opt or asp:
        pid = 'PAR-%06d' % _po[0]
        _po[0] += 1
    else:
        pid = 'PAR-%06d' % _p[0]
        _p[0] += 1
    row = dict(parameter_value_id=pid, mechanism_id='MEC-0031', sub_market_id=ROUNDS[n]['sub'], parameter=parameter,
               qualifier=qualifier, technology=tech, value=value, unit=unit,
               price_base_year=2012 if unit == 'gbp_per_mwh' else '', as_of_date=ROUNDS[n]['results'],
               value_status='final', source_id=RES[n], notes=note, record_status='proposed')
    (pars_opt if (opt or asp) else pars_main).append(row)
    if unit == 'gbp_per_mwh':
        cit('parameter_values', pid, 'price_base_year', RES[n], 'heading of tables (A) and (E)', 'supports', 'high',
            'The results document states strike prices are in 2012 prices.')
    cit('parameter_values', pid, 'value', RES[n], loc, 'supports', conf, note or 'Value as published.')
    return pid


def yr(y):
    return 'delivery year ' + y


E = 'table (E)'
F = 'table (F)'

# AR3 (3 technologies, two delivery years, two clearing prices; capacity total)
ar3 = {  # tech: ((year, price, mw), ...), total
    'act': ((('2023/24', 39.65, 27.50), ('2024/25', 41.611, 6.10)), 33.60, (113, 111)),
    'remote_island_wind': ((('2023/24', 39.65, 225.72), ('2024/25', 41.611, 49.50)), 275.22, (82, 82)),
    'offshore_wind': ((('2023/24', 39.65, 2612.00), ('2024/25', 41.611, 2854.00)), 5466.00, (56, 53)),
}
for tech, (rows, total, asps) in ar3.items():
    for y, p, mw in rows:
        par(3, 'strike_price', tech, p, 'gbp_per_mwh', yr(y), '%s MW awarded at this price for delivery year %s.' % (('%.2f' % mw).rstrip('0').rstrip('.'), y), loc=E)
    par(3, 'capacity_awarded', tech, total, 'mw', '', 'Total across delivery years 2023/24 (%.2f MW) and 2024/25 (%.2f MW).' % (rows[0][2], rows[1][2]), loc=E)
    for (y, p, mw), a in zip(rows, asps):
        par(3, 'administrative_strike_price', tech, a, 'gbp_per_mwh', yr(y), 'Administrative strike price for delivery year %s.' % y, asp=True, loc=F)

# AR4
ar4 = [('solar_pv', 45.99, 2209.41, 47, 'Pot 1; 251.38 MW for delivery year 2023/24 and 1,958.03 MW for 2024/25.'),
       ('onshore_wind', 42.47, 887.96, 53, 'Pot 1; all in delivery year 2024/25.'),
       ('energy_from_waste_chp', 45.99, 30.00, 121, 'Pot 1; all in delivery year 2024/25.'),
       ('tidal_stream', 178.54, 40.82, 211, 'Pot 2; 5.62 MW for delivery year 2025/26 and 35.20 MW for 2026/27.'),
       ('floating_offshore_wind', 87.30, 32.00, 122, 'Pot 2; all in delivery year 2026/27.'),
       ('remote_island_wind', 46.39, 597.60, 62, 'Pot 2; all in delivery year 2026/27.'),
       ('offshore_wind', 37.35, 6994.34, 46, 'Pot 3; all in delivery year 2026/27.')]
for tech, p, mw, a, note in ar4:
    par(4, 'strike_price', tech, p, 'gbp_per_mwh', '', note, loc=E)
    par(4, 'capacity_awarded', tech, mw, 'mw', '', note, loc=E)
    par(4, 'administrative_strike_price', tech, a, 'gbp_per_mwh', '', 'Administrative strike price for the round.', asp=True, loc=F)

# AR5
ar5 = [('solar_pv', 47.00, 1927.68, 47, 'Pot 1; 393.96 MW for delivery year 2025/26, 150.74 MW for 2026/27 and 1,382.98 MW for 2027/28.'),
       ('onshore_wind', 52.29, 1480.74, 53, 'Pot 1; 31.10 MW for 2025/26, 204.40 MW for 2026/27 and 1,245.24 MW for 2027/28.'),
       ('remote_island_wind', 52.29, 223.60, 53, 'Pot 1; all in delivery year 2027/28.'),
       ('tidal_stream', 198.00, 53.04, 202, 'Pot 2; 4.50 MW for delivery year 2026/27 and 48.54 MW for 2027/28.'),
       ('geothermal', 119.00, 12.00, 119, 'Pot 2; 7.00 MW for delivery year 2026/27 and 5.00 MW for 2027/28.')]
for tech, p, mw, a, note in ar5:
    par(5, 'strike_price', tech, p, 'gbp_per_mwh', '', note, loc=E)
    par(5, 'capacity_awarded', tech, mw, 'mw', '', note, loc=E)
    par(5, 'administrative_strike_price', tech, a, 'gbp_per_mwh', '', 'Administrative strike price for the round.', asp=True, loc=F)

# AR6
ar6 = [('solar_pv', '', 50.07, 3288.31, 61, 'Pot 1; 1,091.54 MW for delivery year 2026/27 and 2,196.77 MW for 2027/28.'),
       ('onshore_wind', '', 50.90, 990.37, 64, 'Pot 1; 272.58 MW for delivery year 2026/27 and 717.79 MW for 2027/28.'),
       ('tidal_stream', '', 172.00, 28.00, 261, 'Pot 2; 10 MW for delivery year 2027/28 and 18 MW for 2028/29.'),
       ('floating_offshore_wind', '', 139.93, 400.00, 176, 'Pot 2; all in delivery year 2028/29.'),
       ('offshore_wind', '', 58.87, 3363.07, 73, 'Pot 3; all in delivery year 2028/29.'),
       ('offshore_wind', 'Permitted Reduction', 54.23, 1578.51, 73,
        'Pot 3; offshore wind awarded as a Permitted Reduction, all in delivery year 2027/28. The results table lists it as a separate line, with its own clearing price.')]
for tech, q, p, mw, a, note in ar6:
    par(6, 'strike_price', tech, p, 'gbp_per_mwh', q, note, loc=E)
    par(6, 'capacity_awarded', tech, mw, 'mw', q, note, loc=E)
    par(6, 'administrative_strike_price', tech, a, 'gbp_per_mwh', q, 'Administrative strike price for the round.', asp=True, loc=F)

# AR1 and AR2 (optional: outside the PAR id range)
ar1_projects = {  # tech: [(mw, price, year)]
    'act': [(26, 114.39, '2018-19'), (25, 119.89, '2017-18'), (11, 119.89, '2017-18')],
    'energy_from_waste_chp': [(49.75, 80.00, '2018-19'), (45, 80.00, '2018-19')],
    'offshore_wind': [(714, 119.89, '2017-18'), (448, 114.39, '2018-19')],
    'onshore_wind': [(177, 82.5, '2018-19'), (104, 82.5, '2018-19'), (96, 82.5, '2018-19'), (60, 82.5, '2018-19'),
                     (45, 79.23, '2016-17'), (40, 79.99, '2017-18'), (39.1, 82.5, '2018-19'), (37.5, 82.5, '2018-19'),
                     (37.5, 79.99, '2017-18'), (30, 82.5, '2018-19'), (29.9, 82.5, '2018-19'), (20, 82.5, '2018-19'),
                     (16.4, 82.5, '2018-19'), (10, 82.5, '2018-19'), (6.15, 82.5, '2018-19')],
    'solar_pv': [(19.1, 50.00, '2015-16'), (14.67, 79.23, '2016-17'), (13.78, 50.00, '2015-16'), (12, 79.23, '2016-17'),
                 (12, 79.23, '2016-17')],
}
ar1_pots = {'act': 'Pot 2', 'energy_from_waste_chp': 'Pot 1', 'offshore_wind': 'Pot 2', 'onshore_wind': 'Pot 1',
            'solar_pv': 'Pot 1'}
for tech, rows in ar1_projects.items():
    groups = {}
    for mw, p, y in rows:
        groups.setdefault((p, y), []).append(mw)
    total = round(sum(mw for mw, _, _ in rows), 2)
    for (p, y), mws in sorted(groups.items(), key=lambda kv: kv[0][1]):
        par(1, 'strike_price', tech, p, 'gbp_per_mwh', 'delivery year ' + y,
            '%s MW awarded at this price in %d project%s (sum of the project table); delivery year %s.' % (
                ('%.2f' % sum(mws)).rstrip('0').rstrip('.'), len(mws), '' if len(mws) == 1 else 's', y),
            opt=True, loc='table (A), project rows', conf='medium')
    par(1, 'capacity_awarded', tech, total, 'mw', '', 'Sum of the project sizes in table (A); the document gives no technology total.',
        opt=True, loc='table (A), project rows', conf='medium')

ar2 = {'act': ((('2021/22', 74.75, 56.31), ('2022/23', 40.00, 8.00)), 64.31, (125, 115)),
       'dedicated_biomass_chp': ((('2021/22', 74.75, 85.64),), 85.64, (115,)),
       'offshore_wind': ((('2021/22', 74.75, 860.0), ('2022/23', 57.50, 2336.0)), 3196.0, (105, 100))}
for tech, (rows, total, asps) in ar2.items():
    for y, p, mw in rows:
        par(2, 'strike_price', tech, p, 'gbp_per_mwh', yr(y), '%s MW awarded at this price for delivery year %s.' % (('%.2f' % mw).rstrip('0').rstrip('.'), y), opt=True, loc='table (D)')
    par(2, 'capacity_awarded', tech, total, 'mw', '', 'Total across delivery years as published in table (D).', opt=True, loc='table (D)')
    for (y, p, mw), a in zip(rows, asps):
        par(2, 'administrative_strike_price', tech, a, 'gbp_per_mwh', yr(y), 'Administrative strike price for delivery year %s, from table (E).' % y, asp=True, loc='table (E)',
            conf='medium')

# ------------------------------------------------------------------ edits
mech = [r for r in read('MECHANISM') if r['mechanism_id'] == 'MEC-0031'][0]
old = mech['notes']
new = old.replace('(AR7, AR7a and AR8 so far; AR1 to AR6 are not yet added)', '(AR1 to AR7a and AR8)')
assert new != old
edits = [dict(mechanism_id='MEC-0031', field='notes', old_value=old, new_value=new)]

# ------------------------------------------------------------------ write
def split(rows, pred):
    return [r for r in rows if pred(r)], [r for r in rows if not pred(r)]


main_par = [r for r in pars_main]
opt_par = [r for r in pars_opt if r['parameter'] != 'administrative_strike_price']
asp_par = [r for r in pars_opt if r['parameter'] == 'administrative_strike_price']
write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), SRCS)
write(os.path.join(HERE, 'SUB_MARKET.csv'), header('SUB_MARKET'), subs)
write(os.path.join(HERE, 'MILESTONE.csv'), header('MILESTONE'), mil)
write(os.path.join(OPT, 'MECHANISM_ORG_ROLE.csv'), header('MECHANISM_ORG_ROLE'), mor)
mor_keys = {r['role_id'] for r in mor}
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), PARHDR, main_par)
write(os.path.join(HERE, 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], edits)
main_keys = {r['parameter_value_id'] for r in main_par}
opt_keys = {r['parameter_value_id'] for r in opt_par + asp_par}
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), [c for c in CIT if c['record_key'] not in opt_keys and c['record_key'] not in mor_keys])
write(os.path.join(OPT, 'PARAMETER_VALUES_AR1_AR2_and_asp.csv'), PARHDR, opt_par + asp_par)
write(os.path.join(OPT, 'CITATIONS_for_optional_rows.csv'), header('CITATIONS'),
      [c for c in CIT if c['record_key'] in opt_keys or c['record_key'] in mor_keys])
write(os.path.join(OPT, 'LK_PARAMETER.csv'), header('LK_PARAMETER'),
      [dict(code='administrative_strike_price', label='Administrative strike price',
            definition='The ceiling price per MWh that a CfD allocation round sets for a technology (and delivery year); bids above it are not accepted. A round result compares the clearing strike price with it.',
            source_id=RES[6])])
# optional SCHEME_INFO indexation
write(os.path.join(OPT, 'SCHEME_INFO_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [dict(mechanism_id='MEC-0031', field='indexation', old_value='', new_value='cpi')])
write(os.path.join(OPT, 'CITATIONS_scheme_info_indexation.csv'), header('CITATIONS'),
      [dict(citation_id='CIT-%06d' % 4490, table_name='scheme_info', record_key='MEC-0031', field_name='indexation',
            source_id=TERMS1, locator='Key points on contract terms', support='supports', confidence='medium',
            quote_or_note='The standard CfD terms of 4 December 2013 index payments to inflation (CPI). The document is a 2013 policy decision; the strike prices of AR1 to AR6 are in 2012 prices and the AR6 core parameters give a CPI adjustor, so the indexation is CPI for these rounds.')])
print('PAR main', len(main_par), 'optional', len(opt_par), 'asp', len(asp_par), 'CIT', len(CIT), 'SRC', len(SRCS))
