"""R-059: the R-003 draft converted to the final structure."""
from r059_common import *   # noqa: F401,F403
from r059_r002 import MOR2, SUBKEY
from r059_r002b import par, scheme

MM = MEC3          # R-003 provisional -> final mechanism IDs
TNUOS, DUOS, BSUOS, BSC, CFDLEVY, CFDOPS, CMCHARGE, CMLEVY, ROOBL, FITLEV, RABLEVY, AAHEDC, CCL, CPS, ETS = (
    f'MEC-{n:04d}' for n in range(123, 138))


def mapper3(s):
    return MOR3.get(s) or remap3(s)


def lookups_r003():
    lk = {}
    cls = lambda code, label, definition, src, charge='yes': {
        'code': code, 'label': label, 'definition': definition, 'source_id': remap3(src),
        'has_market_info': 'no', 'has_technical': 'no', 'has_instrument_info': 'no', 'has_scheme_info': 'no',
        'has_charge_info': charge}
    lk['LK_MECHANISM_CLASS'] = [
        cls('network_charge', 'Network charge',
            'A charge that recovers the cost of owning, building and running the transmission or distribution '
            'wires. It is set under an industry charging methodology and billed to the users of the network.',
            'SRC-0100'),
        cls('system_charge', 'System charge',
            'A charge that recovers the cost of running the system rather than owning the wires, such as the cost '
            'of balancing supply and demand in real time or of operating central settlement. It is billed under '
            'an industry code.', 'SRC-0101'),
        cls('policy_levy', 'Policy levy',
            'A charge on electricity suppliers that pays for a government-backed scheme or for the running costs '
            'of the bodies that deliver it. Its rate is fixed under legislation or a licence condition, not by '
            'network or market costs.', 'SRC-0116'),
        cls('tax', 'Tax',
            'A tax collected by HMRC under tax legislation on electricity, on the fuels used to generate it, or '
            'on its business consumption.', 'SRC-0111'),
        cls('emissions_trading', 'Emissions trading scheme',
            'A cap-and-trade scheme in which an authority issues a limited number of tradable allowances, each '
            'covering one tonne of carbon dioxide equivalent, and emitters must surrender one for each tonne '
            'they emit.', 'SRC-0110')]
    lk['LK_CATEGORY'] = [
        {'code': 'network_cost_recovery', 'label': 'Network cost recovery',
         'definition': 'Recovering the cost of electricity networks, including schemes that spread distribution '
                       'costs across a wider base of customers.', 'source_id': remap3('SRC-0100')},
        {'code': 'balancing_cost_recovery', 'label': 'Balancing cost recovery',
         'definition': 'Recovering the cost of balancing supply and demand in real time and of running the central '
                       'balancing and settlement arrangements, as distinct from the cost of the network assets.',
         'source_id': remap3('SRC-0101')}]
    lk['LK_COMMODITY'] = [
        {'code': 'emissions_allowance', 'label': 'Emissions allowance',
         'definition': 'A tradable permit to emit one tonne of carbon dioxide equivalent, issued under an '
                       'emissions trading scheme.', 'source_id': remap3('SRC-0110')},
        {'code': 'not_applicable', 'label': 'Not applicable',
         'definition': 'Researched: the mechanism trades or delivers no commodity. It is a charge, levy or tax '
                       'worked out from a quantity or a sum of money.', 'source_id': 'SRC-0042'}]
    lk['LK_ORG_TYPE'] = [
        {'code': 'statutory_authority', 'label': 'Statutory authority',
         'definition': 'A body, or a group of governments acting together, that legislation names to run a scheme '
                       'and that is not a company.', 'source_id': remap3('SRC-0110')},
        {'code': 'tax_authority', 'label': 'Tax authority',
         'definition': 'A government body that collects a tax and publishes its rates and guidance, but does not '
                       'set energy policy or run a scheme itself.', 'source_id': remap3('SRC-0109')}]
    lk['LK_INDUSTRY_CODE'] = [
        {'code': 'cusc', 'label': 'Connection and Use of System Code',
         'definition': 'The industry code that sets the transmission charging methodologies, including TNUoS and '
                       'BSUoS, and is changed by modification proposals that Ofgem approves.',
         'source_id': remap3('SRC-0100')},
        {'code': 'dcusa', 'label': 'Distribution Connection and Use of System Agreement',
         'definition': 'The multi-party agreement that holds the distribution charging methodologies and the '
                       'rules for connecting to and using distribution networks.', 'source_id': remap3('SRC-0117')},
        {'code': 'bsc', 'label': 'Balancing and Settlement Code',
         'definition': 'The code that governs electricity balancing and settlement in Great Britain and the '
                       'recovery of Elexon\'s costs from BSC Parties.', 'source_id': remap3('SRC-0119')},
        {'code': 'none', 'label': 'No industry code',
         'definition': 'Researched: the charge is set under legislation or a licence condition and not under an '
                       'industry code.', 'source_id': remap3('SRC-0103')}]
    lk['LK_TARIFF_PERIOD'] = [
        {'code': 'financial_year', 'label': 'Financial year',
         'definition': 'A period of one year from 1 April to 31 March.', 'source_id': remap3('SRC-0100')},
        {'code': 'half_year', 'label': 'Half year',
         'definition': 'Two fixed periods a year: April to September and October to March.',
         'source_id': remap3('SRC-0101')},
        {'code': 'calendar_quarter', 'label': 'Calendar quarter',
         'definition': 'A period of three months starting 1 January, 1 April, 1 July or 1 October.',
         'source_id': remap3('SRC-0106')},
        {'code': 'calendar_year', 'label': 'Calendar year',
         'definition': 'A period of one year from 1 January to 31 December.', 'source_id': remap3('SRC-0110')}]
    lk['LK_PARTICIPANT_TYPE'] = [
        {'code': 'bsc_party', 'label': 'BSC Party',
         'definition': 'A party to the Balancing and Settlement Code, of any market role.',
         'source_id': remap3('SRC-0119')}]
    prm = lambda code, label, definition, src: {'code': code, 'label': label, 'definition': definition,
                                                'source_id': src}
    lk['LK_PARAMETER'] = [
        prm('rate', 'Rate', 'A published tariff or charge rate. Qualify by fuel, customer group or zone; the unit '
            'gives the basis.', remap3('SRC-0101')),
        prm('interim_levy_rate', 'Interim levy rate', 'The rate per MWh of supplier demand that suppliers pay for '
            'a quarter towards a scheme, set by the counterparty ahead of the quarter.', remap3('SRC-0106')),
        prm('operational_cost_levy_rate', 'Operational costs levy rate', 'The rate per MWh that suppliers pay '
            'towards the running costs of a scheme body.', remap3('SRC-0116')),
        prm('total_reserve_amount', 'Total reserve amount', 'The credit cover, in money, that the counterparty '
            'requires suppliers to lodge as a whole for a period.', remap3('SRC-0106')),
        prm('budget', 'Budget', 'The sum the charging body sets itself to recover in the period.',
            remap3('SRC-0116')),
        prm('total_revenue', 'Total revenue', 'The total sum a charge is set to recover in the period, in the '
            'stated unit. Qualify by the part of the charge it covers.', remap3('SRC-0100')),
        prm('average_tariff', 'Average tariff', 'The average of a charge\'s tariffs across zones or users, as '
            'published by the charging body. Qualify by user group.', remap3('SRC-0100')),
        prm('demand_residual_tariff', 'Demand residual tariff', 'A fixed charge per site per day that recovers the '
            'part of network revenue not tied to location. Qualify by band.', remap3('SRC-0100')),
        prm('obligation_level', 'Obligation level', 'The number of certificates a supplier must present per MWh of '
            'electricity supplied in an obligation period.', 'SRC-0074'),
        prm('buy_out_price', 'Buy-out price', 'The price a supplier pays for each certificate it is short of, '
            'instead of presenting it.', 'SRC-0075'),
        prm('mutualisation_threshold', 'Mutualisation threshold', 'The level of shortfall in buy-out payments '
            'above which the cost of a supplier default is shared among all suppliers.', 'SRC-0075'),
        prm('government_funded_share', 'Government-funded share', 'The share of a scheme\'s cost that the '
            'government pays instead of bill payers.', remap3('SRC-0115'))]
    return lk


