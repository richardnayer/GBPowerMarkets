"""Build R-051 drafts (connection charging and DUoS). Run: python -I research/drafts/R-051/build_r051.py
Reads CSV/ only; writes research/drafts/R-051/ (main) and optional/ (zonal tariff example + schema proposal)."""
import csv, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
TODAY = '2026-12-16'
OGL_OFGEM = 'Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright).'
NESO_T = 'NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site content; copies for own use only. Facts and links only; text paraphrased.'
ENWL_T = 'Electricity North West says it owns or licenses the intellectual property in its site and material; one copy and extracts may be printed or downloaded for personal reference, not modified, with authorship acknowledged, and commercial use needs a licence; links are allowed to the home page only. Terms page: SRC-1213 (read 2026-12-16, R-019). Facts and links only; text paraphrased.'


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(name, rows, folder=HERE, hdr=None):
    if hdr is None:
        hdr = [header(name[:-6])[0], 'field', 'old_value', 'new_value'] if name.endswith('_edits') else header(name)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name + '.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(hdr)])
    print('wrote', os.path.relpath(os.path.join(folder, name + '.csv'), HERE), len(rows))


# ------------------------------------------------------------------ sources
SRC = []


def src(n, title, pub, url, doc, ver, notes, terms):
    SRC.append(dict(source_id='SRC-%d' % n, title=title, publisher=pub, url=url, source_type='primary', doc_type=doc,
                    version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=terms))
    return 'SRC-%d' % n


ACC = src(1500, 'Access and Forward-Looking Charges Significant Code Review: Final Decision (Ofgem, 3 May 2022)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/2022-05/Access%20SCR%20-%20Final%20Decision.pdf', 'decision', '2022-05-03',
 'Executive summary: Access SCR formally launched December 2018; the DUoS and TNUoS parts were developed outside it. Chapter 3 (footnote 58): DNOs set connection charges with the Common Connection Charging Methodology in DCUSA Schedule 22; IDNOs use their own approved methodologies. Reinforcement costs are split between the connecting customer (upfront connection charge) and DUoS payers. Decision: fully shallow boundary for demand, shallow-ish for generation; generation high-cost cap kept at GBP 200/kW and a demand cap introduced at GBP 1,720/kVA (paras 3.50 to 3.67); changes to apply from 1 April 2023. Downloaded directly from ofgem.gov.uk and read as text.',
 OGL_OFGEM)
DCP = src(1501, 'DCUSA DCP406 Access SCR: Changes to CCCM, Authority decision (Ofgem, 9 February 2023)', 'ORG-0008',
 'https://ofgem.gov.uk/sites/default/files/2023-02/DCUSA%20DCP406%20Authority%27s%20Decision%20.pdf', 'decision', '2023-02-09',
 'Directs that the Alternative of DCP406 be made; implementation date 1 April 2023; DCP406A approved alongside; DCP404 and DCP405 approved 15 December 2022; DCP407 decision still to come. Sets demand and generation connection definitions (Schedule 32), keeps the generation high-cost project threshold at GBP 200/kW, adds GBP 1,720/kVA for demand, and keeps the old Schedule 22 for applications made before 1 April 2023. Read as text from the PDF.',
 OGL_OFGEM)
CUSC = src(1502, 'Connection and Use of System Code, Section 14 Charging Methodologies, v1.48a (NESO, 1 April 2026)', 'ORG-0001',
 'https://www.neso.energy/document/301931/download', 'rulebook', '2026-04-01 (v1.48a)',
 'Part 1 (paras 14.2 to 14.13) is the Statement of the Connection Charging Methodology. 14.2.1 to 14.2.6: connection charges recover the cost of single-user assets; boundary with infrastructure assets. 14.3.9: standard terms are a 40-year life with straight-line depreciation and TOPI indexation. 14.3.21: annual charge formula (depreciation, return on net asset value, site-specific maintenance, running costs). 14.4.4: return of 6% in the one-off charge formula. 14.3.12: optional capital contribution of at least 10% of NAV. Read as text from the PDF.',
 NESO_T)
GUIDE = src(1503, 'Connection Charges: Summary, effective 1 April 2024 (NESO)', 'ORG-0001',
 'https://www.neso.energy/document/148276/download', 'other', '2024-04-01 (effective date)',
 'Five-page guide: NESO invoices one twelfth of the connection charge monthly; charges are capital charges (rate of return on net asset value plus depreciation over an expected 40-year life; the rate of return applied is 6%) plus transmission operation and maintenance charges; application fees are separate. Read as text from the PDF.',
 NESO_T)
