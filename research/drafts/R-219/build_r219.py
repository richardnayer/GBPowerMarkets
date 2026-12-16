"""Build the R-219 drafts: industry relief schemes (Climate Change Agreements, EII exemption, Network Charging
Compensation, British Industrial Competitiveness Scheme) and the RO to Exchequer scheme.
Writes research/drafts/R-219/ (main + approved/). Reads CSV/ only.
Run: python -I research/drafts/R-219/build_r219.py"""
import csv, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
ACC = '2026-12-16'


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') for h in hdr])


OGL_GOV = 'GOV.UK footer says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown copyright).'
OGL_LEG = 'legislation.gov.uk says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown and database right); https://www.legislation.gov.uk/help'
OGL_DOC = 'The document states it is licensed under the Open Government Licence v3.0 except where otherwise stated (Crown copyright); GOV.UK footer gives the same terms for its content.'

G = 'https://www.gov.uk/'
A = 'https://assets.publishing.service.gov.uk/media/'
SRC = []


def src(sid, title, pub, url, dt, ver, notes, terms=OGL_GOV, st='primary'):
    SRC.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type=st, doc_type=dt,
                    version_or_date=ver, accessed_date=ACC, archive_url='', notes=notes, reuse_terms=terms))


DBT, DESNZ, EA, TNA, ELEXON, OFGEM = 'ORG-0150', 'ORG-0007', 'ORG-0115', 'ORG-0042', 'ORG-0003', 'ORG-0008'

src('SRC-1650', 'Energy Intensive Industries: guidance for applicants seeking a certificate for an exemption from the indirect costs of CfD, RO, FiT and CM (DBT, May 2026 revised)', DBT,
    A + '69fc5886cd2e0e8b5b20b21e/energy-intensive-industries-certificate-for-exemption-funding-contracts-for-difference-renewables-obligation-feed-in-tariff.pdf', 'other', '2026-05 (revised)',
    'PDF read by text extraction (pdftotext). Sector test (4-digit NACE; trade intensity at least 4%, electricity intensity at least 7%), business test (electricity cost at least 20% of GVA), Baseline Electricity Price GBP 168.78/MWh in 2012 prices, certificates normally last to 30 June of the following year, and a chapter on the Network Charging Compensation Scheme: 90% from 1 April 2026 on BSUoS, DUoS and TNUoS paid, administered by Elexon, funded by the EII Support Levy on GB suppliers.', OGL_DOC)
src('SRC-1651', 'Contracts for Difference, Renewables Obligation and small-scale Feed-in Tariffs: apply for an exemption or compensation (GOV.UK, updated 12 May 2026)', DBT,
    G + 'government/publications/renewables-obligation-and-small-scale-feed-in-tariffs-apply-for-compensation', 'webpage', '2026-05-12',
    'Page read. EII exemption covers a share of indirect CfD, RO and small-scale FiT costs; up to 100% since April 2024 (page text says 3 April 2024; SRC-1664 and SRC-1663 say 1 April 2024), up from 85%; DBT handles applications. The page lists three publishing departments including the Department for Business, Innovation, Science and Trade.')
src('SRC-1652', 'Proposed uplift to the Network Charging Compensation Scheme for Energy Intensive Industries: government consultation response (DBT, updated 31 October 2025)', DBT,
    G + 'government/consultations/network-charging-compensation-scheme-uplift-for-energy-intensive-industries/outcome/proposed-uplift-to-the-network-charging-compensation-scheme-for-energy-intensive-industries-eiis-government-consultation-response', 'decision', '2025-10-31',
    'Page read. NCC compensation 60% (since April 2025, backdated to April 2024) rises to 90% from 1 April 2026; compensation is paid 12 months in arrears; funded by the EII Support Levy; claim windows lengthen to two months from the Q2 2026 window; existing Supercharger eligibility applies; SI 2024/409 is the existing legislation.')
src('SRC-1653', 'Climate Change Agreements: statutory guidance 2026 (DESNZ, updated 24 February 2026)', DESNZ,
    G + 'government/publications/climate-change-agreements-statutory-guidance/climate-change-agreements-statutory-guidance-2026-accessible-webpage', 'webpage', '2026-02-24',
    'Page read. Environment Agency administers under the Climate Change Agreements (Administration) Regulations 2012 (SI 2012/1976); target periods 7 (2026), 8 (2027-28), 9 (2029-30); scheme administered through to 31 March 2033; 2022 base year; 70% rule; new entrant window 1 January to 31 August 2026 to 2029; certification period 7 extended to 30 June 2027. Discount rates are not on this page.')
src('SRC-1654', 'Climate Change Agreements: consultation on a new scheme, government response (DESNZ, 16 October 2024)', DESNZ,
    G + 'government/consultations/climate-change-agreements-consultation-on-a-new-scheme', 'decision', '2024-10-16',
    'Page read. New six-year scheme: first target period for existing sectors starts 1 January 2026, targets run to end 2030, certification periods to 31 March 2033, CCL reduced rates for those meeting obligations until March 2033. Consultation 22 November 2023 to 14 February 2024.')
src('SRC-1655', 'British Industrial Competitiveness Scheme: guidance for applicants (DBT, updated 9 December 2026)', DBT,
    G + 'government/publications/british-industrial-competitiveness-scheme-business-guidance/british-industrial-competitiveness-scheme-guidance-for-applicants', 'webpage', '2026-12-09',
    'Page read (first 100,000 characters; remainder had no funding or date detail). Exempts eligible manufacturers from RO and FiT indirect costs from April 2027 and CM costs from October 2027; four eligibility tests (Companies House registration, sector electricity intensity over 0.9% frontier or 2.7% foundational, eligible products made in GB, at least 33 MWh a year grid electricity at the site); pro-rating 0%, 50% or 100% by share of eligible electricity; five-year validity with a review at year 2; applications open 1 October 2026 and close 11:59pm on 14 December 2026. Publisher shown as the Department for Business, Innovation, Science and Trade.')
src('SRC-1656', 'British Industrial Competitiveness Scheme (GOV.UK collection page, last updated 30 November 2026)', DBT,
    G + 'government/collections/british-industrial-competitiveness-scheme', 'webpage', '2026-11-30',
    'Page read. Aims to reduce electricity costs for eligible manufacturers; up to GBP 40 per MWh from 2027; exempts indirect costs of the RO, CM and FiT; first published 10 August 2026; accepts applications until 11:59pm on 14 December 2026.')
