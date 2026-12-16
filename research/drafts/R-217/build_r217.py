"""Build the R-217/R-218 drafts: Supplier of Last Resort levy (MEC-0215), Ofgem licence fees (MEC-0216) and
Smart DCC Service Charges (MEC-0217). Writes research/drafts/R-217/ (main, approved/, optional/). Reads CSV/ only.
Run: python -I research/drafts/R-217/build_r217.py"""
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


OGL_OFGEM = 'Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright).'
DCC_TERMS = 'No reuse licence found. The document is marked "DCC Public" and the smartdcc.co.uk pages read carry only a company registration footer, no copyright or reuse statement (checked 2026-12-16). Facts and figures only are recorded; text is not copied.'

# ---------------- sources
SRC = []


def src(sid, title, pub, url, dt, ver, notes, terms, st='primary'):
    SRC.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type=st, doc_type=dt,
                    version_or_date=ver, accessed_date=ACC, archive_url='', notes=notes, reuse_terms=terms))


O = 'https://www.ofgem.gov.uk/'
D = 'https://www.smartdcc.co.uk/'
src('SRC-1550', 'SoLR Levy Offset: Decision (Ofgem OFG1164, 5 August 2025)', 'ORG-0008', O + 'sites/default/files/2025-08/SoLR-Levy-Offset-Decision-2025.pdf', 'decision', '2025-08-05',
    'PDF read by text extraction (first 520 lines: foreword, executive summary, decision, chapters 1 and 2). Licence changes take effect 00:00 on 1 October 2025: suppliers enter a deed of undertaking to pay the networks the amount of any SoLR levy claim (except customer credit balances) if they fail; networks must take reasonable steps to claim in the insolvency; recoveries return to consumers through lower network charges. Conditions changed: electricity supply SLC 9 and 9A, electricity distribution standard SLC 38B, distribution special condition 6.1 (pass-through). 30 suppliers failed in 2021-22 and the SoLR claims cost about GBP 2.3bn (not final, excludes Bulb special administration). The decision stage table dates the final decision 4 August 2025; the publication date is 5 August 2025.', OGL_OFGEM)
src('SRC-1551', 'Decision on the last resort levy claims true-up process (Ofgem OFG1162, 15 September 2022)', 'ORG-0008', O + 'sites/default/files/2022-09/Decision%20on%20the%20last%20resort%20levy%20claims%20true-up%20process.pdf', 'decision', '2022-09-15',
    'PDF read by text extraction (executive summary only). Describes the Last Resort Supply Payment (LRSP, "SoLR levy") as the backstop that lets a SoLR recover additional unrecoverable costs; true-up process for suppliers that failed in late 2021, with an audit to at least ISRS 4400.', OGL_OFGEM)
src('SRC-1552', 'Decision on ending the temporary Last Resort Supply Payment process (Ofgem letter, 24 August 2023)', 'ORG-0008', O + 'sites/default/files/2023-08/Decision%20on%20ending%20the%20temporary%20Last%20Resort%20Supply%20Payment%20process.pdf', 'decision', '2023-08-24',
    'Letter read in full by text extraction. Despite its title it keeps the temporary multiple-claim LRSP process until at least after winter 2023/24 and requires an internal audit with new claims; a later review was promised. The process was introduced in late 2021 in response to the energy crisis.', OGL_OFGEM)
src('SRC-1553', 'Last Resort Supply Payment claim from British Gas Trading Limited: notice of reasons (Ofgem, 23 October 2026)', 'ORG-0008', O + 'sites/default/files/2026-10/british-gas-rebel-lrsp-claim-notice-of-reasons-2026.pdf', 'decision', '2026-10-23',
    'Letter read in full. British Gas gave notice of its claim on 3 June 2026 as SoLR for Rebel Energy (appointed 6 April 2025). Ofgem consents to up to GBP 7,016,925.65 (credit balances GBP 6,283,539.65; other costs GBP 733,386.00 for a transitional services agreement with the administrator). Treated as an Initial Levy Claim under a true-up agreement, conditional on a deed of undertaking; the multi-claim process is a permanent part of the framework.', OGL_OFGEM)
src('SRC-1554', 'Consent under Standard Condition 9 to British Gas Trading Limited (Rebel Energy), electricity (Ofgem, 23 October 2026)', 'ORG-0008', O + 'sites/default/files/2026-10/british-gas-rebel-solr-levy-initial-claim-consent-electricity-2026.pdf', 'decision', '2026-10-23',
    'Consent read in full. Electricity LRSP of up to GBP 3,859,309.11 from the relevant distributors, effective 23 October 2026, reduced by 55% of any amounts British Gas recovers from the liquidation of Rebel Energy Supply Limited (repayable with interest). Schedule 1 allocates the claim to the 14 distribution licensees by premises (30,458,441 in total). The recitals give 1 December 2021 as the date Ofgem published its temporary multi-claim decision and say the licence was later modified to make it permanent.', OGL_OFGEM)
src('SRC-1555', 'Consent under Standard Condition 9 to British Gas Trading Limited (Rebel Energy), gas (Ofgem, 23 October 2026)', 'ORG-0008', O + 'sites/default/files/2026-10/british-gas-rebel-solr-levy-initial-claim-consent-gas-2026.pdf', 'decision', '2026-10-23',
    'Consent read in full by text extraction. Gas LRSP of up to GBP 3,157,616.54 from the relevant gas transporters. With the electricity consent it makes the GBP 7,016,925.65 total.', OGL_OFGEM)
src('SRC-1556', 'EDF Utility Point SoLR Levy Final Claim Consent, Electricity (Ofgem, 18 September 2026)', 'ORG-0008', O + 'sites/default/files/2026-09/EDF-UTILITY-POINT-SoLR-Levy-Final-Claim-Consent-Electricity-2026.pdf', 'decision', '2026-09-18',
    'Consent read. Electricity LRSP of up to GBP 4,470.43 as the valid final levy claim under EDF true-up agreement; the overall true-up position is an excess to be repaid under a final repayment direction. The consent is reduced by 55% of any liquidation recoveries. Records that on 1 October 2025 the multi-claim aspect was formalised in the electricity supply licence standard conditions. Relevant distributors exclude independent distribution network operators.', OGL_OFGEM)
