"""R-059: the R-002 draft converted to the final structure (part 2: sub-markets, SCHEME_INFO, values, roles, sources)."""
from r059_common import *   # noqa: F401,F403
from r059_r002 import SUBKEY, MOR2


def sub_row(key, mid, stype, name, ext='', lo='', hi='', status='', notes=''):
    return {'sub_market_id': SUBKEY[key], 'mechanism_id': mid, 'sub_market_type': stype, 'name': name,
            'external_code': ext, 'min_contract_length': lo, 'max_contract_length': hi,
            'status': status, 'status_as_of': TODAY_READ if status else '', 'notes': notes,
            'record_status': RS}


def sub_markets_r002(cit):
    S = []
    S.append(sub_row('AR7', 'MEC-0031', 'allocation_round', 'Allocation Round 7', 'AR7', 'P15Y', 'P20Y', 'closed',
                     'Offshore wind, floating offshore wind and other technologies; results announced on 14 '
                     'January 2026. Agreements run 15 or 20 years by technology; the split was not given.'))
    S.append(sub_row('AR7a', 'MEC-0031', 'allocation_round', 'Allocation Round 7a', 'AR7a', '', '', 'closed',
                     'Onshore wind, solar and tidal stream; results announced on 10 February 2026. Agreement '
                     'length not read.'))
    S.append(sub_row('AR8', 'MEC-0031', 'allocation_round', 'Allocation Round 8', 'AR8', '', '', 'planned',
                     'Allocation framework published on 6 July 2026. Application and results dates not read '
                     '(R-045).'))
    S.append(sub_row('LDES_W1', 'MEC-0032', 'allocation_round', 'Window 1', '', '', '', 'planned',
                     'Application window opened on 8 April 2025; 16 projects minded-to on 26 June 2026. No '
                     'final decision found.'))
    S.append(sub_row('IC_P', 'MEC-0120', 'allocation_round', 'Pilot (Nemo Link)', '', '', '', '',
                     'Pilot application under the cap and floor regime.'))
    S.append(sub_row('IC_W1', 'MEC-0120', 'allocation_round', 'Window 1', '', '', '', '', ''))
    S.append(sub_row('IC_W2', 'MEC-0120', 'allocation_round', 'Window 2', '', '', '', '', ''))
    S.append(sub_row('IC_W3', 'MEC-0120', 'allocation_round', 'Window 3', '', '', '', '', 'Licence changes '
                     'decided on 8 October 2026.'))
    # citations (name, type, status, lengths)
    srcs = {'AR7': ('SRC-0063', 'results page'), 'AR7a': ('SRC-0064', 'results page'),
            'AR8': ('SRC-0062', 'collection page'), 'LDES_W1': ('SRC-0096', 'timeline'),
            'IC_P': ('SRC-0092', 'scope of the handbook'), 'IC_W1': ('SRC-0092', 'scope of the handbook'),
            'IC_W2': ('SRC-0092', 'scope of the handbook'), 'IC_W3': ('SRC-0092', 'scope of the handbook')}
    for s, key in zip(S, SUBNEW_KEYS):
        src, loc = srcs[key]
        cit.add('sub_market', s['sub_market_id'], 'name', src=src, loc=loc, conf='high',
                note='Round or window name as used by the source.')
        if s['status']:
            cit.add('sub_market', s['sub_market_id'], 'status', src=src, loc=loc,
                    conf='medium' if key in ('AR8', 'LDES_W1') else 'high',
                    note='Status read from the source on 2026-11-23.')
    cit.add('sub_market', SUBKEY['AR7'], 'min_contract_length', 'F-005')
    cit.add('sub_market', SUBKEY['AR7'], 'max_contract_length', 'F-005')
    return S


SUBNEW_KEYS = ['AR7', 'AR7a', 'AR8', 'LDES_W1', 'IC_P', 'IC_W1', 'IC_W2', 'IC_W3']


def scheme(mid, fields, notes='', rec=RS):
    r = {c: '' for c in SCHEME_COLS}
    r.update(fields)
    r['mechanism_id'] = mid
    r['notes'] = notes
    r['record_status'] = rec
    return r


