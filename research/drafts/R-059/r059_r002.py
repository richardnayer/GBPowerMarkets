"""R-059: the R-002 draft converted to the final structure (part 1: lookups, mechanisms, edits)."""
from r059_common import *   # noqa: F401,F403

SUBKEY = {'T1': 'SUB-000001', 'T4': 'SUB-000002'}
SUBNEW = ['AR7', 'AR7a', 'AR8', 'LDES_W1', 'IC_P', 'IC_W1', 'IC_W2', 'IC_W3']
for _i, _k in enumerate(SUBNEW):
    SUBKEY[_k] = f'SUB-{SUB0 + _i:06d}'          # SUB-000066..000073

DEFS = {}      # LK definitions cited to a non-internal source (for lookup-definition citations)


def lookups_r002():
    lk = {}
    lk['LK_MECHANISM_CLASS'] = [{
        'code': 'certificate_scheme', 'label': 'Certificate scheme',
        'definition': ('A scheme in which one certificate is issued for each MWh of qualifying electricity. '
                       'Certificates either carry value that obliged suppliers must present or pay for (the '
                       'Renewables Obligation) or serve as proof of origin (REGOs).'),
        'source_id': 'SRC-0072', 'has_market_info': 'no', 'has_technical': 'no', 'has_instrument_info': 'no',
        'has_scheme_info': 'yes', 'has_charge_info': 'no'}]
    lk['LK_CATEGORY'] = [{
        'code': 'decarbonisation', 'label': 'Decarbonisation',
        'definition': ('Cutting, pricing or accounting for greenhouse-gas emissions linked to electricity '
                       'supply, for example certificates that show electricity came from renewable sources, '
                       'or a price or tax on carbon emissions that discourages high-carbon generation.'),
        'source_id': 'SRC-0082'}]
    lk['LK_ALLOCATION_METHOD'] = [
        {'code': 'sealed_bid', 'label': 'Sealed-bid allocation round',
         'definition': ('Applicants submit one sealed bid each; a delivery body clears the bids against a '
                        'budget and issues contracts to the successful bids.'), 'source_id': 'SRC-0066'},
        {'code': 'descending_clock_auction', 'label': 'Descending clock auction',
         'definition': ('A multi-round auction in which the price falls round by round until supply no '
                        'longer exceeds the amount procured; all winners get the clearing price.'),
         'source_id': 'SRC-0070'},
        {'code': 'application_window', 'label': 'Application window',
         'definition': ('The regulator opens a window for applications, assesses eligible projects against '
                        'published criteria and decides who is awarded support. There is no price auction.'),
         'source_id': 'SRC-0096'},
        {'code': 'ministerial_direction', 'label': 'Ministerial direction',
         'definition': ('The Secretary of State directs the counterparty to offer a contract to a named '
                        'project, outside a competitive allocation round.'), 'source_id': 'SRC-0086'},
        {'code': 'issued_on_application', 'label': 'Issued on application',
         'definition': ('Certificates or entitlements are issued to any eligible applicant on request, in '
                        'proportion to its qualifying output, with no limit on the number issued.'),
         'source_id': 'SRC-0082'},
        {'code': 'allocation_then_negotiation', 'label': 'Allocation round, then negotiation',
         'definition': ('A round selects projects, and the terms of a bilateral contract are then '
                        'negotiated with each of them.'), 'source_id': 'SRC-0093'}]
    lk['LK_INDEXATION'] = [
        {'code': 'cpi', 'label': 'Consumer Prices Index',
         'definition': 'Prices or payments are uprated by changes in the UK Consumer Prices Index (CPI).',
         'source_id': 'SRC-0087'},
        {'code': 'cpih', 'label': 'CPIH',
         'definition': ("Prices or payments are uprated by changes in CPIH, the Consumer Prices Index "
                        "including owner occupiers' housing costs."), 'source_id': 'SRC-0089'}]
    lk['LK_PRICE_BASIS'] = [
        {'code': 'supplier_set', 'label': 'Set by each supplier',
         'definition': ('The scheme sets no price. Each obliged supplier sets the rate it pays, subject '
                        'only to a rule such as "above zero".'), 'source_id': 'SRC-0080'}]
    lk['LK_TARIFF_PERIOD'] = [
        {'code': 'delivery_year', 'label': 'Capacity Market delivery year',
         'definition': 'A period of one year from 1 October to 30 September.', 'source_id': 'SRC-0067'}]
    lk['LK_PARAMETER'] = [
        {'code': 'strike_price', 'label': 'Strike price',
         'definition': ('The price per MWh a CfD generator is guaranteed, as set in the contract or in the '
                        'allocation round result. Qualify by technology or zone.'), 'source_id': 'SRC-0095'},
        {'code': 'administrative_strike_price', 'label': 'Administrative strike price',
         'definition': ('The highest strike price the government will accept in an allocation round for a '
                        'technology. Bids above it are rejected.'), 'source_id': 'SRC-0066'},
        {'code': 'capacity_awarded', 'label': 'Capacity awarded',
         'definition': 'Generation or storage capacity that won contracts or support in a round.',
         'source_id': 'SRC-0063'},
        {'code': 'clean_industry_bonus_budget', 'label': 'Clean Industry Bonus budget',
         'definition': 'Money set aside for the CfD Clean Industry Bonus in an allocation round.',
         'source_id': 'SRC-0066'},
        {'code': 'clearing_price', 'label': 'Clearing price',
         'definition': 'The price at which an auction cleared and that every winner receives.',
         'source_id': 'SRC-0071'},
        {'code': 'capacity_procured', 'label': 'Capacity procured',
         'definition': 'Capacity that was awarded agreements in an auction.', 'source_id': 'SRC-0071'},
        {'code': 'target_capacity', 'label': 'Target capacity',
         'definition': 'The capacity the government sets as the aim for an auction, before the auction runs.',
         'source_id': 'SRC-0068'},
        {'code': 'price_cap', 'label': 'Price cap',
         'definition': 'The highest price an auction may clear at.', 'source_id': 'SRC-0068'},
        {'code': 'multi_year_capex_threshold', 'label': 'Capital spend threshold for a multi-year agreement',
         'definition': ('The minimum capital spend per kW that a Capacity Market unit must show to qualify '
                        'for an agreement of a given multi-year length.'), 'source_id': 'SRC-0068'},
        {'code': 'capacity_limit', 'label': 'Capacity limit',
         'definition': 'The largest installed capacity that may take part in a scheme, in the stated unit.',
         'source_id': 'SRC-0080'},
        {'code': 'projects_selected', 'label': 'Projects selected',
         'definition': 'The number of projects chosen, or minded to be chosen, in a round or window.',
         'source_id': 'SRC-0090'},
    ]
    return lk


