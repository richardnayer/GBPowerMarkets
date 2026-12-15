"""Build the R-071 drafts (DSO details for SP Energy Networks North West, MEC-0094..0103) in apply_research.py format.

Writes research/drafts/R-071/ and research/drafts/R-071/optional/. Reads CSV/ only for headers; never writes to CSV/.
Run:  python research/drafts/R-071/build_r071.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'
ST = 'SRC-0014'    # SP ENW Distribution Flexibility Services Procurement Statement, April 2026 (31 pages; printed page = PDF page)
REP = 'SRC-0700'   # SP ENW Distribution Flexibility Services Procurement Report, May 2026 (29 pages)
A2 = 'SRC-0701'    # SP ENW Appendix 2 Technical Specification, Flexibility Services Monthly Tenders 2026 (31 pages; PDF page = document page + 1)
PS = 'SRC-0702'    # SP ENW Flexibility procurement and dispatch process steps, v1.0 January 2026 (4 pages)
PD = 'SRC-0026'    # FMR-PD v4.2


def header(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(hdr)])
    print('wrote', os.path.relpath(path, ROOT), len(rows))


CITS = []
_n = [6000]


def cite(t, k, f, s, loc, note, support='supports', conf='high', store=None):
    store = CITS if store is None else store
    cid = 'CIT-%06d' % _n[0]
    _n[0] += 1
    store.append(dict(citation_id=cid, table_name=t, record_key=k, field_name=f, source_id=s, locator=loc,
                      support=support, confidence=conf, quote_or_note=note))


FAM = {
    'MEC-0094': dict(short='OU-15', prod='Operational Utilisation', kind='dispatchable', resp=15),
    'MEC-0096': dict(short='OU-2', prod='Operational Utilisation', kind='dispatchable', resp=2),
    'MEC-0098': dict(short='PR', prod='Peak Reduction', kind='scheduled', resp=None),
    'MEC-0100': dict(short='SU', prod='Scheduled Utilisation', kind='scheduled', resp=None),
    'MEC-0102': dict(short='VA OU-15', prod='Variable Availability + Operational Utilisation', kind='dispatchable', resp=15),
    'MEC-0103': dict(short='VA OU-2', prod='Variable Availability + Operational Utilisation', kind='dispatchable', resp=2),
}
IDS = list(FAM)

# ------------------------------------------------------------------ SOURCES
SRC = [
    dict(source_id='SRC-0700', title='SP Electricity North West Distribution Flexibility Services Procurement Report, May 2026',
         publisher='ORG-0018',
         url='https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/document-library/ofgem-dfp-reporting/distribution-flexibility-services-procurement-report-2026.pdf',
         source_type='primary', doc_type='other', version_or_date='2026-05', accessed_date=TODAY,
         notes='SP ENW annual SLC 31E report for 2025/26 (29 pages, read in full as PDF text). Page numbers are the "n of 29" footers. p.3 Table 1 (tendered and contracted MW by product and tender round), p.4 Table 2 (MWh dispatched by product), p.5-6 first month-ahead tenders and Table 3 (earlier rounds), p.8 Table 4 (2025/26 delivery) and the Hattersley bespoke contract, p.9 Table 5 (monthly tender summary), p.24-26 participation criteria, pay-as-bid pricing and dispatch.',
         reuse_terms='terms not checked in this run (R-019).'),
    dict(source_id='SRC-0701', title='SP Electricity North West Flexibility Services Monthly Tenders 2026, Appendix 2 Technical Specification (ITT 115146)',
         publisher='ORG-0018',
         url='https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/monthly-tender/itt111546---sp-enw-flexibility-services-monthly-tenders-2026---appendix-2---technical-specification.pdf',
         source_type='primary', doc_type='service_terms', version_or_date='2026', accessed_date=TODAY,
         notes='Technical specification of the 2026 monthly tender invitation (31 pages; the cover says ITT 115146 and the file name ITT111546). Page numbers are PDF pages (document page plus 1). PDF p.2 index; p.4-8 definitions; p.9-10 conditions precedent and minimum requirements; p.11-14 dispatchable and pre-scheduled services, availability declarations and method of dispatch; p.19-21 performance criteria (Tables 3-1 and 3-2); p.23-24 section 4 product parameters table (checked as page images). Footnote on PDF p.13: the VAOU product is not procured in monthly tenders. The tables cover all four products. The PDF metadata date is 16 December 2025.',
         reuse_terms='terms not checked in this run (R-019).'),
    dict(source_id='SRC-0702', title='SP Electricity North West Flexibility procurement and dispatch process steps (v1.0, January 2026)',
         publisher='ORG-0018',
         url='https://www.enwl.co.uk/globalassets/future-energy/dso/reports/dso-governance/flexibility-procurement-and-dispatch-process-steps.pdf',
         source_type='primary', doc_type='other', version_or_date='2026-01', accessed_date=TODAY,
         notes='Four-page internal summary published for transparency. Section 3.2 procurement steps, section 3.3.1 self-dispatch of peak reduction and scheduled utilisation, section 3.3.2 API dispatch of OU and OUVA, week-ahead notification for OUVA, merit-order dispatch through the ANM/network management system, section 3.4 settlement.',
         reuse_terms='terms not checked in this run (R-019).'),
]

# ------------------------------------------------------------------ MECHANISM edits
MECH_EDITS = []
for m, d in FAM.items():
    MECH_EDITS.append((m, 'status_as_of', '', TODAY))
    MECH_EDITS.append((m, 'direction', 'both', 'up'))
    cite('mechanism', m, 'status', ST, 'PDF p.10-11 (sections 3.3.2, 3.3.3) and p.14 (Table 4)',
         'The April 2026 statement lists %s among the four standard products for 2026/27 and gives it a requirement in Table 4.' % d['prod'] +
         ('' if d['resp'] is None else ' It does not list a separate product per response time: providers declare 2 or 15 minutes in pre-qualification, so the %s family is live as the provider-declared option, not as a separate tender (proposal Q2).' % d['short']),
         conf='high' if d['resp'] is None else 'medium')
    cite('mechanism', m, 'status_as_of', ST, 'PDF p.10-11', 'Date of the review of the 2026/27 statement.')
    cite('mechanism', m, 'direction', ST, 'PDF p.22 (section 4.3 c)',
         'A provider must be able to deliver a net reduction in demand or an increase in export as seen by the network. That is the up direction in this database (less demand or more generation); no down service is described.')
    cite('mechanism', m, 'direction', A2, 'PDF p.10 (section 2.1)',
         'The technical specification repeats that the services procured are a decrease in demand (import) or an increase in generation (export).')
cite('mechanism', 'MEC-0103', 'name', ST, 'PDF p.11 (section 3.3.3, Figure 5 and text)',
     'SP ENW says Variable Availability and Operational Utilisation response times are either 2 or 15 minutes, and the product name is Variable Availability + Operational Utilisation; with FMR-PD Table 3 (VA OU-2) this confirms the family name. The old sub-market name still lacks the word Utilisation (see SUB-000056). Closes the question in the old R-011.')
cite('mechanism', 'MEC-0103', 'name', PD, 'Table 3 (PDF p.7), variant VA OU-2', 'FMR-PD defines VA OU-2 as the 2-minute variant of variable availability plus operational utilisation.')

# ------------------------------------------------------------------ SUB_MARKET edits
SUB_EDITS = []
MONTHLY = {'SUB-000047': 'MEC-0094', 'SUB-000049': 'MEC-0096', 'SUB-000051': 'MEC-0098', 'SUB-000053': 'MEC-0100'}
LONG = {'SUB-000048': 'MEC-0094', 'SUB-000050': 'MEC-0096', 'SUB-000052': 'MEC-0098', 'SUB-000054': 'MEC-0100',
        'SUB-000055': 'MEC-0102', 'SUB-000056': 'MEC-0103'}
OLDNAME = {'SUB-000047': 'Operational Utilisation + 15 mins', 'SUB-000048': 'Operational Utilisation + 15 mins',
           'SUB-000049': 'Operational Utilisation + 2 mins', 'SUB-000050': 'Operational Utilisation + 2 mins',
           'SUB-000051': 'Peak Reduction', 'SUB-000052': 'Peak Reduction (PR)',
           'SUB-000053': 'Scheduled Utilisation', 'SUB-000054': 'Scheduled Utilisation (SU)',
           'SUB-000055': 'Variable Availability Operational Utilisation + 15 mins',
           'SUB-000056': 'Variable Availability Operational + 2 mins'}
NEWNAME = {'SUB-000047': 'Operational Utilisation, 15 min: monthly tenders', 'SUB-000048': 'Operational Utilisation, 15 min: long-term tenders',
           'SUB-000049': 'Operational Utilisation, 2 min: monthly tenders', 'SUB-000050': 'Operational Utilisation, 2 min: long-term tenders',
           'SUB-000051': 'Peak Reduction: monthly tenders', 'SUB-000052': 'Peak Reduction: long-term tenders',
           'SUB-000053': 'Scheduled Utilisation: monthly tenders', 'SUB-000054': 'Scheduled Utilisation: long-term tenders',
           'SUB-000055': 'Variable Availability + Operational Utilisation, 15 min: long-term tenders',
           'SUB-000056': 'Variable Availability + Operational Utilisation, 2 min: long-term tenders'}
MNOTE = ('Monthly (month-ahead) tenders: requirements and ceiling prices are published each calendar month and the contracted delivery is expected in the following month (SRC-0014 PDF p.10). '
         'The first monthly tender was published in January 2026 for delivery in February 2026; the February and March 2026 tenders drew two bids (both rejected as uneconomical) and nothing was contracted in 2025/26 (SRC-0700 p.5, p.9). '
         'The statement does not give the contract length, so the existing band week_to_month (delivery in the month after the tender) is left as it is. Peak Reduction, Scheduled Utilisation and Operational Utilisation are the three monthly products; Variable Availability + Operational Utilisation is not procured monthly (SRC-0014 PDF p.10; SRC-0701 PDF p.13 footnote).')
LNOTE = ('Long-term (bi-annual) tenders: SP ENW moves them from spring and autumn to summer and winter for 2026/27; they cover requirements to the end of RIIO-ED2 on 31 March 2028 across LV, HV and EHV, use all four products and take about four months from tender opening to award (SRC-0014 PDF p.8, p.22). '
         'The summer 2026 round: tender opens 15 June, bidding 7 to 21 September, contracts awarded 21 October (PDF p.10, p.22). '
         'Contracts differ in length (the CEM tool proposes the optimum length per zone, PDF p.26); the autumn and spring 2025 rounds produced contracts running October 2025 to March 2028 (SRC-0700 p.5). The existing band month_to_year (up to a year) is therefore not supported for at least some contracts and is not changed here (proposal Q4).')
for sid, m in list(MONTHLY.items()) + list(LONG.items()):
    monthly = sid in MONTHLY
    SUB_EDITS.append((sid, 'name', OLDNAME[sid], NEWNAME[sid]))
    SUB_EDITS.append((sid, 'procurement_frequency', '', 'monthly' if monthly else 'seasonal'))
    SUB_EDITS.append((sid, 'status_as_of', '', TODAY))
    SUB_EDITS.append((sid, 'notes', '', MNOTE if monthly else LNOTE))
    if monthly:
        cite('sub_market', sid, 'name', ST, 'PDF p.10 (section 3.3.2)', 'Monthly tenders carry Peak Reduction, Scheduled Utilisation and Operational Utilisation; the sub-market is renamed to say so (the old names came from the R-008 week-to-month bands).')
        cite('sub_market', sid, 'procurement_frequency', ST, 'PDF p.10 (section 3.3.2)', 'Tender requirements are issued each calendar month.')
        cite('sub_market', sid, 'procurement_frequency', REP, 'p.5 and p.9', 'Monthly tenders launched in January 2026; February and March 2026 tenders were run.', conf='high')
        cite('sub_market', sid, 'contract_length_band', ST, 'PDF p.10 (section 3.3.2)',
             'Delivery is expected in the month after the tender, which is consistent with the existing week_to_month band, but the statement gives no contract length.', support='context', conf='medium')
    else:
        cite('sub_market', sid, 'name', ST, 'PDF p.8, p.10 (sections 3.3.1, 3.3.3)', 'Long-term (biannual) tenders use all four standard products.')
        cite('sub_market', sid, 'procurement_frequency', ST, 'PDF p.8 and p.22 (sections 3.3.1, 4.2)',
             'Long-term tenders are run twice a year, in summer and winter; stored as seasonal (held once or twice a year ahead of a season).', conf='medium')
        if m in ('MEC-0102', 'MEC-0103'):
            cite('sub_market', sid, 'contract_length_band', ST, 'PDF p.8 and p.10',
                 'No band is set. The statement gives no contract length for VAOU; it is procured in the long-term tenders only.', support='context', conf='low')
        else:
            cite('sub_market', sid, 'contract_length_band', REP, 'p.5 (section 3.1) and p.6 (Table 3)',
                 'Contracts from the 2025 rounds run from October 2025 to March 2028 (more than a year), and Table 3 lists services contracted in 2023 and 2024 rounds still delivering in 2025/26. A month_to_year band does not fit these (proposal Q4).',
                 support='contradicts', conf='medium')
    cite('sub_market', sid, 'status_as_of', ST, 'PDF p.10-11', 'The April 2026 statement describes this tender route for 2026/27.')
    cite('sub_market', sid, 'notes', ST, 'PDF p.8, p.10, p.22, p.26', 'Tender route, timetable, contract length and band notes.')

# ------------------------------------------------------------------ MARKET_INFO edits
MI_EDITS = []
TENDER = ('Tendering (SRC-0014): bids are made on ElectronConnect after commercial and technical qualification; SP ENW assesses them with the ENA Common Evaluation Methodology (CEM) tool against a guide (ceiling) price for each zone and may hold post-quotation negotiation or best-and-final-offer meetings; bids above the ceiling are rejected (PDF p.23; SRC-0700 p.25). The contract is the ENA standard flexibility agreement, version 3 (PDF p.24). Settlement is on measured delivery from minute-by-minute (or agreed equivalent) metering, counted in full minutes (PDF p.20; SRC-0701 PDF p.15); the DSO commercial team settles and the FSP approves the settlement report (SRC-0702 section 3.4).')
NOTES = {
    'MEC-0094': 'Operational Utilisation, 15-minute response. In long-term and monthly tenders (SRC-0014 PDF p.10). Availability window all year, 24/7 (PDF p.15). No availability payment, so no availability declarations are needed: the service is assumed available for the full contracted capacity unless the provider says otherwise (SRC-0701 PDF p.13). The contract response time is 15 minutes unless the provider confirms 2-minute capability in technical pre-qualification, which makes it OU-2 (see MEC-0096); the statement lists one OU requirement of 75.2 MW for 2026/27 without splitting it by response time (PDF p.4, p.11, p.14). ',
    'MEC-0096': 'Operational Utilisation, 2-minute response: the provider declares 2-minute capability in technical pre-qualification, otherwise the contract defaults to 15 minutes (SRC-0014 PDF p.11); the maximum response time in the specification is 15 minutes and faster responses score higher in bid review (SRC-0701 PDF p.6, p.10, p.24). In long-term and monthly tenders; availability window all year, 24/7 (SRC-0014 PDF p.10, p.15). No availability payment. The 75.2 MW OU requirement for 2026/27 is one figure for both response times (see MEC-0094). ',
    'MEC-0098': 'Peak Reduction: a reduction in peak demand over time, which can come from long-term energy efficiency measures (no dispatch is issued for these; the provider keeps demand below an agreed baseline) or from a pre-agreed schedule (SRC-0014 PDF p.11; SRC-0701 PDF p.11-13). In long-term and monthly tenders. Availability windows are set per requirement, generally summer April to October and winter October to March (SRC-0014 PDF p.15). The 608.47 MW Peak Reduction requirement for 2026/27 includes the SU and VAOU requirements (PDF p.14 note), and the 2025/26 report says the same of its Peak Reduction volumes (SRC-0700 p.3). ',
    'MEC-0100': 'Scheduled Utilisation: the delivery time is agreed in advance and the provider delivers to that schedule; SP ENW uses it for its LV requirements (SRC-0014 PDF p.11). In long-term and monthly tenders. The 2026/27 requirement is 4.03 MW at secondary substations (141 LV locations in the autumn 2025 round), which LV distributed resources or customers can meet (PDF p.14, p.19-20; SRC-0700 p.7). Availability windows are set per requirement (PDF p.15). ',
    'MEC-0102': 'Variable Availability + Operational Utilisation, 15-minute response: contracted capacity whose availability is refined nearer the event; the DNO pays utilisation for what it uses (SRC-0014 PDF p.11). Long-term tenders only: VAOU is not procured in monthly tenders (SRC-0014 PDF p.10; SRC-0701 PDF p.13). Availability declarations and agreements are made at least a week before the following week (the Availability Refinement Period), and the availability payment is then based on the agreed availability capacity (SRC-0701 PDF p.13); the DSO technical team notifies the assets needed for the next week or releases them (SRC-0702 section 3.3.2). The statement lists one VAOU requirement of 604.44 MW for 2026/27 without splitting it by response time (PDF p.14). ',
    'MEC-0103': 'Variable Availability + Operational Utilisation, 2-minute response: provider declares 2-minute capability in technical pre-qualification, otherwise 15 minutes applies (SRC-0014 PDF p.11). Long-term tenders only (SRC-0014 PDF p.10; SRC-0701 PDF p.13). Availability is refined a week ahead as for VA OU-15 (see MEC-0102), which shares the 604.44 MW requirement for 2026/27. ',
}
for m, d in FAM.items():
    MI_EDITS.append((m, 'market_structure', '', 'single_buyer'))
    MI_EDITS.append((m, 'pricing_rule', '', 'pay_as_bid'))
    MI_EDITS.append((m, 'notes', '', NOTES[m] + TENDER))
    cite('market_info', m, 'market_structure', ST, 'PDF p.20-24 (sections 3.5, 4.1-4.8)',
         'SP ENW is the only buyer: it publishes requirements, qualifies providers and awards contracts on ElectronConnect.', conf='medium')
    cite('market_info', m, 'pricing_rule', ST, 'PDF p.23 (section 4.6)', 'SP ENW operates a pay-as-bid strategy; the CEM tool gives the guide price above which flexibility is deemed uneconomic.')
    cite('market_info', m, 'pricing_rule', REP, 'p.25 (section 5.3)', 'The 2025/26 report repeats pay-as-bid pricing and says bids above the ceiling price are rejected.')
    cite('market_info', m, 'notes', ST, 'PDF p.4, p.8-11, p.14-15, p.19-20, p.23-24', 'Tender process, products, requirement MW, availability windows, ceiling-price method and contract.', conf='high')
    cite('market_info', m, 'notes', A2, 'PDF p.6, p.10, p.13, p.15, p.24', 'Specification wording on response time, availability declarations, settlement metering and the VAOU monthly exclusion.', conf='high')
    avail = d['prod'].startswith('Variable')
    cite('market_info', m, 'availability_payment', A2, 'PDF p.23 (section 4, payment structure)',
         'SP ENW product parameters: payment structure is %s.' % ('availability and utilisation' if avail else 'utilisation only'))
    cite('market_info', m, 'utilisation_payment_unit', A2, 'PDF p.23 (section 4)', 'Utilisation payment unit is pounds per MWh.')
    if avail:
        cite('market_info', m, 'availability_payment_unit', A2, 'PDF p.23 (section 4)', 'Availability payment unit is pounds per MW per hour; the availability period is a settlement period.')
for m in ('MEC-0094', 'MEC-0096'):
    MI_EDITS.append((m, 'delivery_window_start', '', '00:00'))
    MI_EDITS.append((m, 'delivery_window_end', '', '24:00'))
    for f in ('delivery_window_start', 'delivery_window_end'):
        cite('market_info', m, f, ST, 'PDF p.15 (section 3.4, availability windows)', 'The availability window for Operational Utilisation is all year, 24/7.')

# ------------------------------------------------------------------ TECHNICAL edits
TE_EDITS = []
MINCAP = {'MEC-0094': '0.01', 'MEC-0096': '0.01', 'MEC-0102': '0.01', 'MEC-0103': '0.01', 'MEC-0100': '0.005', 'MEC-0098': '0.005'}
TNOTE = {
    'dispatchable': ('Utilisation instructions are normally sent by API and/or email at the DNO\'s discretion; a provider that cannot use either may be offered an OU instruction through a DNO-owned remote terminal unit at the substation (SRC-0701 PDF p.14). The control room or the ANM system can also dispatch remotely, choosing contracts from the merit order in SP ENW\'s Operational Decision-Making Framework (SRC-0702 section 3.3.2). An instruction carries a requested MW and start time and can be adjusted or ended with a STOP instruction; no payment is made during ramp-up, and delivery must stop if communications are lost (SRC-0701 PDF p.14-17). Delivery must be sustainable for at least 30 minutes (minimum utilisation time) but shorter instructions are paid for the time actually requested and delivered (PDF p.10). A recovery period between service windows is agreed at contract award where needed (PDF p.10). Providers must pass API integration testing on ElectronConnect to bid for API-dispatched products (PDF p.17). Where a provider has not confirmed 2-minute capability the contracted response is 15 minutes (SRC-0014 PDF p.11).'),
    'scheduled': ('No dispatch instruction is issued: the contract sets the forward schedule and the provider delivers it itself (self-dispatch); the provider keeps demand below the contracted baseline (SRC-0702 section 3.3.1; SRC-0701 PDF p.10, p.14; SRC-0014 PDF p.7). Delivery must be sustainable for at least 30 minutes (minimum utilisation time; SRC-0701 PDF p.24).'),
}
for m, d in FAM.items():
    TE_EDITS.append((m, 'min_capacity_mw', '', MINCAP[m]))
    cite('technical', m, 'min_capacity_mw', A2, 'PDF p.9 (section 2 b) and p.23 (section 4, minimum aggregate unit size)',
         {'0.01': 'Minimum aggregate unit size for directly contracted resources is 10 kW for this product. There is no minimum for individual sites inside an aggregated portfolio, only for the portfolio total.',
          '0.005': 'Minimum aggregate unit size is %s. Stored as the lowest threshold.' % ('5 kW for Scheduled Utilisation (currently offered at LV zones only)' if m == 'MEC-0100' else '10 kW at HV or EHV zones and 5 kW at LV zones for Peak Reduction')}[MINCAP[m]],
         conf='high' if m != 'MEC-0098' else 'medium')
    cite('technical', m, 'min_capacity_mw', ST, 'PDF p.22 (section 4.3 b)', 'Statement: at least 10 kW on EHV and HV products and 5 kW for all LV products; no limit on sub-sites of an aggregated portfolio.', conf='high')
    if d['kind'] == 'dispatchable':
        TE_EDITS.append((m, 'dispatcher', '', 'operator'))
        TE_EDITS.append((m, 'dispatch_method', '', 'operator_instruction'))
        cite('technical', m, 'dispatcher', PS, 'Section 3.3.2', 'For the operational dispatch products SP ENW issues the event notification to the provider by API.')
        cite('technical', m, 'dispatch_method', A2, 'PDF p.14 (section 3.6)', 'Instructions are issued as standard through an API and/or email; the DNO may also dispatch remotely.')
        cite('technical', m, 'max_time_to_full_delivery_s', ST, 'PDF p.11 (section 3.3.3)',
             'Operational dispatch products require a maximum response time of 15 minutes; providers confirm 2 or 15 minutes in pre-qualification, defaulting to 15.' + (' The existing value 120 is the 2-minute option and rests on the provider declaring it.' if d['resp'] == 2 else ''),
             conf='high' if d['resp'] == 15 else 'medium')
        cite('technical', m, 'max_time_to_full_delivery_s', A2, 'PDF p.6 (definition of Maximum Response Time) and p.24 (section 4)',
             'Maximum response time is 15 minutes for operational utilisation and VAOU; faster declared response times score higher in bid review.' + (' The specification does not set a 2-minute value itself.' if d['resp'] == 2 else ''),
             conf='high' if d['resp'] == 15 else 'medium')
    else:
        TE_EDITS.append((m, 'dispatcher', '', 'self'))
        TE_EDITS.append((m, 'dispatch_method', '', 'self_dispatch'))
        cite('technical', m, 'dispatcher', PS, 'Section 3.3.1', 'For peak reduction and scheduled utilisation the forward view is in the contract and the provider is responsible for self-dispatching the volume.')
        cite('technical', m, 'dispatch_method', PS, 'Section 3.3.1', 'Non-operational dispatch: the provider self-dispatches the contracted volume.')
        cite('technical', m, 'dispatch_method', ST, 'PDF p.7 (section 3.2)', 'API-based dispatch from SP ENW is not required for Peak Reduction and Scheduled Utilisation; the provider delivers to an agreed forward schedule.')
        cite('technical', m, 'max_time_to_full_delivery_s', A2, 'PDF p.6 and p.24', 'No maximum response time for the pre-scheduled products (existing value not_applicable agrees).', conf='high')
    TE_EDITS.append((m, 'notes', '', TNOTE[d['kind']]))
    cite('technical', m, 'notes', A2, 'PDF p.10, p.14-17, p.24', 'Dispatch, instruction, minimum utilisation time and recovery wording.')
    cite('technical', m, 'notes', PS, 'Sections 3.3.1 and 3.3.2', 'Self-dispatch or API dispatch roles.')

# ------------------------------------------------------------------ ELIGIBILITY
EL = []
_e = [500]
for m, d in FAM.items():
    cond = ('The resource must be in or locatable within a constraint management zone (connected there, or installed one month before delivery starts); minimum size %s; the provider completes commercial and technical qualification on ElectronConnect, signs the standard flexibility agreement and must be able to deliver a net demand reduction or export increase (SRC-0014 PDF p.22-23; SRC-0701 PDF p.9-10).'
            % {'0.01': '10 kW of flexible capacity (portfolio total for aggregators)', '0.005': ('5 kW (LV)' if m == 'MEC-0100' else '10 kW at HV/EHV zones and 5 kW at LV zones')}[MINCAP[m]])
    for ptype, applies, note in (
            ('generation', 'yes', 'Generators exporting more than 16 A per phase need a long-term parallel connection and G59/G99 compliance, and smaller ones G83/G98 (SRC-0701 PDF p.9).'),
            ('storage', 'yes', 'Electricity storage is named alongside generation in the connection requirements (SRC-0701 PDF p.9, p.5 definition of flexible resource).'),
            ('demand', 'yes', 'Demand reduction is the core of the service; energy efficiency measures can provide Peak Reduction (SRC-0014 PDF p.11).')):
        eid = 'ELG-%06d' % _e[0]
        _e[0] += 1
        EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role='provider', applies=applies,
                       conditions=cond, notes='', record_status='proposed'))
        cite('eligibility', eid, 'applies', A2, 'PDF p.5 (definitions), p.9-10 (sections 2, 2.1)', note, conf='high' if ptype != 'storage' else 'medium')
        cite('eligibility', eid, 'conditions', ST, 'PDF p.22-23 (sections 4.3, 4.4)', 'Participation criteria and the ElectronConnect qualification steps.')

# ------------------------------------------------------------------ PARAMETER_VALUES
PV = []
_p = [700]


def pv(m, param, qual, value, unit, src, loc, note, status='final', sub='', vf='', vt='', asof='', store=None, counter=None):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sub, parameter=param, qualifier=qual, value=value, unit=unit,
                   valid_from=vf, valid_to=vt, as_of_date=asof, value_status=status, source_id=src, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', src, loc, note)


GRACE_NOTE = 'Table 3-2 of the 2026 monthly-tender technical specification (SRC-0701 PDF p.21); it lists all four products although VAOU is not procured monthly. Settlement applies by performance band (Table 3-1, PDF p.19-20); validity dates are not stated.'
GF = {'MEC-0094': 10, 'MEC-0096': 10, 'MEC-0098': 5, 'MEC-0100': 5, 'MEC-0102': 5, 'MEC-0103': 5}
PM = {'MEC-0094': 2, 'MEC-0096': 2, 'MEC-0098': 3, 'MEC-0100': 3, 'MEC-0102': 3, 'MEC-0103': 3}
for m, d in FAM.items():
    pv(m, 'utilisation_grace_factor', d['prod'] + ' utilisation payments', GF[m], 'percent', A2, 'PDF p.21 (Table 3-2)',
       'Delivery within this tolerance below the requested MW is paid in full. ' + GRACE_NOTE)
    pv(m, 'performance_multiplier', d['prod'] + ' utilisation payments', PM[m], 'multiplier', A2, 'PDF p.21 (Table 3-2)',
       'Payment is cut by this many percent for each 1 percent of under-delivery below the grace factor, down to the lower band limit (64 percent of requested for PR, SU and VAOU; 45 percent for OU); below that no payment. ' + GRACE_NOTE)
for m in ('MEC-0102', 'MEC-0103'):
    pv(m, 'availability_grace_factor', 'VAOU availability payments', 5, 'percent', A2, 'PDF p.21 (Table 3-2) and p.13 (section 3.5.1)',
       'Tolerance on agreed availability capacity against the capacity the DNO requested in the availability refinement period (worked example PDF p.21). ' + GRACE_NOTE)
for m in IDS:
    pv(m, 'min_continuous_delivery', 'minimum utilisation time', 30, 'minute', A2, 'PDF p.10 (section 2.1 f), p.24 (section 4)',
       'A provider must be able to deliver for at least 30 minutes when dispatched; the DNO may issue shorter instructions and then pays only for the time and level requested and delivered.')
REQ = [('MEC-0094', 75.2, 'Operational Utilisation requirement 2026/27, for both response times (OU-15 and OU-2 not split)', 'PDF p.4 (Table 2) and p.14 (Table 4)', '2,217,728'),
       ('MEC-0102', 604.44, 'Variable Availability + Operational Utilisation requirement 2026/27, for both response times (VA OU-15 and VA OU-2 not split)', 'PDF p.4 (Table 2) and p.14 (Table 4)', '3,913,798'),
       ('MEC-0098', 608.47, 'Peak Reduction requirement 2026/27, which includes the Scheduled Utilisation and VAOU requirements (not additive)', 'PDF p.4 (Table 2) and p.14 (Table 4 note)', '4,039,570'),
       ('MEC-0100', 4.03, 'Scheduled Utilisation requirement 2026/27 (secondary substations, LV)', 'PDF p.4 (Table 2), p.14 and p.19-20', '125,772')]
for m, v, q, loc, gbp in REQ:
    pv(m, 'target_capacity', q, v, 'mw', ST, loc,
       'Sum of 2026/27 capacity required by product across 412 requirements (683.67 MW in total across Cumbria, Lancashire and Greater Manchester). The statement also gives %s GBP as the total ceiling price available for the product; that is a total, not a price, and is not stored as a value. Requirements on the Open Data Portal take precedence.' % gbp,
       status='forecast', vf='2026-04-01', vt='2027-03-31', asof='2026-04-01')
TENDER_Q = {'OU': ('MEC-0094', 'Operational Utilisation'), 'VAOU': ('MEC-0102', 'Variable Availability + Operational Utilisation'),
            'PR': ('MEC-0098', 'Peak Reduction'), 'SU': ('MEC-0100', 'Scheduled Utilisation')}
TAB1 = [('OU', 374.70, 0.26, 150.40, 0.0, None), ('VAOU', 449.36, 5.52, 1422.43, 0.0, None),
        ('PR', 451.68, 0.20, 1437.46, 2.01, 2.00), ('SU', 2.33, 0.06, 15.03, 0.0, None)]
SPLIT = ' Operational Utilisation and VAOU are not split by response time in the report, so the value sits on the %s family and covers both response times.'
TNOTE1 = 'Table 1 of the May 2026 report (tendered and contracted requirements by round; contracts run to 2028). Peak Reduction volumes duplicate Scheduled Utilisation and VAOU.'
for key, t1, c1, t2, c2, bes in TAB1:
    m, nm = TENDER_Q[key]
    extra = SPLIT % FAM[m]['short'] if key in ('OU', 'VAOU') else ''
    if key == 'PR':
        continue   # Peak Reduction tendered volumes duplicate SU and VAOU (report Table 1 note), so they are not stored
    pv(m, 'target_capacity', nm + ': tendered in the spring 2025 round', t1, 'mw', REP, 'p.3 (Table 1)', TNOTE1 + extra, asof='2026-05-01')
    pv(m, 'target_capacity', nm + ': tendered in the autumn 2025 round', t2, 'mw', REP, 'p.3 (Table 1)', TNOTE1 + extra, asof='2026-05-01')
for key, t1, c1, t2, c2, bes in TAB1:
    m, nm = TENDER_Q[key]
    extra = SPLIT % FAM[m]['short'] if key in ('OU', 'VAOU') else ''
    pv(m, 'capacity_procured', nm + ': contracted from the spring 2025 round', c1, 'mw', REP, 'p.3 (Table 1)', TNOTE1 + extra, asof='2026-05-01')
    pv(m, 'capacity_procured', nm + ': contracted from the autumn 2025 round', c2, 'mw', REP, 'p.3 (Table 1)', TNOTE1 + extra, asof='2026-05-01')
    if bes is not None:
        pv(m, 'capacity_procured', nm + ': contracted from the bespoke tender (Hattersley generator turn-down, 6 MW to 4 MW)', bes, 'mw', REP, 'p.3 (Table 1) and p.8 (section 3.4.1)',
           'A one-off tender for delivery 1 October 2025 to 30 April 2026 (24/7) to avoid curtailing flexible connections while a damaged cable near Hattersley was repaired; the generator reduced output from 6 MW to 4 MW.', asof='2026-05-01')
DELIV = {'OU': 0.09, 'VAOU': 0.48, 'PR': 2.0, 'SU': 0.06}
for key, v in DELIV.items():
    m, nm = TENDER_Q[key]
    extra = SPLIT % FAM[m]['short'] if key in ('OU', 'VAOU') else ''
    pv(m, 'capacity_procured', nm + ': contracted for delivery in 2025/26', v, 'mw', REP, 'p.8 (Table 4)',
       'Table 4 of the May 2026 report: actual contracted services for the 2025/26 delivery year against a predicted requirement of 195.92 MW in total.' + extra,
       vf='2025-04-01', vt='2026-03-31', asof='2026-05-01')
DISP = {'OU': (0.24, ''), 'VAOU': (6.15, ''), 'PR': (8736, ' The Peak Reduction figure is almost all the Hattersley bespoke generator turn-down (8,736 MWh; report p.8).'), 'SU': (43.20, '')}
for key, (v, extra2) in DISP.items():
    m, nm = TENDER_Q[key]
    extra = SPLIT % FAM[m]['short'] if key in ('OU', 'VAOU') else ''
    pv(m, 'energy_dispatched', nm + ': dispatched in 2025/26', v, 'mwh', REP, 'p.4 (Table 2) and p.26 (section 5.5)',
       'Table 2 of the May 2026 report: flexibility volume dispatched by product in 2025/26 (8,786 MWh in total, more than double the 4,349 MWh of 2024/25).' + extra2 + extra,
       vf='2025-04-01', vt='2026-03-31', asof='2026-05-01')

# ------------------------------------------------------------------ LK_PARAMETER (new codes)
LKP = [
    dict(code='availability_grace_factor', label='Availability grace factor',
         definition='The share of a requested availability capacity that a provider may fall short of when it agrees its availability with the buyer, before the performance multiplier reduces the availability payment (SP Electricity North West: 5 percent for variable availability products).',
         source_id=A2),
    dict(code='energy_dispatched', label='Energy dispatched',
         definition='The energy delivered by providers under a mechanism or product in a period, as reported by the buyer (for example MWh dispatched by a DNO in a regulatory year).',
         source_id=REP),
]

# ------------------------------------------------------------------ MILESTONES
MS = []
_m = [220]


def ms(mid, sub, mtype, date, prec, status, src, note, loc, conf='high', mstore=None, cstore=None):
    mil = 'MIL-%06d' % _m[0]
    _m[0] += 1
    (MS if mstore is None else mstore).append(dict(milestone_id=mil, mechanism_id=mid, sub_market_id=sub, milestone_type=mtype, milestone_date=date, date_precision=prec,
                                                   date_status=status, source_id=src, notes=note, record_status='proposed'))
    cite('milestone', mil, '*', src, loc, note, conf=conf, store=cstore)


for sid, m in MONTHLY.items():
    ms(m, sid, 'launched', '2026-01-01', 'month', 'actual', REP,
       'SP ENW launched its first month-ahead tenders in January 2026 for delivery in February 2026 (first day of the month stored). The statement says monthly tenders are new for 2026/27.', 'p.5 (section 3.1) and p.9 (section 3.4.2)')
# summer 2026 round milestones go to an option (planned dates already passed, so they would add 12 validator warnings)
MS_OPT = []
CIT_OPT_MS = []
_ms_main_last = _m[0]
for sid, m in LONG.items():
    ms(m, sid, 'application_window_opened', '2026-06-15', 'day', 'planned', ST,
       'Summer 2026 long-term tender opens 15 June (timetable in the April 2026 statement; not confirmed as held).', 'PDF p.10 and p.22 (Figure 4)', mstore=MS_OPT, cstore=CIT_OPT_MS)
for sid, m in LONG.items():
    ms(m, sid, 'results_published', '2026-10-21', 'day', 'planned', ST,
       'Summer 2026 long-term tender contracts awarded 21 October (timetable in the April 2026 statement; not confirmed as held).', 'PDF p.10 and p.22 (Figure 4)', mstore=MS_OPT, cstore=CIT_OPT_MS)

# ------------------------------------------------------------------ roles (confirmations only)
for rid, what in (('MOR-000193', 'ElectronConnect as market platform'), ('MOR-000194', 'ElectronConnect as dispatch platform (API, with ANM/RTU dispatch for some services)'),
                  ('MOR-000199', 'ElectronConnect as market platform'), ('MOR-000200', 'ElectronConnect as dispatch platform'),
                  ('MOR-000205', 'ElectronConnect as market platform'), ('MOR-000206', 'ElectronConnect as dispatch platform'),
                  ('MOR-000211', 'ElectronConnect as market platform'), ('MOR-000212', 'ElectronConnect as dispatch platform'),
                  ('MOR-000217', 'ElectronConnect as market platform'), ('MOR-000218', 'ElectronConnect as dispatch platform'),
                  ('MOR-000220', 'ElectronConnect as market platform'), ('MOR-000221', 'ElectronConnect as dispatch platform')):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.7 and p.20-21 (sections 3.2, 3.5.1, 4.1)',
         'April 2026 statement confirms %s: the March 2024 contract ran 24 months, was extended a year to March 2027, and SP ENW will re-tender the platform service from March 2027. No change.' % what)
for rid in ('MOR-000192', 'MOR-000198', 'MOR-000204', 'MOR-000210', 'MOR-000216', 'MOR-000219'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.4 and p.24', 'SP Electricity North West runs the tenders for its own network and settles through its DSO team (SRC-0702 section 3.4). No change.')


# ------------------------------------------------------------------ write main drafts
def mk(table, rows):
    write(os.path.join(HERE, table + '.csv'), header(table), rows)


def mke(name, keyname, rows, folder=HERE):
    write(os.path.join(folder, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


mk('SOURCES', SRC)
mk('LK_PARAMETER', LKP)
mk('CITATIONS', CITS)
mk('ELIGIBILITY', EL)
mk('PARAMETER_VALUES', PV)
mk('MILESTONE', MS)
mke('MECHANISM', 'mechanism_id', MECH_EDITS)
mke('SUB_MARKET', 'sub_market_id', SUB_EDITS)
mke('MARKET_INFO', 'mechanism_id', MI_EDITS)
mke('TECHNICAL', 'mechanism_id', TE_EDITS)
print('CIT last', CITS[-1]['citation_id'], 'ELG', _e[0] - 1, 'PAR', _p[0] - 1, 'MIL', _m[0] - 1)
assert CITS[-1]['citation_id'] <= 'CIT-006449' and _p[0] - 1 <= 749 and _m[0] - 1 <= 239 and _e[0] - 1 <= 549

# ------------------------------------------------------------------ optional/
_n[0] = 6450


def opt(name, files, cits, edits=None):
    d = os.path.join(OPT, name)
    os.makedirs(d, exist_ok=True)
    for fn, (hdr, rows) in (files or {}).items():
        write(os.path.join(d, fn + '.csv'), hdr, rows)
    for fn, (key, rows) in (edits or {}).items():
        mke(fn, key, rows, d)
    write(os.path.join(d, 'CITATIONS.csv'), header('CITATIONS'), cits)


# 1. keep direction both (reverses the main edit; applied on top of it)
c1 = []
cite('mechanism', 'MEC-0094', 'direction', ST, 'PDF p.22 (section 4.3 c)', 'Option: keep both. The statement describes only demand-reduction and export-increase services, so this keeps the earlier unsourced value; not recommended.', support='context', conf='low', store=c1)
opt('direction_keep_both', None, c1, {'MECHANISM': ('mechanism_id', [(m, 'direction', 'up', 'both') for m in IDS])})

# 2. blank unsupported long-term bands
LT4 = ('SUB-000048', 'SUB-000050', 'SUB-000052', 'SUB-000054')
c2 = []
for sid in LT4:
    cite('sub_market', sid, 'contract_length_band', REP, 'p.5-6', 'Band month_to_year removed: contracts from the 2025 rounds run past one year and the statement gives no contract length.', support='context', conf='medium', store=c2)
opt('blank_long_term_bands', None, c2, {'SUB_MARKET': ('sub_market_id', [(s, 'contract_length_band', 'month_to_year', '') for s in LT4])})

# 3. long-term band gt_year
c3 = []
for sid in LT4:
    cite('sub_market', sid, 'contract_length_band', REP, 'p.5 (section 3.1)', 'Band gt_year: the 46 contracts from the 2025 rounds run from October 2025 to March 2028. Shorter long-term contracts may exist, so medium confidence.', conf='medium', store=c3)
opt('long_term_band_gt_year', None, c3, {'SUB_MARKET': ('sub_market_id', [(s, 'contract_length_band', 'month_to_year', 'gt_year') for s in LT4])})

# 4. combined requirement repeated on the 2-minute families
c4 = []
PV4 = []
_pp = 747
for m, v, q, loc in (('MEC-0096', 75.2, 'Operational Utilisation requirement 2026/27, for both response times (OU-15 and OU-2 not split); same figure as MEC-0094, not additive', 'PDF p.4 (Table 2) and p.14 (Table 4)'),
                     ('MEC-0103', 604.44, 'Variable Availability + Operational Utilisation requirement 2026/27, for both response times; same figure as MEC-0102, not additive', 'PDF p.4 (Table 2) and p.14 (Table 4)')):
    pid = 'PAR-%06d' % _pp
    _pp += 1
    PV4.append(dict(parameter_value_id=pid, mechanism_id=m, parameter='target_capacity', qualifier=q, value=v, unit='mw', valid_from='2026-04-01',
                    valid_to='2027-03-31', as_of_date='2026-04-01', value_status='forecast', source_id=ST,
                    notes='Same combined figure as the sibling response-time family; do not add the two.', record_status='proposed'))
    cite('parameter_values', pid, 'value', ST, loc, 'Combined requirement for both response times, repeated on this family so it shows a figure.', store=c4)
opt('requirement_on_both_response_times', {'PARAMETER_VALUES': (header('PARAMETER_VALUES'), PV4)}, c4)

# 5. aggregation level code
c5 = []
for m in IDS:
    cite('technical', m, 'aggregation_level', A2, 'PDF p.4, p.10 (definitions of Group and CMZ; section 2.1 a, b)',
         'A group of sites may be aggregated to offer a service, and each site or group must lie in one of the constraint management zones on the platform; portfolios carry a minimum on the total.', conf='medium', store=c5)
LKA = [dict(code='constraint_management_zone', label='Within one constraint management zone',
            definition='Assets can be combined into one site or group only if the group sits in one constraint management zone, an area of a distribution network defined by the DNO for its flexibility tenders.', source_id=A2)]
opt('aggregation_level', {'LK_AGGREGATION_LEVEL': (header('LK_AGGREGATION_LEVEL'), LKA)}, c5,
    {'TECHNICAL': ('mechanism_id', [(m, 'aggregation_level', '', 'constraint_management_zone') for m in IDS])})
# 6. summer 2026 round milestones (unconfirmed planned dates that have now passed)
for c in CIT_OPT_MS:
    pass
_n6 = 6470
for i, c in enumerate(CIT_OPT_MS):
    c['citation_id'] = 'CIT-%06d' % (_n6 + i)
opt('summer_2026_round_milestones', {'MILESTONE': (header('MILESTONE'), MS_OPT)}, CIT_OPT_MS)
print('opt CIT last', _n[0] - 1)