MECH_NOTES = {
    TNUOS: "Annual charge recovering transmission owners' allowed revenue from generators (zonal, per kW of "
           "transmission entry capacity) and from demand (locational plus a fixed daily residual per site). Billed by NESO.",
    DUOS: 'Charges by each distribution network operator for use of its network, under the DCUSA charging '
          'methodologies. Rates differ by DNO area. No operator role is recorded until each DNO charging '
          'statement is read (R-051).',
    BSUOS: "Recovers NESO's balancing costs and related internal costs. Paid by final demand only since April "
           "2023. Set as a fixed GBP/MWh tariff for each half-year.",
    BSC: "Elexon's costs and those of the BSC Agents are recovered from BSC Parties through Funding Shares and "
         "fixed specified charges (BSC Section D). Rates not yet collected.",
    CFDLEVY: 'Quarterly interim levy rate (GBP/MWh) and total reserve amount set by LCCC; paid by licensed '
             'suppliers. Funds the Contracts for Difference scheme (MEC-0031).',
    CFDOPS: "Annual levy on suppliers that pays for LCCC's own running costs. Funds the operation of the Contracts "
            "for Difference scheme (MEC-0031).",
    CMCHARGE: 'Monthly charge on suppliers, based on their demand in the high-demand periods, that pays Capacity '
              'Market providers. Funds the Capacity Market (MEC-0029).',
    CMLEVY: "Levy on suppliers that pays for the Electricity Settlements Company's running costs. Funds the "
            "operation of the Capacity Market (MEC-0029).",
    ROOBL: 'Suppliers must present ROCs for each MWh supplied, or pay the buy-out price. Funds the Renewables '
           'Obligation (MEC-0116). From 1 April 2026 the government meets 75% of RO costs for domestic households.',
    FITLEV: 'Suppliers share the cost of Feed-in Tariff payments in proportion to their market share through a '
            'levelisation process run by Ofgem. Funds the Feed-in Tariffs scheme (MEC-0117). Rates not yet collected.',
    RABLEVY: 'Quarterly interim levy rate (GBP/MWh) and total reserve amount set by LCCC, paid by suppliers under '
             'the Nuclear RAB (Revenue Collection) Regulations 2023, with its own operational costs levy. Funds the '
             'Nuclear RAB model (MEC-0114).',
    AAHEDC: 'A p/kWh charge on suppliers, collected by NESO under licence condition F8, passed to the north of '
            'Scotland distributor to lower its distribution charges. Set up by the Energy Act 2004; outside the CUSC.',
    CCL: 'Tax on business use of electricity, gas and other energy, charged by suppliers and collected by HMRC. '
         'Domestic use and charities\' non-business use are outside it. Reduced rates for Climate Change Agreement '
         'holders.',
    CPS: 'Tax on fuels used to generate electricity, paid by generating-station owners and CHP operators. Reported '
         'by press to be removed from April 2028; the Treasury statement was not opened (R-054), so the status stays '
         'live and no closure is recorded. Applies in Great Britain.',
    ETS: 'Cap-and-trade scheme run by the UK ETS Authority for power, industry, aviation and (from 1 July 2026) '
         'domestic maritime emissions. Allowances are issued by free allocation and auction and traded. Auction and '
         'secondary-market mechanics are not covered here (R-050).',
}
UK_JUR = {CCL}      # human decision 2026-11-24: CCL uk; UK ETS and Carbon Price Support gb