def scheme_info_r002(cit):
    S = []

    def add(mid, spec, notes=''):
        """spec: field -> (value, fact_id | (src, loc, conf, note))."""
        row = scheme(mid, {k: v[0] for k, v in spec.items()}, notes)
        S.append(row)
        for k, (v, ref) in spec.items():
            if isinstance(ref, tuple):
                cit.add('scheme_info', mid, k, src=ref[0], loc=ref[1], conf=ref[2], note=ref[3])
            else:
                cit.add('scheme_info', mid, k, ref)
        if notes:
            first = [r for r in spec.values()]
            cit.add('scheme_info', mid, 'notes', src=notes_src[mid][0], loc=notes_src[mid][1], conf=notes_src[mid][2],
                    note=notes_src[mid][3])

    notes_src = {
        'MEC-0029': ('SRC-0067', 'delivery year description', 'high', 'Delivery year runs 1 October to 30 September.'),
        'MEC-0031': ('SRC-0066', 'Indexation', 'medium', 'Secondary source (law firm summary) for the AR8 base-year rule.'),
        'MEC-0032': ('SRC-0090', 'Next steps', 'high', 'Benchmark term, minded-to list and funding route.'),
        'MEC-0113': ('SRC-0086', 'collection page', 'high', 'Term runs from commissioning; directed by the Secretary of State.'),
        'MEC-0114': ('SRC-0084', 'Part 2, s.19', 'high', 'Revenue collection by levy on suppliers.'),
        'MEC-0115': ('SRC-0087', 'Energy Act 2013 and eligibility', 'medium', 'Business model summary of November 2022; the process may have changed.'),
        'MEC-0116': ('SRC-0076', 'page', 'high', 'Generators leave the scheme between 2027 and 2037.'),
        'MEC-0117': ('SRC-0078', 'first paragraph', 'high', 'Closure to new applicants and payment lengths.'),
        'MEC-0118': ('SRC-0080', 'page', 'medium', 'The absence of a levy is inferred.'),
        'MEC-0119': ('SRC-0082', 'page', 'high', 'One certificate per MWh of eligible output.'),
        'MEC-0120': ('SRC-0092', 'Overview', 'high', 'Review frequency; the funding route was not read in full.'),
        'MEC-0121': ('SRC-0093', 'Levy', 'high', 'Possible supplier levy, modelled on the CfD levy.'),
        'MEC-0122': ('SRC-0094', 'summary', 'high', 'Proposal in a consultation; nothing is decided.'),
    }
    cm = ('SRC-0068', 'note under the parameter table', 'high')
    add('MEC-0029', {
        'legal_basis': ('Electricity Capacity Regulations 2014 (SI 2014/2043) and the Capacity Market Rules 2014', 'F-030'),
        'allocation_method': ('descending_clock_auction', 'F-017'),
        'min_agreement_length': ('P1Y', 'F-022'),
        'max_agreement_length': ('P15Y', 'F-027')},
        'Delivery year runs 1 October to 30 September. Per-auction lengths are on SUB_MARKET; clearing prices, '
        'price caps and targets are in PARAMETER_VALUES. Funded by the supplier charge (relationship).')
    add('MEC-0031', {
        'legal_basis': ('Energy Act 2013 Part 2 Chapter 2 (ss.6-26); Contracts for Difference (Allocation) '
                        'Regulations 2014 (SI 2014/2011)', 'F-001'),
        'allocation_method': ('sealed_bid', 'F-003'),
        'allocation_frequency': ('annual', 'F-004'),
        'min_agreement_length': ('P15Y', 'F-005'),
        'max_agreement_length': ('P20Y', 'F-005'),
        'indexation': ('cpi', 'F-014')},
        'Allocation method as described for AR8 (secondary source). Annual rounds from AR5. AR8 base-year rule: '
        'the base-year CPI reverts to the October CPI of the year before the base year. Contract length 15 or 20 '
        'years by technology (AR7). Funded by the CfD supplier obligation levy (relationship).')
    add('MEC-0032', {
        'legal_basis': ('Ofgem regime implemented through special licence conditions; award by Ofgem decision', 'F-067'),
        'allocation_method': ('application_window', 'F-071'),
        'allocation_frequency': ('ad_hoc', 'F-072'),
        'min_agreement_length': ('P20Y', 'F-068'),
        'indexation': ('cpih', 'F-069')},
        'The financial framework sets a minimum term of 20 years and a 25-year benchmark, so no maximum is '
        'recorded. Window 1 opened on 8 April 2025; later windows may follow. Funded through BSUoS (relationship).')
    add('MEC-0113', {
        'allocation_method': ('ministerial_direction', 'F-033'),
        'min_agreement_length': ('P35Y', 'F-031'),
        'max_agreement_length': ('P35Y', 'F-031')},
        'The 35-year term runs from commissioning. Indexation of the strike price (2012 prices) was not read '
        '(R-047).')
    add('MEC-0114', {
        'legal_basis': ('Nuclear Energy (Financing) Act 2022', 'F-034')},
        'Revenue is collected from suppliers through a levy under s.19 (relationship). LCCC is the revenue '
        'collection counterparty.')
    add('MEC-0115', {
        'legal_basis': ('Energy Act 2013 s.10 direction to LCCC; Contracts for Difference (Definition of Eligible '
                        'Generator) Regulations 2014', 'F-038'),
        'allocation_method': ('ministerial_direction', 'F-042'),
        'min_agreement_length': ('P10Y', 'F-039'),
        'max_agreement_length': ('P15Y', 'F-039'),
        'indexation': ('cpi', 'F-040')},
        'Projects are selected through CCUS cluster sequencing and then directed by the Secretary of State '
        '(business model summary of 2022). The availability payment rate is fully indexed to CPI. The term is '
        'chosen by the generator. Funding route not sourced (R-003).')
    add('MEC-0116', {
        'legal_basis': ('Renewables Obligation Order 2015 (SI 2015/1947) (GB)', 'F-044'),
        'indexation': ('cpi', 'F-047')},
        'Generators leave the scheme between 2027 and 2037. The buy-out price and mutualisation threshold are '
        'indexed to CPI from 1 April 2026 (they were indexed to RPI before). Closed to new capacity from 1 April '
        '2017. Obligation level and buy-out price are PARAMETER_VALUES rows on the supplier obligation (MEC-0131).')
    add('MEC-0117', {
        'legal_basis': ('Feed-in Tariffs Order 2012 (SI 2012/2782)', 'F-052'),
        'min_agreement_length': ('P10Y', 'F-053'),
        'max_agreement_length': ('P25Y', 'F-053')},
        'Payment length depends on technology and commissioning date. Closed to new applicants on 1 April 2019. '
        'Funded by levelisation across licensed suppliers (relationship).')
    add('MEC-0118', {
        'legal_basis': ('Smart Export Guarantee Order 2019 (SI 2019/1005) and supply licence conditions under '
                        'Energy Act 2008 s.41', 'F-056'),
        'price_basis': ('supplier_set', 'F-058'),
        'eligibility_summary': ('Low-carbon generators up to 5 MW exporting to a licensed supplier; micro-CHP up '
                                'to 50 kW', 'F-057')},
        'Funding: suppliers meet the cost directly and there is no levy (inferred, medium). Rate and term are '
        'set by each licensee; the rate must be above zero.')
    add('MEC-0119', {
        'legal_basis': ('Electricity (Guarantees of Origin of Electricity Produced from Renewable Energy '
                        'Sources) Regulations 2003 (SI 2003/2562) as amended, including SI 2022/1247', 'F-060'),
        'allocation_method': ('issued_on_application', 'F-061')},
        'One certificate per MWh of eligible output. The base 2003 Regulations were not opened (R-047).')
    add('MEC-0120', {
        'legal_basis': ('Electricity interconnector licence conditions (cap and floor); Ofgem regime handbook', 'F-062'),
        'allocation_method': ('application_window', 'F-064'),
        'min_agreement_length': ('P25Y', 'F-063'),
        'max_agreement_length': ('P25Y', 'F-063')},
        'Revenue is compared with the cap and floor every five years by default, or yearly where approved. '
        'Top-ups and clawback pass through the system operator licence; the nature of the charge was not read '
        '(low confidence; R-003 and R-047). Pilot, Window 1, Window 2 and Window 3 are sub-markets.')
    add('MEC-0121', {
        'legal_basis': ('Energy Independence Bill (powers to create a revenue support scheme by regulations)', 'F-074'),
        'allocation_method': ('allocation_then_negotiation', 'F-075')},
        'A supplier levy modelled on the CfD levy is possible but not decided, so no funded_by relationship is '
        'recorded yet.')
    add('MEC-0122', {
        'min_agreement_length': ('P5Y', 'F-078'),
        'max_agreement_length': ('P10Y', 'F-078')},
        'All values are proposals in a consultation. The consultation proposes an auction run by a delivery body '
        'similar to NESO for CfDs (format not stated, so no allocation_method code). First allocation round '
        'expected late 2027, with contracts from 2028.')
    return S