def mechanisms_r002(cit):
    M = []
    a = M.append
    a(mech_row('MEC-0113', 'Hinkley Point C CfD', 'HPC CfD', 'revenue_support_scheme', 'investment_support',
               'gb', 'live', 'active_power', 'not_applicable',
               'One-off CfD for the Hinkley Point C nuclear station, agreed outside the allocation rounds: the '
               'Secretary of State directed LCCC to offer it. The station is under construction. Term and '
               'strike price are in SCHEME_INFO and PARAMETER_VALUES.'))
    a(mech_row('MEC-0114', 'Nuclear Regulated Asset Base (Sizewell C)', 'Nuclear RAB', 'revenue_support_scheme',
               'investment_support', 'gb', 'live', 'active_power', 'not_applicable',
               'Funding model in the Nuclear Energy (Financing) Act 2022: a nuclear company is designated and a '
               'revenue collection counterparty (LCCC) collects a levy from suppliers. Sizewell C is the first '
               'project; final investment decision on 22 July 2025. Revenue commencement date not recorded.'))
    a(mech_row('MEC-0115', 'Dispatchable Power Agreement (Power CCUS)', 'DPA', 'revenue_support_scheme',
               'investment_support', 'gb', 'live', 'active_power', 'not_applicable',
               'Contract for gas-fired power with carbon capture, built on CfD standard terms: a CPI-indexed '
               'availability payment plus a variable payment. LCCC is the counterparty. First contract: Net '
               'Zero Teesside Power, signed 10 December 2024.'))
    a(mech_row('MEC-0116', 'Renewables Obligation (GB)', 'RO', 'certificate_scheme', 'investment_support',
               'gb', 'live', 'active_power', 'not_applicable',
               'Suppliers present ROCs, or pay the buy-out price, for each MWh supplied; Ofgem administers it. '
               'Closed to new capacity from 1 April 2017 (DESNZ words it as 31 March 2017, with grace periods '
               'to 31 March 2019) but still paying accredited stations until the last leave in 2037. DESNZ '
               'consulted from 3 November 2026 on replacing tradable ROCs with fixed price certificates; no '
               'separate row yet (R-002 D7).', closed='2017-04-01'))
    a(mech_row('MEC-0117', 'Feed-in Tariffs (FIT)', 'FIT', 'revenue_support_scheme', 'investment_support',
               'gb', 'live', 'active_power', 'not_applicable',
               'Small-scale generation tariffs paid by licensed suppliers and levelised across all suppliers by '
               'Ofgem. Closed to new applicants on 1 April 2019; payments continue for 10 to 25 years.',
               closed='2019-04-01'))
    a(mech_row('MEC-0118', 'Smart Export Guarantee', 'SEG', 'revenue_support_scheme', 'investment_support',
               'gb', 'live', 'active_power', 'not_applicable',
               'Obliged suppliers must pay small low-carbon generators for exported electricity at a rate above '
               'zero; the supplier sets rate and term. No government funding or levy (inferred from the Ofgem '
               'page). Started 1 January 2020.'))
    a(mech_row('MEC-0119', 'Renewable Energy Guarantees of Origin (REGO)', 'REGO', 'certificate_scheme',
               'decarbonisation', 'gb', 'live', 'active_power', 'not_applicable',
               'One certificate per MWh of eligible renewable output, issued by Ofgem for DESNZ; used for '
               'supplier Fuel Mix Disclosure.'))
    a(mech_row('MEC-0120', 'Interconnector Cap and Floor', '', 'revenue_support_scheme', 'investment_support',
               'gb', 'live', 'active_power', 'not_applicable',
               'Ofgem regime that sets a revenue cap and floor over 25 years for interconnectors. Nemo Link '
               '(pilot), 5 Window 1, 3 Window 2 and 3 Window 3 projects are covered. Window 3 licence changes '
               'were decided on 8 October 2026. The category is a judgement (R-002 D4): the investment_support '
               'definition names generation and storage.'))
    a(mech_row('MEC-0121', 'Hydrogen to Power Business Model', 'H2P', 'revenue_support_scheme',
               'investment_support', 'gb', 'planned', 'active_power', 'not_applicable',
               'Planned revenue support for hydrogen-fired power stations. The Energy Independence Bill '
               'factsheet (4 November 2026) describes an allocation round followed by bilateral contracts, a '
               'designated counterparty and a possible supplier levy. No dates given.'))
    a(mech_row('MEC-0122', 'Wholesale Contracts for Difference', 'WCfD', 'revenue_support_scheme',
               'investment_support', 'gb', 'planned', 'active_power', 'not_applicable',
               'Proposed voluntary 5- or 10-year CfDs for operational low-carbon generators (consultation 28 '
               'October to 9 December 2026), funded through the supplier obligation. Consultation stage only.'))
    # ---- citations: the old draft's, converted; then new fields
    old = convert_old_citations(os.path.join(D2, 'CITATIONS_draft.csv'), lambda s: MOR2.get(s, s),
                                skip_records=('MEC-0029', 'MEC-0030', 'MEC-0031', 'MEC-0032'))
    cit.rows += old
    namesrc = {r['record_key']: r['source_id'] for r in old
               if r['table_name'] == 'mechanism' and r['field_name'] == 'name'}
    for m in M:
        cit.add('mechanism', m['mechanism_id'], 'jurisdiction', src=namesrc[m['mechanism_id']], loc='',
                conf='medium', note='Judgement: the scheme or its legal basis applies in Great Britain.')
        cit.add('mechanism', m['mechanism_id'], 'status_as_of', src=namesrc[m['mechanism_id']], loc='',
                conf='high', note='Status read from the source on the stated date (accessed 2026-11-23).')
    cit.add('mechanism', 'MEC-0116', 'closed_to_new_entrants_from', 'F-048', src='SRC-0072', loc='scheme page',
            conf='high', note='Ofgem gives 1 April 2017; DESNZ (SRC-0076) says 31 March 2017, with grace periods to 31 March 2019.')
    cit.add('mechanism', 'MEC-0116', 'closed_to_new_entrants_from', src='SRC-0076', loc='page', conf='high',
            note='DESNZ words the closure as 31 March 2017.')
    cit.add('mechanism', 'MEC-0117', 'closed_to_new_entrants_from', 'F-055')
    cit.add('mechanism', 'MEC-0116', 'notes', src='SRC-0077', loc='page', conf='high',
            note='Consultation from 3 November 2026 on fixed price certificates.')
    cit.add('mechanism', 'MEC-0114', 'notes', 'F-037', note='Final investment decision on 22 July 2025.')
    cit.add('mechanism', 'MEC-0115', 'notes', 'F-043', note='Net Zero Teesside Power contract signed 10 December 2024.')
    return M