def mechanisms_r003(cit):
    M = []
    for x in rd(os.path.join(D3, 'KEY_DATA_additions.csv')):
        mid = MM[x['ID']]
        M.append(mech_row(mid, x['Market Name'], x['Acronym'], x['Mechanism Class'], x['Category'],
                          'uk' if mid in UK_JUR else 'gb', x['Status'], x['Commodity'], x['Direction'],
                          MECH_NOTES[mid]))
    old = convert_old_citations(os.path.join(D3, 'CITATIONS_draft.csv'), mapper3)
    cit.rows += old
    namesrc = {r['record_key']: r['source_id'] for r in old
               if r['table_name'] == 'mechanism' and r['field_name'] == 'name'}
    for m in M:
        mid = m['mechanism_id']
        jnote = {CCL: 'Judgement: UK-wide tax (project owner decision 2026-11-24, following the R-056 seed); not read from the source.',
                 CPS: 'Judgement: applies in Great Britain only (project owner decision 2026-11-24); not read from the source.',
                 ETS: 'Judgement: the UK ETS covers Great Britain power; Northern Ireland power stays in the EU ETS under the Windsor Framework (project owner decision 2026-11-24); not read from the source.'}
        cit.add('mechanism', mid, 'jurisdiction', src=namesrc[mid], loc='',
                conf='low' if mid in jnote else 'medium',
                note=jnote.get(mid, 'Judgement: the charge or levy applies in Great Britain.'))
        cit.add('mechanism', mid, 'status_as_of', src=namesrc[mid], loc='', conf='high',
                note='Status read from the source on the stated date (accessed 2026-11-23).')
    return M


def charge(mid, fields, notes=''):
    r = {c: '' for c in CHARGE_COLS}
    r.update(fields)
    r['mechanism_id'] = mid
    r['notes'] = notes
    r['record_status'] = RS
    return r


