"""Build the R-053 drafts: five policy-cost mechanisms (ECO4, GBIS, Warm Home Discount, Electricity Generator Levy,
VAT on electricity). Writes research/drafts/R-053/ (main, approved/, optional/). Reads CSV/ only.
Run: python -I research/drafts/R-053/build_r053.py"""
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
OGL_OFGEM = 'Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright).'
OGL_LEG = 'legislation.gov.uk says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown and database right); https://www.legislation.gov.uk/help'

# ---------------- sources
SRC = []


def src(sid, title, pub, url, dt, ver, notes, terms):
    SRC.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=dt,
                    version_or_date=ver, accessed_date=ACC, archive_url='', notes=notes, reuse_terms=terms))


G = 'https://www.gov.uk/'
O = 'https://www.ofgem.gov.uk/'
src('SRC-1400', 'Energy Company Obligation (ECO) (Ofgem scheme page)', 'ORG-0008', O + 'environmental-and-social-schemes/energy-company-obligation-eco', 'webpage', '', 'Page read. ECO4 covers measures installed from 1 April 2022 and now runs to 31 December 2026 after a nine-month extension. The ECO4 Order (SI 2022/875) came into force in July 2022. Ofgem administers on behalf of DESNZ, which sets policy and legislation. The Home Heating Cost Reduction Obligation falls on medium and large suppliers.', OGL_OFGEM)
src('SRC-1401', 'Great British Insulation Scheme (Ofgem scheme page)', 'ORG-0008', O + 'environmental-and-social-schemes/great-british-Insulation-scheme', 'webpage', '', 'Page read. GBIS began in April 2023 and ended on 31 March 2026; closed to new installations. Obligation on medium and large energy companies; Ofgem administers for DESNZ, which sets policy and legislation. No legislation named on the page.', OGL_OFGEM)
src('SRC-1402', 'Extending the ECO4 end date: government response (DESNZ, updated 23 January 2026)', 'ORG-0007', G + 'government/consultations/extending-the-eco4-end-date/outcome/extending-the-eco4-end-date-government-response-html', 'decision', '2026-01-23', 'HTML page read. ECO4 extended by nine months to 31 December 2026; GBIS ends as planned on 31 March 2026; no successor supplier obligation to ECO4 (Budget November 2025); GBP 1.5bn extra grant funding for low-income households sits outside any obligation.', OGL_GOV)
src('SRC-1403', 'Consultation on extending the ECO4 end date (DESNZ, August 2025)', 'ORG-0007', 'https://assets.publishing.service.gov.uk/media/68b00eb53a052c9c504c8efc/extending-ECO4-consultation-document.pdf', 'consultation', '2025-08', 'PDF read by text extraction. ECO4 end date was 31 March 2026 before the extension; the GBIS target date stays 31 March 2026; mid-scheme changes let suppliers meet up to 75% of their GBIS target through ECO4 delivery.', OGL_GOV)
src('SRC-1404', 'The Electricity and Gas (Energy Company Obligation) Order 2022, article 4 (SI 2022/875)', 'ORG-0042', 'https://www.legislation.gov.uk/uksi/2022/875/article/4', 'statute', '2022-07-27 (in force)', 'Article 4 read: a licence-holder (with its group) is a participant if it supplies at least 300 GWh of electricity or 700 GWh of gas in the qualification year and supplies at least 150,000 domestic customers at the end of that year; commencement note gives 27 July 2022. The Order contents page shows no GBIS mention.', OGL_LEG)
src('SRC-1405', 'Warm Home Discount (Ofgem scheme page)', 'ORG-0008', O + 'environmental-and-social-schemes/warm-home-discount-whd', 'webpage', '', 'Page read. Rebate primarily GBP 150; funded by a levy on all domestic gas and electricity customers; England and Wales and Scotland run as two schemes since 2022; runs to 31 March 2031; suppliers with more than 1,000 customers obligated; scheme year 16 starts 1 April 2026 (England and Wales) and 1 May 2026 (Scotland).', OGL_OFGEM)
src('SRC-1406', 'WHD Guidance: England and Wales, version 3.0 (Ofgem OFG1164, 10 June 2026)', 'ORG-0008', O + 'sites/default/files/2026-06/whd_guidance_england_and_wales_V3_20260608095654.pdf', 'other', '2026-06-10 (v3.0)', 'PDF read by text extraction. Supplier obligation threshold 1,000 or more GB domestic customers at 31 December for scheme years 16 to 20 (to 31 March 2031); Core Group rebate GBP 150; non-core spending targets GBP 78m, 80m, 81m, 83m, 84m for SY16 to SY20; core spending estimate GBP 806m for SY16; caps on boiler replacements (8m), debt write-off (6m) and financial assistance (5m minimum, 10m cap); obligation placed on suppliers under Electricity Act 1989 s25(8) and Sched 6A; DESNZ keeps overall responsibility. Reconciliation rules for SY16-20 were not yet published.', OGL_OFGEM)
src('SRC-1407', 'Warm Home Discount (England and Wales) Regulations 2026 (SI 2026/389), contents', 'ORG-0042', 'https://www.legislation.gov.uk/uksi/2026/389/contents', 'statute', '2026 (original as made)', 'Contents page only: parts on the core spending obligation (rebates, reg 11), non-core spending, Authority functions and scheme years 16 to 20. Text not read; made and in-force dates not shown.', OGL_LEG)
src('SRC-1408', 'Continuing the Warm Home Discount scheme: government response (DESNZ, updated 30 January 2026)', 'ORG-0007', G + 'government/consultations/continuing-the-warm-home-discount-scheme/outcome/continuing-the-warm-home-discount-scheme-government-response-accessible-webpage', 'decision', '2026-01-30', 'First 100,000 characters read. New five-year scheme period 2026/27 to 2030/31 after the 2022 Regulations end on 31 March 2026; GBP 150 rebate; funded through a levy on domestic gas and electricity customers in retail prices, with reconciliation against spend.', OGL_GOV)
src('SRC-1409', 'Warm Home Discount: eligibility statement, England and Wales, 2026 to 2027 (DESNZ, 7 August 2026)', 'ORG-0007', G + 'government/publications/warm-home-discount-eligibility-statement-england-and-wales-2026-to-2027-scheme-year/warm-home-discount-eligibility-statement-england-and-wales-2026-to-2027', 'other', '2026-08-07', 'Issued under regulation 10 of the 2026 Regulations. Core group merged (benefit-based); qualifying date 23 August 2026. Park Homes scheme run by Charis Grants.', OGL_GOV)
src('SRC-1410', 'Households to receive GBP 150 Warm Home Discount confirmation letter (DESNZ news, 22 October 2026)', 'ORG-0007', G + 'government/news/households-to-receive-150-warm-home-discount-confirmation-letter', 'webpage', '2026-10-22', 'About 6 million households across Britain to get GBP 150 off bills this winter; scheme continues through 2030/31.', OGL_GOV)
src('SRC-1411', 'EGL01100 - Introduction: background (HMRC Electricity Generator Levy manual)', 'ORG-0038', 'https://gov.uk/hmrc-internal-manuals/electricity-generator-levy-manual/egl01100', 'webpage', '', 'Levy is a temporary charge on exceptional receipts of UK generators, Finance (No. 2) Act 2023 Part 5; 45% for electricity generated before 1 July 2026 and 55% on or after; applies to generation from 1 January 2023 to 31 March 2028; new investment exemption for projects with no substantive decision to proceed at 22 November 2023.', OGL_GOV)
src('SRC-1412', 'EGL20500 - How liability is computed: computation overview (HMRC Electricity Generator Levy manual)', 'ORG-0038', 'https://gov.uk/hmrc-internal-manuals/electricity-generator-levy-manual/egl20500', 'webpage', '', 'Six-step computation: attributed receipts less receipts at the benchmark price, less allowable exceptional costs, less a GBP 10m annual revenue allowance, then the rate. Benchmark initially GBP 75/MWh, indexed to CPI.', OGL_GOV)
src('SRC-1413', 'EGL21000 - How liability is computed: the benchmark amount (HMRC Electricity Generator Levy manual)', 'ORG-0038', 'https://gov.uk/hmrc-internal-manuals/electricity-generator-levy-manual/egl21000', 'webpage', '', 'Benchmark amount table: GBP 75.00 (2023/24), 77.94 (2024/25), 79.95 (2025/26), 82.61 (2026/27); set at 75 from 1 January 2023 and CPI-indexed from 1 April 2024.', OGL_GOV)
src('SRC-1414', 'Amended rate of the Electricity Generator Levy 2026 to 2027 (HMRC policy paper, 17 June 2026)', 'ORG-0038', G + 'government/publications/increase-in-the-rate-of-the-electricity-generator-levy/amended-rate-of-the-electricity-generator-levy-2026-to-2027', 'webpage', '2026-06-17', 'Rate rises from 45% to 55% from 1 July 2026 (Part 5 of the Finance (No. 2) Act 2023, s279(1)); aims given: encourage competitive participation in CfD and raise exceptional revenue for cost-of-living support; levy scheduled to end in 2028 with an extension intended and to be legislated; benchmark GBP 82.61/MWh for 2026/27. Page wording predates Royal Assent.', OGL_GOV)
src('SRC-1415', 'Electricity Generator Levy rate increase from 1 July 2026 (HMRC technical note)', 'ORG-0038', G + 'government/publications/electricity-generator-levy-technical-note--2/electricity-generator-levy-rate-increase-from-1-july-2026', 'webpage', '2026-05', 'Rate 55% from 1 July 2026; periods straddling that date are apportioned by time; HMRC administers (egl@hmrc.gov.uk); refers to a written ministerial statement of 21 April 2026 (HCWS1528).', OGL_GOV)
src('SRC-1416', 'Finance (No. 2) Act 2023, section 279: charge on exceptional generation receipts', 'ORG-0042', 'https://www.legislation.gov.uk/ukpga/2023/30/section/279', 'statute', '2026-07-15 (revised version)', 'Section read: 55% charge (substituted by the Taxation (Energy and Vehicles) Act 2026 s1 for qualifying periods beginning on or after 1 July 2026); levy threshold 50,000 MWh a year (pro-rated); GBP 10 million revenue allowance (pro-rated).', OGL_LEG)
src('SRC-1417', 'VAT on fuel and power (Notice 701/19) (HMRC, updated 28 October 2026)', 'ORG-0038', G + 'guidance/vat-on-fuel-and-power-notice-70119', 'webpage', '2026-10-28', 'Qualifying electricity (domestic or charity non-business use, or up to 33 kWh a day or 1,000 kWh a month at one premises) is reduced-rated; Northern Ireland stays at 5%; GB temporary zero rate from 1 October 2026 to 30 June 2027 (Budget 2026 extended it from 31 March 2027); EV charging points excluded.', OGL_GOV)
src('SRC-1418', 'Temporary zero rate of VAT in Great Britain for domestic electricity (HMRC policy paper, 8 September 2026)', 'ORG-0038', G + 'government/publications/temporary-zero-rate-of-vat-for-domestic-electricity-in-great-britain/temporary-zero-rate-of-vat-in-great-britain-for-domestic-electricity', 'webpage', '2026-09-08', 'Zero rate for qualifying supplies in England, Scotland and Wales for 1 October 2026 to 31 March 2027 (before the later extension); previous rate 5% reduced rate under VAT Act 1994 Schedule 7A; about 100 electricity suppliers apply the rate; announced 21 July 2026.', OGL_GOV)
src('SRC-1419', 'The Value Added Tax (Supplies of Domestic Electricity) Order 2026 (SI 2026/987)', 'ORG-0042', 'https://www.legislation.gov.uk/uksi/2026/987/made', 'statute', '2026-09-07 (made)', 'Made 7 September 2026, in force 1 October 2026; adds Group 24 to Schedule 8 of the VAT Act 1994 (zero rate for electricity for qualifying use in England, Wales and Scotland) for supplies from 1 October 2026 to 31 March 2027 as made. The later extension to 30 June 2027 was not read in an amending instrument.', OGL_LEG)