src('SRC-1657', 'Government response to the BICS consultation on regulatory changes and scheme delivery (DBT, July 2026)', DBT,
    A + '6a4d185b024e48e52f26f47e/government-response-to-bics-consultation-on-regulatory-changes-and-scheme-delivery.pdf', 'decision', '2026-07',
    'PDF read by text extraction. Exemption of up to 100% (pro-rated) of indirect RO, FiT and CM costs; legislation amended: Renewables Obligation Order 2015, Feed-in Tariff Order 2012, Electricity Capacity (Supplier Payment etc.) Regulations 2014 and the 2024 Amendment and Excluded Electricity Regulations, expected in force by autumn 2026 subject to parliamentary approval; five-year eligibility; one-off additional payment in 2027 funded by the Exchequer via supplier bill credits; first-year identification window stated as 1 October 2026 to 8 January 2027 (later guidance gives 14 December 2026).', OGL_DOC)
src('SRC-1658', 'Applications open for scheme to slash electricity bills for over 10,000 manufacturers (GOV.UK press release, 1 October 2026)', DBT,
    G + 'government/news/applications-open-for-scheme-to-slash-electricity-bills-for-over-10000-manufacturers', 'webpage', '2026-10-01',
    'Page read. Over 10,000 businesses in Great Britain; cut electricity costs by up to 25 percent; applications open 1 October and then close 30 November (later extended to 14 December 2026, SRC-1655); support from April 2027; lump sum equal to about a year of relief for those applying this year.')
src('SRC-1659', 'Moving the Renewables Obligation to the Exchequer (Energy Independence Bill factsheet, DESNZ, 4 November 2026)', DESNZ,
    G + 'government/publications/energy-independence-bill-factsheets/moving-the-renewables-obligation-to-the-exchequer', 'webpage', '2026-11-04',
    'Page read. Government pays 75% of domestic RO costs from the Exchequer instead of bills (about GBP 90 a year off average household bills); powers currently in the Energy Prices Act 2022, renewed every six months, with the Bill to give enduring powers; a direction requires suppliers to pass on all savings, including on fixed-term contracts, to March 2029.')
src('SRC-1660', 'RO to Exchequer and ECO costs schemes: guidance for suppliers (DESNZ, updated 2 July 2026)', DESNZ,
    G + 'government/publications/domestic-energy-tariff-reductions-2026-guidance-for-energy-suppliers/ro-to-exchequer-and-eco-costs-schemes-guidance-for-suppliers-html', 'webpage', '2026-07-02',
    'Page read. Direction under section 22(1)(b)(iv) of the Energy Prices Act 2022; suppliers sign a deed with DESNZ; discount from 1 April 2026 to scheme close on 31 March 2029; monthly grant by the fifth working day, reconciled quarterly; 2026-27 discount (0.75 x GBP 69.34/ROC x 0.472 ROC/MWh) is 2.45 p/kWh; ECO reductions 0.31 p/kWh gas and 0.89 p/kWh electricity (not stored here); Ofgem supplies volume data and monitors compliance.')
src('SRC-1661', 'The Renewables Obligation to Exchequer Scheme Expenditure: 1 April to 30 June 2026 (DESNZ, 10 September 2026)', DESNZ,
    G + 'government/publications/renewables-obligation-to-exchequer-scheme-expenditure-1-april-to-30-june-2026/the-renewables-obligation-to-exchequer-scheme-expenditure-1-april-to-30-june-2026', 'webpage', '2026-09-10',
    'Page read. GBP 520,709,288.19 spent in the quarter (Great Britain, excluding administrative costs); measure announced at Autumn Budget 2025, in effect from 1 April 2026 for three years, removing 75% of RO costs from domestic electricity bills.')
src('SRC-1662', 'The Energy-Intensive Industry Electricity Support Payments and Levy Regulations 2024 (SI 2024/409), contents', TNA,
    'https://www.legislation.gov.uk/uksi/2024/409/contents', 'statute', '2024 (original as made)',
    'Contents page only: Part 2 support for energy-intensive activities (applications, payments, reserve funds), Part 3 EII levy (levy notices, payment obligation, mutualisation), Part 4 electricity support payments, Part 5 includes network charge information (regulation 26). Commencement and powers not shown on the page read.', OGL_LEG)
src('SRC-1663', 'Huge boost for UK industry as Government Supercharger rolls out (DBT press release, 2 April 2024)', DBT,
    G + 'government/news/huge-boost-for-uk-industry-as-government-supercharger-rolls-out', 'webpage', '2024-04-02',
    'Page read. From 1 April 2024 eligible firms are fully exempt from small-scale FiT, CfD, RO and GB Capacity Market costs and get a 60% reduction in network charges; around 370 businesses.')
src('SRC-1664', 'Revising the level of the Renewables Obligation for Great Britain for 2024 to 2025 to implement an increased exemption for energy intensive industries (DESNZ, 26 March 2024)', DESNZ,
    G + 'government/publications/renewables-obligation-level-calculations-2024-to-2025/revising-the-level-of-the-renewables-obligation-for-great-britain-for-2024-to-2025-to-implement-an-increased-exemption-for-energy-intensive-industries', 'webpage', '2024-03-26',
    'Page read. EII exemption from RO costs rises to 100% from 1 April 2024 (previously up to 85% in 2018/19 to 2023/24); Electricity Supplier Obligations (Excluded Electricity) (Amendment) Regulations 2024; RO (Amendment) (Energy Intensive Industries) Order 2024 in force 21 March 2024.')
src('SRC-1665', 'British Industrial Competitiveness Scheme: funding information (DBT, 23 November 2026)', DBT,
    G + 'government/publications/british-industrial-competitiveness-scheme-funding-information', 'webpage', '2026-11-23',
    'Landing page read; the policy PDF, technical annex and data tables were not opened. Mentions Exchequer funding provisions, cost estimates and energy system savings, updated quarterly. No figures taken from it.')

ORGS = [dict(org_id='ORG-0150', name='Department for Business and Trade', short_name='DBT', org_type='government_department', url='', source_id='SRC-1650',
             notes='Named DBT in the EII guidance (May 2026) and the BICS consultation response (July 2026). Later GOV.UK pages from August to December 2026 show the publisher as the Department for Business, Innovation, Science and Trade; whether this is a rename is not confirmed in a source read.', record_status='proposed')]

# ---------------- mechanisms
M = {}


def mech(mid, name, acr, cls, cat, jur, status, notes):
    M[mid] = dict(mechanism_id=mid, name=name, acronym=acr, mechanism_class=cls, category=cat, jurisdiction=jur, status=status,
                  status_as_of=ACC, commodity='not_applicable', direction='not_applicable', notes=notes, record_status='proposed')