def charge_info_r003(cit):
    C = []

    def add(mid, spec, notes='', notes_ref=None):
        C.append(charge(mid, {k: v[0] for k, v in spec.items()}, notes))
        for k, (v, ref) in spec.items():
            if isinstance(ref, tuple):
                cit.add('charge_info', mid, k, src=ref[0], loc=ref[1], conf=ref[2], note=ref[3])
            else:
                cit.add('charge_info', mid, k, ref)
        if notes:
            cit.add('charge_info', mid, 'notes', notes_ref)

    # numeric ids below are the R-003 fact ids (P4F-nnn)
    add(TNUOS, {
        'governing_code': ('cusc', 'P4F-001'),
        'governing_code_section': ('Section 14 (tariffs published under para 14.29)', 'P4F-001'),
        'charging_basis': ('Generation: GBP/kW of transmission entry capacity; half-hourly demand: GBP/kW at peak; '
                           'non-half-hourly demand: p/kWh; demand residual: GBP/site/day', 'P4F-004'),
        'charging_unit': ('gbp_per_kw', 'P4F-004'),
        'tariff_period': ('financial_year', 'P4F-005'),
        'locational': ('yes', 'P4F-006'),
        'zone_basis': ('27 generation zones; demand zones by DNO region (demand zone count not extracted)', 'P4F-007'),
        'single_published_rate': ('no', 'P4F-006'),
        'exemptions_summary': ('Generators under 100 MW pay no generation TNUoS and can get the embedded export '
                               'tariff credit; demand tariffs have a zero floor in zones 1-7', 'P4F-008')},
        'Rates differ by zone, so PARAMETER_VALUES holds averages and totals, not every zonal tariff. Tariffs for '
        '2025/26 and earlier were not collected (R-052).', 'P4F-016')
    add(DUOS, {
        'governing_code': ('dcusa', 'P4F-017'),
        'governing_code_section': ('Schedule 16 (CDCM); Schedules 17 and 18 (EHV charging methodologies)', 'P4F-017'),
        'locational': ('yes', 'P4F-020'),
        'zone_basis': ('By distribution licence area (14 areas)', 'P4F-020')},
        'Ofgem is not prioritising DUoS reform until REMA and the Energy Cost Allocation and Recovery review '
        'progress. Rates not collected: a DNO 2026/27 charging statement is the first source to read (R-051).',
        'P4F-021')
    add(BSUOS, {
        'governing_code': ('cusc', 'P4F-023'),
        'charging_basis': ('GBP/MWh on chargeable volume, fixed ex ante for 6 months with 3 months\' notice '
                           '(CMP408)', 'P4F-026'),
        'charging_unit': ('gbp_per_mwh', 'P4F-026'),
        'tariff_period': ('half_year', 'P4F-027'),
        'locational': ('no', 'P4F-028'),
        'single_published_rate': ('yes', 'P4F-029')},
        'CUSC section numbers not confirmed. Final demand only since 1 April 2023 (CMP308).', 'P4F-025')
    add(BSC, {
        'governing_code': ('bsc', 'P4F-035'),
        'governing_code_section': ('Section D', 'P4F-035'),
        'charging_basis': ('Funding Shares by market role and volume; fixed Main and SVA Specified Charges per '
                           'party', 'P4F-038')},
        'Specified Charges are set before each BSC Year (medium); the year is not stated as April to March, so no '
        'tariff period is recorded. Rates not collected: see the Schedule of Main and SVA Specified Charges.',
        'P4F-039')
    add(CFDLEVY, {
        'legal_basis': ('Contracts for Difference (Electricity Supplier Obligations) Regulations 2014 (SI 2014/2014), '
                        'regs 6 (interim levy rate), 10 (total reserve amount), 13-14', 'P4F-041'),
        'governing_code': ('none', 'P4F-041'),
        'charging_basis': ('GBP/MWh of supplier demand for each quarterly obligation period, plus a total reserve '
                           'amount (credit cover)', 'P4F-044'),
        'charging_unit': ('gbp_per_mwh', 'P4F-044'),
        'tariff_period': ('calendar_quarter', 'P4F-045'),
        'single_published_rate': ('yes', 'P4F-050')},
        'Exemptions (for example the Energy Intensive Industries exemption) not collected.', 'P4F-046')
    add(CFDOPS, {
        'legal_basis': ('Contracts for Difference (Electricity Supplier Obligations) Regulations 2014, reg 23', 'P4F-052'),
        'governing_code': ('none', 'P4F-052'),
        'charging_basis': ('GBP/MWh of forecast gross demand, per fiscal year', 'P4F-054'),
        'charging_unit': ('gbp_per_mwh', 'P4F-054'),
        'single_published_rate': ('yes', 'P4F-056')})
    add(CMCHARGE, {
        'legal_basis': ('Electricity Capacity (Supplier Payment etc.) Regulations 2014 (SI 2014/3354), reg 6 '
                        '(charge), reg 7 (mutualisation)', 'P4F-058'),
        'governing_code': ('none', 'P4F-058'),
        'charging_basis': ('Supplier chargeable demand from 4pm to 7pm on working days from November to February; '
                           'monthly charge and credit cover', 'P4F-061'),
        'tariff_period': ('delivery_year', 'P4F-063'),
        'single_published_rate': ('no', 'P4F-065'),
        'exemptions_summary': ('Energy Intensive Industries exemption: supplier forecasts must be net of exempt '
                               'demand', 'P4F-062')},
        'No single published GBP/MWh rate: the charge is worked out per supplier and per month, with a schedule '
        'issued by EMRS.', 'P4F-065')
    add(CMLEVY, {
        'legal_basis': ('Electricity Capacity (Supplier Payment etc.) Regulations 2014, reg 9', 'P4F-066'),
        'governing_code': ('none', 'P4F-066')},
        'Only the annual budget is recorded (PARAMETER_VALUES); the per-supplier rate was not read.', 'P4F-068')
    add(ROOBL, {
        'legal_basis': ('Renewables Obligation Order 2015', 'P4F-071'),
        'governing_code': ('none', 'P4F-071'),
        'charging_basis': ('ROCs per MWh supplied (the obligation level), or the buy-out price for each ROC not '
                           'presented', 'P4F-073'),
        'charging_unit': ('roc_per_mwh', 'P4F-080'),
        'tariff_period': ('financial_year', 'P4F-074'),
        'single_published_rate': ('yes', 'P4F-080')},
        'Great Britain only: Northern Ireland has its own order. Government pays 75% of domestic RO costs from 1 '
        'April 2026 to 2028-29 (PARAMETER_VALUES, government_funded_share).', 'P4F-072')
    add(FITLEV, {
        'legal_basis': ('Feed-in Tariffs Order 2012', 'P4F-082'),
        'governing_code': ('none', 'P4F-082'),
        'tariff_period': ('financial_year', 'P4F-085')},
        'Legal basis named in search results only and not opened (low). Scheme year runs 1 April to 31 March '
        '(Year 17 is 2026-27); reports are quarterly. Rates not collected: the levelisation fund total per quarter '
        'is in the Ofgem XLSX reports (R-052).', 'P4F-087')
    add(RABLEVY, {
        'legal_basis': ('Nuclear Regulated Asset Base Model (Revenue Collection) Regulations 2023: reg 5 (interim '
                        'levy rate), reg 23 (operational costs levy)', 'P4F-088'),
        'governing_code': ('none', 'P4F-088'),
        'charging_unit': ('gbp_per_mwh', 'P4F-091'),
        'single_published_rate': ('yes', 'P4F-091')},
        'First rates were set for the fourth quarter of 2025.', 'P4F-091')
    add(AAHEDC, {
        'legal_basis': ('Energy Act 2004 (scheme); NESO Electricity System Operator licence condition F8', 'P4F-095'),
        'governing_code': ('none', 'P4F-096'),
        'charging_basis': ('p/kWh on metered consumption in all settlement periods (half-hourly and non-half-hourly), '
                           'exports disregarded', 'P4F-098'),
        'charging_unit': ('p_per_kwh', 'P4F-102'),
        'tariff_period': ('financial_year', 'P4F-099'),
        'locational': ('no', 'P4F-100'),
        'single_published_rate': ('yes', 'P4F-102')},
        'Outside the CUSC; governed by licence conditions on suppliers, distributors and NESO. Rates are published by '
        '15 July, take effect retrospectively and are invoiced quarterly in arrears. Payers pay one rate; the benefit '
        'goes only to the Specified Area (north of Scotland): it funds the reduction of distribution charges there.',
        'P4F-101')
    cit.add('charge_info', AAHEDC, 'tariff_period', src=remap3('SRC-0122'), loc='NESO AAHEDC page', conf='medium',
            note='Rates are published by 15 July and invoiced quarterly in arrears; the NESO page also lists the charging statement.')
    add(CCL, {
        'legal_basis': ('Finance Act 2000, Schedule 6 (paragraph 42 for the main rates)', 'P4F-104'),
        'governing_code': ('none', 'P4F-104'),
        'charging_basis': ('p/kWh of electricity supplied', 'P4F-107'),
        'charging_unit': ('p_per_kwh', 'P4F-107'),
        'tariff_period': ('financial_year', 'P4F-112'),
        'locational': ('no', 'P4F-109'),
        'single_published_rate': ('yes', 'P4F-112'),
        'exemptions_summary': ('Climate Change Agreement holders get a 92% discount on electricity', 'P4F-108')},
        'HMRC collects the levy; the supplier charges the customer. Domestic use and charities\' non-business use are '
        'outside it.', 'P4F-105')
    add(CPS, {
        'legal_basis': ('Finance Act 2000 Schedule 6 as amended (CPS rates are listed with the CCL rates); not '
                        'opened', 'P4F-115'),
        'governing_code': ('none', 'P4F-115'),
        'charging_basis': ('GBP/kWh of gas through the station meter; GBP/kg of LPG; GBP/GJ of coal and other solid '
                           'fuels', 'P4F-118'),
        'charging_unit': ('gbp_per_kwh', 'P4F-119'),
        'single_published_rate': ('yes', 'P4F-119')},
        'Reported removal from April 2028 (Treasury written statement of 16 April 2026) was not read, so no closure '
        'is recorded (R-054). Rates are frozen at the 2016 level to 31 March 2028 on the HMRC page.', 'P4F-122')
    add(ETS, {
        'legal_basis': ('Greenhouse Gas Emissions Trading Scheme Order 2020 (SI 2020/1265)', 'P4F-123'),
        'governing_code': ('none', 'P4F-123'),
        'charging_basis': ('One allowance (UKA) surrendered per tonne CO2e emitted; allowances are issued by free '
                           'allocation and auction', 'P4F-125'),
        'tariff_period': ('calendar_year', 'P4F-126')},
        'The cap falls over time. Allowance prices, auction reserve price and regulators were not collected (R-050).',
        'P4F-126')
    return C