src('SRC-1557', 'Last Resort Supply Payment claims minded-to positions 2026: EDF (Utility Point and Zog) (Ofgem consultation page)', 'ORG-0008', O + 'consultation/last-resort-supply-payment-claims-minded-positions-2026-edf-utility-point-and-zog', 'webpage', '2026-09-18',
    'Page read. EDF claims received 4 June 2026; minded-to positions 21 August 2026; consultation closed 5 September 2026; outcome published 18 September 2026. Costs judged additional, directly incurred, otherwise unrecoverable and economic; repayments from liquidation recoveries to be directed to networks.', OGL_OFGEM)
src('SRC-1558', 'Last Resort Supply Payment repayment direction 2026: Octopus Energy Operations 2 Limited (GoTo) (Ofgem decision page)', 'ORG-0008', O + 'decision/last-resort-supply-payment-repayment-direction-2026-octopus-energy-operations-2-limited-goto', 'decision', '2026-09-18',
    'Page read in full. Octopus received a creditor dividend of GBP 15,720.93 from the administrators of GoTo Energy (UK) Limited; Ofgem issued a Final Repayment Direction for that sum plus interest, to the relevant gas and electricity network operators, with repayment from April 2027. The direction PDF itself was not read.', OGL_OFGEM)
src('SRC-1559', 'Licence fee cost recovery principles (Ofgem OFG1163, May 2024)', 'ORG-0008', O + 'sites/default/files/2024-05/Licence%20fee%20cost%20recovery%20principles%20May%202024.pdf', 'other', '2024-05-07',
    'PDF read in full. Applies from financial year 2024-25. Ofgem licence fees are recovered only from gas transporters, the electricity transmission licensee with system operator (Section C) conditions, and electricity distributors, under SLC 3 (gas transportation), SLC A4 (electricity transmission) and SLC 5 (electricity distribution). Costs: Ofgem net costs plus advocacy and statutory metrology costs. Split by customer numbers at 30 September; half of the electricity share to the system operator and half to distributors; minimum GBP 500 a year; two tranches; treated as a price-control pass-through; surplus returned by credit note.', OGL_OFGEM)
src('SRC-1560', 'Ofgem Annual Report and Accounts 2025-26', 'ORG-0008', O + 'sites/default/files/2026-07/Ofgem-annual-report-and-accounts-2025-to-2026.pdf', 'other', '2026-07',
    'PDF read by text extraction (performance report and note 4). Licence fee income GBP 154.444m in 2025-26 and GBP 138.441m in 2024-25; surplus of GBP 2.7m on the 2025-26 fee (2024-25: GBP 3.3m) to be returned. The report describes licence fees as paid by industry first and passed to consumers through energy pricing.', OGL_OFGEM)
src('SRC-1561', 'Forward Work Programme 2026 to 2027 (Ofgem)', 'ORG-0008', O + 'sites/default/files/2026-03/Forward-Work-Programme-2026-to-2027.pdf', 'other', '2026-03',
    'Section 6 read. Ofgem budget 2026 to 2027: resource Departmental Expenditure Limit (excluding depreciation) GBP 177.2m and capital GBP 16.6m; Ofgem is primarily funded by a levy on consumers\' annual household bills; the June 2025 Spending Review confirmed the levy budget. Scheme administration income is separate.', OGL_OFGEM)
src('SRC-1562', 'DCC Charging Statement for the Regulatory Year ending 31 March 2026, Issue 1.0 (Smart DCC, March 2025)', 'ORG-0140', D + 'media/221bolkk/charging-statement-ry2526-issue-10-final.pdf', 'service_terms', '2025-03 (Issue 1.0)',
    'PDF read by text extraction (sections A and B). Monthly Fixed Charges by charging group (GBP per MSMS, excluding VAT): g1 import suppliers 0.936, g2 export suppliers 0.154, g3 gas suppliers 0.706, g4 electricity distributors 0.104, g5 gas transporters 0.000; Alt HAN Fixed Charges GBP 0.031 (g1, g3); CH Fixed Charges GBP per ESMS g1 0.806, g2 0.140, g3 0.605; total DCC cost estimate GBP 606.0m. In-year amendments were not checked.', DCC_TERMS)
src('SRC-1563', 'DCC2 Charging Statement for the Regulatory Year ending 31 March 2027, Issue 1.0 (DCC 2 Ltd, November 2026)', 'ORG-0141', D + 'media/upxm5aro/dcc2-charging-statement-ry2627-issue-10.pdf', 'service_terms', '2026-11 (Issue 1.0)',
    'PDF read by text extraction (sections 1 to 6 and charging group weights). Text-only update for the transfer to DCC2 on 2 November 2026; charges as published in March 2026. Service Charges are governed by Condition 27 of the DCC2 licence and the SEC Charging Methodology. Fixed Charges (GBP per MSMS per month, excluding VAT): g1 1.006, g2 0.164, g3 0.760, g4 0.122, g5 0.000 (domestic equals non-domestic); Alt HAN GBP 0.033 (g1, g3); CH Fixed Charges g1 0.578, g2 0.100, g3 0.433 (per ESMS); total DCC cost estimate GBP 645.4m. The first ex ante period runs from November 2026 to March 2028. Central Switching Service costs are recovered from RECCo, not through these charges.', DCC_TERMS)
src('SRC-1564', 'DCC2 Indicative Charging Statement for the Regulatory Year ending 31 March 2028, Issue 3.0 (DCC 2 Ltd, November 2026)', 'ORG-0141', D + 'media/ggpfgfp3/dcc2-indicative-charging-statement-ry2728-issue-30.pdf', 'service_terms', '2026-11 (Issue 3.0)',
    'PDF read by text extraction (sections A and B). Indicative values that may change: Fixed Charges g1 0.921, g2 0.003, g3 0.575, g4 0.405, g5 0.000; Alt HAN 0.044 (g1, g3); CH Fixed Charges g1 0.552, g2 0.002, g3 0.344; total DCC cost estimate GBP 665.0m. Issue 2.0 (July 2026) showed different values (g1 1.000, g2 0.163, g4 0.121; total GBP 644.7m); not stored.', DCC_TERMS)
src('SRC-1565', 'Notice of Service Charges for Regulatory Year ending 31 March 2027 (Smart DCC letter to Ofgem, 27 March 2026)', 'ORG-0140', D + 'media/syhaxsvi/notice-letter-to-ofgem-cs27-v10.pdf', 'other', '2026-03-27',
    'Letter read in full. Notice under Condition 19.9(a) of the Smart Meter Communication Licence and SEC J4.2; asks Ofgem to approve the form of the Charging Statement and proposes it takes effect on 1 April 2026; Ofgem\'s price control decision for RY2024/25 cut disallowed costs from GBP 30.84m to GBP 11.25m; total cost estimate for RY2026/27 GBP 645.4m.', DCC_TERMS)