mech('MEC-0225', 'Renewables Obligation to Exchequer scheme', '', 'relief_scheme', 'consumer_support', 'gb', 'live',
     'Government grant that meets 75% of the Renewables Obligation cost of domestic electricity supply from 1 April 2026 to scheme close on 31 March 2029; suppliers must pass the saving on to customers. Same measure as the government_funded_share value on the RO supplier obligation (MEC-0131).')
mech('MEC-0226', 'Climate Change Agreements', 'CCA', 'relief_scheme', 'industry_support', 'uk', 'live',
     'Voluntary agreements in which operators of eligible industrial sites commit to energy-efficiency or emissions targets in return for reduced Climate Change Levy rates (92% off the electricity rate, see MEC-0135). Environment Agency administers; new scheme from 1 January 2026, administered to 31 March 2033.')
mech('MEC-0227', 'Energy Intensive Industries exemption (CfD, RO, FiT and Capacity Market)', 'EII exemption', 'relief_scheme', 'industry_support', 'gb', 'live',
     'Certificate scheme that exempts eligible energy-intensive manufacturers from up to 100% of the indirect cost of the CfD, Renewables Obligation, small-scale Feed-in Tariff and Capacity Market supplier charges since 1 April 2024 (85% before). One part of the British Industry Supercharger with the Network Charging Compensation scheme.')
mech('MEC-0228', 'Network Charging Compensation scheme', 'NCC', 'relief_scheme', 'industry_support', 'gb', 'live',
     'Compensation paid to holders of an EII certificate for BSUoS, DUoS and TNUoS charges they incur: 60% from 1 April 2024 and 90% from 1 April 2026. Elexon runs the claims and the EII Support Levy that pays for it. One part of the British Industry Supercharger.')
mech('MEC-0229', 'British Industrial Competitiveness Scheme', 'BICS', 'relief_scheme', 'industry_support', 'gb', 'planned',
     'Scheme that will exempt eligible manufacturers from the indirect cost of the RO and Feed-in Tariffs from April 2027 and the Capacity Market from October 2027, plus a one-off 2027 payment. Applications for the first year ran from 1 October to 14 December 2026. The amending legislation had not been confirmed as made in the sources read.')

DESC = {
    'MEC-0225': 'The RO to Exchequer scheme moves 75% of the Renewables Obligation cost of supplying domestic electricity from bill payers to the Exchequer. The Department for Energy Security and Net Zero pays a monthly grant to each domestic electricity supplier that has signed a deed with it; the amount is the supplier\'s estimated domestic supply volume (taken from the same quarter a year earlier) multiplied by a volumetric discount, reconciled quarterly against actual volumes. For 2026-27 the discount is 2.45 p/kWh, worked out as 75% of the RO buy-out price (GBP 69.34 per ROC) times the obligation level (0.472 ROC/MWh). A ministerial direction under the Energy Prices Act 2022 requires suppliers to pass the whole saving to customers, including those on fixed-term contracts outside the price cap. It runs from 1 April 2026 to 31 March 2029, was announced at Autumn Budget 2025, and cost GBP 520.7 million in its first quarter. Ofgem supplies volume data and monitors compliance. A Bill would put the arrangement on enduring statutory powers.',
    'MEC-0226': 'Climate Change Agreements are voluntary agreements between industry and government: operators of eligible facilities agree energy-efficiency or emissions targets and, if they meet them, their facilities keep a reduced rate of the Climate Change Levy (92% off the electricity rate, held on the CCL row). The Environment Agency administers the scheme for the whole UK under the Climate Change Agreements (Administration) Regulations 2012, with the Department for Energy Security and Net Zero as policy owner. A new six-year scheme started on 1 January 2026: target periods run 2026, 2027 to 2028 and 2029 to 2030 against a 2022 base year, with certification and administration to 31 March 2033. Operators join through a sector association and must meet the 70% rule on the energy used in covered installations; the new-entrant window runs from 1 January to 31 August each year from 2026 to 2029.',
    'MEC-0227': 'The Energy Intensive Industries exemption lets eligible manufacturers pay none or part of the indirect costs that suppliers pass on to fund Contracts for Difference, the Renewables Obligation, the small-scale Feed-in Tariff and the Capacity Market. A business holds an EII certificate if it makes a product in an eligible sector (4-digit NACE code, with sector trade intensity of at least 4% and electricity intensity of at least 7%) and its electricity cost is at least 20% of gross value added. The exemption is up to 100% of the electricity used for eligible products and applies since 1 April 2024; before that it was up to 85%. Certificates normally last about a year, and the holder gives the certificate to its supplier. The Department for Business and Trade handles applications; the same certificate qualifies a business for the Network Charging Compensation scheme, and together these make up the British Industry Supercharger.',
    'MEC-0228': 'The Network Charging Compensation scheme repays holders of an EII certificate part of the network charges they pay: Balancing Services Use of System, Distribution Use of System (including connection charges and losses) and Transmission Network Use of System (including connection charges and losses). The rate was 60% from April 2024 and is 90% for charges from 1 April 2026, applied to the share of each meter\'s electricity that the certificate treats as eligible. Charges for the Northern Ireland network, private wires, AAHEDC and settlement charges are excluded, and credits cannot be claimed. Claims are made quarterly to Elexon, which administers the scheme for the Department for Business and Trade; from the Q2 2026 window the claim window lasts two months, and payment follows about twelve months in arrears. The cost is recovered through an EII Support Levy on all licensed electricity suppliers in Great Britain, charged on chargeable demand after deducting EII excluded electricity (SI 2024/409, as amended in 2026).',
    'MEC-0229': 'The British Industrial Competitiveness Scheme will cut electricity costs for eligible manufacturers in Great Britain by exempting them from the indirect cost of the Renewables Obligation and Feed-in Tariffs from April 2027 and the Capacity Market from October 2027; the government quotes savings of up to GBP 40 per MWh, or up to 25% of electricity cost. A business must be registered at Companies House, make eligible products (6-digit HS codes) in an eligible sector whose electricity intensity exceeds 0.9% of gross value added for frontier industries or 2.7% for foundational industries, and use at least 33 MWh a year of grid electricity at the site. The exemption is pro-rated by the share of site electricity used for eligible manufacturing (none at 25% or less, 50% above 25% and below 50%, 100% at 50% or more), lasts five years with a review after year two, and cannot overlap with EII exemption on the same electricity. Eligible businesses also get a one-off 2027 payment, funded by the Exchequer and paid through supplier bill credits. The Department for Business and Trade runs it; applications for year one closed on 14 December 2026.',
}