def eligibility_r003(cit):
    E = []
    n = [ELG0]

    def add(mid, ptype, applies, cond, fid):
        eid = f'ELG-{n[0]:06d}'
        n[0] += 1
        E.append({'eligibility_id': eid, 'mechanism_id': mid, 'participant_type': ptype,
                  'participation_role': 'charged_party', 'applies': applies, 'conditions': cond, 'notes': '',
                  'record_status': RS})
        cit.add('eligibility', eid, 'applies', fid)

    add(TNUOS, 'generation', 'yes', 'Transmission-connected generators, and embedded generators of 100 MW or more TEC', 'P4F-003')
    add(TNUOS, 'demand', 'yes', 'Final demand', 'P4F-003')
    add(DUOS, 'supplier', 'yes', 'Not confirmed from a source: suppliers, and some generators and licensed distribution network operators (R-051)', 'P4F-019')
    add(BSUOS, 'demand', 'yes', 'Final demand only, since 1 April 2023 (CMP308)', 'P4F-025')
    add(BSUOS, 'generation', 'no', 'Generators exempt since 1 April 2023 (CMP308)', 'P4F-025')
    add(BSC, 'bsc_party', 'yes', '', 'P4F-037')
    for mid, fid in ((CFDLEVY, 'P4F-043'), (CFDOPS, 'P4F-053'), (CMCHARGE, 'P4F-060'), (CMLEVY, 'P4F-067'),
                     (ROOBL, 'P4F-072'), (FITLEV, 'P4F-084'), (RABLEVY, 'P4F-090'), (AAHEDC, 'P4F-097')):
        cond = 'Licensed electricity suppliers'
        if mid == ROOBL:
            cond += ' in England, Wales and Scotland; Northern Ireland has its own order'
        if mid == FITLEV:
            cond += ', in proportion to supply'
        add(mid, 'supplier', 'yes', cond, fid)
    add(CCL, 'demand', 'yes', 'Business consumers of electricity; domestic use and charities\' non-business use are excluded', 'P4F-106')
    add(CPS, 'generation', 'yes', 'Owners of electricity generating stations and CHP operators', 'P4F-117')
    add(ETS, 'generation', 'yes', 'Operators of installations including power generation; aircraft operators and, from 1 July 2026, domestic maritime operators also pay', 'P4F-124')
    return E