LAUNCH = src(1504, 'Distribution Use of System Charges: Significant Code Review Launch (Ofgem, 25 February 2022)', 'ORG-0008',
 'https://www.ofgem.gov.uk/publications/distribution-use-system-charges-significant-code-review-launch', 'decision', '2022-02-25',
 'Ofgem descoped the wide-ranging DUoS review from the Access SCR and launched a dedicated DUoS SCR with immediate effect. The update note says the work was slowed in November 2022 and relaunched in April 2023. Read from the page HTML.',
 OGL_OFGEM)
ENWL = src(1505, 'Electricity North West: Use of System Charging Statement, Notice of Charges, effective 1 April 2026, v1.0', 'ORG-0025',
 'https://enwl.co.uk/globalassets/about-us/regulatory-information/documents/current-charging-information/26-27/enwl-lc14-statement-2026-27_v1.0-final.docx', 'other', '2025-01-31 (v1.0)',
 'Prepared under Standard Licence Condition 14. Charges from the CDCM (DCUSA Sch 16), EDCM (Sch 18) and PCDM (Sch 29); residual bands by DCUSA Sch 32. Glossary: a User has a use of system agreement with the DNO (supplier, generator or other LDNO); the DCUSA requires all licensed distributors and suppliers to be parties; Distributor IDs 10 to 23 list the 14 distribution service areas and their companies. Annex 1 gives the LV and HV tariffs (fixed p/MPAN/day, red/amber/green p/kWh, capacity p/kVA/day). Downloaded directly (Word file) and read as text. SSEN, NGED, NPg, UKPN and SPEN statements were not read (the SSEN PDF returned HTTP 500).',
 ENWL_T)
C434 = src(1506, 'CUSC CMP434 Implementing Connections Reform: final decision (Ofgem, 15 April 2025)', 'ORG-0008',
 'https://ofgem.gov.uk/sites/default/files/2025-04/CMP434-Final-Decision.pdf', 'decision', '2025-04-15',
 'Approves WACM2 of CMP434 as part of the TMO4+ connections reform package; implementation date 10 June 2025. Read the front matter and summary as text.',
 OGL_OFGEM)
C435 = src(1507, 'CUSC CMP435 Application of Gate 2 criteria to existing contracted background: final decision (Ofgem, 15 April 2025)', 'ORG-0008',
 'https://ofgem.gov.uk/sites/default/files/2025-04/CMP435-Final-Decision.pdf', 'decision', '2025-04-15',
 'Approves the Original Proposal of CMP435 (Gate 2 to Whole Queue process for existing agreements); implementation date 10 June 2025; footnote 8 notes that the Applicable Connection Charging Objectives sit in Condition A1 of the NESO licence and are not relevant to this decision. Read the front matter and summary as text.',
 OGL_OFGEM)
write('SOURCES', SRC)

# ------------------------------------------------------------------ lookups
write('LK_PARAMETER', [
 dict(code='high_cost_project_threshold', label='High-cost project threshold (high-cost cap)', definition='The reinforcement cost per kW (generation) or per kVA (demand) above which a connecting customer pays the whole reinforcement cost instead of sharing it with DUoS payers; called the high-cost cap in Ofgem decisions and the high-cost project threshold in the CCCM. Qualify by connection type.', source_id=ACC),
 dict(code='rate_of_return', label='Rate of return', definition='The return applied to the capital cost or net asset value of assets in a charge, as a percentage. Qualify by charge and formula.', source_id=CUSC),
 dict(code='depreciation_period', label='Depreciation period', definition='The asset life over which capital cost is recovered in an annual charge. Qualify by charge and asset type.', source_id=CUSC)])
write('LK_UNIT', [
 dict(code='gbp_per_kva', label='GBP per kVA', definition='Pounds sterling per kilovolt-ampere of capacity.', source_id=ACC),
 dict(code='year', label='years', definition='A number of years.', source_id='SRC-0129')])
write('LK_MILESTONE_TYPE', [
 dict(code='rules_changed', label='Rules changed', definition='A change to the rules, methodology or parameters of an existing mechanism takes effect; the date is the date it applies from. The announcement is an announced milestone.', source_id='SRC-0129')])

# ------------------------------------------------------------------ mechanisms
mech = [
 dict(mechanism_id='MEC-0210', name='Transmission connection charges', acronym='', mechanism_class='network_charge',
      category='network_cost_recovery', jurisdiction='gb', status='live', status_as_of=TODAY, commodity='not_applicable',
      direction='not_applicable',
      notes='Charges paid by transmission-connected users for the assets that serve only them, set under Part 1 of CUSC Section 14 and billed by NESO. The shared network is recovered separately through TNUoS (MEC-0123).',
      record_status='proposed'),
 dict(mechanism_id='MEC-0211', name='Distribution connection charges', acronym='', mechanism_class='network_charge',
      category='network_cost_recovery', jurisdiction='gb', status='live', status_as_of=TODAY, commodity='not_applicable',
      direction='not_applicable',
      notes='Charges paid by customers connecting to a distribution network, set under the Common Connection Charging Methodology in the DCUSA: the connecting customer pays for new extension assets and, within limits, part of network reinforcement; the rest of reinforcement falls on DUoS payers (MEC-0124). Independent network operators use their own approved methodologies.',
      record_status='proposed')]