# ---------------- scheme info
SI = {
    'MEC-0225': dict(legal_basis='Direction under section 22(1)(b)(iv) of the Energy Prices Act 2022 (RO and ECO costs schemes direction 2026); a deed between each supplier and DESNZ; the Energy Independence Bill would give enduring powers',
                     min_agreement_length='P3Y', max_agreement_length='P3Y',
                     eligibility_summary='Domestic electricity suppliers with Renewables Obligation obligations receive the grant; they must pass the saving on through lower unit rates.',
                     notes='Scheme period 1 April 2026 to 31 March 2029. Monthly payment is the supplier volume estimate times the volumetric discount, reconciled quarterly. Rates and spend are in PARAMETER_VALUES.'),
    'MEC-0226': dict(legal_basis='Finance Act 2000, Schedule 6 (paragraph 52A onwards); Climate Change Agreements (Administration) Regulations 2012 (SI 2012/1976, as amended); Eligible Facilities Regulations 2012',
                     allocation_method='issued_on_application',
                     eligibility_summary='Operators of eligible facilities in listed sectors, joining through a sector association, that meet the 70% rule on energy used in covered installations; UK ETS energy is excluded from targets but reported.',
                     notes='Target period 7 is 2026, 8 is 2027 to 2028, 9 is 2029 to 2030, with a 2022 base year; administered to 31 March 2033; certification period 7 extended to 30 June 2027. The 92% CCL electricity discount is a PARAMETER_VALUES row on the CCL (MEC-0135).'),
    'MEC-0227': dict(legal_basis='Electricity Supplier Obligations (Amendment and Excluded Electricity) Regulations 2015 (as amended, including the 2024 Excluded Electricity Amendment Regulations); Electricity Capacity (Supplier Payment etc.) (Amended and Excluded Electricity) Regulations 2024; Renewables Obligation (Amendment) (Energy Intensive Industries) Order 2024',
                     allocation_method='issued_on_application', allocation_frequency='annual', min_agreement_length='P1Y', max_agreement_length='P1Y',
                     eligibility_summary='Businesses making a product in an eligible 4-digit NACE sector that pass a business-level test (electricity cost at least 20% of gross value added), with at least one quarter of financial data; Great Britain sites only, grid and non-half-hourly meter limits apply.',
                     notes='Certificate normally lasts to 30 June of the following year; eligibility is reassessed at the sixth certificate. Applicants may not receive overlapping relief under BICS (MEC-0229). Exemption level and test thresholds are in PARAMETER_VALUES.'),
    'MEC-0228': dict(legal_basis='Energy-Intensive Industry Electricity Support Payments and Levy Regulations 2024 (SI 2024/409), as amended (Amendment Regulations 2026)',
                     allocation_method='application_window', allocation_frequency='quarterly',
                     eligibility_summary='Holders of a valid EII certificate for the whole month in which charges were incurred; compensation on BSUoS, DUoS and TNUoS charges the holder incurred and paid, for the share of electricity on the certificate. AAHEDC, settlement charges, private wire costs, Northern Ireland network costs and credits are excluded.',
                     notes='Funded by the EII Support Levy on licensed GB suppliers, administered by Elexon; the levy rate was not found (R-236). The 90% rate is not backdated before 1 April 2026. Compensation is paid about 12 months in arrears (SRC-1652).'),
    'MEC-0229': dict(legal_basis='Amendments planned to the Renewables Obligation Order 2015, the Feed-in Tariffs Order 2012 and the Electricity Capacity (Supplier Payment etc.) Regulations 2014 and 2024; expected in force by autumn 2026 subject to parliamentary approval, but not confirmed as made in the sources read',
                     allocation_method='application_window', allocation_frequency='annual', min_agreement_length='P5Y', max_agreement_length='P5Y',
                     eligibility_summary='Businesses registered at Companies House making eligible products in Great Britain in sectors above the electricity-intensity thresholds (0.9% frontier, 2.7% foundational), using at least 33 MWh a year of grid electricity at the claimed site.',
                     notes='Year one: applications 1 October to 14 December 2026; RO and FiT exemption from April 2027, CM exemption from October 2027. Later years: year-round window but joining only at the start of a delivery year. The July 2026 response gave an identification window to 8 January 2027; the December 2026 guidance gives 14 December.'),
}
SI_SRC = {
    'MEC-0225': dict(legal_basis='SRC-1660', min_agreement_length='SRC-1660', max_agreement_length='SRC-1660', eligibility_summary='SRC-1660', notes='SRC-1660'),
    'MEC-0226': dict(legal_basis='SRC-1653', allocation_method='SRC-1653', eligibility_summary='SRC-1653', notes='SRC-1653'),
    'MEC-0227': dict(legal_basis='SRC-1650', allocation_method='SRC-1650', allocation_frequency='SRC-1650', min_agreement_length='SRC-1650', max_agreement_length='SRC-1650', eligibility_summary='SRC-1650', notes='SRC-1650'),
    'MEC-0228': dict(legal_basis='SRC-1650', allocation_method='SRC-1650', allocation_frequency='SRC-1650', eligibility_summary='SRC-1650', notes='SRC-1650'),
    'MEC-0229': dict(legal_basis='SRC-1657', allocation_method='SRC-1655', allocation_frequency='SRC-1657', min_agreement_length='SRC-1657', max_agreement_length='SRC-1657', eligibility_summary='SRC-1655', notes='SRC-1655'),
}

# ---------------- eligibility: (mech, ptype, role, applies, conditions, source, locator)
ELG = [
    ('MEC-0225', 'supplier', 'beneficiary', 'Domestic electricity suppliers with RO obligations that have signed the deed with DESNZ', 'SRC-1660', 'eligibility section'),
    ('MEC-0225', 'demand', 'beneficiary', 'Domestic customers, including those on fixed-term contracts outside the price cap, through the pass-through direction', 'SRC-1659', 'pass-through section'),
    ('MEC-0226', 'demand', 'beneficiary', 'Operators of eligible industrial facilities meeting the 70% rule and their targets', 'SRC-1653', 'eligibility paragraphs 8-15'),
    ('MEC-0227', 'demand', 'beneficiary', 'Manufacturers holding an EII certificate', 'SRC-1650', 'eligibility chapter'),
    ('MEC-0228', 'demand', 'beneficiary', 'Holders of a valid EII certificate, on charges they incurred and paid', 'SRC-1650', 'NCC chapter paras 93-96'),
    ('MEC-0228', 'supplier', 'charged_party', 'Licensed electricity suppliers in Great Britain pay the EII Support Levy', 'SRC-1650', 'EII Support Levy, para 125'),
    ('MEC-0229', 'demand', 'beneficiary', 'Eligible manufacturers at sites using at least 33 MWh a year of grid electricity', 'SRC-1655', 'eligibility section'),
]