def parameter_values_r003(cit):
    P = []
    a = P.append
    fy = ('2026-04-01', '2027-03-31')
    a(par(TNUOS, '', 'total_revenue', 'all TNUoS revenue, 2026/27', '7.61', 'gbp_billion', '', *fy, '', 'final', 'P4F-009'))
    a(par(TNUOS, '', 'average_tariff', 'generation', '12.117642', 'gbp_per_kw', '', *fy, '', 'final', 'P4F-010'))
    a(par(TNUOS, '', 'average_tariff', 'half-hourly demand', '2.793189', 'gbp_per_kw', '', *fy, '', 'final', 'P4F-011'))
    a(par(TNUOS, '', 'average_tariff', 'non-half-hourly demand', '0.381869', 'p_per_kwh', '', *fy, '', 'final', 'P4F-012'))
    a(par(TNUOS, '', 'average_tariff', 'embedded export', '3.045116', 'gbp_per_kw', '', *fy, '', 'final', 'P4F-013'))
    a(par(TNUOS, '', 'demand_residual_tariff', 'domestic', '0.222566', 'gbp_per_site_day', '', *fy, '', 'final', 'P4F-014'))
    a(par(TNUOS, '', 'total_revenue', 'demand residual', '6265.17', 'gbp_million', '', *fy, '', 'final', 'P4F-015'))
    for fid, v, f_, t_, st, q in (('P4F-029', '10.74', '2025-04-01', '2025-09-30', 'final', ''),
                                  ('P4F-030', '15.69', '2025-10-01', '2026-03-31', 'final', ''),
                                  ('P4F-031', '13.74', '2026-04-01', '2026-09-30', 'final', ''),
                                  ('P4F-032', '12.49', '2026-10-01', '2027-03-31', 'final', ''),
                                  ('P4F-033', '21.67', '2027-04-01', '2027-09-30', 'draft', ''),
                                  ('P4F-034', '18.42', '2027-10-01', '2028-03-31', 'draft', '')):
        a(par(BSUOS, '', 'rate', '', v, 'gbp_per_mwh', '', f_, t_, '', st, fid,
              'Draft tariff published in September 2026; the final tariff is set later.' if st == 'draft' else ''))
    a(par(CFDLEVY, '', 'interim_levy_rate', '', '5.529', 'gbp_per_mwh', '', '', '2026-11-04', '', 'final', 'P4F-048',
          'Rate in force before 5 November 2026. The notice gives no start date for this rate or the period.'))
    a(par(CFDLEVY, '', 'interim_levy_rate', '', '0.000', 'gbp_per_mwh', '', '2026-11-05', '', '', 'final', 'P4F-049',
          'Rate cut to zero from 5 November 2026. The notice gives no end date for this rate or the period.'))
    a(par(CFDLEVY, '', 'interim_levy_rate', 'Q1 2027', '2.979', 'gbp_per_mwh', '', '2027-01-01', '2027-03-31', '', 'final', 'P4F-050'))
    a(par(CFDLEVY, '', 'total_reserve_amount', 'Q1 2027', '603629535.31', 'gbp', '', '2027-01-01', '2027-03-31', '', 'final', 'P4F-051'))
    a(par(CFDOPS, '', 'rate', '', '0.1089', 'gbp_per_mwh', '', '2025-04-01', '2026-03-31', '', 'final', 'P4F-055'))
    a(par(CFDOPS, '', 'rate', '', '0.1463', 'gbp_per_mwh', '', *fy, '', 'final', 'P4F-056'))
    a(par(CMLEVY, '', 'budget', '', '9.112', 'gbp_million', '', *fy, '', 'final', 'P4F-068'))
    a(par(CMLEVY, '', 'budget', '', '7.734', 'gbp_million', '', '2025-04-01', '2026-03-31', '', 'final', 'P4F-069'))
    for fid, v, f_, t_ in (('P4F-077', '64.73', '2024-04-01', '2025-03-31'), ('P4F-078', '67.06', '2025-04-01', '2026-03-31'),
                           ('P4F-079', '69.34', '2026-04-01', '2027-03-31')):
        a(par(ROOBL, '', 'buy_out_price', 'GB', v, 'gbp_per_roc', '', f_, t_, '', 'final', fid))
    a(par(ROOBL, '', 'obligation_level', 'GB', '0.472', 'roc_per_mwh', '', *fy, '', 'final', 'P4F-080'))
    a(par(ROOBL, '', 'mutualisation_threshold', 'England and Wales', '83300000', 'gbp', '', *fy, '', 'final', 'P4F-081'))
    a(par(ROOBL, '', 'mutualisation_threshold', 'Scotland', '8300000', 'gbp', '', *fy, '', 'final', 'P4F-081',
          'Read from the same Ofgem data page as the England and Wales threshold; not in the original fact list.'))
    a(par(ROOBL, '', 'government_funded_share', 'domestic RO costs', '75', 'percent', '', '2026-04-01', '2029-03-31', '',
          'final', 'P4F-075', 'Budget 2025: government pays 75% of domestic RO costs from 1 April 2026 to 2028-29.'))
    a(par(RABLEVY, '', 'interim_levy_rate', '', '3.663', 'gbp_per_mwh', '', '2026-01-01', '2026-03-31', '', 'final', 'P4F-091'))
    a(par(RABLEVY, '', 'operational_cost_levy_rate', '', '0.00286', 'gbp_per_mwh', '', '2025-04-01', '2026-03-31', '', 'final', 'P4F-092'))
    a(par(RABLEVY, '', 'operational_cost_levy_rate', '', '0.0063', 'gbp_per_mwh', '', *fy, '', 'final', 'P4F-093'))
    a(par(AAHEDC, '', 'rate', '', '0.044269', 'p_per_kwh', '', *fy, '', 'final', 'P4F-102'))
    a(par(AAHEDC, '', 'rate', 'forecast published March 2026', '0.044201', 'p_per_kwh', '', *fy, '', 'forecast', 'P4F-103'))
    for fid, v, f_, t_, st, note in (('P4F-110', '0.775', '2024-04-01', '2025-03-31', 'final', ''),
                                     ('P4F-111', '0.775', '2025-04-01', '2026-03-31', 'final', ''),
                                     ('P4F-112', '0.801', '2026-04-01', '2027-03-31', 'final', ''),
                                     ('P4F-113', '0.827', '2027-04-01', '2028-03-31', 'final', ''),
                                     ('P4F-114', '0.827', '2028-04-01', '', 'proposed',
                                      'From the policy paper on rates from 1 April 2028 (Finance Bill 2026-27); no end date.')):
        a(par(CCL, '', 'rate', 'main rate, electricity', v, 'p_per_kwh', '', f_, t_, '', st, fid, note))
    a(par(CPS, '', 'rate', 'natural gas', '0.00331', 'gbp_per_kwh', '', '2016-04-01', '2028-03-31', '', 'final', 'P4F-119'))
    a(par(CPS, '', 'rate', 'LPG', '0.05280', 'gbp_per_kg', '', '2016-04-01', '2028-03-31', '', 'final', 'P4F-120'))
    a(par(CPS, '', 'rate', 'coal and other solid fuels', '1.54790', 'gbp_per_gj', '', '2016-04-01', '2028-03-31', '', 'final', 'P4F-121'))
    return P