write('MECHANISM', mech)
OLD124 = 'Charges by each distribution network operator for use of its network, under the DCUSA charging methodologies. Rates differ by DNO area. No operator role is recorded until each DNO charging statement is read (R-051).'
write('MECHANISM_edits', [['MEC-0124', 'notes', OLD124,
 'Charges by each distribution network operator for use of its network, under the DCUSA charging methodologies. Rates differ by DNO area (14 areas) and by tariff; each DNO publishes its own charging statement every year. The six DNO group operator rows are in MECHANISM_ORG_ROLE.']])

desc = [
 dict(mechanism_id='MEC-0210', summary_paragraph="Transmission connection charges recover the cost of the assets that connect one user to the national electricity transmission system and that no other user would normally use. They are set under Part 1 of CUSC Section 14. On the standard terms a connection asset is charged annually for depreciation over 40 years, a return on its net asset value and operation and maintenance costs, or the user can pay part or all of the capital up front, or ask for a different depreciation period or indexation. Where the single-user connection assets end and the shared infrastructure begins decides whether a cost falls in a connection charge or in TNUoS. NESO invoices one twelfth of the annual charge each month. This row covers the methodology; application fees are separate.", record_status='proposed'),
 dict(mechanism_id='MEC-0211', summary_paragraph="Distribution connection charges are paid by customers when they connect to a distribution network. DNOs calculate them with the Common Connection Charging Methodology in the DCUSA, and independent network operators use their own Ofgem-approved methodologies. The customer pays for the new extension assets that link the site to the network. Ofgem's Access SCR decision of May 2022, in force from 1 April 2023, cut the share of network reinforcement that the customer pays: nothing for demand connections and the reinforcement at the voltage of connection for generation connections. Both are protected by a high-cost threshold, above which the customer pays the reinforcement in full. Reinforcement costs not charged to the customer are recovered through DUoS charges.", record_status='proposed')]
write('DESCRIPTION', desc)

# ------------------------------------------------------------------ charge info
ci = [
 dict(mechanism_id='MEC-0210', governing_code='cusc', governing_code_section='Section 14 Part 1 (paras 14.2 to 14.13, Statement of the Connection Charging Methodology)',
      charging_basis='Annual charge for each connection asset: depreciation plus a return on net asset value plus site-specific maintenance and running-cost components, or a one-off capital contribution in place of part or all of the capital charge',
      charging_unit='gbp', tariff_period='financial_year', single_published_rate='no',
      notes='Charges are set for each connection site in the connection agreement, so there is no published rate table; the 40-year depreciation and 6% return are in PARAMETER_VALUES. Application fees and termination amounts are separate charges not recorded here.',
      record_status='proposed'),
 dict(mechanism_id='MEC-0211', governing_code='dcusa', governing_code_section='Schedule 22 (Common Connection Charging Methodology); Schedule 32 (definitions of demand and generation connections)',
      charging_basis='Cost of extension assets paid by the connecting customer; reinforcement share paid by the customer is nil for demand and at the voltage of connection for generation, up to a high-cost threshold above which the customer pays in full',
      charging_unit='gbp', single_published_rate='no',
      notes='Each offer is priced for the site. The high-cost thresholds are in PARAMETER_VALUES. Connections made on applications received before 1 April 2023 stay under the earlier Schedule 22 arrangements.',
      record_status='proposed')]
write('CHARGE_INFO', ci)
OLDN = 'Ofgem is not prioritising DUoS reform until REMA and the Energy Cost Allocation and Recovery review progress. Rates not collected: a DNO 2026/27 charging statement is the first source to read (R-051).'
write('CHARGE_INFO_edits', [
 ['MEC-0124', 'legal_basis', '', 'Each DNO publishes its charges in a charging statement prepared under Standard Licence Condition 14 of its electricity distribution licence; the charges are calculated with the DCUSA methodologies'],
 ['MEC-0124', 'charging_basis', '', 'Per metering point or site: a fixed charge (p/MPAN/day, with residual charge bands for final demand sites), unit charges in three time bands (p/kWh) and, for half-hourly site-specific tariffs, capacity, excess capacity and reactive power charges'],
 ['MEC-0124', 'charging_unit', '', 'p_per_kwh'],
 ['MEC-0124', 'tariff_period', '', 'financial_year'],
 ['MEC-0124', 'single_published_rate', '', 'no'],
 ['MEC-0124', 'exemptions_summary', '', 'Non-final demand sites with a valid certificate, and qualifying back-up connections, are placed on No Residual tariffs'],
 ['MEC-0124', 'notes', OLDN, 'Ofgem is not prioritising DUoS reform until REMA and the Energy Cost Allocation and Recovery review progress. Rates differ by DNO area and tariff, so they are not stored in PARAMETER_VALUES; a worked example for one area and year, with a schema proposal, is in research/drafts/R-051/optional/ (R-051).']])