src('SRC-1566', 'SEC Section K: Charging Methodology (Smart DCC, listed as Issue 23.0)', 'ORG-0141', D + 'media/qeidzwke/sec-section-k-charging-methodology-v230.pdf', 'rulebook', '2026 (Issue 23.0)',
    'PDF read by text extraction (contents and charging group paragraphs K3). Fixed Charges are payable by five charging groups (import suppliers g1, export suppliers g2, gas suppliers g3, electricity distributors g4, gas transporters g5); CH Fixed Charges by g1 to g3; Alt HAN Fixed Charges by g1 and g3; group shares set by weighting factors.', DCC_TERMS)
src('SRC-1567', "Determination of DCC's Required Revenue: November 2026 to March 2028 (Ofgem, 25 September 2026)", 'ORG-0008', O + 'sites/default/files/2026-09/Determination-of-DCC-required-revenue-November-2026-to-March-2028.pdf', 'decision', '2026-09-25',
    'PDF read (executive summary, introduction). Required Revenue GBP 1,163.035m for 2 November 2026 to 31 March 2028: GBP 334.888m for the first five months and GBP 828.147m for RY2027/28 (external GBP 922.163m, internal GBP 171.752m, pass-through GBP 69.121m). New Smart Meter Communication Licence granted 14 April 2026 to DCC 2 Ltd, a subsidiary of Smart Energy Code Company Ltd (SECCo); transfer from Smart DCC Ltd (DCC1, a Capita subsidiary, licensed since 22 September 2013) on 2 November 2026; the DCC1 licence is due to expire in September 2027.', OGL_OFGEM)
src('SRC-1568', 'Charges (Smart DCC governance and regulations page)', 'ORG-0141', D + 'about-dcc/governance-regulations/charges/', 'webpage', '',
    'Page read. DCC recovers its costs from energy suppliers, network operators and other authorised users; the approach is in the Smart Energy Code; the Charging Methodology is reviewed at least once each regulatory year under SEC Section K; charging statements are published, with indicative statements within five working days of April, July, October and January. Company footer: DCC 2 Ltd is a subsidiary of SECCo Ltd, regulated by Ofgem, registered in England, company number 16740622.', DCC_TERMS)

# ---------------- organisations
ORGS = [
    dict(org_id='ORG-0140', name='Smart DCC Ltd', short_name='DCC1', org_type='smart_metering_licensee', url=D, source_id='SRC-1567',
         notes='Holder of the first Smart Meter Communication Licence (granted 22 September 2013; a Capita subsidiary). Responsibility passed to DCC 2 Ltd on 2 November 2026; the licence is due to expire in September 2027 (SRC-1567).', record_status='proposed'),
    dict(org_id='ORG-0141', name='DCC 2 Ltd', short_name='DCC2', org_type='smart_metering_licensee', parent_org_id='ORG-0142', url=D, registry_id='GB-COH-16740622', source_id='SRC-1567',
         notes='Holder of the new Smart Meter Communication Licence granted 14 April 2026; took over on 2 November 2026 (SRC-1567). Company number from the smartdcc.co.uk footer (SRC-1568).', record_status='proposed'),
    dict(org_id='ORG-0142', name='Smart Energy Code Company Ltd', short_name='SECCo', org_type='code_company', source_id='SRC-1567',
         notes='Parent of DCC 2 Ltd (SRC-1567, SRC-1568). The organisation type is a judgement from its link to the Smart Energy Code; no source read states the type.', record_status='proposed'),
]

# ---------------- mechanisms
M = {}


def mech(mid, name, acr, cls, cat, jur, notes):
    M[mid] = dict(mechanism_id=mid, name=name, acronym=acr, mechanism_class=cls, category=cat, jurisdiction=jur, status='live',
                  status_as_of=ACC, commodity='not_applicable', direction='not_applicable', notes=notes, record_status='proposed')


mech('MEC-0215', 'Supplier of Last Resort levy (Last Resort Supply Payment)', 'SoLR levy', 'policy_levy', 'supplier_failure_cost_recovery', 'gb',
     "Payment to a Supplier of Last Resort, with Ofgem consent, for the otherwise unrecoverable costs of taking on a failed supplier's customers (mainly credit balances); paid first by distribution networks and recovered through network charges. Since 1 October 2025 suppliers also give a deed of undertaking (SoLR Levy Offset). The gas side uses the same licence conditions and is not detailed here.")
mech('MEC-0216', 'Ofgem licence fee', 'Ofgem licence fee', 'policy_levy', 'regulatory_cost_recovery', 'gb',
     "Annual fee that recovers Ofgem's net running costs, plus advocacy and statutory metrology costs, from gas transporters, the electricity transmission system operator licensee and electricity distributors; treated as a price-control pass-through. Outside the CUSC and DCUSA.")
mech('MEC-0217', 'Smart DCC Service Charges', 'DCC charges', 'system_charge', 'smart_metering_cost_recovery', 'gb',
     'Charges by the Data Communications Company for smart metering communications, set under the Smart Energy Code Section K Charging Methodology and published in an annual Charging Statement; payable by suppliers and network operators. The licensee changed from Smart DCC Ltd to DCC 2 Ltd on 2 November 2026. Gas-only charging groups are in an optional folder.')