# ---------------- mechanisms
M = {}


def mech(mid, name, acr, cls, cat, jur, status, asof, notes):
    M[mid] = dict(mechanism_id=mid, name=name, acronym=acr, mechanism_class=cls, category=cat, jurisdiction=jur, status=status,
                  status_as_of=asof, commodity='not_applicable', direction='not_applicable', notes=notes, record_status='proposed')


mech('MEC-0200', 'Energy Company Obligation 4 (ECO4)', 'ECO4', 'policy_levy', 'consumer_support', 'gb', 'live', ACC,
     'Supplier obligation to fund heating and insulation upgrades for low-income and fuel-poor homes; measures from 1 April 2022, extended to 31 December 2026. Its cost left domestic tariffs on 1 April 2026.')
mech('MEC-0201', 'Great British Insulation Scheme (GBIS)', 'GBIS', 'policy_levy', 'consumer_support', 'gb', 'closed', ACC,
     'Supplier obligation to fund insulation measures; ran from April 2023 to 31 March 2026. Suppliers could meet up to 75% of the target through ECO4 delivery.')
mech('MEC-0202', 'Warm Home Discount', 'WHD', 'policy_levy', 'consumer_support', 'gb', 'live', ACC,
     'Obligation on domestic energy suppliers to give GBP 150 bill rebates to a core group of low-income households and to fund industry initiatives; run as separate schemes for England and Wales and for Scotland; scheme years 16 to 20 run to 31 March 2031.')