# ------------------------------------------------------------------ roles (MOR-001330..)
mor, n = [], 1330


def role(mec, org, r, s, note, vf=''):
    global n
    mor.append(dict(role_id='MOR-%06d' % n, mechanism_id=mec, org_id=org, role=r, valid_from=vf, source_id=s, notes=note, record_status='proposed'))
    n += 1


role('MEC-0210', 'ORG-0001', 'operator', GUIDE, "Owns the connection charging methodology in CUSC Section 14, invoices one twelfth of the connection charge each month and recovers transmission owners' costs.")
role('MEC-0210', 'ORG-0008', 'regulator', C435, 'The Authority decides CUSC modification proposals (CMP434 and CMP435 decided 15 April 2025); connection charging objectives are set in the NESO licence.')
for org in ['ORG-0014', 'ORG-0016', 'ORG-0017', 'ORG-0018', 'ORG-0020', 'ORG-0021']:
    role('MEC-0211', org, 'operator', ACC, 'DNOs set connection charges with the Common Connection Charging Methodology in DCUSA Schedule 22 (decision footnote 58); this row is for the DNO group, each licensee area is a separate licence.')
role('MEC-0211', 'ORG-0008', 'regulator', DCP, 'Authority approved DCP406 (Alternative) and DCP406A on 9 February 2023 to put the Access SCR connection boundary into the DCUSA.')
write('MECHANISM_ORG_ROLE', mor)

# ------------------------------------------------------------------ eligibility (ELG-001160..)
elg, n = [], 1160


def el(mec, pt, cond):
    global n
    elg.append(dict(eligibility_id='ELG-%06d' % n, mechanism_id=mec, participant_type=pt, participation_role='charged_party', applies='yes', conditions=cond, notes='', record_status='proposed'))
    n += 1
    return elg[-1]['eligibility_id']


E1 = el('MEC-0210', 'generation', 'Users with a connection agreement for single-user connection assets')
E2 = el('MEC-0210', 'demand', 'Users with a connection agreement for single-user connection assets')
E3 = el('MEC-0211', 'generation', 'Customers connecting generation or storage to a distribution network; paid reinforcement share at the voltage of connection')
E4 = el('MEC-0211', 'demand', 'Customers connecting final demand sites to a distribution network; no reinforcement share, extension assets only')
E5 = el('MEC-0124', 'generation', 'Users with a use of system agreement with the DNO; generation tariffs carry capacity and reactive charges and unit credits for export')
write('ELIGIBILITY', elg)
OLDE = 'Not confirmed from a source: suppliers, and some generators and licensed distribution network operators (R-051)'
write('ELIGIBILITY_edits', [['ELG-000048', 'conditions', OLDE, 'Users with a use of system agreement with the DNO, which the charging statement lists as suppliers, generators and other licensed distribution network operators; charges are invoiced to the User for each metering point it supplies']])

# ------------------------------------------------------------------ relationships (REL-0490..)
rel = [
 dict(relationship_id='REL-0490', from_mechanism_id='MEC-0123', to_mechanism_id='MEC-0210', relationship_type='coupled_with', source_id=CUSC,
      notes='CUSC 14.2.4: the first step in setting connection charges is to define the boundary between single-user connection assets (charged here) and shared infrastructure assets (recovered through use of system charges).', record_status='proposed'),
 dict(relationship_id='REL-0491', from_mechanism_id='MEC-0124', to_mechanism_id='MEC-0211', relationship_type='coupled_with', source_id=ACC,
      notes='Network reinforcement costs are split between the connecting customer (connection charge) and DUoS payers; the connection charging boundary decides the split.', record_status='proposed')]
write('MECHANISM_RELATIONSHIP', rel)

# ------------------------------------------------------------------ parameters (PAR-001600..)
par, n = [], 1600