DESC = {
    'MEC-0215': "When an energy supplier fails, Ofgem can appoint another supplier to take over its customers. That Supplier of Last Resort can claim a Last Resort Supply Payment (often called the SoLR levy) for costs it cannot otherwise recover, mostly the credit balances it repays to the failed supplier's customers. Ofgem must consent to each claim under standard licence condition 9 of the supply licence; the claim is paid by the distribution networks (and gas transporters) in proportion to premises and recovered from consumers through network charges. A multi-claim process introduced temporarily in December 2021 is now permanent, so a SoLR can submit an initial claim, further claims and a final true-up claim. The 2021-22 failures of 30 suppliers cost about GBP 2.3 billion. From 1 October 2025 the SoLR Levy Offset requires every supplier to give a deed of undertaking to repay the networks the amount of any levy claim, other than credit balances, if it fails, so networks can claim in its insolvency and return recoveries to consumers.",
    'MEC-0216': "Ofgem is funded mainly by an annual licence fee. Under the licence condition on payments to the Authority, the fee falls on network licensees only: gas transporters, the electricity transmission licensee that holds the system operator conditions, and electricity distributors. The amount is an appropriate proportion of Ofgem's net costs plus the energy advocacy costs of Citizens Advice, Citizens Advice Scotland and Consumer Scotland and statutory metrology costs. It is split between gas and electricity by customer numbers at 30 September; half of the electricity share goes to the system operator and half is divided between distributors by the customers on their networks. The minimum fee is GBP 500 a year; fees above that are invoiced in two tranches, and any over-recovery is returned by credit note. For price control purposes the fee is a pass-through cost, so it reaches consumers through network charges. Licence fee income was GBP 138.4 million in 2024-25 and GBP 154.4 million in 2025-26.",
    'MEC-0217': "The Data Communications Company runs the smart metering communications network and recovers its allowed revenue through Service Charges under Section K of the Smart Energy Code. Each regulatory year (April to March) it publishes a Charging Statement with monthly Fixed Charges per smart metering system for five charging groups (import suppliers, export suppliers, gas suppliers, electricity distributors and gas transporters), Communications Hub Fixed Charges, Alternative HAN charges and one-off Explicit Charges for specific services. Group shares follow weighting factors set in the Charging Methodology. The licence passed from Smart DCC Ltd to DCC 2 Ltd on 2 November 2026, and Ofgem set DCC's Required Revenue at GBP 1,163.0 million for the first ex ante period to 31 March 2028. The total DCC cost estimate was GBP 606.0 million for 2025/26 and GBP 645.4 million for 2026/27.",
}

CH = {
    'MEC-0215': dict(legal_basis="Electricity supply standard licence conditions 9 and 9A (claims for Last Resort Supply Payment; SoLR Levy Offset); electricity distribution standard licence condition 38B; electricity distribution special condition 6.1 (pass-through items); matching gas licence conditions",
                     governing_code='none',
                     charging_basis="A Supplier of Last Resort claims from the relevant distributors (and gas transporters), with Ofgem consent, its otherwise unrecoverable costs of taking on a failed supplier's customers; the claim is shared between distribution licensees in proportion to their premises and recovered through adjustments to network charges. Since 1 October 2025 each supplier gives a deed of undertaking to repay the networks the claim (excluding credit balances) if it fails.",
                     charging_unit='gbp', single_published_rate='no', locational='no',
                     exemptions_summary="Independent distribution network operators are not relevant distributors; customer credit balances are left out of the networks' creditor claim under the offset (the SoLR claims them directly)",
                     notes="No rate: each consented claim is a one-off amount (see PARAMETER_VALUES). Ofgem's stated general preference is that a SoLR does not claim. The allocation percentages by licensee (Schedule 1 of each consent) are not stored."),
    'MEC-0216': dict(legal_basis="Electricity distribution standard licence condition 5 (licensee's payments to the Authority); electricity transmission licence condition A4 (system operator); gas transportation licence condition 3; licence fee cost recovery principles (May 2024)",
                     governing_code='none',
                     charging_basis='Appropriate proportion of Ofgem net costs plus advocacy and statutory metrology costs; gas/electricity split by customer numbers at 30 September; half the electricity share to the system operator and half to distributors by customers connected; minimum GBP 500; two tranches per year',
                     charging_unit='gbp', tariff_period='financial_year', single_published_rate='no', locational='no',
                     exemptions_summary='Only gas transporters, the electricity transmission system operator licensee and electricity distributors pay; suppliers and generators are not charged. New licensees pay from their first full financial year.',
                     notes='Outside the CUSC and DCUSA. Ofgem agrees the budget with HM Treasury (Main and Supplementary Estimates); surplus is returned by credit note with the next invoice. Total fee income by year is in PARAMETER_VALUES.'),
    'MEC-0217': dict(legal_basis='Smart Meter Communication Licence: Condition 27 (DCC2 licence, from 2 November 2026); Condition 19 (first licence, to 1 November 2026)',
                     governing_code='sec', governing_code_section='Section K (Charging Methodology); Section J4 (Charging Statements)',
                     charging_basis='Monthly Fixed Charge per Smart Metering System by charging group (g1 import suppliers, g2 export suppliers, g3 gas suppliers, g4 electricity distributors, g5 gas transporters); CH Fixed Charge per Enrolled Smart Metering System for g1 to g3; Alt HAN Fixed Charge for g1 and g3; plus Explicit Charges for specific services; group shares set by weighting factors',
                     charging_unit='gbp_per_item_month', tariff_period='financial_year', single_published_rate='no', locational='no',
                     notes='Regulatory year runs April to March. Domestic and non-domestic Fixed Charges are equal in the statements read. Central Switching Service costs are recovered from RECCo and excluded from the Charging Statement. Explicit Charges (hubs, test equipment, meter asset providers) are not stored.'),
}

ELG = [
    ('MEC-0215', 'network_licensee', 'Relevant distribution licensees (and gas transporters) pay each consented claim first, in proportion to premises; independent distribution network operators excluded', 'SRC-1556', 'recital O; Schedule 1'),
    ('MEC-0215', 'demand', 'Domestic customers ultimately pay through higher network charges', 'SRC-1550', 'para 1.7'),
    ('MEC-0215', 'supplier', 'Since 1 October 2025 every licensed supplier must give a deed of undertaking to repay the networks the amount of any levy claim (except credit balances) if it fails', 'SRC-1550', 'foreword and para 1.11'),
    ('MEC-0216', 'network_licensee', 'Gas transporters, the electricity transmission licensee with system operator conditions, and electricity distributors', 'SRC-1559', 'para 2.3'),
    ('MEC-0216', 'supplier', 'Costs are recovered only from network licensees (para 2.3)', 'SRC-1559', 'para 2.3'),
    ('MEC-0216', 'generation', 'Costs are recovered only from network licensees (para 2.3)', 'SRC-1559', 'para 2.3'),
    ('MEC-0217', 'supplier', 'Import suppliers (g1), export suppliers (g2) and gas suppliers (g3)', 'SRC-1566', 'K3 charging groups'),
    ('MEC-0217', 'network_licensee', 'Electricity distributors (g4) and gas transporters (g5)', 'SRC-1566', 'K3 charging groups'),
]
ELG_APPLIES = {('MEC-0216', 'supplier'): 'no', ('MEC-0216', 'generation'): 'no'}