def par(mech, sub, parameter, qual, value, unit, pby, vfrom, vto, asof, vstatus, fid, notes='', src=None):
    f = FACTS[fid]
    return {'mechanism_id': mech, 'sub_market_id': SUBKEY.get(sub, sub) if sub else '', 'parameter': parameter,
            'qualifier': qual, 'value': value, 'unit': unit, 'price_base_year': pby, 'valid_from': vfrom,
            'valid_to': vto, 'as_of_date': asof, 'value_status': vstatus, 'source_id': src or f['source_id'],
            'notes': notes, 'record_status': RS}


def parameter_values_r002(cit):
    P = []
    a = P.append
    for q, v, fid, note in (('offshore wind, England and Wales', '91.20', 'F-006', ''),
                            ('offshore wind, Scotland', '89.49', 'F-007', ''),
                            ('floating offshore wind', '216.46', 'F-008', 'The source does not state the price base year.')):
        a(par('MEC-0031', 'AR7', 'strike_price', q, v, 'gbp_per_mwh', '' if 'floating' in q else '2024', '', '',
              '2026-01-14', 'final', fid, note))
    a(par('MEC-0031', 'AR7a', 'strike_price', 'onshore wind', '72.24', 'gbp_per_mwh', '2024', '', '', '2026-02-10',
          'final', 'F-009', '21% below the administrative strike price of GBP 92.'))
    a(par('MEC-0031', 'AR7a', 'strike_price', 'solar', '65.23', 'gbp_per_mwh', '2024', '', '', '2026-02-10',
          'final', 'F-010', '13% below the administrative strike price of GBP 75.'))
    a(par('MEC-0031', 'AR7', 'capacity_awarded', 'offshore wind', '8.4', 'gw', '', '', '', '2026-01-14', 'final', 'F-011'))
    for q, v in (('solar', '4.9'), ('onshore wind', '1.3'), ('tidal stream', '0.0209')):
        a(par('MEC-0031', 'AR7a', 'capacity_awarded', q, v, 'gw', '', '', '', '2026-02-10', 'final', 'F-012'))
    for q, v in (('offshore wind', '113'), ('floating offshore wind (FLOW, ODOW)', '271'),
                 ('solar', '75'), ('onshore wind', '92')):
        a(par('MEC-0031', 'AR8', 'administrative_strike_price', q, v, 'gbp_per_mwh', '2024', '', '', '2026-07-06',
              'final', 'F-013', 'From a law-firm summary; check against the Allocation Framework (R-045).'))
    a(par('MEC-0031', 'AR8', 'clean_industry_bonus_budget', '', '515', 'gbp_million', '', '', '', '2026-07-18',
          'final', 'F-015', 'From a law-firm summary; check against the Clean Industry Bonus guidance (R-045).'))
    # Capacity Market
    dy = {'2026/27': ('2026-10-01', '2027-09-30'), '2027/28': ('2027-10-01', '2028-09-30'),
          '2029/30': ('2029-10-01', '2030-09-30'), '2030/31': ('2030-10-01', '2031-09-30')}
    q = lambda y: f'delivery year {y}'
    a(par('MEC-0029', 'T1', 'clearing_price', q('2026/27'), '5.00', 'gbp_per_kw_year', '', *dy['2026/27'], '2026-03-04', 'final', 'F-018'))
    a(par('MEC-0029', 'T1', 'capacity_procured', q('2026/27'), '7192.317', 'mw', '', *dy['2026/27'], '2026-03-04', 'final', 'F-019'))
    a(par('MEC-0029', 'T1', 'target_capacity', q('2026/27'), '6.3', 'gw', '', *dy['2026/27'], '', 'final', 'F-020',
          'Published in the DESNZ parameters letter of February 2026.'))
    a(par('MEC-0029', 'T1', 'price_cap', q('2026/27'), '75', 'gbp_per_kw_year', '', *dy['2026/27'], '', 'final', 'F-021',
          'Published in the DESNZ parameters letter of February 2026.'))
    a(par('MEC-0029', 'T1', 'target_capacity', q('2027/28'), '5.0', 'gw', '', *dy['2027/28'], '', 'final', 'F-023',
          'Published in the DESNZ letter of July 2026; the auction date is not in the source.'))
    a(par('MEC-0029', 'T4', 'clearing_price', q('2029/30'), '27.10', 'gbp_per_kw_year', '', *dy['2029/30'], '2026-03-10', 'final', 'F-024'))
    a(par('MEC-0029', 'T4', 'capacity_procured', q('2029/30'), '40108.608', 'mw', '', *dy['2029/30'], '2026-03-10', 'final', 'F-025'))
    a(par('MEC-0029', 'T4', 'target_capacity', q('2029/30'), '39.4', 'gw', '', *dy['2029/30'], '', 'final', 'F-026',
          'Published in the DESNZ parameters letter of February 2026.'))
    a(par('MEC-0029', 'T4', 'target_capacity', q('2030/31'), '40.9', 'gw', '', *dy['2030/31'], '', 'final', 'F-028',
          'Published in the DESNZ letter of July 2026.'))
    a(par('MEC-0029', 'T4', 'price_cap', q('2030/31'), '75', 'gbp_per_kw_year', '', *dy['2030/31'], '', 'final', 'F-029',
          'Published in the DESNZ letter of July 2026.'))
    thr = 'Pairing of threshold to agreement length follows the source summary; re-check against the table (R-047). Thresholds indexed to 2024/25 inflation.'
    for y, vals, srcid in (('2029/30', ('350', '205', '65'), None), ('2030/31', ('360', '215', '65'), 'SRC-0069')):
        for lab, v in zip(('15-year agreement', '9-year agreement (declared low carbon)', '3-year agreement'), vals):
            a(par('MEC-0029', 'T4', 'multi_year_capex_threshold', f'{lab}, {q(y)}', v, 'gbp_per_kw', '', *dy[y], '',
                  'final', 'F-027', thr, src=srcid))
    # Hinkley Point C
    a(par('MEC-0113', '', 'strike_price', 'standard', '92.50', 'gbp_per_mwh', '2012', '', '', '', '', 'F-032',
          'Indexation of the 2012-price strike price was not read (R-047).'))
    a(par('MEC-0113', '', 'strike_price', 'if Sizewell C reaches final investment decision', '89.50', 'gbp_per_mwh',
          '2012', '', '', '', '', 'F-032',
          'Contingent price. Sizewell C reached final investment decision on 22 July 2025 (MEC-0114), so this price '
          'may now apply; the source does not say (R-047).'))
    # SEG
    a(par('MEC-0118', '', 'capacity_limit', 'generators in general', '5', 'mw', '', '2020-01-01', '', '', '', 'F-057'))
    a(par('MEC-0118', '', 'capacity_limit', 'micro-CHP', '0.05', 'mw', '', '2020-01-01', '', '', '', 'F-057'))
    # LDES and interconnector windows
    a(par('MEC-0032', 'LDES_W1', 'projects_selected', 'minded-to (not final)', '16', 'count', '', '', '', '2026-06-26',
          'proposed', 'F-073'))
    for k, n in (('IC_W1', '5'), ('IC_W2', '3'), ('IC_W3', '3')):
        a(par('MEC-0120', k, 'projects_selected', 'covered by the regime', n, 'count', '', '', '', '', '', 'F-064',
              'Count as listed in the scope of the Ofgem handbook (December 2024).'))
    return P


def roles_r002():
    rows = rd(os.path.join(D2, 'MECHANISM_ORG_ROLE_additions.csv'))
    out = []
    for r in rows:
        r = dict(r)
        r['role_id'] = MOR2[r['role_id']]
        r['sub_market_id'] = 'SUB-000000' if False else ''
        r['record_status'] = RS
        out.append(r)
    return out


def sources_r002():
    rows = rd(os.path.join(D2, 'SOURCES_additions.csv'))
    for r in rows:
        if r['source_id'] == 'SRC-0075':
            r['notes'] += (' Also gives the buy-out prices GBP 67.06 (2025-26) and GBP 64.73 (2024-25) and the '
                           'mutualisation thresholds (GBP 83.3m for England and Wales, GBP 8.3m for Scotland; read '
                           'for R-003).')
        if r['source_id'] == 'SRC-0074':
            r['version_or_date'] = '2025-09-29'
            r['notes'] += (' The Order requires the level to be published six months before each obligation '
                           'period (read for R-003).')
    return rows