def pv(mec, p, q, v, u, vf, asof, s, notes=''):
    global n
    par.append(dict(parameter_value_id='PAR-%06d' % n, mechanism_id=mec, parameter=p, qualifier=q, value=v, unit=u, valid_from=vf, as_of_date=asof, value_status='final', source_id=s, notes=notes, record_status='proposed'))
    n += 1
    return par[-1]['parameter_value_id']


P1 = pv('MEC-0211', 'high_cost_project_threshold', 'generation connections (and non-final demand sites)', '200', 'gbp_per_kw', '2023-04-01', '', DCP, 'The decision keeps the existing generation threshold; the date its earlier version started was not researched. Whether the figure has been revised since 1 April 2023 was not checked (R-224).')
P2 = pv('MEC-0211', 'high_cost_project_threshold', 'demand connections (final demand sites)', '1720', 'gbp_per_kva', '2023-04-01', '', DCP, 'New threshold for demand, in kVA because demand capacity is quoted in kVA. Whether the figure has been revised since was not checked (R-224).')
P3 = pv('MEC-0210', 'rate_of_return', 'Return element in the one-off charge for works and the capital contribution formula; the NESO guide states 6% as the rate applied to net asset value for annual capital charges', '6', 'percent', '', '2026-04-01', CUSC, 'CUSC v1.48a para 14.4.4. The standard terms allow other return rates where a user chooses a different indexation (14.3.11).')
P4 = pv('MEC-0210', 'depreciation_period', 'Standard terms for post-vesting connection assets (straight-line depreciation)', '40', 'year', '', '2026-04-01', CUSC, 'CUSC v1.48a para 14.3.9; a different period can be agreed (the NESO guide says never more than 40 years).')
write('PARAMETER_VALUES', par)

# ------------------------------------------------------------------ milestones (MIL-000560..)
mil, n = [], 560


def ms(mec, t, d, prec, st, s, notes):
    global n
    mil.append(dict(milestone_id='MIL-%06d' % n, mechanism_id=mec, milestone_type=t, milestone_date=d, date_precision=prec, date_status=st, source_id=s, notes=notes, record_status='proposed'))
    n += 1


ms('MEC-0211', 'announced', '2018-12-01', 'month', 'actual', ACC, 'Ofgem formally launched the Access and Forward-Looking Charges Significant Code Review, which led to the connection boundary reform.')
ms('MEC-0211', 'announced', '2022-05-03', 'day', 'actual', ACC, 'Ofgem published the Access SCR final decision and its direction to DNOs to raise DCUSA changes.')
ms('MEC-0211', 'announced', '2023-02-09', 'day', 'actual', DCP, 'Ofgem approved DCUSA DCP406 (Alternative) and DCP406A, which put the new boundary and high-cost thresholds into the connection charging methodology.')
ms('MEC-0211', 'rules_changed', '2023-04-01', 'day', 'actual', DCP, 'Implementation date of DCP406: fully shallow boundary for demand and shallow-ish for generation; earlier arrangements stay for applications made before this date.')
ms('MEC-0124', 'announced', '2022-02-25', 'day', 'actual', LAUNCH, 'Ofgem launched a dedicated DUoS Significant Code Review, separate from the Access SCR.')
ms('MEC-0124', 'announced', '2024-11-14', 'day', 'actual', 'SRC-1158', 'Ofgem published guidance on managing the effects of surplus residual charges in DUoS charges.')
ms('MEC-0124', 'announced', '2025-04-22', 'day', 'actual', 'SRC-0114', 'Ofgem update: DUoS reform not to be prioritised until the REMA and Energy Cost Allocation and Recovery work is clearer.')
ms('MEC-0210', 'announced', '2025-04-15', 'day', 'actual', C434, 'Ofgem decided CMP434 (WACM2) and CMP435 (Original), the CUSC changes for the TMO4+ connections reform (Gate 2 criteria and the Gate 2 to Whole Queue process). They change the connection application and queue process, not the connection charging methodology; kept here for review (R-051 Q3).')
ms('MEC-0210', 'rules_changed', '2025-06-10', 'day', 'actual', C434, 'Implementation date of CMP434 and CMP435 (see the 15 April 2025 entry).')
write('MILESTONE', mil)

# ------------------------------------------------------------------ citations (CIT-014000..)
cit, cn = [], 14000


def c(table, key, field, s, loc, conf, note, sup='supports'):
    global cn
    cit.append(dict(citation_id='CIT-%06d' % cn, table_name=table, record_key=key, field_name=field, source_id=s, locator=loc, support=sup, confidence=conf, quote_or_note=note))
    cn += 1


