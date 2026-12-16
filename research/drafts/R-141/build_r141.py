"""Build the R-141 drafts (NGED follow-ups: Sustain, SU_SPP, SU_SEP, FlexUp, Responder, Restore status)
in apply_research.py format. Writes research/drafts/R-141/ (main drafts) and research/drafts/R-141/optional/<name>/.
Reads CSV/ for headers and old values only; never writes to CSV/.
Run:  python research/drafts/R-141/build_r141.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
TODAY = '2026-12-16'


def read(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def header(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(hdr)])
    print('wrote', os.path.relpath(path, ROOT), len(rows))


def table(name, rows, base=HERE):
    write(os.path.join(base, name + '.csv'), header(name), rows)


def edits(name, keyname, rows, base=HERE):
    write(os.path.join(base, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


def old(name, keycol, key, field):
    for r in read(name):
        if r[keycol] == key:
            return r[field]
    raise KeyError((name, key))


SRC_ROW = {r['source_id']: r for r in read('SOURCES')}
NG_TERMS = SRC_ROW['SRC-0011']['reuse_terms']
ENA_TERMS = SRC_ROW['SRC-0028']['reuse_terms']

ST26, RP26, DD, ST25 = 'SRC-0011', 'SRC-0043', 'SRC-0450', 'SRC-0451'
ST24, RP24, RP25, ENA24, CDP, LIC = 'SRC-1800', 'SRC-1801', 'SRC-1802', 'SRC-1803', 'SRC-1804', 'SRC-1805'
ENA_FEB, ENA_2022 = 'SRC-0028', 'SRC-0029'

# ------------------------------------------------------------------ SOURCES
SOURCES = [
    dict(source_id=ST24, title='Distribution Flexibility Services Procurement Statement April 2024 (NGED)',
         publisher='ORG-0014', url='https://nationalgrid.co.uk/downloads-view-reciteme/662358',
         source_type='primary', doc_type='other', version_or_date='2024-04', accessed_date=TODAY,
         notes='NGED statement for 2024/25 (about 40 pages), read as a PDF. PDF p.8 (Figure 4) summarises the four legacy services Sustain, Secure, Dynamic and Restore; p.9 (Figures 6-7) maps them to the standard products (Sustain and Secure to Scheduled Utilisation specific and settlement periods, Dynamic to SAOU day ahead, Restore to OU 15 minutes); p.10 explains Sustain versus Secure and the settlement mechanics; p.15-16 (Tables 2-4) give LV Sustain, pre-fault and post-fault volumes and volumes per product; p.17-18 give weekly and long-term procedures and how Restore, Secure and Dynamic are utilised. Found through the National Grid download link reciteme/662358; the canonical dso.nationalgrid.co.uk URL is not known.',
         reuse_terms=NG_TERMS),
    dict(source_id=RP24, title='Distribution Flexibility Services Procurement Report May 2024 (NGED, regulatory year 2023/24)',
         publisher='ORG-0014', url='https://nationalgrid.co.uk/downloads-view-reciteme/662808',
         source_type='primary', doc_type='other', version_or_date='2024-05', accessed_date=TODAY,
         notes='NGED report for 2023/24, read as a PDF. PDF p.4-5: Table 1 (peak MW by product for Sustain, Secure, Dynamic and Restore; the text layer of the table is scrambled so no value is stored from it) and zone rows pairing Secure with Restore. Used only to show that Restore was procured in 2023/24.',
         reuse_terms=NG_TERMS),
    dict(source_id=RP25, title='Distribution Flexibility Services Procurement Report 2024-25 (NGED, v1.0)',
         publisher='ORG-0014',
         url='https://dso.nationalgrid.co.uk/downloads/15070/nged-distribution-flexibility-services-procurement-report-2024-25-v1-0.pdf',
         source_type='primary', doc_type='other', version_or_date='2025-05', accessed_date=TODAY,
         notes='NGED report for 2024/25, read as a PDF. PDF p.5 Table 1 (Sustain, Secure, Dynamic, Restore, SU_SPP, SU_SEP, SAOU_DA, OU_15; Table 1 read from a rendered image because the text layer is scrambled); p.15 long-term timeline (the September 2024 requirements include a Low Voltage SU_SPP service); p.28-31 Appendix 1 expands SU_SEP and SU_SPP and says Sustain and SU_SPP have pre-arranged periods and are not dispatched.',
         reuse_terms=NG_TERMS),
    dict(source_id=ENA24, title='Open Networks programme: Flexibility Products and Stackability, Review of standard flexibility products (December 2024)',
         publisher='ORG-0009',
         url='https://www.energynetworks.org/assets/images/202412-rationalisation-of-dso-flexibility-products-%281%29-%282%29.pdf',
         source_type='primary', doc_type='other', version_or_date='2024-12', accessed_date=TODAY,
         notes='Four-page ENA review of which standard flexibility products to retain or retire. Table 1 lists each product variant with the DSOs using it and the decision; Table 2 (PDF p.4) says NGED will stop procuring SU (Blocks) at the end of the 2024 procurement rounds and keep existing contracts until they expire, and that NGED had implemented SAOU day ahead in September 2024. The URL with the brackets written as %28 and %29 downloads; the unencoded URL returns HTTP 403 to automated clients. The Table 1 text layer is jumbled, so only the sentences of Table 2 are used.',
         reuse_terms=ENA_TERMS),
    dict(source_id=CDP, title='Flexibility - Trades Data and Results (NGED Connected Data Portal dataset)',
         publisher='ORG-0014', url='https://connecteddata.nationalgrid.co.uk/dataset/flexibility-trades-data-and-results',
         source_type='primary', doc_type='dataset', version_or_date='dataset modified 2026-12-16 (page and files read 2026-12-16)',
         accessed_date=TODAY,
         notes='CKAN dataset with 13 resources. Used here: LV Long Term Trade Parameters (Scheduled Utilisation - LV, 727 zones, trade 21 Sep to 2 Nov 2026 for 2027/28, DTD and DTU zones); Trade Results Summary (T10A long-term round, trade open 29 Sep 2025 to 1 Dec 2025, products Scheduled Availability Operational Utilisation Day Ahead Notice, the same with DTU/GTD Only for 28 zones, Operational Utilisation 15min Instruction and Scheduled Utilisation LV); Short Term Trade Parameters (SU_HV day ahead); Responder Trade Parameters and Responder Trade Results (Operational Utilisation - Responder, trade 27 Jul to 11 Sep 2026, delivery 1 Sep 2026 to 31 Mar 2027). Dispatch and day-ahead result files were not read.',
         reuse_terms='The dataset record names the NGED Open Data Licence (shown as WPD Open Data Licence in the record), classed Open; the licence is based on the Open Government Licence v3.0: copy, adapt and use commercially, acknowledging NGED as the source with the statement "Supported by NGED Open Data"; it excludes personal data, third-party rights and NGED logos and trademarks (licence text: SRC-1805). Values only; the files are not redistributed.'),
    dict(source_id=LIC, title='NGED Open Data Licence (December 2020 version)',
         publisher='ORG-0014', url='https://www.nationalgrid.co.uk/open-data-licence',
         source_type='primary', doc_type='service_terms', version_or_date='2020-12 (page read 2026-12-16)', accessed_date=TODAY,
         notes='Licence text for the datasets on the NGED Connected Data Portal marked Open; based on the Open Government Licence v3.0. Read for R-141 to state the reuse terms of SRC-1804.',
         reuse_terms='NGED Open Data Licence applies to Connected Data datasets marked Open: free to copy, publish, adapt and exploit commercially, with the attribution "Supported by NGED Open Data" and no use of NGED logos, design rights or trademarks; no warranty; English law. The licence page itself sits on the National Grid website (terms: SRC-1203).'),
]

# ------------------------------------------------------------------ CITATIONS helper
CITS = []
_n = [17000]


def cite(t, k, f, s, loc, note, support='supports', conf='high'):
    CITS.append(dict(citation_id='CIT-%06d' % _n[0], table_name=t, record_key=k, field_name=f, source_id=s,
                     locator=loc, support=support, confidence=conf, quote_or_note=note))
    _n[0] += 1


# ------------------------------------------------------------------ identifiers
M_SUST = 'MEC-0240'
S_SPP, S_SEP, S_SUST, S_RESP = 'SUB-001180', 'SUB-001181', 'SUB-001182', 'SUB-001183'

# ------------------------------------------------------------------ LOOKUP additions
LK_PARAMETER = [dict(code='whole_system_benefit', label='Whole-system benefit value',
                     definition='The value per MWh that a network operator attributes to the whole-system benefit of a service, and uses as the basis for pricing it (NGED prices FlexUp from the value of extra distributed generation access found in its Headroom project).',
                     source_id=ST26)]

# ------------------------------------------------------------------ MECHANISM: new row and edits
MECH_NEW = [dict(mechanism_id=M_SUST, name='NGED Sustain (legacy ENA product)', mechanism_class='dso_flexibility',
                 category='thermal_constraint', jurisdiction='gb', status='live', status_as_of=TODAY,
                 commodity='active_power', direction='up', standard_variant='legacy_sustain', record_status='proposed')]
MECH_EDITS = [
    ('MEC-0069', 'status', 'live', 'closed'),
    ('MEC-0069', 'status_as_of', '', TODAY),
]
cite('mechanism', 'MEC-0069', 'status', RP26, 'PDF p.6 (Table 1) and p.7-17 (zone tables)',
     'Restore has a dash in every Table 1 column for 2025/26 (no contracts in prior years, none tendered, none contracted) and no zone row of the 2025/26 report names Restore.', conf='medium')
cite('mechanism', 'MEC-0069', 'status', RP25, 'PDF p.5 (Table 1)',
     'For 2024/25 Restore shows 566.02 MW contracted in prior years and dashes everywhere else (nothing tendered or contracted that year); no zone row names it. It had zone rows in 2023/24 (SRC-1801).', conf='medium')
cite('mechanism', 'MEC-0069', 'status', ST24, 'PDF p.9 (Figures 6-7)',
     'NGED planned to move Restore to the standard Operational Utilisation 15-minute product and to stop procuring the old product once the transition completed; the replaced product is now closed.', conf='medium')
cite('mechanism', 'MEC-0069', 'status', ST26, 'PDF p.6 (Figure 3) and p.15',
     'The April 2026 statement names only SU, SAOU_DA and OU_15 for 2026/27; Restore is not a procured product.', conf='medium')
cite('mechanism', 'MEC-0069', 'status_as_of', RP26, 'PDF p.6 (Table 1)',
     'Status read from the May 2026 report and re-checked on 2026-12-16.', conf='medium')
cite('mechanism', M_SUST, 'name', ST24, 'PDF p.8 (Figure 4) and p.10',
     'NGED calls the service Sustain among its four legacy ENA services; the row name adds the owner and legacy.', conf='medium')
cite('mechanism', M_SUST, 'mechanism_class', RP25, 'PDF p.5 and p.28-31',
     'A distribution flexibility product reported by a DNO under Standard Licence Condition 31E (the report states this on PDF p.4): dso_flexibility.')
cite('mechanism', M_SUST, 'jurisdiction', RP25, 'PDF p.5 (Table 2 by licence area)',
     'Reported for NGED licence areas (East and West Midlands, South West, South Wales): `gb`.')
cite('mechanism', M_SUST, 'commodity', RP25, 'PDF p.5 (Table 1, MW)',
     'Capacities reported in MW, the active power basis of the table.', conf='medium')
cite('mechanism', M_SUST, 'category', ST24, 'PDF p.8 (Figure 4)',
     'Sustain is a scheduled constraint-management service; `thermal_constraint` is the project-wide DSO default (see the post-fault category rule in the proposal).', conf='medium')
cite('mechanism', M_SUST, 'direction', ST24, 'PDF p.15 (Table 2)',
     'Every Sustain row (0.4 kV, four licence areas) is DTD/GTU.', conf='medium')
cite('mechanism', M_SUST, 'standard_variant', ENA_2022, 'PDF p.9',
     'ENA definition of the legacy Sustain product (a pre-agreed change over an agreed period, utilisation-only payment); the variant is the legacy code, as for Dynamic, Secure and Restore.', conf='medium')
cite('mechanism', M_SUST, 'standard_variant', ST24, 'PDF p.8 (Figure 4)',
     'NGED lists Sustain as one of its four legacy services.', conf='medium')
cite('mechanism', M_SUST, 'status', RP26, 'PDF p.7-17 (Table 3 zone rows) and p.37',
     'The 2025/26 report still lists Sustain among the products of several HV zones, shows no Sustain volume in Table 1, and says non-standard legacy long-term products will cease in 2029: running under existing contracts.', conf='low')
cite('mechanism', M_SUST, 'status', RP25, 'PDF p.5 (Table 1 and Table 2)',
     'In 2024/25 Sustain had 3.08 MW contracted in prior years, 92.20 MW tendered and 2.38 MW contracted in the year, mostly low voltage.', support='context', conf='medium')
cite('mechanism', M_SUST, 'status_as_of', RP26, 'PDF p.7-17',
     'Status from the May 2026 report, re-checked on 2026-12-16.', conf='low')

# ------------------------------------------------------------------ SUB_MARKET
SUB_NEW = [
    dict(sub_market_id=S_SPP, mechanism_id='MEC-0072', sub_market_type='dso_sub_market',
         name='SU_SPP (Scheduled Utilisation, Specific Periods)', direction='up', external_code='SU_SPP',
         procurement_frequency='annual', status='live', status_as_of=TODAY,
         notes='NGED product code for Scheduled Utilisation with specific periods: low-voltage utilisation-only service with pre-arranged delivery windows common to all zones, so it needs no dispatch signal (SRC-1802 PDF p.28-31, SRC-0043 PDF p.38-40). It is the standard-name successor of Sustain (SRC-1800 PDF p.9-10). ENA lists the same variant as SU with utilisation periods in blocks (SRC-0028 Appendix A) and in December 2024 said NGED would retire procurement of SU (Blocks) at the end of the 2024 rounds, keeping existing contracts to expiry (SRC-1803 PDF p.4); NGED still reports SU_SPP volume for 2025/26, so the retirement is not confirmed in the NGED reports (R-249).',
         record_status='proposed'),
    dict(sub_market_id=S_SEP, mechanism_id='MEC-0072', sub_market_type='dso_sub_market',
         name='SU_SEP (Scheduled Utilisation, Settlement Periods)', direction='up', external_code='SU_SEP',
         status='live', status_as_of=TODAY,
         notes='NGED product code for Scheduled Utilisation with settlement periods: utilisation-only, fixed in the trade, with zone-specific windows (SRC-1802 PDF p.28; SRC-1800 PDF p.9-10). NGED said Secure transitions to this variant with the arming fee dropped (SRC-1800 PDF p.9). It appears in zone rows next to Secure and SU_HV (SRC-0043 PDF p.7-17) and was tendered in the weekly trades in 2024/25 (SRC-1802 PDF p.5). Procurement frequency is not stated for this code, so it is left blank.',
         record_status='proposed'),
    dict(sub_market_id=S_SUST, mechanism_id=M_SUST, sub_market_type='dso_sub_market', name='Sustain LT',
         direction='up', procurement_frequency='annual', status='live', status_as_of=TODAY,
         notes='Sustain was used mainly for low-voltage zones (0.4 kV), with delivery windows common to all zones, and was bought in the long-term round (SRC-1800 PDF p.10 and p.15).',
         record_status='proposed'),
    dict(sub_market_id=S_RESP, mechanism_id='MEC-0068', sub_market_type='dso_sub_market',
         name='OU Responder (storm response)', direction='down', delivery_start_date='2026-09-01',
         delivery_end_date='2027-03-31', status='live', status_as_of=TODAY,
         notes='NGED Responder: ahead of an extreme-weather event customers are asked to raise demand the day or evening before, so that later load transfers are less stressful; expected use two to three times a year, procured through OU_15 (SRC-0011 PDF p.18). The Connected Data Portal publishes a Responder product (Operational Utilisation - Responder) with HV zone parameters, and its 2026/27 results cover monthly 30-minute evening windows from September 2026 to March 2027 in four licence areas (SRC-1804).',
         record_status='proposed'),
]
for sid, f, loc, note, conf, sup in [
    (S_SPP, 'external_code', 'PDF p.28', 'Appendix 1 lists "Scheduled Utilisation - Specific Periods (SU_SPP)" among the products procured under the new naming.', 'high', 'supports'),
    (S_SPP, '*', 'PDF p.15, p.28-31', 'The September 2024 long-term requirements include a Low Voltage SU_SPP service; Sustain and SU_SPP are pre-arranged and not dispatched.', 'high', 'supports'),
    (S_SPP, 'direction', 'PDF p.15 (Table 2)', 'The Sustain rows, which SU_SPP succeeds, are DTD/GTU at 0.4 kV; SU_SPP itself carries no stated direction, hence medium.', 'medium', 'supports'),
]:
    src = RP25 if sid == S_SPP and f != 'direction' else ST24
    cite('sub_market', sid, f, src, loc, note, sup, conf)
cite('sub_market', S_SPP, '*', ST24, 'PDF p.9-10 (Figure 7 and text)',
     'Sustain and Secure are variants of the standard Scheduled Utilisation product (specific periods and settlement periods); Sustain has common windows across zones and is used for LV.', conf='medium')
cite('sub_market', S_SPP, '*', ENA_FEB, 'PDF p.18 (Appendix A)',
     'ENA defines SU - Specific Periods (utilisation period in blocks) and SU - Settlement Periods (utilisation period in settlement periods), both utilisation only, in GBP/MWh, minimum utilisation 30 minutes.', conf='high')
cite('sub_market', S_SPP, '*', ENA24, 'PDF p.4 (Table 2)',
     'NGED will not procure SU (Blocks) after the 2024 procurement rounds and keeps existing contracts until expiry. Blocks is ENA wording for the specific-periods variant, but NGED does not say so.', conf='low', support='context')
cite('sub_market', S_SPP, 'procurement_frequency', RP25, 'PDF p.15',
     'The Low Voltage SU_SPP requirement is published with the single annual long-term round (August 2024), with trades in September to November 2024 and a response deadline of January 2025.', conf='medium')
cite('sub_market', S_SPP, 'status', RP26, 'PDF p.6 (Table 1 and Table 2)',
     'SU_SPP has 3.24 MW contracted in prior years and in the reporting year 2025/26, with 21.94 MW forecast and tendered; the 2026/27 statement lists only SU_HV for the short-term product, so continuation after 2025/26 is not confirmed.', conf='medium')
cite('sub_market', S_SEP, 'external_code', RP25, 'PDF p.28',
     'Appendix 1 lists "Scheduled Utilisation - Settlement Periods (SU_SEP)".')
cite('sub_market', S_SEP, '*', ST24, 'PDF p.9-10',
     'Secure transitions to Scheduled Utilisation - Settlement Periods; the arming fee is dropped to make a utilisation-only product; Secure has zone-specific windows.', conf='high')
cite('sub_market', S_SEP, '*', RP25, 'PDF p.5 (Table 1)',
     'SU_SEP was tendered in the 2024/25 weekly trades (145.78 MW tendered, 2.50 MW contracted).', conf='medium')
cite('sub_market', S_SEP, '*', RP26, 'PDF p.6 (Table 1) and p.7-17',
     'SU_SEP has 310.57 MW forecast, 33.91 MW tendered and 1.66 MW contracted in 2025/26, and appears in zone rows with Secure and SU_HV.', conf='high')
cite('sub_market', S_SEP, 'direction', ST24, 'PDF p.13-15 (Table 1)',
     'The Secure rows, which SU_SEP succeeds, are DTD/GTU; SU_SEP itself carries no stated direction, hence medium.', conf='medium')
cite('sub_market', S_SEP, 'status', RP26, 'PDF p.6 (Table 1)',
     'Contracted volume in 2025/26 (1.66 MW), so contracts exist; not named in the April 2026 statement.', conf='medium')
cite('sub_market', S_SUST, '*', ST24, 'PDF p.8 (Figure 4), p.10, p.15 (Table 2)',
     'Sustain: scheduled constraint management with fixed delivery periods and a utilisation-only payment; used for LV zones with windows common to all zones; four LV licence-area rows.', conf='high')
cite('sub_market', S_SUST, 'procurement_frequency', RP25, 'PDF p.15',
     'LV requirements are in the annual long-term round (the SU_SPP service of the September 2024 round). Sustain itself is not named in that timeline, hence medium.', conf='medium')
cite('sub_market', S_SUST, 'status', RP26, 'PDF p.7-17 and p.37', 'See the status citations on the mechanism row.', support='context', conf='low')
cite('sub_market', S_RESP, '*', ST26, 'PDF p.18 (section 2.4.3)',
     'Responder asks customers to raise demand before a storm; used two to three times a year; procured through OU_15.', conf='high')
cite('sub_market', S_RESP, '*', CDP, 'Dataset page and Responder Trade Parameters / Results resources',
     'A Responder product (Operational Utilisation - Responder, HV responder zones) with results for 2026/27 (T10A): four licence areas, monthly windows September 2026 to March 2027.', conf='high')
cite('sub_market', S_RESP, 'direction', ST26, 'PDF p.18',
     'Increase in demand ahead of the event: demand turn up, `down` in this database.', conf='high')
cite('sub_market', S_RESP, 'delivery_start_date', CDP, 'Responder Trade Results (earliest Delivery Start Date 2026-09-01)',
     'First delivery date in the published 2026/27 results.', conf='high')
cite('sub_market', S_RESP, 'delivery_end_date', CDP, 'Responder Trade Results (latest Delivery End Date 2027-03-31)',
     'Last delivery date in the published 2026/27 results.', conf='high')
cite('sub_market', S_RESP, 'status', CDP, 'Responder Trade Results (created 2026-09-30)',
     'Results published 30 September 2026 with delivery from 1 September 2026, so delivering at 2026-12-16.', conf='medium')

SUB_EDITS = [
    ('SUB-000022', 'status', 'live', 'closed'),
    ('SUB-000022', 'status_as_of', '', TODAY),
    ('SUB-000027', 'external_code', '', 'SU_LV'),
    ('SUB-000151', 'notes', old('SUB_MARKET', 'sub_market_id', 'SUB-000151', 'notes'),
     'SAOU_DA for Demand Turn Up and Generation Turn Down (SRC-0450 p.20; 3 zones and 2.30 MW in SRC-0451 Table 4). FlexUp is NGED\'s DTU-based use case for reducing curtailment of low-carbon generation (23 zones, 52 GWh secured in the latest DTU tender, SRC-0011 p.17). NGED states no product code for FlexUp, but the 2025 long-term (T10A) trade results show a single product for DTU/GTD zones, "Scheduled Availability, Operational Utilisation - Day Ahead Notice - DTU/GTD Only", in 28 zones (SRC-1804), and 28 is the 5 DTU plus 23 FlexUp zones named in SRC-0450 p.26 and SRC-0011. FlexUp is therefore recorded as a use case of this sub-market, not a separate row (R-141).'),
]
cite('sub_market', 'SUB-000022', 'status', RP26, 'PDF p.6 (Table 1)', 'See the status citations on MEC-0069: no Restore volume in 2025/26.', conf='medium')
cite('sub_market', 'SUB-000022', 'status', ST24, 'PDF p.9 (Figure 7)', 'Restore moves to OU_15.', conf='medium')
cite('sub_market', 'SUB-000027', 'external_code', RP26, 'PDF p.38-39',
     'The Appendix 1 notes name SU_LV with SU_SPP as products with pre-arranged, non-dispatched periods. SU_LV is the 2025/26 report\'s own code for the low-voltage Scheduled Utilisation product; its relationship to SU_SPP is not explained (R-249).', conf='medium')
cite('sub_market', 'SUB-000151', 'notes', CDP, 'Trade Results Summary (T10A 2026/27, product DTU/GTD Only)',
     'The 28 distinct zone codes of this product (483 rows in T10A, 18 in T9A) match the 28 DTU/GTD zones of the 2026/27 statement; the mapping of FlexUp to this product is an inference from the counts.', conf='medium')
cite('sub_market', 'SUB-000151', 'notes', ST26, 'PDF p.17 (section 2.4.2)',
     'FlexUp: 23 zones, about half the network, 52 GWh secured in the latest DTU tender; first DSO to procure explicitly to reduce renewable curtailment.', conf='high')

# ------------------------------------------------------------------ MARKET_INFO, TECHNICAL (new rows)
MI_NEW = [
    dict(mechanism_id='MEC-0069', market_structure='single_buyer', availability_payment='no', utilisation_payment='yes',
         notes='Restore pays no availability payment, only a premium utilisation payment, and every availability declaration is accepted automatically (SRC-1800 PDF p.8 and p.17). Premium utilisation unit not stated.',
         record_status='proposed'),
    dict(mechanism_id=M_SUST, market_structure='single_buyer', availability_payment='no', utilisation_payment='yes',
         notes='Utilisation-only payment with fixed delivery periods (SRC-1800 PDF p.8); delivery windows are common to all zones (PDF p.10); periods are pre-arranged and need no dispatch signal (SRC-0043 PDF p.40).',
         record_status='proposed'),
]
cite('market_info', 'MEC-0069', 'availability_payment', ST24, 'PDF p.8 (Figure 4) and p.17', 'No availability payment; availability declarations accepted automatically.')
cite('market_info', 'MEC-0069', 'utilisation_payment', ST24, 'PDF p.8 (Figure 4)', 'A premium utilisation payment instead.')
cite('market_info', 'MEC-0069', 'market_structure', ST24, 'PDF p.7 and p.8', 'NGED buys the service alone through its Market Gateway: single buyer, as for NGED\'s other products (SRC-0011 PDF p.6 and p.21).', conf='medium')
cite('market_info', M_SUST, 'availability_payment', ST24, 'PDF p.8 (Figure 4)', 'Utilisation-only payment.')
cite('market_info', M_SUST, 'utilisation_payment', ST24, 'PDF p.8 (Figure 4)', 'Utilisation-only payment.')
cite('market_info', M_SUST, 'market_structure', ST24, 'PDF p.7 and p.8', 'NGED is the only buyer: single buyer, as for NGED\'s other products (SRC-0011 PDF p.6 and p.21).', conf='medium')
cite('market_info', M_SUST, 'notes', RP26, 'PDF p.39-40', 'Sustain and SU_SPP periods are pre-arranged, no dispatch signal, and a single block of time per day.')

TECH_NEW = [
    dict(mechanism_id='MEC-0069', min_capacity_mw='0', dispatcher='operator', dispatch_method='operator_instruction',
         post_fault='yes',
         notes='Restore supports restoration after rare fault conditions (SRC-1800 PDF p.8). Utilisation is triggered by network conditions and the provider responds as soon as possible after an API instruction (PDF p.18). min_capacity_mw 0: NGED sets no contractual minimum capacity (PDF p.10). pre_fault left blank.',
         record_status='proposed'),
    dict(mechanism_id=M_SUST, min_capacity_mw='0', pre_fault='yes',
         notes='LV Sustain is reported as pre-fault (SRC-1800 PDF p.16, Table 3, "pre-fault low voltage Sustain"). Periods are pre-arranged and are not dispatched (SRC-0043 PDF p.38-40), so dispatcher and dispatch_method are left blank. min_capacity_mw 0: NGED sets no contractual minimum capacity (SRC-1800 PDF p.10).',
         record_status='proposed'),
]
cite('technical', 'MEC-0069', 'post_fault', ST24, 'PDF p.8 (Figure 4)', 'Restore is the service that supports power restoration following rare fault conditions.')
cite('technical', 'MEC-0069', 'post_fault', ST24, 'PDF p.16 (Table 3)', 'The statement reports post-fault volumes separately from pre-fault volumes; Restore (OU) is the post-fault product in the ENA definitions.', support='context', conf='medium')
cite('technical', 'MEC-0069', 'dispatcher', ST24, 'PDF p.18', 'Utilisation is triggered in response to network conditions by NGED through the API.')
cite('technical', 'MEC-0069', 'dispatch_method', ST24, 'PDF p.18', 'Instruction sent via the API; the provider responds as soon as possible.')
cite('technical', 'MEC-0069', 'min_capacity_mw', ST24, 'PDF p.10', 'No contractual minimum capacity limit for participation.', conf='medium')
cite('technical', M_SUST, 'pre_fault', ST24, 'PDF p.16 (Table 3)', 'Table 3 has a column for pre-fault low voltage Sustain volumes (92.32 MW peak, 31,387.95 MWh).')
cite('technical', M_SUST, 'min_capacity_mw', ST24, 'PDF p.10', 'No contractual minimum capacity limit for participation.', conf='medium')

# ------------------------------------------------------------------ ELIGIBILITY, ROLES
ELG = [dict(eligibility_id='ELG-001280', mechanism_id=M_SUST, participant_type='generation', participation_role='provider', applies='yes',
            conditions='No contractual minimum capacity; low-voltage assets can take part (SRC-1800 PDF p.10 and p.15).', record_status='proposed'),
       dict(eligibility_id='ELG-001281', mechanism_id=M_SUST, participant_type='demand', participation_role='provider', applies='yes',
            conditions='No contractual minimum capacity; low-voltage assets can take part (SRC-1800 PDF p.10 and p.15).', record_status='proposed')]
for e in ('ELG-001280', 'ELG-001281'):
    cite('eligibility', e, 'applies', ST24, 'PDF p.10 and p.15 (Table 2)',
         'Sustain is bought from a wide range of providers with no contractual minimum capacity; its zones are 0.4 kV low-voltage zones.', conf='medium')

MOR = [dict(role_id='MOR-001450', mechanism_id=M_SUST, org_id='ORG-0014', role='operator', source_id=ST24,
            notes='NGED buys and operates the service (SRC-1800 PDF p.7-8).', record_status='proposed'),
       dict(role_id='MOR-001451', mechanism_id=M_SUST, org_id='ORG-0014', role='market_platform', platform_code='nged_market_gateway',
            source_id=ST24, notes='NGED launched the Market Gateway in 2023 as the entry point for registration and trading (SRC-1800 PDF p.7).',
            record_status='proposed')]
for m in ('MOR-001450', 'MOR-001451'):
    cite('mechanism_org_role', m, '*', ST24, 'PDF p.7-8', 'NGED as operator and the Market Gateway as platform.', conf='high')

# ------------------------------------------------------------------ RELATIONSHIPS (from = new product, to = the product it replaced)
REL = [
    dict(relationship_id='REL-0550', from_mechanism_id='MEC-0072', to_mechanism_id=M_SUST, relationship_type='replaces', source_id=ST24,
         notes='Sustain and Secure become variants of Scheduled Utilisation (specific and settlement periods); Sustain, with common windows across zones, is the basis of the specific-periods variant (PDF p.9-10). No start date is stated.', record_status='proposed'),
    dict(relationship_id='REL-0551', from_mechanism_id='MEC-0072', to_mechanism_id='MEC-0071', relationship_type='replaces', source_id=ST24,
         notes='NGED: "Our Secure product transitions to Scheduled Utilisation - Settlement Periods", dropping the arming fee (PDF p.9). No start date is stated.', record_status='proposed'),
    dict(relationship_id='REL-0552', from_mechanism_id='MEC-0070', to_mechanism_id='MEC-0067', relationship_type='replaces', source_id=ST24,
         notes='NGED: Dynamic transitions to Scheduled Availability + Operational Utilisation, day ahead, so the dispatch instruction moves from 15 minutes ahead to the day before (PDF p.9). No start date is stated.', record_status='proposed'),
    dict(relationship_id='REL-0553', from_mechanism_id='MEC-0068', to_mechanism_id='MEC-0069', relationship_type='replaces', source_id=ST24,
         notes='Figure 7 (PDF p.9) maps NGED Restore to Operational Utilisation, 15 minutes; the text does not describe this transition in words (medium). No start date is stated.', record_status='proposed'),
]
for r in REL:
    cite('mechanism_relationship', r['relationship_id'], '*', ST24, 'PDF p.9 (Figure 7)' if r['relationship_id'] in ('REL-0550', 'REL-0553') else 'PDF p.9 (text under Figure 7)',
         r['notes'], conf='medium' if r['relationship_id'] in ('REL-0550', 'REL-0553') else 'high')

# ------------------------------------------------------------------ PARAMETER_VALUES
PAR = []
_p = [2000]


def par(mech, sub, parameter, qualifier, value, unit, vf, vt, asof, status, src, loc, note, conf='high'):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    PAR.append(dict(parameter_value_id=pid, mechanism_id=mech, sub_market_id=sub, parameter=parameter, qualifier=qualifier,
                    value=value, unit=unit, valid_from=vf, valid_to=vt, as_of_date=asof, value_status=status,
                    source_id=src, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', src, loc, note, conf=conf)


Y2526 = ('2025-04-01', '2026-03-31', '2025-04-01')
Y2425 = ('2024-04-01', '2025-03-31', '2024-04-01')
Y2627 = ('2026-04-01', '2027-03-31', '2026-04-01')
par('MEC-0070', 'SUB-000151', 'capacity_procured', 'FlexUp: availability secured across 23 zones in the latest DTU long-term tender', '52000', 'mwh', *Y2627, 'final',
    ST26, 'PDF p.17 (section 2.4.2)', 'The statement gives 52 GWh (stored as MWh). The attachment to this sub-market follows the T10A trade results (SRC-1804).', conf='medium')
par('MEC-0070', '', 'capacity_procured', 'availability awarded in the latest long-term tender, all zones (about ten times the previous year)', '196000', 'mwh', *Y2627, 'final',
    RP26, 'PDF p.3 (executive summary)', 'The report gives 196 GWh of availability. Only SAOU_DA carries an availability payment, so it is attached to SAOU_DA; the report does not name the product.', conf='medium')
par('MEC-0070', 'SUB-000151', 'whole_system_benefit', 'FlexUp price basis: whole-system benefit of increased DER access (Headroom - Whole System Thinking project)', '97', 'gbp_per_mwh', *Y2627, 'final',
    ST26, 'PDF p.27 (section 4)', 'NGED prices FlexUp from a whole-system benefit of GBP 97/MWh found in its Headroom project.')
par('MEC-0070', 'SUB-000151', 'energy_dispatched', 'DTU trial: three zones, summer 2025 (about 3,800 events)', '498', 'mwh', *Y2526, 'final',
    RP26, 'PDF p.3 and p.5', 'NGED dispatched 498 MWh through about 3,800 events in the first Demand Turn Up trial across three zones; the trial product is taken as SAOU_DA DTU/GTD from the three zones of SRC-0451 Table 4.', conf='medium')
par('MEC-0072', S_SPP, 'capacity_procured', 'contracted in prior years', '3.24', 'mw', *Y2526, 'final', RP26, 'PDF p.6 (Table 1)', 'SU_SPP: 3.24 MW total peak contracted in prior years.')
par('MEC-0072', S_SPP, 'capacity_procured', 'contracted in the reporting year', '3.24', 'mw', *Y2526, 'final', RP26, 'PDF p.6 (Table 1)', 'SU_SPP: 3.24 MW total peak contracted in 2025/26 (21.94 MW tendered, 10.06 MW unmet).')
par('MEC-0072', S_SPP, 'target_capacity', 'forecast peak requirement in the delivery year', '21.94', 'mw', *Y2526, 'forecast', RP26, 'PDF p.6 (Table 1)', 'SU_SPP: total peak forecast in the Procurement Statement for 2025/26.')
par('MEC-0072', S_SEP, 'capacity_procured', 'contracted in the reporting year', '1.66', 'mw', *Y2526, 'final', RP26, 'PDF p.6 (Table 1)', 'SU_SEP: 1.66 MW contracted in 2025/26 (33.91 MW tendered, 33.67 MW unmet).')
par('MEC-0072', S_SEP, 'target_capacity', 'forecast peak requirement in the delivery year', '310.57', 'mw', *Y2526, 'forecast', RP26, 'PDF p.6 (Table 1)', 'SU_SEP: total peak forecast for 2025/26.')
par('MEC-0072', S_SEP, 'capacity_procured', 'contracted in the reporting year', '2.50', 'mw', *Y2425, 'final', RP25, 'PDF p.5 (Table 1)', 'SU_SEP: 2.50 MW contracted in 2024/25 (145.78 MW tendered).')
par(M_SUST, S_SUST, 'capacity_procured', 'contracted in prior years', '3.08', 'mw', *Y2425, 'final', RP25, 'PDF p.5 (Table 1)', 'Sustain: 3.08 MW total peak contracted in prior years, read from the rendered table.')
par(M_SUST, S_SUST, 'capacity_procured', 'contracted in the reporting year', '2.38', 'mw', *Y2425, 'final', RP25, 'PDF p.5 (Table 1)', 'Sustain: 2.38 MW contracted in 2024/25 (92.20 MW tendered).')
par('MEC-0069', 'SUB-000022', 'capacity_procured', 'contracted in prior years', '566.02', 'mw', *Y2425, 'final', RP25, 'PDF p.5 (Table 1)',
    'Restore: 566.02 MW total peak contracted in prior years, nothing forecast, tendered or contracted in 2024/25; as reported, the figure is large against the 144.58 MW requirement in SRC-1800 p.16.', conf='medium')

# ------------------------------------------------------------------ MILESTONES
MIL = []
_m = [680]


def mil(mech, sub, typ, date, prec, status, src, loc, note, conf='high'):
    mid = 'MIL-%06d' % _m[0]
    _m[0] += 1
    MIL.append(dict(milestone_id=mid, mechanism_id=mech, sub_market_id=sub, milestone_type=typ, milestone_date=date,
                    date_precision=prec, date_status=status, source_id=src, notes=note, record_status='proposed'))
    cite('milestone', mid, '*', src, loc, note, conf=conf)


T10 = 'T10A long-term trade for delivery in 2026/27 (Trade Results Summary): trade opened 29 September 2025 and closed 1 December 2025 at 22:00.'
for sub, mech, name in [('SUB-000023', 'MEC-0070', 'SAOU_DA'), ('SUB-000151', 'MEC-0070', 'SAOU_DA DTU/GTD only'), ('SUB-000021', 'MEC-0068', 'OU_15')]:
    mil(mech, sub, 'application_window_opened', '2025-09-29', 'day', 'actual', CDP, 'Trade Results Summary', name + ': ' + T10)
    mil(mech, sub, 'application_window_closed', '2025-12-01', 'day', 'actual', CDP, 'Trade Results Summary', name + ': ' + T10)
mil('MEC-0072', 'SUB-000027', 'application_window_opened', '2025-09-29', 'day', 'actual', CDP, 'Trade Results Summary',
    'LV Scheduled Utilisation trade for winter 2026/27: opened 29 September 2025, closed 1 December 2025 at 22:00 (1,144 zones).')
mil('MEC-0072', 'SUB-000027', 'application_window_closed', '2025-12-01', 'day', 'actual', CDP, 'Trade Results Summary',
    'LV Scheduled Utilisation trade for winter 2026/27: opened 29 September 2025, closed 1 December 2025 at 22:00 (1,144 zones).')
mil('MEC-0072', 'SUB-000027', 'application_window_opened', '2026-09-21', 'day', 'actual', CDP, 'LV Long Term Trade Parameters',
    'LV Scheduled Utilisation trade for summer and winter 2027/28: opened 21 September 2026, closed 2 November 2026 (727 zones, DTD and DTU).')
mil('MEC-0072', 'SUB-000027', 'application_window_closed', '2026-11-02', 'day', 'actual', CDP, 'LV Long Term Trade Parameters',
    'LV Scheduled Utilisation trade for summer and winter 2027/28: opened 21 September 2026, closed 2 November 2026 (727 zones, DTD and DTU).')
mil('MEC-0068', S_RESP, 'application_window_opened', '2026-07-27', 'day', 'actual', CDP, 'Responder Trade Results',
    'First Responder trade (T10A, 2026/27): opened 27 July 2026, closed 11 September 2026 at 10:00.')
mil('MEC-0068', S_RESP, 'application_window_closed', '2026-09-11', 'day', 'actual', CDP, 'Responder Trade Results',
    'First Responder trade (T10A, 2026/27): opened 27 July 2026, closed 11 September 2026 at 10:00.')
mil(M_SUST, '', 'closed', '2029-01-01', 'year', 'planned', RP26, 'PDF p.37',
    'The report says NGED still dispatches non-standard long-term legacy products that "will cease in 2029" (year stored as 1 January); it does not name them. The legacy ENA products (Sustain, Secure, Dynamic) are the non-standard ones, as for MIL-000123 and MIL-000125.', conf='medium')

MIL_EDITS = [
    ('MIL-000124', 'record_status', 'proposed', 'deprecated'),
    ('MIL-000124', 'notes', old('MILESTONE', 'milestone_id', 'MIL-000124', 'notes'),
     old('MILESTONE', 'milestone_id', 'MIL-000124', 'notes') + ' Deprecated in R-141: Restore has no volume in 2025/26 and is recorded as closed on its row, so a planned 2029 closure no longer applies.'),
]
cite('milestone', 'MIL-000124', 'record_status', RP26, 'PDF p.6 (Table 1)', 'Restore shows no contract in 2025/26, so the planned 2029 cessation of the product is superseded by its closed status.', conf='medium')

# ------------------------------------------------------------------ DESCRIPTION
d69_old = old('DESCRIPTION', 'mechanism_id', 'MEC-0069', 'summary_paragraph')
d72_old = old('DESCRIPTION', 'mechanism_id', 'MEC-0072', 'summary_paragraph')
DESC_NEW = [dict(mechanism_id=M_SUST,
                 summary_paragraph='Sustain is a scheduled constraint-management service from NGED that was mainly used in low-voltage zones: NGED agrees fixed delivery periods, common to all zones, and buys a change in a provider\'s import or export during them, paid on utilisation only with no availability payment. Because the periods are pre-arranged, the service needs no dispatch signal. NGED\'s April 2024 statement planned to move Sustain and Secure to the standard Scheduled Utilisation product (specific and settlement periods). The 2025/26 procurement report still names Sustain in zone entries but shows no volume for it, and says legacy long-term products will cease in 2029.',
                 record_status='proposed')]
DESC_EDITS = [
    ('MEC-0069', 'summary_paragraph', d69_old,
     "Restore is one of the four active power products that the Energy Networks Association defined before the 2024 alignment: after a loss of supply, the network operator instructs a provider to stay off supply, or to reconnect with lower demand or with generation, so that supplies can be restored faster. NGED's April 2024 statement describes it as a post-fault service with a premium utilisation payment and no availability payment, and shows it moving to the standard 15-minute Operational Utilisation product. NGED's May 2026 procurement report for 2025/26 shows no volume for it in any column, and its April 2026 statement does not list it for 2026/27 (it names SU, SAOU_DA and OU_15), so the database treats it as closed. It has no FMR-PD standard variant."),
    ('MEC-0072', 'summary_paragraph', d72_old,
     d72_old + " NGED's reports name two variants of the product: SU_SPP (specific periods, mainly low voltage, pre-arranged windows) and SU_SEP (settlement periods, the successor of Secure), alongside the SU_HV and SU_LV codes."),
]
cite('description', M_SUST, 'summary_paragraph', ST24, 'PDF p.8-10', 'Fixed delivery periods, utilisation-only payment, common windows across zones, planned move to Scheduled Utilisation.', conf='high')
cite('description', M_SUST, 'summary_paragraph', RP26, 'PDF p.6-7, p.37 and p.40', 'Sustain named in zone rows, no volume in Table 1, legacy products cease in 2029, pre-arranged periods need no dispatch.', conf='medium')
cite('description', 'MEC-0069', 'summary_paragraph', ST24, 'PDF p.8-9 and p.17', 'Premium utilisation payment, no availability payment, post-fault restoration, mapping to OU.', conf='high')
cite('description', 'MEC-0072', 'summary_paragraph', RP25, 'PDF p.28-31', 'Defines SU_SEP and SU_SPP codes; SU_SPP periods pre-arranged.', conf='high')
cite('description', 'MEC-0072', 'summary_paragraph', RP26, 'PDF p.38-39', 'SU_SPP and SU_LV non-dispatchable with pre-arranged periods; SU_SEP appears with Secure.', conf='high')

# ------------------------------------------------------------------ write main drafts
table('SOURCES', SOURCES)
table('LK_PARAMETER', LK_PARAMETER)
table('MECHANISM', MECH_NEW)
edits('MECHANISM', 'mechanism_id', MECH_EDITS)
table('SUB_MARKET', SUB_NEW)
edits('SUB_MARKET', 'sub_market_id', SUB_EDITS)
table('MARKET_INFO', MI_NEW)
table('TECHNICAL', TECH_NEW)
table('ELIGIBILITY', ELG)
table('MECHANISM_ORG_ROLE', MOR)
table('MECHANISM_RELATIONSHIP', REL)
table('PARAMETER_VALUES', PAR)
table('MILESTONE', MIL)
edits('MILESTONE', 'milestone_id', MIL_EDITS)
table('DESCRIPTION', DESC_NEW)
edits('DESCRIPTION', 'mechanism_id', DESC_EDITS)
table('CITATIONS', CITS)

# LK_PARAMETER citations are carried by the lookup row's own source_id; no CITATIONS rows needed.

# ------------------------------------------------------------------ optional folders (each applied on top of the main drafts)
# legacy_direction_up: direction `up` for Restore, Dynamic and Secure (both -> up), medium confidence
_main_cits = CITS[:]
CITS[:] = []
_n[0] = 17400
cite('mechanism', 'MEC-0069', 'direction', ENA_2022, 'PDF p.9 (definition of Restore)',
     'ENA definition: the provider stays off supply or reconnects with lower demand or with generation, which is demand turn down or generation turn up (`up`). Read in R-008; the ENA file returned HTTP 403 in R-099.', conf='medium')
cite('mechanism', 'MEC-0069', 'direction', ST24, 'PDF p.10 (section 2.2.1)',
     'The statement says procurement to date had mostly been demand turn down or generation turn up and that demand turn up was only starting in 2024/25. Restore is therefore recorded as `up`.', support='context', conf='medium')
for m, nm in [('MEC-0067', 'Dynamic'), ('MEC-0071', 'Secure')]:
    cite('mechanism', m, 'direction', ST24, 'PDF p.13-15 (Table 1 zone rows)',
         '%s zone rows in the April 2024 statement are all DTD/GTU; the statement says demand turn up was only starting in 2024/25 (p.10), so the legacy product is `up`.' % nm,
         conf='medium')

o1 = os.path.join(OPT, 'legacy_direction_up')
edits('MECHANISM', 'mechanism_id', [('MEC-0069', 'direction', 'both', 'up'), ('MEC-0067', 'direction', 'both', 'up'),
                                    ('MEC-0071', 'direction', 'both', 'up')], o1)
table('CITATIONS', CITS, o1)