ROLES = [
    ('MEC-0215', 'ORG-0008', 'operator', '', '', 'SRC-1554', 'Ofgem assesses each claim, consults and gives consent under licence condition 9, and administers true-up agreements and repayment directions.'),
    ('MEC-0216', 'ORG-0008', 'operator', '', '', 'SRC-1559', 'Ofgem calculates the fee, sends invoices and credit notes and keeps the principles under review.'),
    ('MEC-0217', 'ORG-0141', 'operator', '2026-11-02', '', 'SRC-1567', 'Licensee delivering the authorised business and issuing charging statements from the transfer date.'),
    ('MEC-0217', 'ORG-0140', 'operator', '', '2026-11-01', 'SRC-1567', 'Licensee until the transfer date of 2 November 2026; issued the charging statement for RY2025/26 and the March 2026 notice for RY2026/27.'),
    ('MEC-0217', 'ORG-0008', 'regulator', '', '', 'SRC-1567', 'Sets DCC Required Revenue and approves the form of each Charging Statement.'),
]

MIL = [
    ('MEC-0215', 'announced', '2021-12-01', 'day', 'actual', 'SRC-1554', 'Ofgem published its decision to introduce a temporary multi-claim LRSP process (date from the consent recitals).'),
    ('MEC-0215', 'announced', '2022-09-15', 'day', 'actual', 'SRC-1551', 'Ofgem decision on the true-up process for LRSP claims (a later Ofgem notice dates this policy 21 September 2022).'),
    ('MEC-0215', 'announced', '2023-08-24', 'day', 'actual', 'SRC-1552', 'Ofgem decided to keep the temporary multi-claim process until at least after winter 2023/24 and to require an internal audit with claims.'),
    ('MEC-0215', 'announced', '2025-08-05', 'day', 'actual', 'SRC-1550', 'Ofgem published its decision to implement the SoLR Levy Offset (the decision stage table says 4 August 2025).'),
    ('MEC-0215', 'launched', '2025-10-01', 'day', 'actual', 'SRC-1550', 'SoLR Levy Offset licence changes take effect; the multi-claim process is also formalised in the supply licence from this date (SRC-1556).'),
    ('MEC-0216', 'announced', '2024-05-07', 'day', 'actual', 'SRC-1559', 'Current licence fee cost recovery principles published; they apply from financial year 2024-25.'),
    ('MEC-0217', 'launched', '2013-09-22', 'day', 'actual', 'SRC-1567', 'Smart Meter Communication Licence granted to Smart DCC Ltd by the Secretary of State; the charges began later.'),
    ('MEC-0217', 'announced', '2026-04-14', 'day', 'actual', 'SRC-1567', 'Ofgem granted the new Smart Meter Communication Licence to DCC 2 Ltd.'),
    ('MEC-0217', 'results_published', '2026-09-25', 'day', 'actual', 'SRC-1567', 'Ofgem determined DCC Required Revenue of GBP 1,163.035m for 2 November 2026 to 31 March 2028.'),
    ('MEC-0217', 'operator_changed', '2026-11-02', 'day', 'actual', 'SRC-1567', 'Transfer of the authorised business from Smart DCC Ltd to DCC 2 Ltd; charges unchanged by the transfer (SRC-1563).'),
]

PAR = []


def par(m, p, q, v, u, vf, vt, st, s, n=''):
    PAR.append((m, p, q, v, u, vf, vt, st, s, n))


par('MEC-0215', 'total_cost', 'cost of SoLR claims for the 30 suppliers that failed in 2021-22 (domestic customers; excludes Bulb special administration)', '2.3', 'gbp_billion', '', '', 'draft', 'SRC-1550', 'Ofgem says the total is not final as claims and returns are still being processed.')
par('MEC-0215', 'consented_claim', 'British Gas (Rebel Energy) initial claim, electricity, from distributors', '3859309.11', 'gbp', '2026-10-23', '', 'final', 'SRC-1554', 'Up to this amount; reduced by 55% of liquidation recoveries. Date is the effective date of the consent.')
par('MEC-0215', 'consented_claim', 'British Gas (Rebel Energy) initial claim, gas, from gas transporters', '3157616.54', 'gbp', '2026-10-23', '', 'final', 'SRC-1555', 'Gas side of the same claim: with electricity it totals GBP 7,016,925.65 (credit balances 6,283,539.65; other costs 733,386.00; SRC-1553).')
par('MEC-0215', 'consented_claim', 'EDF (Utility Point) final claim, electricity, from distributors', '4470.43', 'gbp', '2026-09-18', '', 'final', 'SRC-1556', 'Valid final levy claim; the overall true-up position is an excess repayable by EDF.')
par('MEC-0215', 'recovery_return_share', 'share of liquidation recoveries that reduces a consented claim and is repaid to distributors with interest', '55', 'percent', '', '', 'final', 'SRC-1554', 'Condition in the British Gas (Rebel) and EDF (Utility Point) consents; the sources read do not explain how the share was set.')
par('MEC-0215', 'repayment_amount', 'Octopus (GoTo Energy) creditor dividend to be repaid to network operators, plus interest', '15720.93', 'gbp', '2026-09-18', '', 'final', 'SRC-1558', 'Final Repayment Direction; repayments start April 2027. Gas and electricity networks both receive a share.')
par('MEC-0216', 'total_revenue', 'licence fee income', '138.441', 'gbp_million', '2024-04-01', '2025-03-31', 'final', 'SRC-1560', 'Note 4 of the accounts; the report text rounds it to GBP 138.4m.')
par('MEC-0216', 'total_revenue', 'licence fee income', '154.444', 'gbp_million', '2025-04-01', '2026-03-31', 'final', 'SRC-1560', 'Note 4 of the accounts; the report text rounds it to GBP 154.4m.')
par('MEC-0216', 'licence_fee_surplus', 'over-recovery of the licence fee to be returned to the sector', '3.3', 'gbp_million', '2024-04-01', '2025-03-31', 'final', 'SRC-1560', 'Stated for 2024-25 in the comparison with 2025-26.')
par('MEC-0216', 'licence_fee_surplus', 'over-recovery of the licence fee to be returned to the sector', '2.7', 'gbp_million', '2025-04-01', '2026-03-31', 'final', 'SRC-1560', 'Deferred licence fees, note 11.')
par('MEC-0216', 'budget', 'Ofgem resource Departmental Expenditure Limit, excluding depreciation', '177.2', 'gbp_million', '2026-04-01', '2027-03-31', 'final', 'SRC-1561', 'Whole-of-Ofgem resource limit, not the licence fee alone (scheme income is separate); the licence fee total for 2026-27 was not found.')
par('MEC-0216', 'budget', 'Ofgem capital Departmental Expenditure Limit', '16.6', 'gbp_million', '2026-04-01', '2027-03-31', 'final', 'SRC-1561', 'As above.')
par('MEC-0216', 'minimum_charge', 'minimum licence fee per licensee per year', '500', 'gbp', '2024-04-01', '', 'final', 'SRC-1559', 'Principles apply from 2024-25 until changed; minimum-fee payers are billed in tranche 1 only.')