c('mechanism', 'MEC-0210', 'name', CUSC, 'Section 14 Part 1 title and 14.2.1', 'high', 'Part 1 is the Connection Charging Methodology; connection charges recover the cost of connection assets.')
c('mechanism', 'MEC-0210', 'mechanism_class', CUSC, '14.2.1 to 14.2.3', 'medium', 'A charge on users for single-user assets; class and category are judgements against the lookup definitions.')
c('mechanism', 'MEC-0210', 'category', CUSC, '14.2.1', 'medium', 'Charge recovers network asset costs with a rate of return.')
c('mechanism', 'MEC-0210', 'notes', GUIDE, 'Connection Charges section', 'high', 'NESO invoices one twelfth monthly; capital plus operation and maintenance components.')
c('mechanism', 'MEC-0210', 'notes', CUSC, '14.2.4 to 14.2.6', 'high', 'Single-user connection assets versus infrastructure assets recovered elsewhere.')
c('mechanism', 'MEC-0210', 'status', CUSC, 'v1.48a, 1 April 2026', 'medium', 'The current CUSC version, in force from 1 April 2026, carries the methodology.')
c('mechanism', 'MEC-0210', 'jurisdiction', CUSC, '14.2.3', 'medium', 'Applies to the GB national electricity transmission system.')
c('mechanism', 'MEC-0210', 'commodity', 'SRC-0042', '', 'high', 'Charges have commodity not applicable by project rule.')
c('mechanism', 'MEC-0210', 'direction', 'SRC-0042', '', 'high', 'Charges have direction not applicable by project rule.')
c('mechanism', 'MEC-0210', 'status_as_of', CUSC, '', 'medium', 'Date the current text was checked.')
c('description', 'MEC-0210', 'summary_paragraph', CUSC, '14.2.1 to 14.2.6; 14.3.9 to 14.3.12; 14.3.21', 'high', 'Principles, boundary, standard 40-year terms, options and the annual charge formula.')
c('description', 'MEC-0210', 'summary_paragraph', GUIDE, 'Connection Charges; Capital Charges', 'high', 'Monthly invoicing and capital contribution options.')
for f, loc, note in [('governing_code', 'Section 14 contents', 'Part 1 sits in CUSC Section 14.'), ('governing_code_section', 'Section 14 contents', 'Paragraph range 14.2 to 14.13 is Part 1.'),
                     ('charging_basis', '14.3.21; 14.3.10 to 14.3.12', 'Annual charge formula and capital contribution options.'), ('charging_unit', '14.3.21', 'Charges are amounts in pounds per asset per financial year.'),
                     ('tariff_period', '14.3.21', 'The formula gives the charge for Financial Year n.'), ('single_published_rate', '14.3.21', 'Charge is worked out per asset and site, not a single rate.'), ('notes', '14.3.9; 14.4.4', '40-year life and 6% return.')]:
    c('charge_info', 'MEC-0210', f, CUSC, loc, 'medium' if f == 'tariff_period' else 'high', note)
c('mechanism', 'MEC-0211', 'name', ACC, 'Chapter 3 title and case for change', 'high', 'Decision on the distribution connection charging boundary; the charge is paid on connecting.')
c('mechanism', 'MEC-0211', 'mechanism_class', ACC, 'Chapter 3 case for change', 'medium', 'Upfront charge on connecting customers; class is a judgement against the lookup definitions.')
c('mechanism', 'MEC-0211', 'category', ACC, 'Chapter 3 case for change', 'medium', 'Reinforcement costs split between the customer and DUoS payers.')
c('mechanism', 'MEC-0211', 'notes', ACC, 'Chapter 3, footnote 58 and boundary decision', 'high', 'CCCM in DCUSA Schedule 22; IDNOs use own methodologies; new boundary.')
c('mechanism', 'MEC-0211', 'status', DCP, 'Implementation date 1 April 2023', 'medium', 'New boundary in force from 1 April 2023; arrangement continues.')
c('mechanism', 'MEC-0211', 'jurisdiction', ACC, 'Chapter 3', 'medium', 'Ofgem decision for Great Britain distribution networks.')
c('mechanism', 'MEC-0211', 'commodity', 'SRC-0042', '', 'high', 'Charges have commodity not applicable by project rule.')
c('mechanism', 'MEC-0211', 'direction', 'SRC-0042', '', 'high', 'Charges have direction not applicable by project rule.')
c('mechanism', 'MEC-0211', 'status_as_of', DCP, '', 'medium', 'Implementation date and date checked.')
c('description', 'MEC-0211', 'summary_paragraph', ACC, 'Chapter 3 summary; paras 3.50 to 3.67', 'high', 'Boundary depths, thresholds and DUoS recovery of reinforcement.')
c('description', 'MEC-0211', 'summary_paragraph', DCP, 'Background; The proposal', 'high', 'Implementation 1 April 2023 and Schedule 22 retained for earlier applications.')
for f, s, loc, note in [('governing_code', ACC, 'footnote 58', 'CCCM is in DCUSA Schedule 22.'), ('governing_code_section', DCP, 'Background; The proposal', 'Schedule 22 and Schedule 32 named.'),
                        ('charging_basis', ACC, 'Chapter 3 case for change; details of our decision', 'Extension assets paid by the customer; reinforcement depth and high-cost cap.'),
                        ('charging_unit', ACC, 'Chapter 3', 'Charges are amounts in pounds; thresholds are per kW and per kVA.'), ('single_published_rate', ACC, 'Chapter 3', 'Priced per application.'),
                        ('notes', DCP, 'Background', 'In-flight applications stay under the earlier Schedule 22.')]:
    c('charge_info', 'MEC-0211', f, s, loc, 'medium' if f in ('governing_code_section', 'charging_unit', 'single_published_rate') else 'high', note)