ROLES = [
    ('MEC-0225', DESNZ, 'operator', 'SRC-1660', 'DESNZ pays the monthly grant and oversees compliance, with a third-party auditor.'),
    ('MEC-0225', DESNZ, 'policy_owner', 'SRC-1659', 'DESNZ makes the direction and sponsors the Energy Independence Bill factsheet.'),
    ('MEC-0225', OFGEM, 'regulator', 'SRC-1660', 'Ofgem supplies supply volume data and monitors supplier compliance.'),
    ('MEC-0226', EA, 'operator', 'SRC-1653', 'The Environment Agency administers the scheme under the 2012 Administration Regulations.'),
    ('MEC-0226', DESNZ, 'policy_owner', 'SRC-1653', 'DESNZ publishes the statutory guidance and advises on new entrant cases.'),
    ('MEC-0227', DBT, 'operator', 'SRC-1651', 'DBT handles applications and issues EII certificates.'),
    ('MEC-0227', DBT, 'policy_owner', 'SRC-1650', 'DBT publishes the guidance; the guidance refers to DBT as the Department.'),
    ('MEC-0228', ELEXON, 'operator', 'SRC-1650', 'Elexon administers the scheme and the EII Support Levy on behalf of DBT.'),
    ('MEC-0228', DBT, 'policy_owner', 'SRC-1650', 'DBT is the Department responsible for the scheme.'),
    ('MEC-0229', DBT, 'operator', 'SRC-1655', 'DBT runs applications and eligibility decisions.'),
    ('MEC-0229', DBT, 'policy_owner', 'SRC-1657', 'DBT consulted on and will implement the scheme.'),
]

# (mech, type, date, precision, status, source, note)
MIL = [
    ('MEC-0225', 'announced', '2025-11-01', 'month', 'actual', 'SRC-1661', 'Announced at Autumn Budget 2025 (November 2025).'),
    ('MEC-0225', 'launched', '2026-04-01', 'day', 'actual', 'SRC-1661', 'The measure came into effect on 1 April 2026.'),
    ('MEC-0225', 'closed', '2029-03-31', 'day', 'planned', 'SRC-1660', 'Scheme close and end of the supplier discount.'),
    ('MEC-0131', 'funding_changed', '2026-04-01', 'day', 'actual', 'SRC-1661', 'Government pays 75% of domestic RO costs through the RO to Exchequer scheme (MEC-0225).'),
    ('MEC-0226', 'announced', '2024-10-16', 'day', 'actual', 'SRC-1654', 'Government response confirming a new six-year scheme.'),
    ('MEC-0226', 'launched', '2026-01-01', 'day', 'actual', 'SRC-1653', 'New scheme: first target period (target period 7) starts.'),
    ('MEC-0226', 'application_window_opened', '2026-01-01', 'day', 'actual', 'SRC-1653', 'New entrant window opens 1 January each year from 2026 to 2029.'),
    ('MEC-0226', 'application_window_closed', '2026-08-31', 'day', 'actual', 'SRC-1653', 'New entrant window closes 31 August each year from 2026 to 2029.'),
    ('MEC-0226', 'closed', '2033-03-31', 'day', 'planned', 'SRC-1653', 'Administration and CCL reduced rates run to 31 March 2033; end of the scheme period, not necessarily of the scheme.'),
    ('MEC-0227', 'rate_changed', '2024-04-01', 'day', 'actual', 'SRC-1664', 'Exemption level rises from up to 85% to up to 100%.'),
    ('MEC-0227', 'scope_extended', '2024-04-01', 'day', 'actual', 'SRC-1663', 'Capacity Market costs added to the exemption alongside CfD, RO and FiT.'),
    ('MEC-0228', 'launched', '2024-04-01', 'day', 'actual', 'SRC-1663', 'Network charge reduction of 60% begins as part of the Supercharger.'),
    ('MEC-0228', 'rate_changed', '2026-04-01', 'day', 'actual', 'SRC-1650', 'Compensation rate rises from 60% to 90%; not backdated.'),
    ('MEC-0228', 'rules_changed', '2026-06-30', 'day', 'actual', 'SRC-1652', 'Q2 2026 claim window opens on this date and is two months long instead of one.'),
    ('MEC-0229', 'application_window_opened', '2026-10-01', 'day', 'actual', 'SRC-1658', 'Year-one applications open.'),
    ('MEC-0229', 'application_window_closed', '2026-12-14', 'day', 'actual', 'SRC-1655', 'Closes 11:59pm on 14 December 2026; the 1 October press release gave 30 November, so the close was extended.'),
    ('MEC-0229', 'first_delivery', '2027-04-01', 'month', 'planned', 'SRC-1655', 'RO and FiT exemption starts (April 2027).'),
    ('MEC-0229', 'first_delivery', '2027-10-01', 'month', 'planned', 'SRC-1655', 'Capacity Market exemption starts (October 2027).'),
]

# (from, to, type, source, note)
REL = [
    ('MEC-0225', 'MEC-0131', 'relieves', 'SRC-1660', 'Meets 75% of the domestic share of RO costs.'),
    ('MEC-0226', 'MEC-0135', 'relieves', 'SRC-1654', 'Reduced CCL rates for agreement holders meeting their targets, until March 2033.'),
    ('MEC-0227', 'MEC-0127', 'relieves', 'SRC-1651', 'Exempts eligible electricity from indirect CfD costs.'),
    ('MEC-0227', 'MEC-0131', 'relieves', 'SRC-1651', 'Exempts eligible electricity from indirect RO costs.'),
    ('MEC-0227', 'MEC-0132', 'relieves', 'SRC-1651', 'Exempts eligible electricity from indirect small-scale FiT costs.'),
    ('MEC-0227', 'MEC-0129', 'relieves', 'SRC-1650', 'Exempts eligible electricity from indirect Capacity Market costs.'),
    ('MEC-0228', 'MEC-0123', 'relieves', 'SRC-1650', 'Compensates TNUoS charges incurred (BSUoS and DUoS links deferred to R-236).'),
    ('MEC-0229', 'MEC-0131', 'relieves', 'SRC-1655', 'Exempts eligible electricity from indirect RO costs from April 2027.'),
    ('MEC-0229', 'MEC-0132', 'relieves', 'SRC-1655', 'Exempts eligible electricity from indirect FiT costs from April 2027.'),
    ('MEC-0229', 'MEC-0129', 'relieves', 'SRC-1655', 'Exempts eligible electricity from indirect Capacity Market costs from October 2027.'),
]