mech('MEC-0203', 'Electricity Generator Levy', 'EGL', 'tax', 'public_revenue', 'uk', 'live', ACC,
     'Temporary tax on exceptional receipts of UK electricity generators above a benchmark price; applies to generation from 1 January 2023 to 31 March 2028, with an extension intended.')
mech('MEC-0204', 'Value Added Tax on electricity', 'VAT', 'tax', 'public_revenue', 'uk', 'live', ACC,
     'VAT on supplies of electricity: reduced rate for domestic and similar qualifying use, with a temporary zero rate in Great Britain from 1 October 2026 to 30 June 2027. Northern Ireland stays at the reduced rate.')

DESC = {
    'MEC-0200': 'ECO4 requires larger energy suppliers to deliver heating and insulation measures to low-income and fuel-poor households, under the Electricity and Gas (Energy Company Obligation) Order 2022. It covers measures installed from 1 April 2022 and was extended by nine months to 31 December 2026; the government has said no successor supplier obligation will follow. A supplier or group takes part if it supplies at least 150,000 domestic customers and meets an electricity (300 GWh) or gas (700 GWh) supply test. Ofgem administers the scheme for DESNZ. Until 31 March 2026 the cost was recovered through the price cap; from 1 April 2026 the price cap allowance is zero.',
    'MEC-0201': 'GBIS was a supplier obligation to fund insulation measures in Great Britain, run by Ofgem for DESNZ. It started in April 2023 and ended on 31 March 2026, and is now closed to new installations. Its obligation fell on medium and large energy companies, who could meet up to 75% of their GBIS target through ECO4 delivery after the mid-scheme changes. Its cost left consumer bills from 1 April 2026.',
    'MEC-0202': 'The Warm Home Discount obliges domestic energy suppliers with 1,000 or more GB domestic customers to give a GBP 150 rebate to a core group of low-income households, and to spend set amounts on industry initiatives such as debt help and energy-efficiency work. The England and Wales scheme is governed by the Warm Home Discount (England and Wales) Regulations 2026, with a separate Scottish scheme. Scheme years 16 to 20 run to 31 March 2031. The cost is recovered through a levy on domestic gas and electricity customers; DESNZ sets the rules and eligibility and Ofgem administers the industry initiatives. For England and Wales, the non-core spending target is GBP 78 million in 2026/27 rising to GBP 84 million in 2030/31.',
    'MEC-0203': 'The Electricity Generator Levy charges UK generators on exceptional receipts: the receipts from their generation above what a benchmark price would give (GBP 75/MWh from 1 January 2023, indexed to CPI from April 2024, GBP 82.61/MWh for 2026/27), after allowable costs and a GBP 10 million annual allowance. Undertakings generating less than 50,000 MWh a year are outside it, as are some projects that had not reached a substantive decision to proceed by 22 November 2023. The rate was 45% and became 55% for electricity generated from 1 July 2026. It is set in Part 5 of the Finance (No. 2) Act 2023 and administered by HMRC. It applies to generation to 31 March 2028; the government intends to extend it.',
    'MEC-0204': 'VAT on electricity is charged by suppliers and administered by HMRC. Electricity supplied for domestic use, or charity use outside a business, and small supplies up to 33 kWh a day or 1,000 kWh a month at one premises, are normally at the 5% reduced rate. From 1 October 2026 to 30 June 2027 the rate for those supplies in England, Scotland and Wales is 0%; Northern Ireland stays at 5%. The zero rate was first set to end on 31 March 2027 and was extended by three months in Budget 2026. Electricity from publicly accessible or workplace EV charge points is not covered.',
}