EDIT_COLS = ['table_name', 'record_key', 'column', 'old_value', 'new_value', 'source_id', 'reason']


def edits_r002(cit):
    E = []

    def edit(table, key, col, old_v, new_v, src, note):
        E.append({'table_name': table, 'record_key': key, 'column': col, 'old_value': old_v,
                  'new_value': new_v, 'source_id': src, 'reason': note})

    edit('mechanism', 'MEC-0029', 'direction', '', 'not_applicable', 'SRC-0042',
         'A capacity payment has no up/down delivery direction (LK_DIRECTION definition).')
    edit('mechanism', 'MEC-0029', 'status_as_of', '', TODAY_READ, 'SRC-0070', 'Status checked on the date the sources were read.')
    edit('mechanism', 'MEC-0029', 'record_status', 'draft', 'proposed', 'SRC-0070', 'New sourced facts (J4).')
    edit('mechanism', 'MEC-0031', 'direction', '', 'not_applicable', 'SRC-0042', 'A CfD has no up/down delivery direction.')
    edit('mechanism', 'MEC-0031', 'status_as_of', '', TODAY_READ, 'SRC-0065', 'Status checked on the date the sources were read.')
    edit('mechanism', 'MEC-0031', 'notes', '',
         'One row for the whole scheme. Allocation rounds are sub-markets (AR7, AR7a and AR8 so far; AR1 to AR6 '
         'are not yet added). Agreements run 15 or 20 years by technology (SCHEME_INFO). NESO is delivery body, '
         'LCCC counterparty.', 'SRC-0065', 'Notes was blank.')
    edit('mechanism', 'MEC-0031', 'record_status', 'draft', 'proposed', 'SRC-0065', 'New sourced facts (J4).')
    edit('mechanism', 'MEC-0032', 'status', 'live', 'planned', 'SRC-0090',
         'Only a minded-to list of 16 Window 1 projects exists (26 June 2026); no cap and floor award is final (SRC-0091).')
    edit('mechanism', 'MEC-0032', 'status_as_of', '', TODAY_READ, 'SRC-0090', 'Status checked on the date the sources were read.')
    edit('mechanism', 'MEC-0032', 'direction', '', 'not_applicable', 'SRC-0042', 'A cap and floor has no up/down delivery direction.')
    edit('mechanism', 'MEC-0032', 'commodity', '', 'active_power', 'SRC-0089',
         'Storage projects earn revenue from energy and balancing services; low confidence (R-002 D5).')
    edit('mechanism', 'MEC-0032', 'notes', '',
         'Ofgem regime: revenue cap and floor, indexed to CPIH; floor top-ups funded through BSUoS with NESO as '
         'payment intermediary. Window 1 final decisions expected later in 2026.', 'SRC-0089', 'Notes was blank.')
    edit('mechanism', 'MEC-0032', 'record_status', 'draft', 'proposed', 'SRC-0089', 'New sourced facts (J4).')
    # CM sub-markets. MEC-0030 is a deprecated row: nothing is added to it (R-001 Change 12).
    edit('sub_market', 'SUB-000001', 'min_contract_length', '', 'P1Y', 'SRC-0068', 'T-1 awards one-year agreements only.')
    edit('sub_market', 'SUB-000001', 'max_contract_length', '', 'P1Y', 'SRC-0068', 'As above.')
    edit('sub_market', 'SUB-000001', 'procurement_lead_time', '', 'P1Y', 'SRC-0068', 'T-1: held one year before the delivery year.')
    edit('sub_market', 'SUB-000001', 'status_as_of', '', TODAY_READ, 'SRC-0071', 'Checked on the date the sources were read.')
    edit('sub_market', 'SUB-000001', 'record_status', 'draft', 'proposed', 'SRC-0068', 'New sourced facts (J4).')
    edit('sub_market', 'SUB-000002', 'status', '', 'live', 'SRC-0070',
         'T-4 for delivery year 2029/30 ran on 10 March 2026; parameters for 2030/31 were set in July 2026 (SRC-0069).')
    edit('sub_market', 'SUB-000002', 'status_as_of', '', TODAY_READ, 'SRC-0070', 'Checked on the date the sources were read.')
    edit('sub_market', 'SUB-000002', 'max_contract_length', '', 'P15Y', 'SRC-0068',
         'T-4 offers 3, 9 and 15-year agreements by capital spend; the shortest length (one year, existing capacity) was not read.')
    edit('sub_market', 'SUB-000002', 'procurement_lead_time', '', 'P4Y', 'SRC-0068', 'T-4: held four years before the delivery year.')
    edit('sub_market', 'SUB-000002', 'record_status', 'draft', 'proposed', 'SRC-0070', 'New sourced facts (J4).')
    # citations for the edits
    cit.add('mechanism', 'MEC-0029', 'direction', src='SRC-0042', loc='LK_DIRECTION', conf='high',
            note='A capacity payment has no up/down delivery direction (project convention).')
    cit.add('mechanism', 'MEC-0031', 'direction', src='SRC-0042', loc='LK_DIRECTION', conf='high',
            note='A CfD has no up/down delivery direction (project convention).')
    cit.add('mechanism', 'MEC-0032', 'direction', src='SRC-0042', loc='LK_DIRECTION', conf='high',
            note='A cap and floor has no up/down delivery direction (project convention).')
    cit.add('mechanism', 'MEC-0031', 'notes', src='SRC-0065', loc='NESO role section', conf='high',
            note='NESO runs the CfD allocation as delivery body; rounds AR7, AR7a and AR8 are named by the source pages.')
    cit.add('mechanism', 'MEC-0032', 'status', 'F-073', src='SRC-0090', loc='press release',
            note='Only a minded-to list of 16 Window 1 projects exists; no award is final.')
    cit.add('mechanism', 'MEC-0032', 'status', src='SRC-0096', loc='Window 1 timeline', conf='medium',
            note='The decision page gives no final decision.')
    cit.add('mechanism', 'MEC-0032', 'commodity', src='SRC-0089', loc='financial framework', conf='low',
            note='Storage projects earn revenue from energy and balancing services; the decision does not name a commodity.')
    cit.add('mechanism', 'MEC-0032', 'notes', src='SRC-0089', loc='paras 2.2, 2.42-2.43, section 8', conf='high',
            note='Cap and floor with CPIH indexation, funded through BSUoS.')
    cit.add('sub_market', 'SUB-000001', 'min_contract_length', 'F-022')
    cit.add('sub_market', 'SUB-000001', 'max_contract_length', 'F-022')
    cit.add('sub_market', 'SUB-000001', 'procurement_lead_time', src='SRC-0068', loc='parameter table', conf='high',
            note='T-1 means a one-year lead time (the delivery year starts one year after the auction).')
    cit.add('sub_market', 'SUB-000002', 'status', src='SRC-0070', loc='Section 4', conf='high',
            note='T-4 for delivery year 2029/30 ran in March 2026.')
    cit.add('sub_market', 'SUB-000002', 'max_contract_length', 'F-027')
    cit.add('sub_market', 'SUB-000002', 'procurement_lead_time', src='SRC-0068', loc='parameter table', conf='high',
            note='T-4 means a four-year lead time.')
    return E