for f, loc, note in [('legal_basis', 'Introduction', 'Statement prepared consistent with Standard Licence Condition 14; methodologies from DCUSA Schedules 16, 18, 29.'),
                     ('charging_basis', 'Charge application: supercustomer and site-specific billing', 'Fixed, unit, capacity, excess capacity and reactive power components.'),
                     ('charging_unit', 'Annex 1', 'Unit charges are in pence per kWh; fixed in p/MPAN/day.'), ('tariff_period', 'Cover page and version control', 'Tariffs for 2026-27 effective 1 April 2026.'),
                     ('single_published_rate', 'Annex 1', 'Many tariffs per area, not one rate.'), ('exemptions_summary', 'Components of charges; sections 10 and 11', 'No Residual tariffs for certified non-final demand sites and qualifying back-up connections.'),
                     ('notes', 'Annex 1', 'Rates differ by area and tariff.')]:
    c('charge_info', 'MEC-0124', f, ENWL, loc, 'medium' if f in ('tariff_period', 'notes') else 'high', note + ' One DNO statement (Electricity North West); other DNOs not read.')
c('charge_info', 'MEC-0124', 'zone_basis', ENWL, 'Glossary, Distributor IDs', 'high', 'Distributor IDs 10 to 23 list the 14 distribution service areas.')
c('charge_info', 'MEC-0124', 'locational', ENWL, 'Glossary, Distributor IDs; Annex 1', 'high', 'Each DNO area publishes its own tariffs.')
c('mechanism', 'MEC-0124', 'notes', ENWL, 'Glossary, Distribution Network Operator; Distributor IDs', 'high', 'DNO operates one of 14 distribution service areas and publishes its own statement.')
c('eligibility', 'ELG-000048', '*', ENWL, 'Glossary, User; charge application', 'high', 'User is a party with a use of system agreement, e.g. supplier, generator or LDNO; invoices go to the User.')
c('eligibility', E5, '*', ENWL, 'Site-specific billed charges; Annex 1 generation tariffs', 'high', 'Generation tariffs exist with capacity, reactive and unit credit components.')
for e, s, loc, note in [(E1, CUSC, '14.2.3', 'Methodology applies to both connections existing at vesting and later ones, without discrimination between Users.'), (E2, CUSC, '14.2.3', 'Same methodology applies to all Users.'),
                        (E3, ACC, 'Chapter 3, generation boundary', 'Shallow-ish boundary for generation connections.'), (E4, ACC, 'Chapter 3, demand boundary', 'Fully shallow boundary for demand connections.')]:
    c('eligibility', e, '*', s, loc, 'medium', note)
for r in mor:
    c('mechanism_org_role', r['role_id'], '*', r['source_id'], '', 'medium', r['notes'])
for r in rel:
    c('mechanism_relationship', r['relationship_id'], '*', r['source_id'], '', 'high', r['notes'])
c('parameter_values', P1, 'value', DCP, 'The proposal (HCPT paragraph)', 'high', 'Generation threshold kept at GBP 200/kW.')
c('parameter_values', P2, 'value', DCP, 'The proposal (HCPT paragraph)', 'high', 'Demand threshold of GBP 1,720/kVA introduced.')
c('parameter_values', P1, 'value', ACC, 'The generation high-cost cap', 'high', 'Decision keeps the generation cap at GBP 200/kW.')
c('parameter_values', P2, 'value', ACC, 'The demand high-cost cap', 'high', 'Decision sets the demand cap at GBP 1720/kVA.')
c('parameter_values', P3, 'value', CUSC, '14.4.4', 'medium', 'Return % = 6% in the one-off charge formula; para 14.11 uses 6% as an illustrative rate for annual charges.')
c('parameter_values', P3, 'value', GUIDE, 'Capital Charges', 'high', 'Guide states the rate of return applied to NAV is 6% (effective 1 April 2024).')
c('parameter_values', P4, 'value', CUSC, '14.3.9', 'high', 'Standard terms: 40-year life, straight-line depreciation.')
for m in mil:
    c('milestone', m['milestone_id'], 'milestone_date', m['source_id'], '', 'medium' if m['source_id'] == 'SRC-0114' else 'high', m['notes'][:160])