CH = {
    'MEC-0200': dict(legal_basis='Electricity and Gas (Energy Company Obligation) Order 2022 (SI 2022/875)', governing_code='none',
                     charging_basis='Obligation on participating suppliers to deliver heating and insulation measures to a home-heating cost reduction target; cost recovered through domestic tariffs until 31 March 2026',
                     single_published_rate='no', locational='no',
                     exemptions_summary='Suppliers (with their group) below 150,000 domestic customers, or below the 300 GWh electricity or 700 GWh gas supply test, are not participants',
                     notes='No per-unit rate: the cost sat in the price cap ECO and GBIS allowance, which is zero from 1 April 2026. The ECO4 total obligation and earlier allowance values were not found in the sources read (R-216).'),
    'MEC-0201': dict(governing_code='none',
                     charging_basis='Obligation on medium and large energy companies to deliver insulation measures; cost recovered through domestic tariffs until 31 March 2026',
                     single_published_rate='no', locational='no',
                     notes='Legal basis not named on the Ofgem page and the participant threshold was not found. Measures could be met through ECO4 delivery up to 75% of the target.'),
    'MEC-0202': dict(legal_basis='Warm Home Discount (England and Wales) Regulations 2026 (SI 2026/389); Electricity Act 1989 s25(8) and Schedule 6A (supplier obligation); a separate Scottish scheme',
                     governing_code='none', charging_basis='GBP 150 rebate per core-group household plus non-core industry-initiative spending, shared between suppliers by market share; funded by a levy on domestic customers',
                     charging_unit='gbp_per_household', tariff_period='financial_year', locational='yes',
                     zone_basis='England and Wales scheme and a separate Scotland scheme (Scotland scheme year 16 starts 1 May 2026)', single_published_rate='yes',
                     exemptions_summary='Suppliers with under 1,000 GB domestic customers are not obligated unless a connected supplier takes the group over the threshold; they may join voluntarily for the core group',
                     notes='Reconciliation rules for scheme years 16 to 20 were not yet published at guidance version 3.0. Spending caps for boilers, debt write-off and financial assistance are in an optional folder.'),
    'MEC-0203': dict(legal_basis='Finance (No. 2) Act 2023, Part 5 (charge in section 279)', governing_code='none',
                     charging_basis='Share of exceptional generation receipts: receipts above a benchmark price, less allowable costs and a revenue allowance', charging_unit='percent',
                     locational='no', single_published_rate='yes',
                     exemptions_summary='Generation below the 50,000 MWh yearly threshold; projects with no substantive decision to proceed at 22 November 2023 (new investment exemption)',
                     notes='Qualifying periods that straddle 1 July 2026 are split by time. HMRC administers. The 55% rate comes from the Taxation (Energy and Vehicles) Act 2026.'),
    'MEC-0204': dict(legal_basis='Value Added Tax Act 1994, Schedule 7A (reduced rate) and Schedule 8 Group 24 inserted by the Value Added Tax (Supplies of Domestic Electricity) Order 2026 (SI 2026/987)', governing_code='none',
                     charging_basis='Percentage of the value of electricity supplied for qualifying use (domestic, charity non-business, or small supplies)', charging_unit='percent', locational='yes',
                     zone_basis='Zero rate in England, Scotland and Wales; Northern Ireland stays at the 5% reduced rate', single_published_rate='yes',
                     exemptions_summary='EV charging at publicly accessible or workplace charge points is outside the reduced and zero rates',
                     notes='SI 2026/987 as made ends the zero rate on 31 March 2027; HMRC Notice 701/19 (28 October 2026) says 30 June 2027 after Budget 2026. The amending instrument was not read.'),
}

ELG = [
    ('MEC-0200', 'supplier', 'Suppliers or groups meeting the 150,000 domestic customer and supply tests', 'SRC-1404', 'article 4'),
    ('MEC-0200', 'demand', 'Cost recovered from domestic customers through tariffs until 31 March 2026', 'SRC-0111', 'PDF p.1'),
    ('MEC-0201', 'supplier', 'Medium and large energy companies', 'SRC-1401', 'obligation statement'),
    ('MEC-0201', 'demand', 'Cost recovered from domestic customers through tariffs until 31 March 2026', 'SRC-0111', 'PDF p.1'),
    ('MEC-0202', 'supplier', 'Domestic suppliers with 1,000 or more GB domestic customers (smaller suppliers may join voluntarily)', 'SRC-1406', 'supplier obligation threshold, intro and para 3.1'),
    ('MEC-0202', 'demand', 'Funded through a levy on all domestic gas and electricity customers', 'SRC-1405', 'funding statement'),
    ('MEC-0203', 'generation', 'UK generators with attributed generation above 50,000 MWh a year', 'SRC-1416', 's279(3)-(4)'),
    ('MEC-0204', 'demand', 'Customers pay VAT on electricity; suppliers charge and account for it; reduced and zero rates for qualifying use', 'SRC-1417', 'rates and qualifying use sections'),
]