PAR = []


def par(m, p, q, v, u, vf, vt, st, s, n='', base='', asof=''):
    PAR.append((m, p, q, v, u, vf, vt, st, s, n, base, asof))


par('MEC-0225', 'volumetric_discount', 'domestic RO grant discount, 2026-27', 2.45, 'p_per_kwh', '2026-04-01', '2027-03-31', 'final', 'SRC-1660', 'Equals 0.75 x GBP 69.34 per ROC x 0.472 ROC per MWh, expressed per kWh.')
par('MEC-0225', 'total_cost', 'Exchequer spend on the scheme, Great Britain, excluding administrative costs', 520709288.19, 'gbp', '2026-04-01', '2026-06-30', 'final', 'SRC-1661', 'First quarter of the scheme.')
par('MEC-0227', 'exemption_level', 'maximum exemption from indirect RO costs for EII certificate holders (up to, on the share of electricity used for eligible products)', 85, 'percent', '2018-04-01', '2024-03-31', 'final', 'SRC-1664', 'Source gives 2018/19 to 2023/24 as up to 85% of indirect RO costs.')
par('MEC-0227', 'exemption_level', 'maximum exemption from indirect CfD, RO, FiT and CM costs for EII certificate holders (on the share of electricity used for eligible products)', 100, 'percent', '2024-04-01', '', 'final', 'SRC-1651', 'GOV.UK page text says 3 April 2024; the DESNZ RO page and the Supercharger release say 1 April 2024.')
par('MEC-0227', 'trade_intensity_threshold', 'sector level test: minimum trade intensity', 4, 'percent', '', '', 'final', 'SRC-1650', 'Sector must also pass the electricity intensity test.')
par('MEC-0227', 'electricity_intensity_threshold', 'sector level test: minimum electricity intensity', 7, 'percent', '', '', 'final', 'SRC-1650', 'The government intended a data refresh by 2026.')
par('MEC-0227', 'electricity_intensity_threshold', 'business level test: minimum electricity cost as a share of gross value added', 20, 'percent', '', '', 'final', 'SRC-1650', 'Calculated over the relevant period using the Baseline Electricity Price.')
par('MEC-0227', 'benchmark_price', 'Baseline Electricity Price used in the eligibility test (2025 industrial price deflated to 2012 prices)', 168.78, 'gbp_per_mwh', '', '', 'final', 'SRC-1650', 'Updated when the price changes; value as stated in the May 2026 revision.', '2012', '2026-05-01')
par('MEC-0228', 'compensation_rate', 'share of eligible BSUoS, DUoS and TNUoS charges compensated', 60, 'percent', '2024-04-01', '2026-03-31', 'final', 'SRC-1652', 'Claims submitted before 1 April 2026 stay at 60%.')
par('MEC-0228', 'compensation_rate', 'share of eligible BSUoS, DUoS and TNUoS charges compensated', 90, 'percent', '2026-04-01', '', 'final', 'SRC-1650', 'Not backdated before 1 April 2026.')
par('MEC-0229', 'exemption_level', 'site with 25% or less of its electricity used for eligible manufacturing', 0, 'percent', '', '', 'final', 'SRC-1655', 'Pro-rating band. The Subsidy Advice Unit report describes the lower bound as under 25% (boundary at exactly 25% differs).')
par('MEC-0229', 'exemption_level', 'site with more than 25% and less than 50% of its electricity used for eligible manufacturing', 50, 'percent', '', '', 'final', 'SRC-1655', 'Pro-rating band.')
par('MEC-0229', 'exemption_level', 'site with 50% or more of its electricity used for eligible manufacturing', 100, 'percent', '', '', 'final', 'SRC-1655', 'Pro-rating band; sites making only eligible products get 100% subject to verification.')
par('MEC-0229', 'electricity_intensity_threshold', 'sector test, frontier industries: electricity cost over gross value added', 0.9, 'percent', '', '', 'final', 'SRC-1655', 'Sector must exceed the threshold.')
par('MEC-0229', 'electricity_intensity_threshold', 'sector test, foundational industries: electricity cost over gross value added', 2.7, 'percent', '', '', 'final', 'SRC-1655', 'Sector must exceed the threshold.')
par('MEC-0229', 'volume_threshold', 'minimum grid-supplied electricity at the claimed site, per year', 33, 'mwh', '', '', 'final', 'SRC-1655', 'The July 2026 response gives the same figure (as 33 MW/h, apparently a typing slip).')
par('MEC-0229', 'max_saving', 'electricity cost saving per MWh from 2027', 40, 'gbp_per_mwh', '', '', 'forecast', 'SRC-1656', 'Government statement of the most a business will save; start given only as 2027.')
par('MEC-0229', 'max_saving', 'reduction in manufacturers\' electricity costs', 25, 'percent', '', '', 'forecast', 'SRC-1658', 'Government statement of the most a business will save; start given as April 2027.')

LKP = [
    ('volumetric_discount', 'Volumetric discount', 'A per-kWh reduction that a supplier must apply to customer unit rates because the government pays part of a scheme cost (RO to Exchequer).', 'SRC-1660'),
    ('exemption_level', 'Exemption level', 'The share of a levy or supplier charge that a qualifying consumer does not have to bear, applied to the part of its electricity that qualifies (EII exemption, BICS).', 'SRC-1650'),
    ('compensation_rate', 'Compensation rate', 'The share of eligible charges that a scheme pays back to a qualifying consumer (Network Charging Compensation).', 'SRC-1650'),
    ('trade_intensity_threshold', 'Trade intensity threshold', 'The minimum share of a sector\'s output that is traded internationally for it to be eligible for a relief scheme (EII exemption sector test).', 'SRC-1650'),
    ('electricity_intensity_threshold', 'Electricity intensity threshold', 'The minimum electricity cost as a share of gross value added, for a sector or business to be eligible for a relief scheme.', 'SRC-1650'),
    ('max_saving', 'Maximum saving', 'The most that a relief scheme is expected to save an eligible business, as stated by the government (per MWh or as a share of electricity cost).', 'SRC-1656'),
]
LKC = [('industry_support', 'Industry support', 'Schemes that reduce electricity, levy or network costs, or reward efficiency, for industrial and manufacturing businesses to protect their competitiveness.', 'SRC-1650')]
LKCLASS = [dict(code='relief_scheme', label='Relief scheme', definition='A scheme that cuts what a defined group of electricity consumers pays, by exempting them from a charge, levy or tax, compensating them for charges paid, or paying part of a cost from public funds.', source_id='SRC-0042',
                has_market_info='no', has_technical='no', has_instrument_info='no', has_scheme_info='yes', has_charge_info='no')]