CG = [('g1', 'import suppliers'), ('g2', 'export suppliers'), ('g4', 'electricity distributors')]
FIXED = {  # valid_from, valid_to, status, source, fixed, CH, AltHAN, total
    'RY2025/26': ('2025-04-01', '2026-03-31', 'final', 'SRC-1562', dict(g1='0.936', g2='0.154', g3='0.706', g4='0.104', g5='0.000'), dict(g1='0.806', g2='0.140', g3='0.605'), dict(g1='0.031', g3='0.031'), '606.0'),
    'RY2026/27': ('2026-04-01', '2027-03-31', 'final', 'SRC-1563', dict(g1='1.006', g2='0.164', g3='0.760', g4='0.122', g5='0.000'), dict(g1='0.578', g2='0.100', g3='0.433'), dict(g1='0.033', g3='0.033'), '645.4'),
    'RY2027/28': ('2027-04-01', '2028-03-31', 'draft', 'SRC-1564', dict(g1='0.921', g2='0.003', g3='0.575', g4='0.405', g5='0.000'), dict(g1='0.552', g2='0.002', g3='0.344'), dict(g1='0.044', g3='0.044'), '665.0'),
}
NOTE_Y = {'RY2025/26': 'Charging Statement Issue 1.0 (March 2025); in-year amendments not checked.',
          'RY2026/27': 'Charging Statement RY2026/27 (charges published March 2026, text updated November 2026).',
          'RY2027/28': 'Indicative Charging Statement Issue 3.0 (November 2026); indicative and may change.'}
for y, (vf, vt, st, s, fx, ch, ah, tot) in FIXED.items():
    for g, nm in CG:
        par('MEC-0217', 'fixed_charge', 'Fixed Charge %s (%s), %s, per MSMS per month excl VAT' % (g, nm, y), fx[g], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y] + ' Domestic and non-domestic are equal.')
for y, (vf, vt, st, s, fx, ch, ah, tot) in FIXED.items():
    for g, nm in CG[:2]:
        par('MEC-0217', 'ch_fixed_charge', 'CH Fixed Charge %s (%s), %s, per ESMS per month excl VAT' % (g, nm, y), ch[g], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y])
for y, (vf, vt, st, s, fx, ch, ah, tot) in FIXED.items():
    par('MEC-0217', 'alt_han_fixed_charge', 'Alt HAN Fixed Charge g1 (import suppliers), %s, per MSMS per month excl VAT' % y, ah['g1'], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y] + ' The same value applies to gas suppliers (g3).')
for y, (vf, vt, st, s, fx, ch, ah, tot) in FIXED.items():
    par('MEC-0217', 'total_cost_estimate', 'total DCC cost estimate for %s (excluding VAT, Communications Hub device revenue and correction factor, including disallowed cost)' % y, tot, 'gbp_million', vf, vt, st, s, NOTE_Y[y])
par('MEC-0217', 'required_revenue', 'DCC Required Revenue, first ex ante period, 2 November 2026 to 31 March 2027 (five months)', '334.888', 'gbp_million', '2026-11-02', '2027-03-31', 'final', 'SRC-1567', 'Ofgem determination of 25 September 2026.')
par('MEC-0217', 'required_revenue', 'DCC Required Revenue, regulatory year 2027/28', '828.147', 'gbp_million', '2027-04-01', '2028-03-31', 'final', 'SRC-1567', 'External GBP 660.223m, internal GBP 118.278m, pass-through GBP 49.646m.')
par('MEC-0217', 'required_revenue', 'DCC Required Revenue, first ex ante period total, 2 November 2026 to 31 March 2028', '1163.035', 'gbp_million', '2026-11-02', '2028-03-31', 'final', 'SRC-1567', 'DCC asked for GBP 1,161.5m, then GBP 1,189.5m; Ofgem consulted on GBP 1,091.4m.')

# optional: gas charging groups
GASPAR = []
for y, (vf, vt, st, s, fx, ch, ah, tot) in FIXED.items():
    GASPAR.append(('MEC-0217', 'fixed_charge', 'Fixed Charge g3 (gas suppliers), %s, per MSMS per month excl VAT' % y, fx['g3'], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y]))
    GASPAR.append(('MEC-0217', 'fixed_charge', 'Fixed Charge g5 (gas transporters), %s, per MSMS per month excl VAT' % y, fx['g5'], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y]))
    GASPAR.append(('MEC-0217', 'ch_fixed_charge', 'CH Fixed Charge g3 (gas suppliers), %s, per ESMS per month excl VAT' % y, ch['g3'], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y]))
    GASPAR.append(('MEC-0217', 'alt_han_fixed_charge', 'Alt HAN Fixed Charge g3 (gas suppliers), %s, per MSMS per month excl VAT' % y, ah['g3'], 'gbp_per_item_month', vf, vt, st, s, NOTE_Y[y]))