ROLES = [
    ('MEC-0200', 'ORG-0008', 'operator', 'SRC-1400', 'Ofgem administers ECO4 on behalf of DESNZ.'),
    ('MEC-0200', 'ORG-0007', 'policy_owner', 'SRC-1400', 'DESNZ sets ECO4 policy and legislation.'),
    ('MEC-0201', 'ORG-0008', 'operator', 'SRC-1401', 'Ofgem administers GBIS on behalf of DESNZ.'),
    ('MEC-0201', 'ORG-0007', 'policy_owner', 'SRC-1401', 'DESNZ set GBIS policy and legislation.'),
    ('MEC-0202', 'ORG-0008', 'operator', 'SRC-1405', 'Ofgem administers the industry initiatives and helps suppliers comply.'),
    ('MEC-0202', 'ORG-0007', 'policy_owner', 'SRC-1406', 'DESNZ keeps overall responsibility, publishes eligibility statements and sets the aggregate core spending estimate (guidance para 1.22).'),
    ('MEC-0203', 'ORG-0038', 'operator', 'SRC-1415', 'HMRC administers the levy.'),
    ('MEC-0204', 'ORG-0038', 'operator', 'SRC-1417', 'HMRC publishes the VAT rules and collects the tax; suppliers apply the rate.'),
]

MIL = [
    ('MEC-0200', 'launched', '2022-04-01', 'day', 'actual', 'SRC-1400', 'ECO4 covers measures installed from 1 April 2022 (the Order came into force on 27 July 2022).'),
    ('MEC-0200', 'funding_changed', '2026-04-01', 'day', 'actual', 'SRC-0111', 'Price cap allowance for ECO and GBIS set to zero: the cost of the scheme leaves consumer bills.'),
    ('MEC-0200', 'closed', '2026-12-31', 'day', 'planned', 'SRC-1402', 'End date of ECO4 after the nine-month extension (originally 31 March 2026); no successor supplier obligation.'),
    ('MEC-0201', 'launched', '2023-04-01', 'month', 'actual', 'SRC-1401', 'Scheme began in April 2023.'),
    ('MEC-0201', 'funding_changed', '2026-04-01', 'day', 'actual', 'SRC-0111', 'Price cap allowance for ECO and GBIS set to zero.'),
    ('MEC-0201', 'closed', '2026-03-31', 'day', 'actual', 'SRC-1401', 'GBIS ended on 31 March 2026 and is closed to new installations.'),
    ('MEC-0202', 'launched', '2011-01-01', 'year', 'actual', 'SRC-1405', 'Scheme first introduced in 2011 (year only).'),
    ('MEC-0202', 'closed', '2031-03-31', 'day', 'planned', 'SRC-1406', 'Scheme years 16 to 20 end on 31 March 2031 (end of the current scheme period, not necessarily of the scheme).'),
    ('MEC-0203', 'launched', '2023-01-01', 'day', 'actual', 'SRC-1411', 'The levy applies to generation from 1 January 2023.'),
    ('MEC-0203', 'rate_changed', '2026-07-01', 'day', 'actual', 'SRC-1414', 'Rate rises from 45% to 55% for electricity generated from 1 July 2026 (enacted in the Taxation (Energy and Vehicles) Act 2026).'),
    ('MEC-0203', 'closed', '2028-03-31', 'day', 'planned', 'SRC-1411', 'Generation period ends 31 March 2028; the government intends to extend the levy (SRC-1414), legislation to follow.'),
    ('MEC-0204', 'rate_changed', '2026-10-01', 'day', 'actual', 'SRC-1417', 'Temporary zero rate begins for qualifying electricity in Great Britain.'),
    ('MEC-0204', 'rate_changed', '2027-07-01', 'day', 'planned', 'SRC-1417', 'Zero rate period ends on 30 June 2027; the reduced rate resumes unless extended again.'),
]

REL = [('MEC-0200', 'MEC-0201', 'coupled_with', 'SRC-1403', 'Mid-scheme changes let suppliers meet up to 75% of their GBIS target through ECO4 delivery.')]

PAR = []


def par(m, p, q, v, u, vf, vt, st, s, n=''):
    PAR.append((m, p, q, v, u, vf, vt, st, s, n))


par('MEC-0200', 'customer_threshold', 'participant test: domestic customers at the end of the qualification year', 150000, 'count', '2022-07-27', '', 'final', 'SRC-1404', 'Applies alongside the electricity or gas supply test.')
par('MEC-0200', 'volume_threshold', 'participant test: electricity supplied in the qualification year', 300000, 'mwh', '2022-07-27', '', 'final', 'SRC-1404', '300 GWh. Alternative to the gas test.')
par('MEC-0200', 'volume_threshold', 'participant test: gas supplied in the qualification year', 700000, 'mwh', '2022-07-27', '', 'final', 'SRC-1404', '700 GWh. Alternative to the electricity test.')
par('MEC-0202', 'rebate_amount', 'Core Group rebate, England and Wales', 150, 'gbp_per_household', '2026-04-01', '', 'final', 'SRC-1406', 'Guidance for scheme years 16 to 20; end date not fixed by the guidance.')
par('MEC-0202', 'customer_threshold', 'supplier obligation threshold, GB domestic customers at 31 December', 1000, 'count', '2026-04-01', '2031-03-31', 'final', 'SRC-1406', 'Scheme years 16 to 20.')
for sy, v, a, b in [(16, 78, '2026-04-01', '2027-03-31'), (17, 80, '2027-04-01', '2028-03-31'), (18, 81, '2028-04-01', '2029-03-31'), (19, 83, '2029-04-01', '2030-03-31'), (20, 84, '2030-04-01', '2031-03-31')]:
    par('MEC-0202', 'spending_target', 'aggregate non-core spending target, England and Wales, scheme year %d' % sy, v, 'gbp_million', a, b, 'final', 'SRC-1406', 'Industry initiatives and specified activities.')
