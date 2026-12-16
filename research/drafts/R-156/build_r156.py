"""Build the R-156 drafts (Capacity Market auction history: targets, price caps and exact volumes on MEC-0029).
Writes research/drafts/R-156/*.csv (main) and optional/<name>/ (alternatives). Reads CSV/ for headers and old values only.
Run: python research/drafts/R-156/build_r156.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
TODAY = '2026-12-16'
OGL = ('GOV.UK footer says content is available under the Open Government Licence v3.0 except where otherwise '
       'stated (Crown copyright).')
NESO = ('The NESO data portal names the NESO Open Data Licence v1.0, which is based on the Open Government Licence '
        "v3.0: copy, adapt and exploit commercially, acknowledging 'Supported by National Energy SO Open Data'.")


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def rows(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write(path, hdr, rs):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rs:
            w.writerow([r.get(h, '') for h in hdr])
    print('wrote', os.path.relpath(path, ROOT), len(rs))


# ------------------------------------------------------------------ sources (SRC-1750..)
SRCS = []
_s = [1750]
A = 'https://assets.publishing.service.gov.uk/media/'
G = 'https://www.gov.uk/government/publications/'


def src(title, url, pub, doc_type, ver, notes, terms=OGL):
    sid = 'SRC-%04d' % _s[0]
    _s[0] += 1
    SRCS.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=doc_type,
                     version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=terms))
    return sid


NS = 'https://www.neso.energy/data-portal/capacity-market-register/'
S_STATIC = src('Capacity Market Auction Static Data (NESO Data Portal dataset)', NS + 'capacity_market_auction_static_data',
               'ORG-0001', 'dataset', '2026-09-09',
               'NESO (EMR Delivery Body) Capacity Market Register dataset, one row per auction since 2016/17: clearing price, '
               'auction target capacity (MW) and total volume of agreements awarded (MW), plus termination fee and penalty-cap '
               'terms. CSV read: https://api.neso.energy/dataset/0b3ab475-5622-4465-8825-9d35d03bb28b/resource/'
               '784fa703-1460-42cd-a8bb-fba4dcabac8d/download/capacity-market-auction-static-data.csv (resource last modified '
               '2026-09-09). The portal does not define "target"; in every row checked the value equals the final target in the '
               'Secretary of State letters. The Early Auction row is labelled "2017-18 (T-1)" and the Transitional rows "(TR)". '
               'The T-4 2022/23 row is blank because that auction was suspended.', NESO)
S_COST = src('Capacity Market Auction Capacity and Cost (NESO Data Portal dataset)', NS + 'capacity_market_auction_capacity_and_cost',
             'ORG-0001', 'dataset', '2026-09-09',
             'NESO (EMR Delivery Body) Capacity Market Register dataset: capacity awarded (MW, to three decimals) and forecast cost '
             '(awarded capacity times clearing price) by auction and delivery year, including multi-year agreements. CSV read: '
             'https://api.neso.energy/dataset/0b3ab475-5622-4465-8825-9d35d03bb28b/resource/b1b58919-eaa4-40ea-80df-3d3e526f8223/'
             'download/capacity-market-auction-capacity-and-cost.csv. The first-year row of each auction is its headline volume; '
             'for two auctions it differs slightly from the Auction Monitor figure (see the R-156 proposal).', NESO)


def letter(title, asset, page, pub, ver, note):
    return src(title, A + asset, pub, 'other', ver, 'Letter from the Secretary of State or Minister to National Grid (EMR Delivery '
               'Body), published on GOV.UK (page: %s%s). %s' % (G, page, note))


L = {}
L['davey_jun14'] = letter('Letter from Edward Davey to National Grid confirming the first capacity auction parameters (27 June 2014)',
                          '5a7dd3a0ed915d2ac884dc9a/20140627_Edward_Davey_to_Nick_Winser_and_Mark_Ripley.pdf',
                          'letter-from-edward-davey-confirming-auction-parameters', 'ORG-0105', '2014-06-27',
                          'Initial T-4 parameters for delivery 2018/19: target 50,800 MW, price cap GBP 75/kW/yr (2012 prices).')
L['davey_oct14'] = letter('Update to the target capacity for the Capacity Market auction (Edward Davey letter, 13 October 2014)',
                          '5a7e493be5274a2e8ab47089/141013_SoS_to_NG_re_auction_parameters.pdf',
                          'update-to-the-target-capacity-for-the-capacity-market-auction', 'ORG-0105', '2014-10-13',
                          'Scanned letter with no text layer; read from a rendered image. Cuts the 2018/19 T-4 target by 2,200 MW to 48,600 MW.')
L['rudd_jun15'] = letter('Letter from Amber Rudd to National Grid confirming capacity auction parameters (29 June 2015)',
                         '5a7f3988e5274a2e8ab4ae22/150629_SoS_NG_Confirmation_of_Capacity_Auction_Parameters.pdf',
                         'letter-from-amber-rudd-to-national-grid-about-the-capacity-market-t4-auction-and-the-first-transitional-arrangement-auction',
                         'ORG-0105', '2015-06-29',
                         'Scanned letter, read from a rendered image. Initial T-4 2019/20 target 45,400 MW, price cap GBP 75/kW/yr; '
                         'first Transitional Arrangements (TA) auction target 1,500 MW, price cap GBP 40/kW/yr.')
L['rudd_oct15'] = letter('Confirmation of demand curve parameters for the next T-4 and first TA capacity auctions (Amber Rudd letter, 12 October 2015)',
                         '5a80711d40f0b62302693876/151012_SoS_to_Grid_re_CM_parameters.pdf',
                         'letter-from-amber-rudd-to-national-grid-about-the-revised-auction-parameters-for-the-capacity-market-t4-auction-and-the-first-transitional-arrangement',
                         'ORG-0105', '2015-10-12',
                         'Scanned letter, read from a rendered image. T-4 2019/20 target 44.665 GW; TA 2016/17 target cut to 900 MW; other '
                         'parameters unchanged. Table 1 is headed "2014 T-4 auction" in its first column, an evident slip: the text and the '
                         'heading say the 2015 auction for 2019/20.')
L['rudd_jul16'] = letter('Confirmation of capacity auction parameters (Amber Rudd letter, 6 July 2016)',
                         '5a80a50c40f0b62305b8c564/Amber_Rudd_Letter.pdf',
                         'letter-from-amber-rudd-to-national-grid-about-second-capacity-market-auction-the-201718-early-auction-and-the-second-transitional-arrangement-auctio',
                         'ORG-0105', '2016-07-06',
                         'Scanned letter, read from a rendered image. Initial parameters: T-4 2020/21 target 52,000 MW, supplementary '
                         '(early) auction 2017/18 target 53,800 MW, second TA auction 300 MW; price cap GBP 75/kW/yr in all three.')
L['clark_oct16'] = letter('Capacity Market auction parameters: open letter from BEIS to National Grid (27 October 2016)',
                          '5a801fb140f0b62302691a81/161027_SoS_to_NG_on_CM_Parameters.pdf',
                          'capacity-market-auction-parameters-open-letter-from-beis-to-national-grid', 'ORG-0106', '2016-10-27',
                          'Scanned letter, read from a rendered image. Final targets: T-4 2020/21 51.7 GW, early auction 2017/18 53.6 GW; '
                          'TA parameters unchanged; other parameters unchanged.')
L['norman_feb17'] = letter('Letter from Jesse Norman to National Grid confirming parameters for the Transitional Arrangements auction 2017 (February 2017)',
                           '5a7488efed915d0e8e398f7e/Cordi_O_Hara_LO.pdf',
                           'letter-from-jesse-norman-to-national-grid-confirming-parameters-for-the-transitional-arrangements-capacity-market-auction-2017',
                           'ORG-0106', '2017-02',
                           'Scanned letter with a poor text layer (day of the month illegible; February 2017); table read from the text layer. '
                           'TA 2017/18: target 300 MW, price cap GBP 75/kW, tolerance widened to plus or minus 200 MW.')
L['clark_jul17'] = letter('Security of Electricity Supply: confirmation of Capacity Auction parameters (Greg Clark letter, 5 July 2017)',
                          '5a82c17f40f0b62305b942d1/170705_SoS_to_National_Grid.pdf',
                          'capacity-market-auction-parameters-open-letter-from-beis-to-national-grid-july-2017', 'ORG-0106', '2017-07-05',
                          'Scanned letter, poor text layer. T-4 2021/22: 50,500 MW total with 400 MW set aside, so 50,100 MW to auction; T-1 '
                          '2018/19: 6,000 MW. The parameters may be refined after prequalification.')
L['clark_may19'] = letter('Capacity Market auction parameters: open letter from BEIS to National Grid ESO (9 May 2019)',
                          '647dab4d5f7bb700127fa427/capacity-market-letter-sos-duncan-burt-t1-parameters-9-May-2019.pdf',
                          'capacity-market-auction-parameters-open-letter-from-beis-to-national-grid-eso-may-2019', 'ORG-0106', '2019-05-09',
                          'Replacement T-1 auction for 2019/20 (postponed from January 2019): target 2.7 GW, other parameters unchanged.')
L['skid_jul19'] = letter('Capacity Market auction parameters letter from BEIS to National Grid ESO (9 July 2019)',
                         '647dd61f5f7bb7000c7fa4ac/capacity-market-auction-parameters-letter-ng-eso-9-july-2019.pdf',
                         'capacity-market-auction-parameters-letter-from-beis-to-national-grid-eso-july-2019', 'ORG-0106', '2019-07-09',
                         'T-1 2020/21 (target 300 MW), T-4 2023/24 (total 44,700 MW, 1,200 MW set aside, so 43,500 MW) and the minded-to '
                         'T-3 2022/23; price cap GBP 75/kW/yr. The table text layer is jumbled; read together with the 11 December 2019 letter.')
L['skid_t3'] = letter('Capacity Market T-3 auction parameters letter from BEIS to National Grid ESO (18 July 2019)',
                      '5d317eaae5274a14f6df1b28/Letter_Chris_Skidmore_to_ESO_T-3_parameters_decision_18July2019.pdf',
                      'capacity-market-auction-parameters-letter-from-beis-to-national-grid-eso-july-2019', 'ORG-0106', '2019-07-18',
                      'T-3 auction for 2022/23: target 44.2 GW, price cap GBP 75/kW/yr.')
L['leadsom_dec19'] = letter('Capacity Market auction determination: open letter from BEIS to National Grid (11 December 2019)',
                            '5e1c4d24e5274a06bd505734/20191211-andrea-leadsom-letter-to-eso-confirming-parameters-update-2019.pdf',
                            'capacity-market-auction-determination-open-letter-from-beis-to-national-grid-december-2019', 'ORG-0106', '2019-12-11',
                            'Adjusted parameters: T-1 2020/21 target 0.3 GW, T-3 2022/23 44 GW, T-4 2023/24 43.3 GW; price cap GBP 75/kW/yr. '
                            'The table text layer is misaligned; the price cap is identified from the parallel table in the 11 February 2020 letter.')
L['kwarteng_feb20'] = letter('Capacity Market auction parameters: open letter from BEIS to National Grid (11 February 2020)',
                             '5e44274240f0b677c9e38c9b/Open_letter_from_BEIS_to_National_Grid__February_2020.pdf',
                             'capacity-market-auction-parameters-open-letter-from-beis-to-national-grid-february-2020', 'ORG-0106', '2020-02-11',
                             'Final T-4 2023/24 target 43.1 GW; price cap GBP 75/kW/yr.')
L['kwarteng_jan22'] = letter('Capacity Market auction parameters confirmation: letter from BEIS to National Grid ESO (21 January 2022)',
                             '61ee8751e90e0703787c56b9/capacity-market-auction-parameters-2022.pdf',
                             'capacity-market-auction-parameters-confirmation-letter-from-beis-to-national-grid-eso-january-2022', 'ORG-0106',
                             '2022-01-21',
                             'Final parameters for the February 2022 auctions: T-1 2022/23 target 5.361 GW; T-4 2025/26 target 42.1 GW; price cap '
                             'GBP 75/kW/yr in both.')

# ------------------------------------------------------------------ parameter values (PAR-001900..)
PARS, CITS = [], []
_p = [1900]
_c = [16500]


def dy(y):
    a = int(y[:4])
    return '%d-10-01' % a, '%d-09-30' % (a + 1)


def cit(table, key, field, s, loc, sup, conf, note):
    CITS.append(dict(citation_id='CIT-%06d' % _c[0], table_name=table, record_key=key, field_name=field, source_id=s,
                     locator=loc, support=sup, confidence=conf, quote_or_note=note))
    _c[0] += 1


def par(sub, parameter, y, value, unit, s, note, asof='', status='final', qual=None):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    vf, vt = dy(y)
    PARS.append(dict(parameter_value_id=pid, mechanism_id='MEC-0029', sub_market_id=sub, parameter=parameter,
                     qualifier=qual or ('delivery year ' + y), value=value, unit=unit, valid_from=vf, valid_to=vt,
                     as_of_date=asof, value_status=status, source_id=s, notes=note, record_status='proposed'))
    return pid


REG_KEY = {  # NESO static data row name for each auction
    ('SUB-000002', '2018/19'): '2018-19 (T-4)', ('SUB-000002', '2019/20'): '2019-20 (T-4)',
    ('SUB-000002', '2020/21'): '2020-21 (T-4)', ('SUB-000351', '2017/18'): '2017-18 (T-1) [the Early Auction]',
    ('SUB-000350', '2022/23'): '2022-23 (T-3)', ('SUB-000002', '2023/24'): '2023-24 (T-4)',
    ('SUB-000001', '2020/21'): '2020-21 (T-1)', ('SUB-000352', '2016/17'): '2016-17 (TR)',
    ('SUB-000352', '2017/18'): '2017-18 (TR)',
}
NAME = {'SUB-000001': 'T-1', 'SUB-000002': 'T-4', 'SUB-000350': 'T-3', 'SUB-000351': 'Early Auction',
        'SUB-000352': 'Transitional Arrangements'}

# target: (sub, delivery year, MW, source, locator, note, [extra supporting letters])
TGT = [
    ('SUB-000002', '2018/19', '48600', L['davey_oct14'], 'Table 1',
     'Final target for the 2014 T-4 auction, set on 13 October 2014 after prequalification (2,200 MW below the 50,800 MW of 27 June 2014).'),
    ('SUB-000002', '2019/20', '44665', L['rudd_oct15'], 'Table 1',
     'Final target for the 2015 T-4 auction, set on 12 October 2015 (735 MW below the 45,400 MW of 29 June 2015).'),
    ('SUB-000002', '2020/21', '51700', L['clark_oct16'], 'T4 table',
     'Final target for the 2016 T-4 auction, set on 27 October 2016 (the 6 July 2016 letter gave 52,000 MW; the Delivery Body had advised 51,100 MW).'),
    ('SUB-000351', '2017/18', '53600', L['clark_oct16'], 'Early auction table',
     'Final target for the early (supplementary) auction, set on 27 October 2016 (the 6 July 2016 letter gave 53,800 MW).'),
    ('SUB-000350', '2022/23', '44000', L['leadsom_dec19'], 'parameter table',
     'Target for the T-3 auction held January 2020, confirmed on 11 December 2019 (the 18 July 2019 letter gave 44.2 GW).'),
    ('SUB-000002', '2023/24', '43100', L['kwarteng_feb20'], 'parameter table',
     'Final target for the T-4 auction held March 2020, confirmed on 11 February 2020 (earlier letters gave 43.5 GW in July 2019 and 43.3 GW in December 2019).'),
    ('SUB-000001', '2020/21', '300', L['leadsom_dec19'], 'parameter table',
     'Target for the T-1 auction held February 2020 (0.3 GW, confirmed 11 December 2019; same figure in the 9 July 2019 letter).'),
    ('SUB-000352', '2016/17', '900', L['rudd_oct15'], 'Table 2',
     'Target for the first Transitional Arrangements auction (January 2016), cut from 1,500 MW to 900 MW on 12 October 2015.'),
    ('SUB-000352', '2017/18', '300', L['norman_feb17'], 'parameter table',
     'Target for the second Transitional Arrangements auction (22 March 2017): 300 MW, with tolerance widened to plus or minus 200 MW.'),
]
for sub, y, mw, s, loc, note in TGT:
    p = par(sub, 'target_capacity', y, mw, 'mw', s, note)
    cit('parameter_values', p, 'value', s, loc, 'supports', 'high', note)
    k = REG_KEY[(sub, y)]
    cit('parameter_values', p, 'value', S_STATIC, "row %s, column Auction Target Capacity_MW" % k.split(' [')[0], 'supports', 'high',
        'NESO register gives the same target (%s MW).' % mw)

# price caps: (sub, year, value, source, locator, note)
CAP = [
    ('SUB-000002', '2018/19', '75', L['davey_jun14'], 'Table 2', 'Price cap stated for the 2014 T-4 auction; the letter says its prices are in 2012 terms, indexed to the delivery year by CPI.'),
    ('SUB-000002', '2019/20', '75', L['rudd_jun15'], 'Table 1a', 'Price cap for the 2015 T-4 auction (indexation base period 2014/15).'),
    ('SUB-000002', '2020/21', '75', L['rudd_jul16'], 'Table 1', 'Price cap for the 2016 T-4 auction (indexation base 2015/16).'),
    ('SUB-000351', '2017/18', '75', L['rudd_jul16'], 'Table 2', 'Price cap for the early (supplementary) auction.'),
    ('SUB-000350', '2022/23', '75', L['skid_t3'], 'Table 1', 'Price cap for the T-3 auction.'),
    ('SUB-000002', '2023/24', '75', L['kwarteng_feb20'], 'parameter table', 'Price cap for the 2020 T-4 auction.'),
    ('SUB-000001', '2020/21', '75', L['leadsom_dec19'], 'parameter table', 'Price cap for the T-1 auction held February 2020.'),
    ('SUB-000352', '2016/17', '40', L['rudd_jun15'], 'Table 2', 'Price cap for the first Transitional Arrangements auction (set lower than the main auctions; the 12 October 2015 letter left it unchanged).'),
    ('SUB-000352', '2017/18', '75', L['norman_feb17'], 'parameter table', 'Price cap for the second Transitional Arrangements auction (also in the 6 July 2016 letter, Table 3).'),
]
for sub, y, v, s, loc, note in CAP:
    p = par(sub, 'price_cap', y, v, 'gbp_per_kw_year', s, note)
    cit('parameter_values', p, 'value', s, loc, 'supports', 'high', note)

# T-1 2020/21: the 9 July 2019 letter gave the same target and cap
for p in PARS:
    if p['sub_market_id'] == 'SUB-000001' and p['qualifier'] == 'delivery year 2020/21':
        cit('parameter_values', p['parameter_value_id'], 'value', L['skid_jul19'], 'Table 1 (T-1 column)', 'supports', 'medium',
            'The 9 July 2019 letter already set this T-1 %s (%s %s); table text layer is jumbled, read against the 11 December 2019 letter.'
            % ('target' if p['parameter'] == 'target_capacity' else 'price cap', p['value'], p['unit']))

# ----- existing rows: second primary source (the register) agreeing with the stored target
EXIST_TGT = [  # (PAR id, register row, MW)
    ('PAR-000645', '2024-25 (T-4)', '40100'), ('PAR-000646', '2025-26 (T-4)', '42100'), ('PAR-000647', '2026-27 (T-4)', '43900'),
    ('PAR-000648', '2027-28 (T-4)', '44000'), ('PAR-000649', '2028-29 (T-4)', '43700'), ('PAR-000650', '2018-19 (T-1)', '4900'),
    ('PAR-000652', '2021-22 (T-1)', '2400'), ('PAR-000653', '2022-23 (T-1)', '5361'), ('PAR-000654', '2023-24 (T-1)', '5800'),
    ('PAR-000655', '2024-25 (T-1)', '7700'), ('PAR-000656', '2025-26 (T-1)', '7500'),
]
for pid, k, mw in EXIST_TGT:
    cit('parameter_values', pid, 'value', S_STATIC, 'row %s, column Auction Target Capacity_MW' % k, 'supports', 'high',
        'NESO register gives the same target (%s MW).' % mw)
cit('parameter_values', 'PAR-000646', 'value', L['kwarteng_jan22'], 'Table 1 and text', 'supports', 'high',
    'Secretary of State set the T-4 2025/26 target at 42.1 GW (43.6 GW less 1.5 GW set aside for the later T-1).')
cit('parameter_values', 'PAR-000653', 'value', L['kwarteng_jan22'], 'Table 1 and text', 'supports', 'high',
    'Secretary of State set the T-1 2022/23 target at 5.361 GW, above the 4.7 GW the Delivery Body recommended.')
cit('parameter_values', 'PAR-000662', 'value', L['kwarteng_jan22'], 'Table 1', 'supports', 'high', 'Price cap GBP 75/kW/yr for the T-4 2025/26 auction.')
cit('parameter_values', 'PAR-000663', 'value', L['kwarteng_jan22'], 'Table 1', 'supports', 'high', 'Price cap GBP 75/kW/yr for the T-1 2022/23 auction.')

# ----- contradictions kept visible (stored values unchanged)
cit('parameter_values', 'PAR-000644', 'value', S_STATIC, 'row 2021-22 (T-4), column Auction Target Capacity_MW', 'contradicts', 'medium',
    'NESO register gives 49,500 MW, not the 49.2 GW Ofgem quotes from the auction guidance.')
cit('parameter_values', 'PAR-000644', 'value', L['clark_jul17'], 'Table 1 and text', 'context', 'medium',
    'The July 2017 letter set 50,100 MW to be auctioned (50,500 MW total less 400 MW set aside); the figure was later refined, but no document read gives 49.2 or 49.5 GW.')
cit('parameter_values', 'PAR-000607', 'value', S_COST, 'row 2021-22 (T-4), 2021/2022', 'contradicts', 'medium',
    'NESO register gives 50,415.403 MW awarded, 5.284 MW more than the Auction Monitor figure stored; the two primary sources are not reconciled.')
cit('parameter_values', 'PAR-000623', 'value', S_COST, 'row 2018-19 (T-1), 2018/2019', 'contradicts', 'medium',
    'NESO register gives 5,798.214 MW awarded, 15.322 MW more than the Auction Monitor figure stored; the two primary sources are not reconciled.')

# ----- edits (PARAMETER_VALUES_edits.csv)
old = {r['parameter_value_id']: r for r in rows('PARAMETER_VALUES')}
EDITS = []


def edit(pid, field, new):
    EDITS.append(dict(parameter_value_id=pid, field=field, old_value=old[pid][field], new_value=new))


# exact volumes for the February 2022 auctions
edit('PAR-000615', 'value', '42364.314')
edit('PAR-000615', 'unit', 'mw')
edit('PAR-000615', 'source_id', S_COST)
edit('PAR-000615', 'notes', 'Cleared in round 9 (Ofgem). Exact MW from the NESO capacity-and-cost register (Ofgem rounds it to 42.4 GW); no Auction Monitor report found.')
cit('parameter_values', 'PAR-000615', 'value', S_COST, 'row 2025-26 (T-4), 2025/2026', 'supports', 'high',
    'Register gives 42,364.314 MW awarded in the first delivery year; forecast cost 1,295,924,365 GBP divided by GBP 30.59 gives the same MW.')
cit('parameter_values', 'PAR-000615', 'value', S_STATIC, 'row 2025-26 (T-4), column Total Volume of Agreements Awarded', 'supports', 'high',
    'Second NESO register dataset gives the same 42,364.314 MW.')
edit('PAR-000631', 'value', '4996.224')
edit('PAR-000631', 'unit', 'mw')
edit('PAR-000631', 'source_id', S_COST)
edit('PAR-000631', 'notes', 'Cleared in round 1 at the price cap (Ofgem). Exact MW from the NESO capacity-and-cost register (Ofgem rounds it to 4.996 GW), below the 5,361 MW target; no Auction Monitor report found.')
cit('parameter_values', 'PAR-000631', 'value', S_COST, 'row 2022-23 (T-1), 2022/2023', 'supports', 'high',
    'Register gives 4,996.224 MW awarded; forecast cost 374,716,800 GBP divided by GBP 75 gives the same MW.')
cit('parameter_values', 'PAR-000631', 'value', S_STATIC, 'row 2022-23 (T-1), column Total Volume of Agreements Awarded', 'supports', 'high',
    'Second NESO register dataset gives the same 4,996.224 MW.')

# T-1 2019/20 target: SoS letter and register say 2.7 GW; Ofgem's 3,684 MW conflicts
edit('PAR-000651', 'value', '2700')
edit('PAR-000651', 'source_id', L['clark_may19'])
edit('PAR-000651', 'notes', 'Target for the replacement T-1 auction held 11 to 12 June 2019, set by the Secretary of State on 9 May 2019. Ofgem (SRC-0671) quotes 3,684 MW as the final target; the letter and the NESO register both say 2.7 GW, so Ofgem is not used.')
cit('parameter_values', 'PAR-000651', 'value', L['clark_may19'], 'table', 'supports', 'high',
    'Secretary of State confirmed a 2.7 GW target for the replacement T-1 auction.')
cit('parameter_values', 'PAR-000651', 'value', S_STATIC, 'row 2019-20 (T-1), column Auction Target Capacity_MW', 'supports', 'high',
    'NESO register gives a 2,700 MW target.')
cit('parameter_values', 'PAR-000651', 'value', 'SRC-0671', 'para 3.7 (target 3,684 MW)', 'contradicts', 'medium',
    'Ofgem states 3,684 MW as the target capacity (and 3.68 GW final in para 4.2); this conflicts with the letter and the register. The 3,684 figure may be an earlier target for the postponed January 2019 auction, but no source read says so.')

# ------------------------------------------------------------------ write main drafts
write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), SRCS)
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), header('PARAMETER_VALUES'), PARS)
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), CITS)
write(os.path.join(HERE, 'PARAMETER_VALUES_edits.csv'), ['parameter_value_id', 'field', 'old_value', 'new_value'], EDITS)
print('last ids: SRC', _s[0] - 1, 'PAR', _p[0] - 1, 'CIT', _c[0] - 1)

# ------------------------------------------------------------------ optional/target_history
# Earlier (superseded) targets, kept as dated rows so the move from first to final target is visible.
OPT = os.path.join(HERE, 'optional', 'target_history')
LKV = [dict(code='superseded', label='Superseded',
            definition='A value that was published as applying and was later replaced by another published value before the event it governs.',
            source_id='SRC-0042')]
PARS_H, CITS_H = [], []
_p[0] = 1930
cit_save = (CITS[:], _c[0])
CITS.clear()
_c[0] = 16900
HIST = [  # sub, year, MW, source, as_of, locator, note
    ('SUB-000002', '2018/19', '50800', L['davey_jun14'], '2014-06-27', 'Table 1', 'Initial 2014 T-4 target (53,300 MW recommended less 2,500 MW set aside for a T-1); replaced on 13 October 2014 by 48,600 MW.'),
    ('SUB-000002', '2019/20', '45400', L['rudd_jun15'], '2015-06-29', 'Table 1a', 'Initial 2015 T-4 target (47.9 GW less 2.5 GW set aside); replaced on 12 October 2015 by 44.665 GW.'),
    ('SUB-000002', '2020/21', '52000', L['rudd_jul16'], '2016-07-06', 'Table 1', 'Initial 2016 T-4 target (52,600 MW total less 600 MW set aside); replaced on 27 October 2016 by 51.7 GW.'),
    ('SUB-000351', '2017/18', '53800', L['rudd_jul16'], '2016-07-06', 'Table 2', 'Initial early auction target (no set-aside); replaced on 27 October 2016 by 53.6 GW.'),
    ('SUB-000352', '2016/17', '1500', L['rudd_jun15'], '2015-06-29', 'Table 2', 'Initial first TA auction target; replaced on 12 October 2015 by 900 MW.'),
    ('SUB-000352', '2017/18', '300', L['rudd_jul16'], '2016-07-06', 'Table 3', 'Initial second TA auction target; unchanged at the 22 March 2017 auction (tolerance widened).'),
    ('SUB-000002', '2021/22', '50100', L['clark_jul17'], '2017-07-05', 'Table 1 and text', 'Initial 2017 T-4 target (50,500 MW less 400 MW set aside). The value stored on PAR-000644 (49.2 GW, Ofgem) is a later figure.'),
    ('SUB-000001', '2018/19', '6000', L['clark_jul17'], '2017-07-05', 'Table 1 and text', 'Initial 2017 T-1 target; the final target stored on PAR-000650 is 4.9 GW.'),
    ('SUB-000350', '2022/23', '44200', L['skid_t3'], '2019-07-18', 'Table 1', 'Target confirmed on 18 July 2019 for the planned T-3 auction; replaced on 11 December 2019 by 44 GW.'),
    ('SUB-000002', '2023/24', '43500', L['skid_jul19'], '2019-07-09', 'text above Table 1', 'Target of 44,700 MW less 1,200 MW set aside; replaced on 11 December 2019 by 43.3 GW and on 11 February 2020 by 43.1 GW.'),
    ('SUB-000002', '2023/24', '43300', L['leadsom_dec19'], '2019-12-11', 'parameter table', 'Intermediate target; replaced on 11 February 2020 by 43.1 GW.'),
]
for sub, y, mw, s, asof, loc, note in HIST:
    q = 'delivery year %s; target in force from %s' % (y, asof)
    p = par(sub, 'target_capacity', y, mw, 'mw', s, note, asof=asof, status='superseded', qual=q)
    PARS_H.append(PARS.pop())
    cit('parameter_values', p, 'value', s, loc, 'supports', 'high', note)
    CITS_H.append(CITS.pop())
write(os.path.join(OPT, 'PARAMETER_VALUES.csv'), header('PARAMETER_VALUES'), PARS_H)
write(os.path.join(OPT, 'CITATIONS.csv'), header('CITATIONS'), CITS_H)
write(os.path.join(OPT, 'LK_VALUE_STATUS.csv'), header('LK_VALUE_STATUS'), LKV)
CITS[:] = cit_save[0]
_c[0] = cit_save[1]