LKREL = [dict(code='relieves', label='relieves', definition='The first mechanism (a relief, exemption or compensation scheme) removes or repays part of the cost of the second (a charge, levy, tax or obligation) for those who qualify.', source_id='SRC-0042', inverse_label='is relieved by', symmetric='no')]
LKPR = [('beneficiary', 'Beneficiary', 'Receives the relief, exemption, rebate or compensation that the mechanism gives.', 'SRC-0042')]

# ---------------- citations
cit = []
cn = [15500]


def C(table, key, field, s, loc, sup, conf, note):
    cit.append(dict(citation_id='CIT-%06d' % cn[0], table_name=table, record_key=key, field_name=field, source_id=s,
                    locator=loc, support=sup, confidence=conf, quote_or_note=note))
    cn[0] += 1


MS = {'MEC-0225': ('SRC-1661', 'scheme description'), 'MEC-0226': ('SRC-1653', 'paragraphs 1-9'), 'MEC-0227': ('SRC-1651', 'scheme description'),
      'MEC-0228': ('SRC-1650', 'Network Charging Compensation Scheme chapter'), 'MEC-0229': ('SRC-1655', 'scheme description')}
NOTE_SRC = {'MEC-0225': ['SRC-1660', 'SRC-1659', 'SRC-1661'], 'MEC-0226': ['SRC-1653', 'SRC-1654', 'SRC-0109'], 'MEC-0227': ['SRC-1650', 'SRC-1664', 'SRC-1663'],
            'MEC-0228': ['SRC-1650', 'SRC-1652'], 'MEC-0229': ['SRC-1655', 'SRC-1657', 'SRC-1658']}
DESC_SRC = {'MEC-0225': ['SRC-1660', 'SRC-1659', 'SRC-1661'], 'MEC-0226': ['SRC-1653', 'SRC-1654'], 'MEC-0227': ['SRC-1650', 'SRC-1651', 'SRC-1664'],
            'MEC-0228': ['SRC-1650', 'SRC-1652', 'SRC-1662'], 'MEC-0229': ['SRC-1655', 'SRC-1656', 'SRC-1657', 'SRC-1658']}
for m, (s, loc) in MS.items():
    C('mechanism', m, 'name', s, 'page title / heading', 'supports', 'high', 'Scheme name as given by the source.')
    C('mechanism', m, 'status', s, loc, 'supports', 'high', 'Status as read from the source on 2026-12-16.')
    C('mechanism', m, 'status_as_of', s, loc, 'supports', 'high', 'Status read from the source on the accessed date.')
    C('mechanism', m, 'mechanism_class', 'SRC-0042', '', 'supports', 'medium', 'Project class relief_scheme (R-219): a scheme that relieves a defined group of consumers of part of a charge, levy or tax.')
    C('mechanism', m, 'category', s, '', 'supports', 'medium', 'Category from the purpose the source gives.')
    C('mechanism', m, 'jurisdiction', s, '', 'supports', 'medium', 'Coverage as stated by the source.')
    C('mechanism', m, 'direction', 'SRC-0042', '', 'supports', 'high', 'not_applicable: a relief scheme has no delivery direction (project convention).')
    C('mechanism', m, 'commodity', 'SRC-0042', '', 'supports', 'high', 'not_applicable: a relief scheme trades no commodity (project convention).')
    for ns in NOTE_SRC[m]:
        C('mechanism', m, 'notes', ns, 'see source', 'supports', 'high', 'Facts in the notes are stated by this source.')
    for ds in DESC_SRC[m]:
        C('description', m, 'summary_paragraph', ds, 'see source', 'supports', 'high', 'Facts in the summary come from this source.')

si_rows = []
for m in sorted(SI):
    r = dict(SI[m]); r['mechanism_id'] = m; r['record_status'] = 'proposed'; si_rows.append(r)
    for f, v in SI[m].items():
        C('scheme_info', m, f, SI_SRC[m][f], 'see source', 'supports', 'high' if f != 'allocation_method' else 'medium', 'Stated by, or read directly from, the source for this field.')

elg_rows = []
for i, (m, pt, role, cond, s, loc) in enumerate(ELG):
    eid = 'ELG-%06d' % (1220 + i)
    elg_rows.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=pt, participation_role=role, applies='yes', conditions=cond, record_status='proposed'))
    C('eligibility', eid, 'applies', s, loc, 'supports', 'high', 'Role as stated by the source.')

mor_rows = []
for i, (m, o, role, s, n) in enumerate(ROLES):
    rid = 'MOR-%06d' % (1390 + i)
    mor_rows.append(dict(role_id=rid, mechanism_id=m, org_id=o, role=role, source_id=s, notes=n, record_status='proposed'))
    C('mechanism_org_role', rid, 'role', s, 'see source', 'supports', 'high', n)

mil_rows = []
for i, (m, t, d, p, st, s, n) in enumerate(MIL):
    mid = 'MIL-%06d' % (620 + i)
    mil_rows.append(dict(milestone_id=mid, mechanism_id=m, milestone_type=t, milestone_date=d, date_precision=p, date_status=st, source_id=s, notes=n, record_status='proposed'))
    C('milestone', mid, '*', s, 'see source', 'supports', 'high', n)

rel_rows = []
for i, (a, b, t, s, n) in enumerate(REL):
    rid = 'REL-%04d' % (520 + i)
    rel_rows.append(dict(relationship_id=rid, from_mechanism_id=a, to_mechanism_id=b, relationship_type=t, source_id=s, notes=n, record_status='proposed'))
    C('mechanism_relationship', rid, '*', s, 'see source', 'supports', 'high', n)

par_rows = []
for i, (m, p, q, v, u, vf, vt, st, s, n, base, asof) in enumerate(PAR):
    pid = 'PAR-%06d' % (1750 + i)
    par_rows.append(dict(parameter_value_id=pid, mechanism_id=m, parameter=p, qualifier=q, value=v, unit=u, price_base_year=base, valid_from=vf, valid_to=vt,
                         as_of_date=asof, value_status=st, source_id=s, notes=n, record_status='proposed'))
    C('parameter_values', pid, 'value', s, 'see source', 'supports', 'high' if st == 'final' else 'medium', 'Value as stated by the source for this scope and period.')