def relationships_r003():
    R = []
    n = [REL0]

    def add(frm, to, src, notes, vfrom=''):
        R.append({'relationship_id': f'REL-{n[0]:04d}', 'from_mechanism_id': frm, 'to_mechanism_id': to,
                  'relationship_type': 'funded_by', 'valid_from': vfrom, 'valid_to': '', 'source_id': src,
                  'notes': notes, 'record_status': RS})
        n[0] += 1

    cfd, cm = 'MEC-0031', 'MEC-0029'
    add(cfd, CFDLEVY, 'SRC-0095', 'Energy Act 2013 s.9: suppliers pay the counterparty through the supplier obligation.')
    add(cfd, CFDOPS, FACTS['P4F-057']['source_id'], 'The operational costs levy pays for LCCC to run the CfD scheme.')
    add('MEC-0113', CFDLEVY, 'SRC-0095', 'Inference (medium): Hinkley Point C is a CfD under the Energy Act 2013, so the '
        'supplier obligation applies; the GOV.UK collection page does not describe the funding.')
    add('MEC-0114', RABLEVY, 'SRC-0084', 'Nuclear Energy (Financing) Act 2022 s.19: levy on electricity suppliers.')
    add('MEC-0116', ROOBL, 'SRC-0072', 'The buy-out fund is recycled to suppliers and the cost passes to bills.')
    add('MEC-0117', FITLEV, 'SRC-0078', 'Levelisation across licensed suppliers by market share.')
    add('MEC-0032', BSUOS, 'SRC-0089', 'Ofgem decision section 8: floor top-ups are collected through BSUoS, with NESO as '
        'payment intermediary.', vfrom='2025-09-23')
    add('MEC-0122', CFDLEVY, 'SRC-0094', 'Proposal only: the consultation says the scheme would be funded through the '
        'supplier obligation.')
    add(cm, CMCHARGE, FACTS['P4F-064']['source_id'], 'Suppliers pay the monthly supplier charge to fund Capacity Market payments.')
    add(cm, CMLEVY, FACTS['P4F-070']['source_id'], 'The settlement costs levy pays for the Electricity Settlements Company to run the Capacity Market.')
    return R