par('MEC-0202', 'spending_estimate', 'core group rebate spending estimate, England and Wales, scheme year 16', 806, 'gbp_million', '2026-04-01', '2027-03-31', 'forecast', 'SRC-1406', 'Impact assessment estimate; adjusted after supplier notifications and data matching.')
par('MEC-0203', 'rate', 'exceptional generation receipts, electricity generated before 1 July 2026', 45, 'percent', '2023-01-01', '2026-06-30', 'final', 'SRC-1411', '')
par('MEC-0203', 'rate', 'exceptional generation receipts, electricity generated on or after 1 July 2026', 55, 'percent', '2026-07-01', '', 'final', 'SRC-1416', 'Statute text (s279(1) as amended); the generation period runs to 31 March 2028.')
for v, a, b in [('75.00', '2023-01-01', '2024-03-31'), ('77.94', '2024-04-01', '2025-03-31'), ('79.95', '2025-04-01', '2026-03-31'), ('82.61', '2026-04-01', '2027-03-31')]:
    par('MEC-0203', 'benchmark_price', 'benchmark amount for generation receipts', v, 'gbp_per_mwh', a, b, 'final', 'SRC-1413',
        'CPI-indexed each financial year from 1 April 2024.' if a != '2023-01-01' else 'Set at GBP 75 from commencement on 1 January 2023.')
par('MEC-0203', 'revenue_allowance', 'annual revenue allowance (group-wide)', 10, 'gbp_million', '2023-01-01', '', 'final', 'SRC-1412', 'Pro-rated for periods shorter than a year (s279).')
par('MEC-0203', 'volume_threshold', 'levy threshold: attributed generation per year', 50000, 'mwh', '2023-01-01', '', 'final', 'SRC-1416', 'Pro-rated for shorter periods.')
par('MEC-0204', 'rate', 'electricity for qualifying use, Great Britain, reduced rate', 5, 'percent', '', '2026-09-30', 'final', 'SRC-1418', 'Source gives the rate in force before the zero rate; its start date was not read.')
par('MEC-0204', 'rate', 'electricity for qualifying use, Great Britain, temporary zero rate', 0, 'percent', '2026-10-01', '2027-06-30', 'final', 'SRC-1417', 'SI 2026/987 as made and the HMRC policy paper give 31 March 2027; Notice 701/19 gives 30 June 2027 after Budget 2026.')
par('MEC-0204', 'rate', 'electricity for qualifying use, Northern Ireland, reduced rate', 5, 'percent', '', '', 'final', 'SRC-1417', 'Northern Ireland supplies remain at the reduced rate.')

LKP = [
    ('rebate_amount', 'Rebate amount', 'A fixed bill rebate given to each eligible household under a supplier obligation (Warm Home Discount core group rebate; unit gbp_per_household).', 'SRC-1406'),
    ('spending_target', 'Spending target', 'The amount a scheme requires suppliers in aggregate to spend on a category of activity in a scheme year (Warm Home Discount non-core spending).', 'SRC-1406'),
    ('spending_estimate', 'Spending estimate', 'A forecast of the total spend a scheme will cause in a scheme year, set before the year (Warm Home Discount core group estimate).', 'SRC-1406'),
    ('customer_threshold', 'Customer threshold', 'The number of domestic customers at or above which a supplier takes part in a supplier obligation (ECO4, Warm Home Discount).', 'SRC-1406'),
    ('volume_threshold', 'Volume threshold', 'The yearly volume of energy (MWh) at or above which a party takes part in, or is charged under, a scheme: supply for ECO4, attributed generation for the Electricity Generator Levy.', 'SRC-1416'),
    ('benchmark_price', 'Benchmark price', 'The reference price per MWh above which receipts count as exceptional for the Electricity Generator Levy; indexed to CPI.', 'SRC-1413'),
    ('revenue_allowance', 'Revenue allowance', 'A yearly amount of receipts deducted before a tax rate is applied (Electricity Generator Levy, GBP 10 million).', 'SRC-1412'),
]
LKC = [
    ('consumer_support', 'Consumer support', 'Schemes whose purpose is to cut household energy costs or fund energy-efficiency work for low-income or fuel-poor households, paid for through suppliers.', 'SRC-1405'),
    ('public_revenue', 'Public revenue', 'Taxes whose purpose is to raise or shape government revenue from electricity supply or generation.', 'SRC-1414'),
]
LKM = [
    ('rate_changed', 'Rate changed', 'A change to the headline rate, charge or tax rate of a scheme or tax (the dated values are in PARAMETER_VALUES).', 'SRC-1414'),
    ('funding_changed', 'Funding changed', 'A change to who pays for a scheme or how it is funded, for example costs leaving consumer bills.', 'SRC-0111'),
]

