"""Build R-046 drafts (closed and legacy support schemes: FIDeR, SBR, DSBR, OHA pilot; RO and FIT histories and milestones).
Run: python -I research/drafts/R-046/build_r046.py   (reads CSV/, never writes it)"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
TODAY = '2026-12-16'
OGL_OFGEM = 'Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright).'
OGL_GOV = 'GOV.UK footer says content is available under the Open Government Licence v3.0 except where otherwise stated (Crown copyright).'


def read(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(name, rows):
    if name.endswith('_edits'):
        hdr = [header(name[:-6])[0], 'field', 'old_value', 'new_value']
    else:
        hdr = header(name)
    path = os.path.join(HERE, name + '.csv')
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(hdr)])
    print('wrote', name, len(rows))


# ---------------------------------------------------------------- sources
SRC = []


def src(n, title, pub, url, doc, ver, notes, terms):
    SRC.append(dict(source_id='SRC-%d' % n, title=title, publisher=pub, url=url, source_type='primary', doc_type=doc,
                    version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=terms))
    return 'SRC-%d' % n


GT = src(1350, 'Independent evaluation of FID Enabling for Renewables, final report (Grant Thornton for DECC)', 'ORG-0105',
 'https://assets.publishing.service.gov.uk/media/5a7f3a2be5274a2e87db4932/Independent_evaluation_of_FID_Enabling_for_Renewables_-_Final_report_-_1....pdf',
 'other', '2015-10-15',
 'Evaluation commissioned by DECC and published on GOV.UK. Table 1 (executive summary): the eight Investment Contracts with technology, target capacity, contract length or end date and strike price in GBP/MWh (2012 prices). Para 2.3: process concluded, eight contracts (5 offshore wind, 1 biomass CHP, 2 biomass conversion). Section 7: phases (Phase 1 March to June 2013; Phase 2 July to December 2013; Phase 3 December 2013 to April 2014); Update 1 Invitation to Participate published March 2013; awards announced 23 April 2014; all contracts signed May 2014; offshore wind contracts transferred to LCCC in August 2014 (paras 10.42 to 10.44: six of eight transferred, the two biomass conversions awaiting State aid approval at the time of writing). Read from the PDF fetched directly.',
 'Grant Thornton UK LLP report for DECC; carries a 2015 Grant Thornton copyright line and no reuse statement, so facts and links only.')
FIDGOV = src(1351, 'FID Enabling for Renewables: investment contracts (GOV.UK publication)', 'ORG-0105',
 'https://www.gov.uk/government/publications/final-investment-decision-fid-enabling-for-renewables-investment-contracts', 'other', '2014-06-10',
 'Eight projects awarded contracts on 23 April 2014; signed contracts laid before Parliament 4 June 2014; legal basis the Energy Act 2013; contracts signed on behalf of the Secretary of State and to be transferred to the CfD counterparty once an eligible-generator definition, the counterparty designation and supplier-payment regulations are in force. The contracts are scanned zip files (not read).',
 OGL_GOV)
FIDNEWS = src(1352, 'Record investments of 40 billion in renewable electricity (DECC press release, 4 December 2013)', 'ORG-0105',
 'https://www.gov.uk/government/news/record-investments-of-40-billion-in-renewable-electricity-to-bring-green-jobs-and-growth-to-the-uk', 'webpage', '2013-12-04',
 'Names the 16 qualifying FID Enabling for Renewables projects by technology; says the strike prices are maximum prices, that investment contracts give a fixed strike price for output, that final applications are assessed against the available budget in spring 2014 and that the contracts are delivered within the Levy Control Framework.',
 OGL_GOV)
O1 = src(1353, 'Ofgem decision: SBR and DSBR costs for winter 2014-15 (letter of 28 April 2015)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/docs/2015/04/nbs_decision_letter.pdf', 'decision', '2015-04-28',
 'Decision not to direct any adjustment to the GBP 31,288,683 NGET reported for SBR and DSBR procurement and testing in 2014-15: SBR capability GBP 23,505,210 and testing GBP 6,086,467 (SBR total 29,591,677); DSBR administration 99,000, set-up 802,381 and testing 795,625 (DSBR total 1,697,006).',
 OGL_OFGEM)
O2 = src(1354, 'Ofgem decision: SBR and DSBR costs for winter 2015-16 (letter of 8 July 2016)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/docs/2016/07/decision_on_sbr_and_dsbr_cost_recovery_for_2015_16_0.pdf', 'decision', '2016-07-08',
 'Table 1: SBR capability GBP 26,482,178.18, SBR testing 2,318,623.87 (SBR total 28,800,802.05); DSBR set-up 1,664,302.77, admin 183,000, testing 443,843.66, utilisation 17,494.16 (DSBR total 2,308,640.59); total GBP 31,109,442.64, about GBP 0.2m less than 2014-15.',
 OGL_OFGEM)
O3 = src(1355, 'Ofgem decision: SBR costs for winter 2016-17 (letter of 28 April 2017)', 'ORG-0008',
 'https://www.ofgem.gov.uk/system/files/docs/2017/04/20170412_draft_decision_on_sbr_and_dsbr_cost_recovery_for_2016_17.pdf', 'decision', '2017-04-28',
 'The file name says "draft" but the letter is the 28 April 2017 decision. NGET bought about 3.5 GW de-rated SBR capability for winter 2016/17: capability GBP 113,586,648.27, testing 4,948,907.69, availability 866,607.36; total GBP 119,402,163.32. NGET published in August 2016 its decision not to procure any DSBR for 2016/17, so no DSBR costs.',
 OGL_OFGEM)
O4 = src(1356, 'Ofgem decision to remove SBR and DSBR cost recovery arrangements for 2017/18 (letter of 7 March 2017)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/docs/2017/03/decision_to_remove_sbr_and_dsbr_cost_recovery_arrangements_for_2017-18.pdf', 'decision', '2017-03-07',
 'Authority approved NGET application to introduce SBR and DSBR in December 2013; licence modification to recover costs for 2014/15 and 2015/16 effective 6 June 2014; extended to 2016/17 and 2017/18 by a November 2015 Direction; both can only be used after all other balancing actions including Balancing Mechanism offers are exhausted; 7 March 2017 direction removes 2017/18 cost recovery after the Early Capacity Auction procured 54.43 GW; 2016/17 unaffected.',
 OGL_OFGEM)
O5 = src(1357, 'National Grid: Supplemental Balancing Reserve update and Demand Side Balancing Reserve (slides, March 2015)', 'ORG-0107',
 'https://neso.energy/document/61486/download', 'other', '2015-03 (PDF created 19 March 2015)',
 'Slides hosted on the NESO site. SBR 2014/15: contracts with Littlebrook 2 (570 MW), Rye House (675 MW) and Peterhead (780 MW); service period closed end of February. SBR 2015/16 tender round 1: Corby (353 MW), Barry (227 MW) and South Humber Bank (40 MW extra), 620 MW. DSBR 2014/15: 24 units from 12 companies, 431 sites, 319 MW, 83% delivery. Winter 2015/16 volume requirement up to 1,800 MW.',
 'National Grid presentation hosted on the NESO site; no reuse statement. Facts and links only.')
O6 = src(1358, 'Ofgem decision not to direct any adjustment of the SBR and DSBR tender option contract payment costs (letter of 2 July 2015)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/docs/2015/07/decision_not_to_direct_any_adjustment_of_the_tender_option_contract_payment_costs_for_sbr_and_dsbr.pdf', 'decision', '2015-07-02',
 'Says NGET recovered the 2014/15 tender option contract payment costs (GBP 972,995.12) through Balancing Services Use of System charges; describes SBR and DSBR as tools to balance the system when the market has too little capacity, approved in December 2013.',
 OGL_OFGEM)
H1 = src(1359, 'Decision on the Initial Project Assessment of the Offshore Hybrid Asset pilot projects (Ofgem, 12 November 2024)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/2024-11/OHA_IPA_Decision_Document.pdf', 'decision', '2024-11-12',
 'Both pilot projects, LionLink (Netherlands) and Nautilus (Belgium), Non-Standard Interconnectors, are granted a Pilot OHA regulatory regime in principle at the Initial Project Assessment, subject to conditions.',
 OGL_OFGEM)
H2 = src(1360, 'Further detailed regime parameters for the Offshore Hybrid Asset pilot scheme: decision (Ofgem, 4 April 2025)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/2025-04/Further-detailed-regime-parameters-for-the-Offshore-Hybrid-Asset-pilot-scheme-decision.pdf', 'decision', '2025-04-04',
 'Sets the detailed parameters of the narrow cap and floor regime for the two pilot NSIs: yearly cap and floor on revenue over a 25-year regime duration, set from project costs using a form of regulated asset base model; applies only to the two pilot projects.',
 OGL_OFGEM)
H3 = src(1361, 'Decision to amend the IPA conditions for pilot Offshore Hybrid Asset cap and floor projects (Ofgem letter, 29 August 2025)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/2025-08/Decision-on-Pilot-OHA-IPA-Condition-Amendments.pdf', 'decision', '2025-08-29',
 'The pilot was open for applications between September and October 2022; two eligible projects (LionLink, Nautilus, both developed by National Grid Ventures); IPA decision November 2024; the condition to be operational by the end of 2032 is moved to 31 December 2035.',
 OGL_OFGEM)
H4 = src(1362, 'Timelines and incentives for the Offshore Hybrid Asset pilot scheme: consultation (Ofgem, 17 September 2026)', 'ORG-0008',
 'https://www.ofgem.gov.uk/sites/default/files/2026-09/Timelines-and-incentives-for-the-Offshore-Hybrid-Asset-Pilot-Scheme.pdf', 'consultation', '2026-09-17',
 'Consultation (closed 15 October 2026) on applying the Third Cap and Floor Window timelines and incentives framework to the two pilot NSIs; describes OHAs as assets combining offshore wind transmission in the connecting state with an interconnector to GB; stages IPA, Final Project Assessment, Post-Construction Review. No decision on this consultation found.',
 OGL_OFGEM)
RO = src(1363, 'Renewables Obligation: buy-out price and obligation levels (Ofgem applicants page)', 'ORG-0008',
 'https://www.ofgem.gov.uk/environmental-and-social-schemes/renewables-obligation-ro/applicants', 'webpage', '',
 'Table of buy-out price per ROC and obligation level (England, Wales and Scotland, and Northern Ireland) for 2009-10 to 2023-24. The 2009-10 row (GBP 37.19, 0.097) is not on the 2026-27 data page (SRC-0075); the other rows agree with it.',
 OGL_OFGEM)
FD = src(1364, 'Feed-in Tariffs determinations: FIT year 17, 1 April 2026 to 31 March 2027 (Secretary of State notice)', 'ORG-0007',
 'https://assets.publishing.service.gov.uk/media/699f49cedb2401de164d6d8c/feed-in-tariffs-determinations-year-17.pdf', 'decision', '2026-02-25',
 'Annual determination notice signed 25 February 2026 under the Feed-in Tariffs Order 2012: deemed exports 50% (CHP, AD, solar PV, wind) and 75% (hydro) for installations of 30 kW or less; qualifying FIT costs per generator by licensee size; mutualisation trigger range lower limit GBP 5,764,757 and higher limit GBP 57,647,573 for FIT year 17.',
 OGL_GOV)
FT = src(1365, 'Feed-in Tariff (FIT): tariff table 1 April 2026 (Ofgem)', 'ORG-0008',
 'https://www.ofgem.gov.uk/data/feed-tariff-fit-tariff-table-1-april-2026', 'dataset', '2026-03-23',
 'Page says relevant tariffs were adjusted by CPI of 3.4% from 1 April 2026; the XLSX https://www.ofgem.gov.uk/sites/default/files/2026-03/fit_rates_cpi_update_26_27_20260311102855.xlsx (read, not stored) lists every generation tariff by technology, capacity band, solar PV type and tariff start date (about 900 rows across tabs) plus export tariffs.',
 OGL_OFGEM)

# ---------------------------------------------------------------- citations
CIT = []


def cit(t, k, f, s, loc, sup, conf, note):
    CIT.append(['CIT-%06d' % (12500 + len(CIT)), t, k, f, s, loc, sup, conf, note])


def cites(t, k, fields, s, loc, conf, note):
    for f in fields:
        cit(t, k, f, s, loc, 'supports', conf, note)


# ---------------------------------------------------------------- mechanisms
M0120 = {r['mechanism_id']: r for r in read('MECHANISM')}['MEC-0120']
FID, SBR, DSBR, OHA = 'MEC-0195', 'MEC-0196', 'MEC-0197', 'MEC-0198'
MECH = [
 dict(mechanism_id=FID, name='FID Enabling for Renewables investment contracts (FIDeR)', acronym='FIDeR', mechanism_class='revenue_support_scheme',
  category='investment_support', jurisdiction='gb', status='live', status_as_of='', closed_to_new_entrants_from='2014-04-23', commodity='active_power', direction='not_applicable',
  notes='One-off 2013 to 2014 DECC process that awarded eight investment contracts (early forms of the Contracts for Difference) on 23 April 2014: five offshore wind, one dedicated biomass CHP and two biomass conversion projects. No later awards. Status is unconfirmed after October 2015: the two biomass conversion contracts were still awaiting State aid approval then (R-214).'),
 dict(mechanism_id=SBR, name='Supplemental Balancing Reserve', acronym='SBR', mechanism_class='so_ancillary_service', category='reserve', jurisdiction='gb',
  status='closed', status_as_of=TODAY, closed_to_new_entrants_from='', commodity='active_power', direction='up',
  notes='Standby generation contracted by National Grid Electricity Transmission for winters 2014/15 to 2016/17; cost recovery for 2017/18 was removed on 7 March 2017. Costs are PARAMETER_VALUES total_cost.'),
 dict(mechanism_id=DSBR, name='Demand Side Balancing Reserve', acronym='DSBR', mechanism_class='so_ancillary_service', category='reserve', jurisdiction='gb',
  status='closed', status_as_of=TODAY, closed_to_new_entrants_from='', commodity='active_power', direction='up',
  notes='Demand-side counterpart of SBR, for large customers and aggregators who shift or shed demand when instructed by National Grid Electricity Transmission. Contracted for 2014/15 and 2015/16; NGET decided in August 2016 not to procure any for 2016/17; cost recovery for 2017/18 removed on 7 March 2017.'),
 dict(mechanism_id=OHA, name='Offshore Hybrid Asset pilot (cap and floor)', acronym='OHA', mechanism_class='revenue_support_scheme', category='investment_support', jurisdiction='gb',
  status='planned', status_as_of=TODAY, closed_to_new_entrants_from='', commodity=M0120['commodity'], direction=M0120['direction'],
  notes='Ofgem pilot regime for assets that combine an interconnector with offshore wind transmission. Applications were open September to October 2022 (milestones); two Non-Standard Interconnector projects, LionLink (Netherlands) and Nautilus (Belgium), hold the regime in principle. Both are developed by National Grid Ventures; neither has reached a Final Project Assessment in the sources read.'),
]
for m in MECH:
    m['record_status'] = 'proposed'
cites('mechanism', FID, ['name', 'acronym', 'mechanism_class', 'category', 'jurisdiction', 'commodity'], GT, 'Executive summary and para 2.3', 'medium', 'Scheme name as used by the evaluation; class and category are judgements against the lookup definitions (strike-price contracts for renewable generation).')
cit('mechanism', FID, 'status', GT, 'paras 10.42 to 10.44', 'supports', 'low', 'Contracts were in force and partly transferred to LCCC when the report was written (October 2015); no later source read, so status_as_of is blank.')
cit('mechanism', FID, 'closed_to_new_entrants_from', FIDGOV, 'page summary', 'supports', 'medium', 'Eight projects awarded contracts on 23 April 2014; no later awards are mentioned.')
cit('mechanism', FID, 'closed_to_new_entrants_from', GT, 'para 2.3 and Phase 3 description', 'supports', 'medium', 'Process concluded; awards announced 23 April 2014.')
cit('mechanism', FID, 'direction', 'SRC-0042', 'LK_DIRECTION', 'supports', 'high', 'Schemes have no delivery direction; not_applicable by project convention.')
cit('mechanism', FID, 'notes', GT, 'Table 1; paras 10.44', 'supports', 'high', 'Eight projects by technology; two biomass conversion contracts awaiting State aid approval at the time.')
cites('mechanism', SBR, ['name', 'acronym', 'mechanism_class', 'category', 'jurisdiction', 'commodity'], O4, 'footnote 1 and background', 'medium', 'Name and purpose from Ofgem; class and category are judgements: a reserve service procured by the system operator.')
cit('mechanism', SBR, 'status', O4, 'Our decision', 'supports', 'medium', 'Cost recovery for 2017/18 removed and 2016/17 the last year; no later procurement found in the sources read.')
cit('mechanism', SBR, 'status_as_of', O4, '', 'supports', 'low', 'Date is the check date; the latest source on the service is the 28 April 2017 cost decision (SRC-1355).')
cit('mechanism', SBR, 'direction', O4, 'footnote 1', 'supports', 'medium', 'A generation service held on standby, so an upward reserve.')
cit('mechanism', SBR, 'notes', O3, 'letter and Table 1', 'supports', 'high', 'Winter 2016/17 SBR cost and absence of DSBR.')
cit('mechanism', SBR, 'notes', O4, 'Our decision', 'supports', 'high', '7 March 2017 direction.')
cites('mechanism', DSBR, ['name', 'acronym', 'mechanism_class', 'category', 'jurisdiction', 'commodity'], O4, 'footnote 2 and background', 'medium', 'Name and purpose from Ofgem; class and category are judgements: a reserve service procured by the system operator.')
cit('mechanism', DSBR, 'status', O4, 'Our decision', 'supports', 'medium', 'Cost recovery for 2017/18 removed; no DSBR procured for 2016/17 (SRC-1355).')
cit('mechanism', DSBR, 'status_as_of', O4, '', 'supports', 'low', 'Date is the check date; latest source is the 2017 cost decision.')
cit('mechanism', DSBR, 'direction', O4, 'footnote 2', 'supports', 'medium', 'Demand shifted or shed on instruction supports the system like an upward reserve.')
cit('mechanism', DSBR, 'notes', O3, 'letter para after Table 1', 'supports', 'high', 'NGET published in August 2016 its decision not to procure DSBR for 2016/17.')
cit('mechanism', DSBR, 'notes', O4, 'footnote 2 and Our decision', 'supports', 'high', 'Description of the service and the 2017/18 removal.')
cites('mechanism', OHA, ['name', 'acronym', 'mechanism_class', 'category', 'jurisdiction', 'commodity', 'direction'], H4, 'paras 1.1 to 1.3', 'medium', 'Name from the consultation; class and category are judgements (cap and floor revenue regime, like MEC-0120); commodity and direction copied from MEC-0120.')
cit('mechanism', OHA, 'status', H4, 'paras 1.2 and 1.3', 'supports', 'medium', 'Two projects approved in principle and progressing through the pilot; not yet in operation.')
cit('mechanism', OHA, 'status_as_of', H4, '', 'supports', 'medium', 'Latest source is the 17 September 2026 consultation (closed 15 October 2026).')
cit('mechanism', OHA, 'notes', H3, 'Background', 'supports', 'high', 'Window dates, projects and developer.')

DESC = [
 (FID, 'FID Enabling for Renewables (FIDeR) was a one-off process run by DECC in 2013 and 2014 that let developers of selected renewable projects sign investment contracts before the Contracts for Difference regime opened, so that they could reach a final investment decision earlier. Projects applied in phases from March 2013 and were ranked against the budget available under the Levy Control Framework. On 23 April 2014 eight projects were awarded contracts: five offshore wind farms (Beatrice, Burbo Bank extension, Dudgeon, Hornsea 1 and Walney extension), one dedicated biomass CHP plant (Teesside) and two coal-to-biomass conversions (Drax unit 1 and Lynemouth). Each contract guarantees a strike price, in 2012 prices, taken from the CfD administrative strike prices; the wind and CHP contracts run for 15 years. Contracts were signed with the Secretary of State and, from August 2014, the Low Carbon Contracts Company took over six of them and manages them like other CfDs.'),
 (SBR, 'Supplemental Balancing Reserve (SBR) was a standby generation service that National Grid Electricity Transmission contracted for winters 2014/15 to 2016/17, as extra insurance while generation margins were tight and before the Capacity Market began delivering. Ofgem approved the service in December 2013. Contracted stations were held back from the market and could be called on only after all other balancing actions, including every Balancing Mechanism offer, had been used. In 2014/15 NGET contracted three stations (Littlebrook 2, Rye House and Peterhead); in 2016/17 it bought about 3.5 GW of de-rated capability. The costs were recovered through Balancing Services Use of System charges. After the Early Capacity Auction in February 2017 Ofgem removed the cost-recovery arrangements for 2017/18.'),
 (DSBR, 'Demand Side Balancing Reserve (DSBR) was the demand-side counterpart of Supplemental Balancing Reserve. Large electricity users and aggregators were paid to shift or shed demand when National Grid Electricity Transmission instructed it, as a last resort after all other balancing actions. For winter 2014/15 NGET contracted 24 DSBR units from 12 companies (431 sites, 319 MW); tender rounds ran again for 2015/16. NGET decided in August 2016 not to procure DSBR for 2016/17, and Ofgem removed the cost-recovery arrangements for 2017/18 on 7 March 2017. Costs were recovered through Balancing Services Use of System charges.'),
 (OHA, 'The Offshore Hybrid Asset (OHA) pilot is an Ofgem scheme for new offshore assets that combine offshore wind transmission with an interconnector to another country, with a revenue regime modelled on the interconnector cap and floor. The pilot opened for applications from September to October 2022. Two Non-Standard Interconnectors, both developed by National Grid Ventures, qualified: LionLink to the Netherlands and Nautilus to Belgium. In November 2024 Ofgem granted both a pilot cap and floor regime in principle at the Initial Project Assessment, set further regime parameters in April 2025 (a narrow cap and floor over 25 years), moved the date by which they must be operating to the end of 2035 in August 2025, and in September 2026 consulted on applying the Third Window timelines and incentives framework to them.'),
]
DESCR = [dict(mechanism_id=a, summary_paragraph=b, record_status='proposed') for a, b in DESC]
cit('description', FID, 'summary_paragraph', GT, 'Table 1; sections 7 and 10', 'supports', 'high', 'Projects, dates, strike price basis, 15-year terms and transfer to LCCC.')
cit('description', FID, 'summary_paragraph', FIDGOV, 'page summary', 'supports', 'high', 'Eight awards on 23 April 2014; signed with the Secretary of State.')
cit('description', FID, 'summary_paragraph', FIDNEWS, 'page text', 'supports', 'medium', 'Levy Control Framework budget and maximum strike prices.')
cit('description', SBR, 'summary_paragraph', O4, 'Background; Our decision', 'supports', 'high', 'Approval December 2013, last-resort use, 2017/18 removal.')
cit('description', SBR, 'summary_paragraph', O5, 'slide 4', 'supports', 'high', 'Three 2014/15 stations.')
cit('description', SBR, 'summary_paragraph', O3, 'letter', 'supports', 'high', 'About 3.5 GW de-rated for 2016/17.')
cit('description', SBR, 'summary_paragraph', O6, 'Background', 'supports', 'medium', 'Costs recovered through BSUoS (stated for tender option payments; the cost decisions treat all costs alike).')
cit('description', DSBR, 'summary_paragraph', O4, 'footnote 2; Our decision', 'supports', 'high', 'Service definition and 2017/18 removal.')
cit('description', DSBR, 'summary_paragraph', O5, 'slides 8 and 9', 'supports', 'high', '2014/15 contracting and 2015/16 tender rounds.')
cit('description', DSBR, 'summary_paragraph', O3, 'letter', 'supports', 'high', 'No DSBR procured for 2016/17.')
cit('description', OHA, 'summary_paragraph', H3, 'Background and Decision', 'supports', 'high', 'Window dates, projects, 2035 condition.')
cit('description', OHA, 'summary_paragraph', H1, 'Decision', 'supports', 'high', 'In principle approval, November 2024.')
cit('description', OHA, 'summary_paragraph', H2, 'Introduction', 'supports', 'high', 'Narrow cap and floor, 25-year regime, further parameters April 2025.')
cit('description', OHA, 'summary_paragraph', H4, 'paras 1.1 to 1.3', 'supports', 'high', 'Asset definition and September 2026 consultation.')

SCH = [
 dict(mechanism_id=FID, legal_basis='Energy Act 2013 (investment contracts under the Secretary of State statement published with each contract)', allocation_method='application_window',
  max_agreement_length='P15Y',
  eligibility_summary='Renewable projects that passed the three FIDeR phases: wind, biomass conversion and dedicated biomass CHP; 16 qualified for binding applications and eight received contracts.',
  notes='Agreements run 15 years for the offshore wind and CHP projects; the Drax unit 1 and Lynemouth contracts are shown ending in 2027 (Grant Thornton Table 1), so the minimum length is left blank. Strike prices are PARAMETER_VALUES (2012 prices). Projects applied once; no later rounds.', record_status='proposed'),
 dict(mechanism_id=OHA, allocation_method='application_window', min_agreement_length='P25Y', max_agreement_length='P25Y',
  eligibility_summary='Offshore Hybrid Assets: assets that combine offshore wind transmission in the connecting country with an interconnector linking it to GB. The pilot covers Non-Standard Interconnectors (generation located in the connecting country).',
  notes='Narrow cap and floor regime for the two pilot projects only, built on the interconnector cap and floor (MEC-0120); a licence period of 25 years. The legal basis was not stated in the sources read.', record_status='proposed'),
]
cit('scheme_info', FID, 'legal_basis', FIDGOV, 'page summary', 'supports', 'medium', 'Page names the Energy Act 2013 as the legal basis and a Secretary of State statement with each contract; the section was not read.')
cit('scheme_info', FID, 'allocation_method', GT, 'section 7 (Phases 1 to 3)', 'supports', 'medium', 'Phased applications ranked against an available budget, then contracts; judged to fit application_window.')
cit('scheme_info', FID, 'max_agreement_length', GT, 'Table 1', 'supports', 'high', '15 years for the offshore wind and CHP contracts.')
cit('scheme_info', FID, 'eligibility_summary', FIDNEWS, 'page text', 'supports', 'high', '16 qualifying projects by technology; eight awarded (GT para 2.3).')
cit('scheme_info', FID, 'notes', GT, 'Table 1', 'supports', 'high', 'Contract lengths and end dates.')
cit('scheme_info', OHA, 'allocation_method', H3, 'Background', 'supports', 'medium', 'Pilot open for applications September to October 2022.')
cites('scheme_info', OHA, ['min_agreement_length', 'max_agreement_length'], H2, 'section 3 (25-year licence period)', 'high', 'Cap and floor applies over a 25-year regime duration.')
cit('scheme_info', OHA, 'eligibility_summary', H4, 'paras 1.1 and 1.2', 'supports', 'high', 'Definition of OHAs, NSIs and MPIs.')
cit('scheme_info', OHA, 'notes', H2, 'Introduction', 'supports', 'high', 'Applies only to the two pilot NSIs.')

SCH_ED = [
 ('MEC-0116', 'allocation_method', '', 'issued_on_application'),
 ('MEC-0116', 'eligibility_summary', '', 'Renewable generating stations accredited by Ofgem under the Renewables Obligation Order 2015; the scheme is closed to new capacity from 1 April 2017 (grace periods to 31 March 2019). Suppliers are the obligated parties.'),
 ('MEC-0117', 'allocation_method', '', 'issued_on_application'),
 ('MEC-0117', 'indexation', '', 'cpi'),
 ('MEC-0117', 'eligibility_summary', '', 'Installations of up to 5 MW (2 kW for micro CHP) using solar PV, wind, hydro, anaerobic digestion or micro CHP, accredited by Ofgem; closed to new applicants from 1 April 2019 with limited exceptions.'),
]
cit('scheme_info', 'MEC-0116', 'allocation_method', 'SRC-0072', 'scheme page', 'supports', 'medium', 'Ofgem accredits stations and issues ROCs on application; judged to fit issued_on_application.')
cit('scheme_info', 'MEC-0116', 'eligibility_summary', 'SRC-0072', 'scheme page', 'supports', 'high', 'Accreditation by Ofgem; closure to new capacity.')
cit('scheme_info', 'MEC-0116', 'eligibility_summary', 'SRC-0076', 'Closure and grace periods', 'supports', 'high', 'Closed to most new applications on 31 March 2017; grace periods to 31 March 2019.')
cit('scheme_info', 'MEC-0117', 'allocation_method', 'SRC-0078', 'scheme page', 'supports', 'medium', 'Ofgem processes FIT accreditation applications; judged to fit issued_on_application.')
cit('scheme_info', 'MEC-0117', 'indexation', FT, 'page text', 'supports', 'high', 'Tariffs adjusted by CPI of 3.4% from 1 April 2026.')
cit('scheme_info', 'MEC-0117', 'eligibility_summary', 'SRC-0078', 'scheme page', 'supports', 'high', 'Technologies, 5 MW (2 kW micro CHP) limit and closure from 1 April 2019.')
cit('mechanism', 'MEC-0116', 'acronym', 'SRC-0072', 'scheme page title', 'supports', 'high', 'Page title uses RO.')
cit('mechanism', 'MEC-0117', 'acronym', 'SRC-0078', 'scheme page title', 'supports', 'high', 'Page title uses FIT.')
cit('mechanism', 'MEC-0116', 'commodity', 'SRC-0072', 'scheme page', 'supports', 'medium', 'Certificates are issued per MWh of eligible renewable electricity; active_power by project convention.')
cit('mechanism', 'MEC-0117', 'commodity', 'SRC-0078', 'scheme page', 'supports', 'medium', 'Tariffs are paid per kWh generated and exported; active_power by project convention.')

# ---------------------------------------------------------------- milestones
MIL = []


def mil(mech, typ, date, prec, st, s, note):
    m = 'MIL-%06d' % (500 + len(MIL))
    MIL.append(dict(milestone_id=m, mechanism_id=mech, sub_market_id='', milestone_type=typ, milestone_date=date,
                    date_precision=prec, date_status=st, source_id=s, notes=note, record_status='proposed'))
    cit('milestone', m, 'milestone_date', s, '', 'supports', 'high' if prec == 'day' else 'medium', note)


mil(FID, 'application_window_opened', '2013-03-01', 'month', 'actual', GT, 'The Invitation to Participate (Update 1) was published in March 2013; Phase 1 ran March to June 2013.')
mil(FID, 'results_published', '2014-04-23', 'day', 'actual', GT, 'DECC announced the eight Investment Contract awards on 23 April 2014 (the GOV.UK page says the same).')
mil(FID, 'first_contract_signed', '2014-05-01', 'month', 'actual', GT, 'All contracts were signed in May 2014 (laid before Parliament on 4 June 2014, SRC-1351).')
mil(SBR, 'launched', '2013-12-01', 'month', 'actual', O4, 'The Authority approved the NGET application to introduce SBR and DSBR in December 2013; first service winter 2014/15. An approval date, not a first delivery date.')
mil(SBR, 'closed', '2017-03-07', 'day', 'actual', O4, 'Ofgem direction removing SBR and DSBR cost recovery for 2017/18; the last winter procured was 2016/17.')
mil(DSBR, 'launched', '2013-12-01', 'month', 'actual', O4, 'The Authority approved the NGET application to introduce SBR and DSBR in December 2013; first service winter 2014/15. An approval date, not a first delivery date.')
mil(DSBR, 'closed', '2017-03-07', 'day', 'actual', O4, 'Ofgem direction removing SBR and DSBR cost recovery for 2017/18; NGET had already decided not to procure DSBR for 2016/17.')
mil(OHA, 'application_window_opened', '2022-09-01', 'month', 'actual', H3, 'Pilot open for applications from September 2022.')
mil(OHA, 'application_window_closed', '2022-10-01', 'month', 'actual', H3, 'Applications closed in October 2022 (day not stated); two eligible projects went to the IPA.')
mil(OHA, 'results_published', '2024-11-12', 'day', 'actual', H1, 'IPA decision: LionLink and Nautilus granted a Pilot OHA regime in principle.')
mil('MEC-0116', 'application_window_closed', '2017-04-01', 'day', 'actual', 'SRC-0072', 'Closed to new generating capacity from 1 April 2017 (Ofgem wording; DESNZ says most new applications closed on 31 March 2017).')
mil('MEC-0116', 'application_window_closed', '2019-03-31', 'day', 'actual', 'SRC-0076', 'End of the limited grace periods that extended the deadline for certain projects.')
mil('MEC-0116', 'closed', '2037-01-01', 'year', 'planned', 'SRC-0076', 'Generators leave the scheme between 2027 and 2037; 2037 is the last year stated.')
mil('MEC-0117', 'application_window_closed', '2019-04-01', 'day', 'actual', 'SRC-0078', 'Closed to new applicants from 1 April 2019, with exceptions for grid or radar delay grace periods and MCS-FIT installations commissioned before that date.')

# ---------------------------------------------------------------- parameter values
PAR = []


def par(mech, parameter, value, unit, s, qual='', tech='', vf='', vt='', asof='', base='', notes=''):
    pid = 'PAR-%06d' % (1450 + len(PAR))
    PAR.append(dict(parameter_value_id=pid, mechanism_id=mech, sub_market_id='', order_type_id='', parameter=parameter, qualifier=qual, technology=tech, zone='',
                    value=value, unit=unit, price_base_year=base, valid_from=vf, valid_to=vt, as_of_date=asof, value_status='final', source_id=s, notes=notes, record_status='proposed'))
    return pid


RO_TAB = [('2009-10', '37.19', '0.097'), ('2010-11', '36.99', '0.111'), ('2011-12', '38.69', '0.124'), ('2012-13', '40.71', '0.158'), ('2013-14', '42.02', '0.206'),
 ('2014-15', '43.30', '0.244'), ('2015-16', '44.33', '0.290'), ('2016-17', '44.77', '0.348'), ('2017-18', '45.58', '0.409'), ('2018-19', '47.22', '0.468'),
 ('2019-20', '48.78', '0.484'), ('2020-21', '50.05', '0.471'), ('2021-22', '50.80', '0.492'), ('2022-23', '52.88', '0.491'), ('2023-24', '59.01', '0.469'), ('2024-25', None, '0.491')]
for yr, bo, ob in RO_TAB:
    y0 = int(yr[:4])
    vf, vt = '%d-04-01' % y0, '%d-03-31' % (y0 + 1)
    main = RO if yr == '2009-10' else 'SRC-0075'
    row = yr.replace('-', ' to ') if yr != '2009-10' else '2009-2010'
    if bo:
        p = par('MEC-0131', 'buy_out_price', bo, 'gbp_per_roc', main, qual='GB', vf=vf, vt=vt, notes='Ofgem table, England, Wales and Scotland.')
        cit('parameter_values', p, 'value', main, 'buy-out price table, row ' + row, 'supports', 'high', 'Buy-out price per ROC for the obligation period.')
        if yr != '2009-10' and yr != '2024-25':
            cit('parameter_values', p, 'value', RO, 'table, row ' + yr, 'supports', 'high', 'Second Ofgem page gives the same value.')
    p = par('MEC-0131', 'obligation_level', ob, 'roc_per_mwh', main, qual='GB', vf=vf, vt=vt, notes='Ofgem column England, Wales and Scotland; Northern Ireland has its own level.')
    cit('parameter_values', p, 'value', main, 'obligation level table, row ' + row, 'supports', 'high', 'Obligation level for the period (ROCs per MWh).')
    if yr != '2009-10' and yr != '2024-25':
        cit('parameter_values', p, 'value', RO, 'table, row ' + yr, 'supports', 'high', 'Second Ofgem page gives the same value.')

FIDER = [('Beatrice (SSE)', 'offshore_wind', '140'), ('Burbo Bank extension (DONG)', 'offshore_wind', '150'), ('Walney extension (DONG)', 'offshore_wind', '150'),
 ('Dudgeon (Statoil and Statkraft)', 'offshore_wind', '150'), ('Hornsea 1 (DONG)', 'offshore_wind', '140'), ('Teesside biomass CHP (MGT)', 'dedicated_biomass_chp', '125'),
 ('Drax unit 1 (Drax)', 'biomass_conversion', '105'), ('Lynemouth (RWE)', 'biomass_conversion', '105')]
for proj, tech, v in FIDER:
    p = par(FID, 'strike_price', v, 'gbp_per_mwh', GT, qual=proj, tech=tech, asof='2014-04-23', base='2012', notes='Strike price in 2012 prices from the evaluation Table 1; fixed for the contract term.')
    cit('parameter_values', p, 'value', GT, 'Table 1 (executive summary)', 'supports', 'high', 'Strike price in GBP/MWh (2012 prices) for this project.')
SBRC = [(SBR, 'winter 2014/15 SBR costs (capability, testing)', '29591677', O1), (DSBR, 'winter 2014/15 DSBR costs (set-up, administration, testing)', '1697006', O1),
 (SBR, 'winter 2015/16 SBR costs (capability, testing)', '28800802.05', O2), (DSBR, 'winter 2015/16 DSBR costs (set-up, administration, testing, utilisation)', '2308640.59', O2),
 (SBR, 'winter 2016/17 SBR costs (capability, testing, availability)', '119402163.32', O3)]
for m, q, v, s in SBRC:
    p = par(m, 'total_cost', v, 'gbp', s, qual=q, notes='Total reported by NGET; Ofgem made no adjustment.')
    cit('parameter_values', p, 'value', s, 'Table 1', 'supports', 'high', 'Ofgem table of costs NGET incurred.')
for lab, v in [('lower limit of the mutualisation trigger range, FIT year 17', '5764757'), ('higher limit of the mutualisation trigger range, FIT year 17', '57647573')]:
    p = par('MEC-0132', 'mutualisation_threshold', v, 'gbp', FD, qual=lab, vf='2026-04-01', vt='2027-03-31')
    cit('parameter_values', p, 'value', FD, 'Mutualisation Range (Article 38 (1) (d))', 'supports', 'high', 'Trigger range for FIT year 17 set by the Secretary of State.')

# ---------------------------------------------------------------- roles
MOR = []


def mor(mech, org, role, s, notes, vf=''):
    r = 'MOR-%06d' % (1270 + len(MOR))
    MOR.append(dict(role_id=r, mechanism_id=mech, sub_market_id='', org_id=org, role=role, platform_code='', valid_from=vf, valid_to='', source_id=s, notes=notes, record_status='proposed'))
    cit('mechanism_org_role', r, '*', s, '', 'supports', 'medium', notes)


mor(FID, 'ORG-0105', 'policy_owner', FIDGOV, 'DECC ran the FIDeR process and published the contracts; the Energy Act 2013 is the legal basis.')
mor(FID, 'ORG-0105', 'counterparty', FIDGOV, 'Contracts were signed on behalf of the Secretary of State for Energy and Climate Change; two biomass conversion contracts were still managed by DECC in October 2015 (SRC-1350).')
mor(FID, 'ORG-0005', 'counterparty', GT, 'Offshore wind and CHP contracts transferred to LCCC; August 2014 is given as a month only. Six of the eight had transferred by October 2015.', vf='2014-08-01')
mor(SBR, 'ORG-0107', 'operator', O4, 'NGET procured, tested and used SBR as the system operator of the time.')
mor(SBR, 'ORG-0008', 'regulator', O4, 'Ofgem approved the service, set cost recovery and reviewed the costs each winter.')
mor(DSBR, 'ORG-0107', 'operator', O4, 'NGET procured, tested and used DSBR as the system operator of the time.')
mor(DSBR, 'ORG-0008', 'regulator', O4, 'Ofgem approved the service, set cost recovery and reviewed the costs each winter.')
mor(OHA, 'ORG-0008', 'operator', H2, 'Ofgem sets and applies the pilot regime (framework, IPA and regime parameter decisions).')

# ---------------------------------------------------------------- eligibility
ELG = []


def elg(mech, ptype, role, cond, s, note):
    e = 'ELG-%06d' % (1100 + len(ELG))
    ELG.append(dict(eligibility_id=e, mechanism_id=mech, participant_type=ptype, participation_role=role, applies='yes', conditions=cond, notes='', record_status='proposed'))
    cit('eligibility', e, '*', s, '', 'supports', 'medium', note)


elg(FID, 'generation', 'provider', 'Renewable projects that passed the FIDeR phases (eight awarded)', GT, 'Contracts awarded to generators of wind, biomass conversion and biomass CHP.')
elg(SBR, 'generation', 'provider', 'Power stations tendered for contracts; in 2014/15 three stations were contracted', O5, 'SBR is a generation service (Ofgem footnote 1; slides).')
elg(DSBR, 'demand', 'provider', 'Large electricity users and aggregators who shift or shed demand on instruction', O4, 'DSBR is a demand-side service (Ofgem footnote 2).')
elg('MEC-0116', 'generation', 'provider', 'Stations accredited by Ofgem; closed to new capacity from 1 April 2017', 'SRC-0072', 'Accredited stations receive ROCs.')
elg('MEC-0116', 'supplier', 'charged_party', 'Licensed suppliers must present ROCs or pay the buy-out price', 'SRC-0072', 'Ofgem scheme page: suppliers present ROCs or pay into the buy-out fund.')
elg('MEC-0117', 'generation', 'provider', 'Accredited installations of up to 5 MW (2 kW micro CHP); closed to new applicants from 1 April 2019', 'SRC-0078', 'Ofgem FIT page.')
elg('MEC-0117', 'supplier', 'charged_party', 'FIT licensees pay the tariffs; all licensed suppliers share the cost through levelisation', 'SRC-0078', 'Ofgem FIT page: licensees pay; Ofgem levelises across suppliers.')

# ---------------------------------------------------------------- relationships
REL = []


def rel(a, b, typ, s, notes):
    r = 'REL-%04d' % (460 + len(REL))
    REL.append(dict(relationship_id=r, from_mechanism_id=a, to_mechanism_id=b, relationship_type=typ, valid_from='', valid_to='', source_id=s, notes=notes, record_status='proposed'))
    cit('mechanism_relationship', r, '*', s, '', 'supports', 'medium', notes)


rel(FID, 'MEC-0031', 'variant_of', GT, 'The Investment Contracts were described as an early form of Contracts for Difference, run as a proof of concept for the CfD.')
rel(FID, 'MEC-0127', 'funded_by', FIDGOV, 'Once transferred to LCCC the contracts are treated like other CfDs; the page makes transfer depend on regulations letting suppliers pay the counterparty. Medium confidence: the CfD supplier obligation levy is not named for FIDeR contracts.')
rel(SBR, 'MEC-0125', 'funded_by', O6, 'NGET recovered SBR and DSBR costs through Balancing Services Use of System charges (stated for tender option payments; the cost decisions treat all costs alike).')
rel(DSBR, 'MEC-0125', 'funded_by', O6, 'NGET recovered SBR and DSBR costs through Balancing Services Use of System charges (stated for tender option payments; the cost decisions treat all costs alike).')
rel(OHA, 'MEC-0120', 'variant_of', H4, 'The pilot uses the cap and floor model; Ofgem proposes the Third Window framework for the two pilot projects.')

# ---------------------------------------------------------------- lookups
LKT = [dict(code='biomass_conversion', label='Biomass conversion', definition='A coal-fired generating unit converted to burn biomass. A technology type in the FID Enabling for Renewables investment contracts and the CfD.', source_id=GT)]
LKP = [dict(code='total_cost', label='Total cost incurred', definition='The total cost a body reports it incurred for a service in a period, as submitted for cost recovery (for example NGET for SBR and DSBR in a winter). Unit gbp. Qualify by service and period.', source_id=O1)]

# ---------------------------------------------------------------- write
write('SOURCES', SRC)
write('CITATIONS', CIT)
write('MECHANISM', MECH)
write('DESCRIPTION', DESCR)
write('SCHEME_INFO', SCH)
write('SCHEME_INFO_edits', SCH_ED)
write('MILESTONE', MIL)
write('PARAMETER_VALUES', PAR)
write('MECHANISM_ORG_ROLE', MOR)
write('ELIGIBILITY', ELG)
write('MECHANISM_RELATIONSHIP', REL)
write('LK_TECHNOLOGY', LKT)
write('LK_PARAMETER', LKP)