def roles_r003():
    out = []
    for r in rd(os.path.join(D3, 'MECHANISM_ORG_ROLE_additions.csv')):
        old_id = r['role_id']
        if MOR3[old_id] in DROP_MOR:      # provisional DUoS and CM supplier charge operator rows (decision 2026-11-24)
            continue
        r = {k: remap3(v) for k, v in r.items()}
        r['role_id'] = MOR3[old_id]
        r['sub_market_id'] = ''
        r['record_status'] = RS
        out.append(r)
    return out


def organisations_r003():
    out = []
    for r in rd(os.path.join(D3, 'ORGANISATIONS_additions.csv')):
        r = {k: remap3(v) for k, v in r.items()}
        r['record_status'] = RS
        if r['org_id'] == 'ORG-0038':      # HMRC: new tax_authority type (human decision 2026-11-24)
            r['org_type'] = 'tax_authority'
            r['notes'] = ('Publishes and administers the Climate Change Levy and Carbon Price Support guidance '
                          '(GOV.UK page published by HMRC). url and registry_id not confirmed.')
        out.append(r)
    return out


def sources_r003():
    out = []
    for r in rd(os.path.join(D3, 'SOURCES_additions.csv')):
        if r['source_id'] in SRC_MERGED:
            continue
        r = {k: remap3(v) for k, v in r.items()}
        out.append(r)
    return out