# ---------------- citations
cit = []
cn = [13000]


def C(table, key, field, s, loc, sup, conf, note):
    cit.append(dict(citation_id='CIT-%06d' % cn[0], table_name=table, record_key=key, field_name=field, source_id=s,
                    locator=loc, support=sup, confidence=conf, quote_or_note=note))
    cn[0] += 1


MS = {'MEC-0200': ('SRC-1400', 'ECO4 page, runs to 31 December 2026'), 'MEC-0201': ('SRC-1401', 'status line, ended 31 March 2026'),
      'MEC-0202': ('SRC-1405', 'scheme overview'), 'MEC-0203': ('SRC-1411', 'introduction'), 'MEC-0204': ('SRC-1417', 'rates sections')}
NOTE_SRC = {'MEC-0200': ['SRC-1400', 'SRC-1402', 'SRC-0111'], 'MEC-0201': ['SRC-1401', 'SRC-1403', 'SRC-0111'], 'MEC-0202': ['SRC-1406', 'SRC-1405'],
            'MEC-0203': ['SRC-1411', 'SRC-1414'], 'MEC-0204': ['SRC-1417', 'SRC-1418']}
for m, (s, loc) in MS.items():
    C('mechanism', m, 'name', s, 'page title / heading', 'supports', 'high', 'Scheme or tax name as given by the source.')
    C('mechanism', m, 'status', s, loc, 'supports', 'high', 'Status as read from the source on 2026-12-16.')
    C('mechanism', m, 'status_as_of', s, loc, 'supports', 'high', 'Status read from the source on the accessed date.')
    C('mechanism', m, 'mechanism_class', s, '', 'supports', 'medium',
      'Judgement from the lookup definition: ' + ('a supplier-funded government scheme (policy_levy; ECO and WHD are obligations rather than rates, see proposal question).' if M[m]['mechanism_class'] == 'policy_levy' else 'a tax collected by HMRC.'))
    C('mechanism', m, 'category', s, '', 'supports', 'medium', 'Category from the purpose the source gives.')
    C('mechanism', m, 'jurisdiction', s, '', 'supports', 'medium', 'Coverage as stated by the source (Great Britain or UK).')
    C('mechanism', m, 'direction', 'SRC-0042', '', 'supports', 'high', 'not_applicable: a charge or tax has no delivery direction (project convention).')
    C('mechanism', m, 'commodity', 'SRC-0042', '', 'supports', 'high', 'not_applicable: a charge, levy or tax trades no commodity (project convention).')
    for ns in NOTE_SRC[m]:
        C('mechanism', m, 'notes', ns, 'see source', 'supports', 'high', 'Facts in the notes are stated by this source.')
    C('description', m, 'summary_paragraph', s, 'whole page', 'supports', 'high', 'Summary restates the facts of this source in own words.')
for m, ss in {'MEC-0200': ['SRC-1402', 'SRC-1404', 'SRC-0111'], 'MEC-0201': ['SRC-1403', 'SRC-0111'], 'MEC-0202': ['SRC-1406', 'SRC-1408', 'SRC-1410'],
              'MEC-0203': ['SRC-1412', 'SRC-1413', 'SRC-1416', 'SRC-1414'], 'MEC-0204': ['SRC-1418', 'SRC-1419']}.items():
    for s in ss:
        C('description', m, 'summary_paragraph', s, 'see source', 'supports', 'high', 'Further facts in the summary come from this source.')

CHG_SRC = {'MEC-0200': ('SRC-1404', 'SRC-0111'), 'MEC-0201': ('SRC-1401', 'SRC-0111'), 'MEC-0202': ('SRC-1406', 'SRC-1405'),
           'MEC-0203': ('SRC-1416', 'SRC-1411'), 'MEC-0204': ('SRC-1418', 'SRC-1417')}
ch_rows = []
for m in sorted(CH):
    r = dict(CH[m]); r['mechanism_id'] = m; r['record_status'] = 'proposed'; ch_rows.append(r)
    s1, s2 = CHG_SRC[m]
    for f, v in CH[m].items():
        if not v:
            continue
        s = s1 if f in ('legal_basis', 'governing_code') else s2
        C('charge_info', m, f, s, 'see source', 'supports',
          'medium' if f in ('locational', 'single_published_rate', 'governing_code', 'tariff_period') else 'high',
          'Stated by, or read directly from, the source for this field.')

elg_rows = []
for i, (m, pt, cond, s, loc) in enumerate(ELG):
    eid = 'ELG-%06d' % (1120 + i)
    elg_rows.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=pt, participation_role='charged_party', applies='yes', conditions=cond, record_status='proposed'))
    C('eligibility', eid, 'applies', s, loc, 'supports', 'high' if s != 'SRC-0111' else 'medium', 'Charged party as stated by the source.')

mor_rows = []
for i, (m, o, role, s, n) in enumerate(ROLES):
    rid = 'MOR-%06d' % (1290 + i)
    mor_rows.append(dict(role_id=rid, mechanism_id=m, org_id=o, role=role, source_id=s, notes=n, record_status='proposed'))
    C('mechanism_org_role', rid, 'role', s, 'see source', 'supports', 'high', n)

mil_rows = []
for i, (m, t, d, p, st, s, n) in enumerate(MIL):
    mid = 'MIL-%06d' % (520 + i)
    mil_rows.append(dict(milestone_id=mid, mechanism_id=m, milestone_type=t, milestone_date=d, date_precision=p, date_status=st, source_id=s, notes=n, record_status='proposed'))
    C('milestone', mid, '*', s, 'see source', 'supports', 'high', n)