LKP = [
    ('consented_claim', 'Consented claim', 'The amount Ofgem consents a Supplier of Last Resort to claim as a Last Resort Supply Payment for one failed supplier and one fuel (an upper limit, "up to").', 'SRC-1554'),
    ('recovery_return_share', 'Recovery return share', "The share of any money the Supplier of Last Resort later recovers from the failed supplier's liquidation that reduces its consented claim and is repaid, with interest, to the networks.", 'SRC-1554'),
    ('repayment_amount', 'Repayment amount', 'A sum a supplier must repay to network operators under an Ofgem repayment direction after recovering money already funded through the levy.', 'SRC-1558'),
    ('licence_fee_surplus', 'Licence fee surplus', "The amount by which the licence fee collected from the sector exceeded Ofgem's costs for a year and is returned to licensees.", 'SRC-1560'),
    ('minimum_charge', 'Minimum charge', 'The least amount a charged party pays in a year, however small its share of the cost.', 'SRC-1559'),
    ('fixed_charge', 'Fixed Charge (DCC)', 'The monthly Fixed Charge in the DCC Charging Statement per Mandated Smart Metering System for one charging group, excluding VAT (unit gbp_per_item_month; the qualifier names the group).', 'SRC-1563'),
    ('ch_fixed_charge', 'CH Fixed Charge (DCC)', 'The monthly Communications Hub Fixed Charge in the DCC Charging Statement per Enrolled Smart Metering System for one charging group, excluding VAT.', 'SRC-1563'),
    ('alt_han_fixed_charge', 'Alt HAN Fixed Charge (DCC)', 'The monthly Alternative Home Area Network Fixed Charge in the DCC Charging Statement per smart metering system for one charging group, excluding VAT.', 'SRC-1563'),
    ('required_revenue', 'Required Revenue', 'The total forecast cost of DCC that Ofgem determines under the licence for a price control period, which DCC may recover through Service Charges.', 'SRC-1567'),
    ('total_cost_estimate', 'Total cost estimate', "The total DCC cost estimate shown in a Charging Statement for a regulatory year, as defined in that statement's footnote (excludes hub device revenue and correction factor).", 'SRC-1563'),
]
LKC = [
    ('supplier_failure_cost_recovery', 'Supplier failure cost recovery', "Recovery of the costs of a supplier failure (a Supplier of Last Resort's unrecoverable costs) from networks, then consumers, or from the failed supplier's insolvency.", 'SRC-1550'),
    ('regulatory_cost_recovery', 'Regulatory cost recovery', 'Recovery of the running costs of the energy regulator from licensees, passed on to consumers.', 'SRC-1559'),
    ('smart_metering_cost_recovery', 'Smart metering cost recovery', 'Recovery of the cost of the smart metering communications network from suppliers and network operators under the Smart Energy Code.', 'SRC-1568'),
]
LKM = [('operator_changed', 'Operator changed', 'The licensed or contracted body that runs or administers a mechanism changes to a different body.', 'SRC-1567')]
LKPT = [('network_licensee', 'Network licensee', 'A licensed owner or operator of a network or of the system: electricity distributor, electricity transmission or system operator licensee, or gas transporter. Used where a charge is paid by network businesses rather than suppliers.', 'SRC-1559')]
LKIC = [('sec', 'Smart Energy Code', 'The industry code that governs smart metering communications in Great Britain; Section K sets the DCC Charging Methodology and Section J the Charging Statements.', 'SRC-1568')]
LKOT = [('smart_metering_licensee', 'Smart metering communications licensee', 'The company that holds the Smart Meter Communication Licence from Ofgem and provides the smart metering data and communications service (the Data Communications Company).', 'SRC-1567')]

# ---------------- citations
cit = []
cn = [14500]


def C(table, key, field, s, loc, sup, conf, note):
    cit.append(dict(citation_id='CIT-%06d' % cn[0], table_name=table, record_key=key, field_name=field, source_id=s,
                    locator=loc, support=sup, confidence=conf, quote_or_note=note))
    cn[0] += 1


MS = {'MEC-0215': ('SRC-1550', 'foreword and chapter 1'), 'MEC-0216': ('SRC-1559', 'paras 1.1 to 2.4'), 'MEC-0217': ('SRC-1568', 'page text')}
NOTE_SRC = {'MEC-0215': ['SRC-1550', 'SRC-1554'], 'MEC-0216': ['SRC-1559'], 'MEC-0217': ['SRC-1563', 'SRC-1567']}
for m, (s, loc) in MS.items():
    C('mechanism', m, 'name', s, 'title / heading', 'supports', 'medium', 'Name composed from the term the source uses.')
    C('mechanism', m, 'status', s, loc, 'supports', 'high', 'In operation on the accessed date (latest decision or statement is 2026).')
    C('mechanism', m, 'status_as_of', s, loc, 'supports', 'high', 'Status read from the source on the accessed date.')
    C('mechanism', m, 'mechanism_class', s, '', 'supports', 'medium', 'Judgement from the lookup definition (policy_levy: charge fixed by licence condition; system_charge: central-service cost recovery under an industry code).')
    C('mechanism', m, 'category', s, '', 'supports', 'medium', 'Category chosen from the purpose the source gives; new category code added.')
    C('mechanism', m, 'jurisdiction', s, '', 'supports', 'medium', 'Great Britain licensees and consumers (Ofgem regulates GB).')
    C('mechanism', m, 'direction', 'SRC-0042', '', 'supports', 'high', 'not_applicable: a charge has no delivery direction (project convention).')
    C('mechanism', m, 'commodity', 'SRC-0042', '', 'supports', 'high', 'not_applicable: a charge trades no commodity (project convention).')
    for ns in NOTE_SRC[m]:
        C('mechanism', m, 'notes', ns, 'see source', 'supports', 'high', 'Facts in the notes are stated by this source.')
    C('description', m, 'summary_paragraph', s, 'whole source', 'supports', 'high', 'Summary restates the facts of this source in own words.')
for m, ss in {'MEC-0215': ['SRC-1551', 'SRC-1552', 'SRC-1553', 'SRC-1554'], 'MEC-0216': ['SRC-1560', 'SRC-1561'], 'MEC-0217': ['SRC-1562', 'SRC-1563', 'SRC-1566', 'SRC-1567']}.items():
    for s in ss:
        C('description', m, 'summary_paragraph', s, 'see source', 'supports', 'high', 'Further facts in the summary come from this source.')

CHG_SRC = {'MEC-0215': ('SRC-1550', 'SRC-1554'), 'MEC-0216': ('SRC-1559', 'SRC-1559'), 'MEC-0217': ('SRC-1563', 'SRC-1566')}
ch_rows = []
for m in sorted(CH):
    r = dict(CH[m]); r['mechanism_id'] = m; r['record_status'] = 'proposed'; ch_rows.append(r)
    s1, s2 = CHG_SRC[m]
    for f, v in CH[m].items():
        if not v:
            continue
        s = s1 if f in ('legal_basis', 'governing_code') else s2
        C('charge_info', m, f, s, 'see source', 'supports',
          'medium' if f in ('locational', 'single_published_rate', 'governing_code', 'tariff_period', 'charging_unit') else 'high',
          'Stated by, or read directly from, the source for this field.')
C('charge_info', 'MEC-0215', 'exemptions_summary', 'SRC-1556', 'recital O', 'supports', 'high', 'Independent distribution network operators are excluded from relevant distributors.')
C('charge_info', 'MEC-0215', 'charging_basis', 'SRC-1553', 'decision section', 'supports', 'high', 'Claim of up to a stated sum from relevant distributors and gas transporters, allocated by premises (Schedule 1).')
C('charge_info', 'MEC-0217', 'legal_basis', 'SRC-1565', 'notice paragraph', 'supports', 'high', 'Notice under licence condition 19.9(a) of the first licence and SEC J4.2.')