write('CITATIONS', cit)
print('citations to', cn - 1)

# ------------------------------------------------------------------ OPTIONAL: zonal tariff worked example
OPT = os.path.join(HERE, 'optional')
tb = json.load(open(os.path.join(OPT, '_enwl_annex_tables.json')))[5]
comps = [(3, 'unit_rate_red', 'p_per_kwh'), (4, 'unit_rate_amber', 'p_per_kwh'), (5, 'unit_rate_green', 'p_per_kwh'), (6, 'fixed_charge', 'p_per_mpan_day'),
         (7, 'capacity_charge', 'p_per_kva_day'), (8, 'exceeded_capacity_charge', 'p_per_kva_day'), (9, 'reactive_power_charge', 'p_per_kvarh')]
rows, k = [], 1
for r in tb[1:]:
    for idx, comp, unit in comps:
        v = r[idx].strip()
        if v == '':
            continue
        rows.append(dict(tariff_rate_id='TRF-%06d' % k, mechanism_id='MEC-0124', zone='dno_area_16_north_western', tariff_name=r[0], llfc_list=r[1], profile_classes=r[2],
                         component=comp, value=v, unit=unit, valid_from='2026-04-01', valid_to='2027-03-31', value_status='final', source_id=ENWL,
                         notes='Annex 1 of the ENWL statement; the red/amber/green hours are not in the statement text read (see TIME_BAND proposal).'))
        k += 1
write('TARIFF_RATE_example', rows, OPT, hdr=['tariff_rate_id', 'mechanism_id', 'zone', 'tariff_name', 'llfc_list', 'profile_classes', 'component', 'value', 'unit', 'valid_from', 'valid_to', 'value_status', 'source_id', 'notes'])
ids = [('10', 'East of England', 'UK Power Networks'), ('11', 'East Midlands', 'National Grid Electricity'), ('12', 'London', 'UK Power Networks'), ('13', 'Merseyside and North Wales', 'Scottish Power'),
       ('14', 'Midlands', 'National Grid Electricity'), ('15', 'Northern', 'Northern Powergrid'), ('16', 'North Western', 'Electricity North West'), ('17', 'Scottish Hydro Electric', 'Scottish Hydro Electric Power Distribution plc'),
       ('18', 'South Scotland', 'Scottish Power'), ('19', 'South East England', 'UK Power Networks'), ('20', 'Southern Electric', 'Southern Electric Power Distribution plc'), ('21', 'South Wales', 'National Grid Electricity'),
       ('22', 'South Western', 'National Grid Electricity'), ('23', 'Yorkshire', 'Northern Powergrid')]
write('LK_ZONE_example', [dict(code='dno_area_%s_%s' % (i, a.lower().replace(' ', '_')), label='%s (distributor ID %s)' % (a, i), definition='Distribution services area %s, run by %s; distributor ID %s in the DCUSA and the DNO charging statements.' % (a, o, i), source_id=ENWL) for i, a, o in ids],
      OPT, hdr=['code', 'label', 'definition', 'source_id'])
write('LK_TARIFF_COMPONENT_example', [dict(code=c_, label=l, definition=d, source_id=ENWL) for c_, l, d in [
    ('unit_rate_red', 'Red (or black) unit charge', 'Charge per kWh in the highest-priced time band of a DUoS tariff (red for half-hourly and black for some unrestricted tariffs).'),
    ('unit_rate_amber', 'Amber (or yellow) unit charge', 'Charge per kWh in the middle time band of a DUoS tariff.'),
    ('unit_rate_green', 'Green unit charge', 'Charge per kWh in the lowest-priced time band of a DUoS tariff.'),
    ('fixed_charge', 'Fixed charge', 'Daily charge per metering point or metering system (p/MPAN/day); carries the residual charge for final demand sites.'),
    ('capacity_charge', 'Capacity charge', 'Daily charge per kVA of maximum import or export capacity.'),
    ('exceeded_capacity_charge', 'Exceeded capacity charge', 'Daily charge per kVA of capacity used above the agreed maximum.'),
    ('reactive_power_charge', 'Reactive power charge', 'Charge per kVArh for reactive power above the threshold.')]], OPT, hdr=['code', 'label', 'definition', 'source_id'])