rel_rows = []
for i, (a, b, t, s, n) in enumerate(REL):
    rid = 'REL-%04d' % (470 + i)
    rel_rows.append(dict(relationship_id=rid, from_mechanism_id=a, to_mechanism_id=b, relationship_type=t, source_id=s, notes=n, record_status='proposed'))
    C('mechanism_relationship', rid, '*', s, 'proposals section', 'supports', 'high', n)


def pardraft(plist, start):
    rows = []
    for i, (m, p, q, v, u, vf, vt, st, s, n) in enumerate(plist):
        pid = 'PAR-%06d' % (start + i)
        rows.append(dict(parameter_value_id=pid, mechanism_id=m, parameter=p, qualifier=q, value=v, unit=u, valid_from=vf, valid_to=vt,
                         value_status=st, source_id=s, notes=n, record_status='proposed'))
    return rows


par_rows = pardraft(PAR, 1500)
for r in par_rows:
    C('parameter_values', r['parameter_value_id'], 'value', r['source_id'], 'see source', 'supports', 'high' if r['value_status'] != 'forecast' else 'medium', 'Value as stated by the source for this scope and period.')
vat0 = [r for r in par_rows if r['mechanism_id'] == 'MEC-0204' and str(r['value']) == '0'][0]['parameter_value_id']
C('parameter_values', vat0, 'valid_to', 'SRC-1419', 'article 1(2)', 'contradicts', 'medium', 'The Order as made ends the zero rate on 31 March 2027; later Notice 701/19 gives 30 June 2027 (Budget 2026 extension).')
C('parameter_values', vat0, 'valid_to', 'SRC-1418', 'period statement', 'contradicts', 'medium', 'Policy paper of 8 September 2026 gives 31 March 2027, before the extension.')
for r in par_rows:
    if r['mechanism_id'] == 'MEC-0203' and str(r['value']) == '55':
        C('parameter_values', r['parameter_value_id'], 'value', 'SRC-1411', 'rate statement', 'supports', 'high', 'Manual also states 55% for generation on or after 1 July 2026.')
        C('parameter_values', r['parameter_value_id'], 'valid_from', 'SRC-1415', 'effective date', 'supports', 'high', 'Rate applies to electricity generated from 1 July 2026.')
for s in SRC:
    C('sources', s['source_id'], 'reuse_terms', s['source_id'], 'publisher terms recorded for this publisher (R-019)', 'supports', 'medium', 'Wording follows the terms already recorded for the publisher.')

# optional folder citations come after the main ones
cit_main = list(cit)
caps = [
    ('MEC-0202', 'spending_cap', 'boiler and central heating system replacements, England and Wales, per scheme year', 8, 'gbp_million', '2026-04-01', '2031-03-31', 'final', 'SRC-1406', 'Repairs are outside the cap.'),
    ('MEC-0202', 'spending_cap', 'debt write-off, England and Wales, per scheme year', 6, 'gbp_million', '2026-04-01', '2031-03-31', 'final', 'SRC-1406', 'Customers without prepayment meters: 3 million of the 6 million; GBP 2,000 per customer limit.'),
    ('MEC-0202', 'spending_cap', 'financial assistance with energy bills, England and Wales, per scheme year', 10, 'gbp_million', '2026-04-01', '2031-03-31', 'final', 'SRC-1406', 'A minimum spend of GBP 5 million also applies; payments are capped at GBP 150 per customer.'),
]
pr = pardraft(caps, 1530)
cit = []
for r in pr:
    C('parameter_values', r['parameter_value_id'], 'value', 'SRC-1406', 'chapter 2 spending limits', 'supports', 'high', 'Cap as stated in the guidance.')
cit_opt = cit


def lk(rows):
    return [dict(code=a, label=b, definition=c, source_id=d) for a, b, c, d in rows]


out = os.path.join(HERE, 'approved')
if os.path.isdir(out):
    shutil.rmtree(out)


def w(n, rows, d=out):
    write(os.path.join(d, n + '.csv'), header(n), rows)


w('SOURCES', SRC); w('MECHANISM', [M[k] for k in sorted(M)])
w('DESCRIPTION', [dict(mechanism_id=m, summary_paragraph=DESC[m], record_status='proposed') for m in sorted(DESC)])
w('CHARGE_INFO', ch_rows); w('ELIGIBILITY', elg_rows); w('MECHANISM_ORG_ROLE', mor_rows)
w('MILESTONE', mil_rows); w('MECHANISM_RELATIONSHIP', rel_rows); w('PARAMETER_VALUES', par_rows)
w('LK_PARAMETER', lk(LKP)); w('LK_CATEGORY', lk(LKC)); w('LK_MILESTONE_TYPE', lk(LKM)); w('CITATIONS', cit_main)

opt = os.path.join(HERE, 'optional', 'whd_spending_caps')
if os.path.isdir(opt):
    shutil.rmtree(opt)
w('PARAMETER_VALUES', pr, opt)
w('CITATIONS', cit_opt, opt)
w('LK_PARAMETER', lk([('spending_cap', 'Spending cap', 'The most a scheme lets suppliers count towards their obligation for one category of activity in a scheme year (Warm Home Discount non-core caps).', 'SRC-1406')]), opt)

for n in os.listdir(out):
    shutil.copy(os.path.join(out, n), os.path.join(HERE, n))
print('citations', len(cit_main), 'next', cn[0])