elg_rows = []
for i, (m, pt, cond, s, loc) in enumerate(ELG):
    eid = 'ELG-%06d' % (1180 + i)
    neg = (m, pt) in ELG_APPLIES
    elg_rows.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=pt, participation_role='charged_party', applies=ELG_APPLIES.get((m, pt), 'yes'), conditions=cond, record_status='proposed'))
    C('eligibility', eid, 'applies', s, loc, 'supports', 'medium' if neg else 'high',
      'Read as the negative of the source statement that costs are recovered only from network businesses.' if neg else 'Charged party as stated by the source.')

mor_rows = []
for i, (m, o, role, vf, vt, s, n) in enumerate(ROLES):
    rid = 'MOR-%06d' % (1350 + i)
    mor_rows.append(dict(role_id=rid, mechanism_id=m, org_id=o, role=role, valid_from=vf, valid_to=vt, source_id=s, notes=n, record_status='proposed'))
    C('mechanism_org_role', rid, 'role', s, 'see source', 'supports', 'high', n)

mil_rows = []
for i, (m, t, d, p, st, s, n) in enumerate(MIL):
    mid = 'MIL-%06d' % (580 + i)
    mil_rows.append(dict(milestone_id=mid, mechanism_id=m, milestone_type=t, milestone_date=d, date_precision=p, date_status=st, source_id=s, notes=n, record_status='proposed'))
    C('milestone', mid, '*', s, 'see source', 'supports', 'high', n)

for o in ORGS:
    C('organisations', o['org_id'], 'org_type', o['source_id'], 'introduction', 'supports', 'medium' if o['org_id'] == 'ORG-0142' else 'high', 'Role of the body as described in the Ofgem determination.')
    C('organisations', o['org_id'], 'name', o['source_id'], 'introduction', 'supports', 'high', 'Name as given by the source.')


def pardraft(plist, start):
    rows = []
    for i, (m, p, q, v, u, vf, vt, st, s, n) in enumerate(plist):
        pid = 'PAR-%06d' % (start + i)
        rows.append(dict(parameter_value_id=pid, mechanism_id=m, parameter=p, qualifier=q, value=v, unit=u, valid_from=vf, valid_to=vt,
                         value_status=st, source_id=s, notes=n, record_status='proposed'))
    return rows


par_rows = pardraft(PAR, 1650)
for r in par_rows:
    C('parameter_values', r['parameter_value_id'], 'value', r['source_id'], 'see source', 'supports', 'high' if r['value_status'] == 'final' else 'medium', 'Value as stated by the source for this scope and period.')
    if r['parameter'] == 'recovery_return_share':
        C('parameter_values', r['parameter_value_id'], 'value', 'SRC-1556', 'recital N', 'supports', 'high', 'EDF Utility Point consent carries the same 55% condition.')
    if r['parameter'] == 'consented_claim' and 'British Gas' in r['qualifier']:
        C('parameter_values', r['parameter_value_id'], 'value', 'SRC-1553', 'decision', 'supports', 'medium', 'Decision letter gives the combined GBP 7,016,925.65 consent; the fuel split is from the consent letters.')
    if r['parameter'] == 'total_cost_estimate' and '2026/27' in r['qualifier']:
        C('parameter_values', r['parameter_value_id'], 'value', 'SRC-1565', 'page 2', 'supports', 'high', 'March 2026 notice gives the same GBP 645.4m.')
for s in SRC:
    ofg = s['publisher'] == 'ORG-0008'
    C('sources', s['source_id'], 'reuse_terms', s['source_id'], 'publisher terms recorded for this publisher (R-019)' if ofg else 'no reuse statement found', 'supports', 'medium',
      'Wording follows the terms already recorded for Ofgem.' if ofg else 'No licence found on the pages read; recorded as unlicensed (R-217).')
cit_main = list(cit)

# optional folders
cit = []
gp = pardraft(GASPAR, 1687)
for r in gp:
    C('parameter_values', r['parameter_value_id'], 'value', r['source_id'], 'see source', 'supports', 'high' if r['value_status'] == 'final' else 'medium', 'Gas charging group value as stated by the source.')
cit_gas = cit
cit = []
C('mechanism_relationship', 'REL-0500', '*', 'SRC-1550', 'para 1.7', 'supports', 'medium', 'The source says SoLR levy costs paid first by the networks are recovered through increases in network charges; naming DUoS (MEC-0124) as that charge for the electricity side is an inference.')
cit_rel = cit
rel = [dict(relationship_id='REL-0500', from_mechanism_id='MEC-0215', to_mechanism_id='MEC-0124', relationship_type='funded_by', source_id='SRC-1550',
            notes='Distributors pay consented claims first and recover the cost through adjustments to network charges (para 1.7); the electricity pass-through item is in the distribution special licence (SC 6.1).', record_status='proposed')]


def lk(rows):
    return [dict(code=a, label=b, definition=c, source_id=d) for a, b, c, d in rows]


out = os.path.join(HERE, 'approved')
if os.path.isdir(out):
    shutil.rmtree(out)


def w(n, rows, d=out):
    write(os.path.join(d, n + '.csv'), header(n), rows)


w('SOURCES', SRC); w('ORGANISATIONS', ORGS); w('MECHANISM', [M[k] for k in sorted(M)])
w('DESCRIPTION', [dict(mechanism_id=m, summary_paragraph=DESC[m], record_status='proposed') for m in sorted(DESC)])
w('CHARGE_INFO', ch_rows); w('ELIGIBILITY', elg_rows); w('MECHANISM_ORG_ROLE', mor_rows)
w('MILESTONE', mil_rows); w('PARAMETER_VALUES', par_rows)
w('LK_PARAMETER', lk(LKP)); w('LK_CATEGORY', lk(LKC)); w('LK_MILESTONE_TYPE', lk(LKM)); w('LK_PARTICIPANT_TYPE', lk(LKPT))
w('LK_INDUSTRY_CODE', lk(LKIC)); w('LK_ORG_TYPE', lk(LKOT)); w('CITATIONS', cit_main)

d = os.path.join(HERE, 'optional', 'dcc_gas_groups')
if os.path.isdir(d):
    shutil.rmtree(d)
w('PARAMETER_VALUES', gp, d); w('CITATIONS', cit_gas, d)
d = os.path.join(HERE, 'optional', 'solr_levy_duos_link')
if os.path.isdir(d):
    shutil.rmtree(d)
w('MECHANISM_RELATIONSHIP', rel, d); w('CITATIONS', cit_rel, d)
for n in os.listdir(out):
    shutil.copy(os.path.join(out, n), os.path.join(HERE, n))
print('citations', len(cit_main), 'next', cn[0], 'par', len(par_rows), 'opt gas', len(gp))