# extra support
by = {(r['mechanism_id'], r['parameter'], str(r['value'])): r['parameter_value_id'] for r in par_rows}
C('parameter_values', by[('MEC-0227', 'exemption_level', '100')], 'value', 'SRC-1664', 'effective date statement', 'supports', 'high', 'Also states 100% from 1 April 2024 for RO costs.')
C('parameter_values', by[('MEC-0227', 'exemption_level', '100')], 'valid_from', 'SRC-1663', 'measures start date', 'supports', 'high', 'Supercharger measures roll out on 1 April 2024.')
C('parameter_values', by[('MEC-0227', 'exemption_level', '100')], 'valid_from', 'SRC-1651', 'key dates', 'contradicts', 'low', 'Page text says the 100% level applies since 3 April 2024.')
C('parameter_values', by[('MEC-0228', 'compensation_rate', '60')], 'valid_from', 'SRC-1663', 'network charges bullet', 'supports', 'medium', 'Press release gives the 60% reduction from the 1 April 2024 roll-out.')
C('parameter_values', by[('MEC-0228', 'compensation_rate', '90')], 'value', 'SRC-1652', 'uplift section', 'supports', 'high', 'Consultation response confirms the uplift to 90% from 1 April 2026.')
C('parameter_values', by[('MEC-0225', 'volumetric_discount', '2.45')], 'value', 'SRC-1659', 'pass-through section', 'context', 'medium', 'Factsheet states the saving is passed to all domestic contracts but gives no p/kWh figure.')
C('parameter_values', by[('MEC-0229', 'electricity_intensity_threshold', '0.9')], 'value', 'SRC-1657', 'executive summary', 'context', 'medium', 'Response confirms the targeting of frontier and foundational sectors that meet an electricity intensity threshold.')

# RO existing-record support (citations on records already in CSV/)
C('parameter_values', 'PAR-000077', 'value', 'SRC-1661', 'scheme description', 'supports', 'high', 'DESNZ expenditure report: 75% of RO costs removed from domestic electricity bills from 1 April 2026, three years.')
C('parameter_values', 'PAR-000077', 'valid_to', 'SRC-1660', 'period section', 'supports', 'high', 'Supplier discount applies until scheme close on 31 March 2029.')
C('parameter_values', 'PAR-000077', 'valid_from', 'SRC-1660', 'period section', 'supports', 'high', 'Discount applies from 1 April 2026.')

# CHARGE_INFO edits on levy rows (exemption notes)
CE = [
    ('MEC-0127', 'exemptions_summary', '', 'Energy Intensive Industries exemption: eligible electricity of EII certificate holders (MEC-0227); BICS exemption is for RO, FiT and CM only'),
    ('MEC-0131', 'exemptions_summary', '', 'Energy Intensive Industries exemption: up to 100% for EII certificate holders (MEC-0227); BICS exemption planned from April 2027 (MEC-0229); government meets 75% of domestic RO costs (MEC-0225)'),
    ('MEC-0132', 'exemptions_summary', '', 'Energy Intensive Industries exemption: EII certificate holders (MEC-0227); BICS exemption planned from April 2027 (MEC-0229)'),
]
for m, f, o, n in CE:
    C('charge_info', m, f, 'SRC-1650' if m != 'MEC-0132' else 'SRC-1651', 'see source', 'supports', 'high', 'Exemption stated by the source for this levy.')
    if m in ('MEC-0131', 'MEC-0132'):
        C('charge_info', m, f, 'SRC-1657', 'executive summary', 'supports', 'high', 'BICS exemption for RO and FiT costs planned from April 2027.')
    if m == 'MEC-0131':
        C('charge_info', m, f, 'SRC-1660', 'scheme section', 'supports', 'high', 'Government meets 75% of domestic RO costs.')
for s in SRC:
    C('sources', s['source_id'], 'reuse_terms', s['source_id'], 'publisher terms recorded for this publisher (R-019)', 'supports', 'medium', 'Wording follows the terms already recorded for the publisher.')
C('organisations', 'ORG-0150', 'org_type', 'SRC-1650', 'guidance front page / text', 'supports', 'high', 'Government department that runs the EII exemption and publishes the guidance.')
for code, label, d, s in LKP:
    C('lk_parameter', code, 'definition', s, 'see source', 'supports', 'medium', 'Definition paraphrased from the cited source; code chosen for this project.')
C('lk_category', 'industry_support', 'definition', 'SRC-1650', 'see source', 'supports', 'medium', 'Definition paraphrased from the cited source; code chosen for this project.')
C('lk_mechanism_class', 'relief_scheme', 'definition', 'SRC-0042', 'design decision', 'supports', 'high', 'Project-defined class; schemes cite SCHEME_INFO.')
C('lk_relationship_type', 'relieves', 'definition', 'SRC-0042', 'design decision', 'supports', 'high', 'Project-defined link type for relief schemes.')
C('lk_participation_role', 'beneficiary', 'definition', 'SRC-0042', 'design decision', 'supports', 'high', 'Project-defined role for relief schemes.')


def lk(rows):
    return [dict(code=a, label=b, definition=c, source_id=d) for a, b, c, d in rows]


out = os.path.join(HERE, 'approved')
if os.path.isdir(out):
    shutil.rmtree(out)


def w(n, rows, d=out):
    write(os.path.join(d, n + '.csv'), header(n), rows)


w('SOURCES', SRC); w('ORGANISATIONS', ORGS); w('MECHANISM', [M[k] for k in sorted(M)])
w('DESCRIPTION', [dict(mechanism_id=m, summary_paragraph=DESC[m], record_status='proposed') for m in sorted(DESC)])
w('SCHEME_INFO', si_rows); w('ELIGIBILITY', elg_rows); w('MECHANISM_ORG_ROLE', mor_rows)
w('MILESTONE', mil_rows); w('MECHANISM_RELATIONSHIP', rel_rows); w('PARAMETER_VALUES', par_rows)
w('LK_PARAMETER', lk(LKP)); w('LK_CATEGORY', lk(LKC)); w('LK_MECHANISM_CLASS', LKCLASS); w('LK_RELATIONSHIP_TYPE', LKREL)
w('LK_PARTICIPATION_ROLE', lk(LKPR)); w('CITATIONS', cit)
write(os.path.join(out, 'CHARGE_INFO_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [dict(mechanism_id=m, field=f, old_value=o, new_value=n) for m, f, o, n in CE])
for n in os.listdir(out):
    shutil.copy(os.path.join(out, n), os.path.join(HERE, n))
print('citations', len(cit), 'next', cn[0], 'par', len(par_rows), 'mil', len(mil_rows), 'rel', len(rel_rows))
