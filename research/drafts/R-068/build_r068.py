"""Build the R-068 drafts (DSO details for NGED, MEC-0067..0072) in apply_research.py format.

Writes research/drafts/R-068/ and research/drafts/R-068/optional/. Reads CSV/ only for headers; never writes to CSV/.
Run:  python research/drafts/R-068/build_r068.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'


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


NG_TERMS = 'terms not checked in this run (R-019).'
ST26, RP26, DD, ST25, PD = 'SRC-0011', 'SRC-0043', 'SRC-0450', 'SRC-0451', 'SRC-0026'

# ------------------------------------------------------------------ SOURCES
SOURCES = [
    dict(source_id='SRC-0450',
         title='Unlocking the power of flexibility: a deep dive (DSO Electricity Futures Autumn Conference, 14 October 2025)',
         publisher='ORG-0014',
         url='https://dso.nationalgrid.co.uk/downloads/15098/unlocking-the-power-of-flexibility-deep-dive-oct-2025-1-.pdf',
         source_type='primary', doc_type='other', version_or_date='2025-10-14', accessed_date=TODAY, archive_url='',
         notes='NGED DSO slide deck (31 pages). PDF p.11-13: per-product "What we procure" tables for SAOU (DTD/GTU and DTU/GTD, HV, yearly, pay-as-clear, availability + utilisation, service window DSO defined), SU (DTD and DTU, HV+LV, yearly and weekly, pay-as-clear, utilisation only, four 4-hour windows) and OU (DTD/GTU, HV, yearly, fixed premium price, utilisation only, three 8-hour windows, 15 min ahead dispatch). PDF p.14: SU is long term (year ahead) for LV and short term (week ahead, at the time of the deck) for HV. PDF p.20: Market Gateway product codes SU_HV, SU_HV_DTUGTD, SAOU_DA, SAOU_DA_DTUGTD, OU_15. Written before the day-ahead market launched in March 2026.',
         reuse_terms=NG_TERMS),
    dict(source_id='SRC-0451', title='Distribution Flexibility Services Procurement Statement April 2025 (NGED)',
         publisher='ORG-0014', url='https://www.nationalgrid.co.uk/downloads-view-reciteme/697312',
         source_type='primary', doc_type='other', version_or_date='2025-04', accessed_date=TODAY, archive_url='',
         notes='Previous year statement (32 pages), found through a National Grid download link; the file is the April 2025 statement. PDF p.9-11: zonal requirements with columns for 2025/26 and 2027-29. PDF p.13 Table 4: volumes per product for LV SU, SAOU_DA (DTD/GTU) and SAOU_DA (DTU/GTD), OU_15; the 2027-29 columns show multi-year long-term requirements for SAOU_DA DTD/GTU.',
         reuse_terms=NG_TERMS),
]

# ------------------------------------------------------------------ CITATIONS helper
CITS = []
_n = [3500]


def cite(t, k, f, s, loc, note, support='supports', conf='high'):
    CITS.append(dict(citation_id='CIT-%06d' % _n[0], table_name=t, record_key=k, field_name=f, source_id=s,
                     locator=loc, support=support, confidence=conf, quote_or_note=note))
    _n[0] += 1


# ------------------------------------------------------------------ MECHANISM edits
MECH_EDITS = []
for m in ['MEC-0067', 'MEC-0068', 'MEC-0070', 'MEC-0071', 'MEC-0072']:
    MECH_EDITS.append((m, 'status_as_of', '', TODAY))
# MEC-0069 (Restore): no evidence of contracts in any source read, so status_as_of is not set (see proposal Q3)

cite('mechanism', 'MEC-0068', 'status', ST26, 'PDF p.6 (Figure 3) and p.15 (section 2.3.1)',
     'The April 2026 statement lists OU_15 among the three products NGED procures for 2026/27.')
cite('mechanism', 'MEC-0070', 'status', ST26, 'PDF p.6 (Figure 3) and p.15 (section 2.3.1)',
     'SAOU_DA is one of the three products NGED procures for 2026/27; long-term availability is bought each autumn.')
cite('mechanism', 'MEC-0072', 'status', ST26, 'PDF p.6 (Figure 3) and p.15 (section 2.3)',
     'SU is the short-term product; the short-term market moved from week ahead to day ahead.')
cite('mechanism', 'MEC-0067', 'status', RP26, 'PDF p.6 (Table 1)',
     'Dynamic: 93.47 MW contracted in prior years for delivery in 2025/26 and 0.02 MW tendered and contracted in the year, so still running under existing contracts. Not in the 2026/27 product list (SRC-0011 p.6).',
     conf='medium')
cite('mechanism', 'MEC-0071', 'status', RP26, 'PDF p.6-8 (Table 3, zone rows naming Secure)',
     'Secure has no volume in the Table 1 summary, but several HV zone rows name Secure with MW contracted in prior years (for example CMZ_T4B_EM_0002, 4.71 MW), so contracts were still running in 2025/26.',
     conf='medium')
cite('mechanism', 'MEC-0069', 'status', RP26, 'PDF p.6 (Table 1)',
     'Restore shows a dash in every Table 1 column and is not in the 2026/27 list; no source read shows an existing contract, so `live` is not confirmed.',
     support='context', conf='low')
# direction
cite('mechanism', 'MEC-0072', 'direction', ST26, 'PDF p.14 (Table 3)',
     'Table 3 splits SU into DTD/GTU (686.75 MW peak, 48 zones) and DTU/GTD (173.29 MW, 28 zones), so the family works in both directions.')
cite('mechanism', 'MEC-0070', 'direction', ST25, 'PDF p.13 (Table 4)',
     'Table 4 lists SAOU_DA (DTD/GTU) 224.06 MW in 42 zones and SAOU_DA (DTU/GTD) 2.30 MW in 3 zones for 2025/26.')
cite('mechanism', 'MEC-0070', 'direction', DD, 'PDF p.11 and p.20',
     'SAOU service required: DTD/GTU and DTU/GTD; Market Gateway codes SAOU_DA and SAOU_DA_DTUGTD.')
cite('mechanism', 'MEC-0068', 'direction', ST26, 'PDF p.18 (section 2.4.3, Responder)',
     'NGED will procure the Responder service (customers raise demand before a storm) through OU_15, which is a demand turn-up use.',
     conf='medium')
cite('mechanism', 'MEC-0068', 'direction', DD, 'PDF p.13',
     'The October 2025 deck lists OU as Demand Turn Down / Generation Turn Up only. The statement (2026) is later and adds Responder, hence `both` (medium).',
     support='context', conf='medium')
cite('mechanism', 'MEC-0067', 'direction', RP26, 'PDF p.5-6',
     'No source read gives a direction for Dynamic; `both` is unsourced (left as is, see proposal).', support='context', conf='low')
cite('mechanism', 'MEC-0071', 'direction', RP26, 'PDF p.5-6',
     'No source read gives a direction for Secure; `both` is unsourced (left as is, see proposal).', support='context', conf='low')
cite('mechanism', 'MEC-0069', 'direction', RP26, 'PDF p.5-6',
     'No source read gives a direction for Restore; `both` is unsourced (left as is, see proposal).', support='context', conf='low')

# ------------------------------------------------------------------ LOOKUPS (new codes)
LK_PRICING_RULE = [dict(code='fixed_price', label='Fixed price (set by the buyer)',
                        definition='The buyer sets the price in advance and every accepted provider is paid it; there is no bid-based price discovery. NGED keeps its OU_15 service at a fixed premium price so it can be used quickly.',
                        source_id=ST26)]
LK_UNIT = [dict(code='multiplier', label='multiplier (dimensionless)',
                definition='A dimensionless factor applied to a quantity, for example the performance multiplier applied to under-delivery.',
                source_id=ST26)]
LK_PARAMETER = [
    dict(code='utilisation_grace_factor', label='Utilisation grace factor',
         definition='The share of an instructed volume that a provider may under-deliver before the performance multiplier is applied to its utilisation payment (NGED: 5 percent for SU and SAOU_DA, 10 percent for OU_15).',
         source_id=ST26),
    dict(code='performance_multiplier', label='Performance multiplier',
         definition='The factor by which a utilisation payment is reduced for each 1 percent of under-delivery beyond the grace factor (NGED: 3 for SU and SAOU_DA, 2 for OU_15).',
         source_id=ST26),
]

# ------------------------------------------------------------------ SUB_MARKET
SUB_NEW = [
    dict(sub_market_id='SUB-000150', mechanism_id='MEC-0072', sub_market_type='dso_sub_market',
         name='SU_HV_DTUGTD (Day Ahead)', direction='down', external_code='SU_HV_DTUGTD', status='live', status_as_of=TODAY,
         notes='Scheduled Utilisation for Demand Turn Up and Generation Turn Down (summer zones). Market Gateway product code from SRC-0450 p.20; the 2026/27 statement lists 28 zones for SU (DTU/GTD) in Table 3 (PDF p.14). Short-term market: day ahead since March 2026.',
         record_status='proposed'),
    dict(sub_market_id='SUB-000151', mechanism_id='MEC-0070', sub_market_type='dso_sub_market',
         name='SAOU_DA_DTUGTD', direction='down', external_code='SAOU_DA_DTUGTD', status='live', status_as_of=TODAY,
         notes='SAOU_DA for Demand Turn Up and Generation Turn Down (SRC-0450 p.20; 3 zones and 2.30 MW in SRC-0451 Table 4). NGED also describes FlexUp, a new DTU-based service for 23 zones secured in the latest long-term tender (52 GWh; SRC-0011 p.17); its FMR-PD product code is not stated, so FlexUp is not a separate row here (R-141).',
         record_status='proposed'),
]
SUB_EDITS = [
    ('SUB-000025', 'direction', '', 'up'),
    ('SUB-000025', 'external_code', '', 'SU_HV'),
    ('SUB-000025', 'procurement_lead_time', '', 'P1D'),
    ('SUB-000025', 'procurement_frequency', '', 'daily'),
    ('SUB-000025', 'status_as_of', '', TODAY),
    ('SUB-000026', 'status', 'live', 'closed'),
    ('SUB-000026', 'status_as_of', '', TODAY),
    ('SUB-000026', 'notes', '', 'Week-ahead short-term procurement of SU_HV, retired by NGED from April 2026 and replaced by the day-ahead sub-market (SUB-000025). The 2025/26 report says the transition began in March 2026 in a few zones.'),
    ('SUB-000027', 'procurement_frequency', '', 'annual'),
    ('SUB-000027', 'status_as_of', '', TODAY),
    ('SUB-000023', 'direction', '', 'up'),
    ('SUB-000023', 'external_code', '', 'SAOU_DA'),
    ('SUB-000023', 'procurement_frequency', '', 'annual'),
    ('SUB-000023', 'status_as_of', '', TODAY),
    ('SUB-000021', 'procurement_frequency', '', 'annual'),
    ('SUB-000021', 'external_code', '', 'OU_15'),
    ('SUB-000021', 'notes', '', 'NGED does not tender OU_15 on its own: it is attached to the main product in a zone, so each SAOU_DA or SU procurement also procures the matching OU_15 volume (SRC-0043 PDF p.38).'),
    ('SUB-000021', 'status_as_of', '', TODAY),
]
cite('sub_market', 'SUB-000025', 'direction', ST26, 'PDF p.14 (Table 3)', 'SU DTD/GTU (up) and DTU/GTD (down) are reported as separate lines.')
cite('sub_market', 'SUB-000150', 'direction', ST26, 'PDF p.14 (Table 3)', 'SU (DTU/GTD) is a separate line in Table 3 (28 zones).')
cite('sub_market', 'SUB-000025', 'external_code', DD, 'PDF p.20', 'Market Gateway product code SU_HV.')
cite('sub_market', 'SUB-000150', 'external_code', DD, 'PDF p.20', 'Market Gateway product code SU_HV_DTUGTD.')
cite('sub_market', 'SUB-000150', '*', DD, 'PDF p.12 and p.20', 'The deck lists SU_HV_DTUGTD as a Market Gateway product and SU as Demand Turn Down and Demand Turn Up.')
cite('sub_market', 'SUB-000150', '*', ST26, 'PDF p.14 (Table 3), p.17', 'SU (DTU/GTD): 173.29 MW peak, 28 zones; DTU is business as usual.')
cite('sub_market', 'SUB-000025', 'procurement_lead_time', ST26, 'PDF p.22 (Table 4)',
     'Final bid cut-off is the day before delivery (D-1) with a 12:00 deadline; for Saturday, Sunday and Monday delivery the cut-off is Friday 12:00, so P1D is the normal lead time only.',
     conf='medium')
cite('sub_market', 'SUB-000025', 'procurement_frequency', ST26, 'PDF p.22 (Table 4)', 'Bids close every day (by 12:00) for Tuesday to Friday delivery.')
cite('sub_market', 'SUB-000025', 'status_as_of', ST26, 'PDF p.17 (section 2.4.1)',
     'The day-ahead market launched in March 2026; the statement (April 2026) describes it as the short-term mechanism.')
cite('sub_market', 'SUB-000026', 'status', RP26, 'PDF p.22 (section 2.3)',
     'From April 2026 week-ahead procurement was fully retired and day-ahead became the primary short-term mechanism.')
cite('sub_market', 'SUB-000026', 'notes', RP26, 'PDF p.21-22', 'Transition began in March 2026 in a few zones; week ahead retired from April 2026.')
cite('sub_market', 'SUB-000027', 'procurement_frequency', DD, 'PDF p.14',
     'SU for LV is procured long term, a year ahead (the deck predates the March 2026 day-ahead launch).')
cite('sub_market', 'SUB-000027', 'procurement_frequency', RP26, 'PDF p.21 (Table 4)',
     'The 2025/26 long-term calendar includes a Low Voltage Scheduled Utilisation service.', conf='medium')
cite('sub_market', 'SUB-000027', 'status_as_of', ST25, 'PDF p.13 (Table 4)',
     'LV SU: 21.94 MW and 7,459 MWh for 2025/26 across 744 zones. The April 2026 statement lists only HV zones (PDF p.7-8), so LV SU for 2026/27 is not confirmed: `live` is kept as it was.',
     conf='low')
cite('sub_market', 'SUB-000023', 'direction', ST25, 'PDF p.13 (Table 4)', 'SAOU_DA DTD/GTU is the main line (224.06 MW, 42 zones).')
cite('sub_market', 'SUB-000023', 'external_code', DD, 'PDF p.20', 'Market Gateway product code SAOU_DA.')
cite('sub_market', 'SUB-000023', 'procurement_frequency', ST26, 'PDF p.22 (Figure 7 text)',
     'Long-term trades open once a year; tender in September, declarations October to November, acceptances by end December.')
cite('sub_market', 'SUB-000023', 'status_as_of', ST26, 'PDF p.15 (section 2.3)', 'Availability is secured through the long-term SAOU_DA procurement.')
cite('sub_market', 'SUB-000151', '*', DD, 'PDF p.11 and p.20', 'SAOU for DTD/GTU and DTU/GTD; product code SAOU_DA_DTUGTD.')
cite('sub_market', 'SUB-000151', '*', ST25, 'PDF p.13 (Table 4)', 'SAOU_DA (DTU/GTD): 2.30 MW in 3 zones for 2025/26.')
cite('sub_market', 'SUB-000151', 'direction', DD, 'PDF p.11', 'DTU/GTD is the down direction.')
cite('sub_market', 'SUB-000021', 'procurement_frequency', ST26, 'PDF p.22 (section 3.3.1)',
     'OU_15 availability declarations are accepted automatically in the long-term round (no availability payment).')
cite('sub_market', 'SUB-000021', 'notes', RP26, 'PDF p.38', 'Report notes OU_15 is not tendered as a sole product; it is attached to SAOU_DA or SU.')
cite('sub_market', 'SUB-000021', 'external_code', DD, 'PDF p.20', 'Market Gateway product code OU_15.')
cite('sub_market', 'SUB-000021', 'status_as_of', ST26, 'PDF p.6', 'OU_15 is among the three products NGED procures for 2026/27.')

# ------------------------------------------------------------------ MARKET_INFO edits
MI_EDITS = [
    ('MEC-0068', 'market_structure', '', 'single_buyer'),
    ('MEC-0068', 'pricing_rule', '', 'fixed_price'),
    ('MEC-0068', 'delivery_window_start', '', '00:00'),
    ('MEC-0068', 'delivery_window_end', '', '24:00'),
    ('MEC-0068', 'notes', '', 'Three 8-hour service windows (00:00-08:00, 08:00-16:00, 16:00-24:00) per SRC-0450 PDF p.13, stored as one delivery window covering the day. Availability declarations are accepted automatically because there is no availability payment (SRC-0011 PDF p.22). Priced at a fixed premium price, not pay-as-clear (SRC-0011 PDF p.21).'),
    ('MEC-0070', 'market_structure', '', 'single_buyer'),
    ('MEC-0070', 'pricing_rule', '', 'pay_as_clear'),
    ('MEC-0070', 'notes', '', 'Long-term annual round: tender published each September, availability declarations October and November, acceptances by end December and awards in January (SRC-0011 PDF p.22). Service window is DSO defined (SRC-0450 PDF p.11). Providers holding a long-term position can offer a lower utilisation price in the short-term market through the Joint Utilisation Competition (SRC-0011 PDF p.15).'),
    ('MEC-0072', 'market_structure', '', 'single_buyer'),
    ('MEC-0072', 'pricing_rule', '', 'pay_as_clear'),
    ('MEC-0072', 'gate_closure_offset_days', '', '-1'),
    ('MEC-0072', 'gate_closure_time', '', '12:00'),
    ('MEC-0072', 'notes', '', 'Day-ahead short-term market: bids close at 12:00 the day before delivery; for Saturday, Sunday and Monday delivery the cut-off is 12:00 on Friday; outcomes are communicated from 15:00 (SRC-0011 PDF p.22). Day-ahead timings may differ for providers trading through Piclo. Four fixed 4-hour service windows (night 00:00-04:00, morning 08:00-12:00, afternoon 12:00-16:00, evening 16:00-20:00) per SRC-0450 PDF p.12, which do not fit one delivery window, so none is stored (R-140). Long-term SU is also procured for LV, year ahead.'),
]
for m in ('MEC-0068', 'MEC-0070', 'MEC-0072'):
    cite('market_info', m, 'market_structure', ST26, 'PDF p.6 and p.21', 'NGED is the sole buyer, running tenders on its Market Gateway.', conf='medium')
cite('market_info', 'MEC-0068', 'pricing_rule', ST26, 'PDF p.21 (section 3.2)',
     'Default pricing for OU_15 is a fixed price, kept fixed so services can be used quickly after rare high-impact events.')
cite('market_info', 'MEC-0068', 'pricing_rule', DD, 'PDF p.13', 'OU: pricing mechanic "fixed premium price".')
cite('market_info', 'MEC-0070', 'pricing_rule', ST26, 'PDF p.21 (section 3.2)', 'Default pricing for SAOU_DA is pay-as-clear; the trade can specify fixed pricing instead.')
cite('market_info', 'MEC-0072', 'pricing_rule', ST26, 'PDF p.21 (section 3.2)', 'Default pricing for SU is pay-as-clear; the trade can specify fixed pricing instead.')
cite('market_info', 'MEC-0070', 'pricing_rule', DD, 'PDF p.11', 'SAOU: pricing mechanic pay-as-clear.')
cite('market_info', 'MEC-0072', 'pricing_rule', DD, 'PDF p.12', 'SU: pricing mechanic pay-as-clear.')
cite('market_info', 'MEC-0068', 'delivery_window_start', DD, 'PDF p.13',
     'OU service window: availability; three 8-hour windows 00:00-08:00, 08:00-16:00 and 16:00-24:00.', conf='medium')
cite('market_info', 'MEC-0068', 'delivery_window_end', DD, 'PDF p.13', 'The three windows end at 24:00, so the union is the full day.', conf='medium')
cite('market_info', 'MEC-0068', 'notes', ST26, 'PDF p.21-22', 'Fixed price and automatic acceptance of availability declarations.')
cite('market_info', 'MEC-0070', 'notes', ST26, 'PDF p.15 and p.22', 'Long-term timeline and the Joint Utilisation Competition.')
cite('market_info', 'MEC-0072', 'gate_closure_offset_days', ST26, 'PDF p.22 (Table 4)', 'Final bid cut-off: day before delivery (D-1).')
cite('market_info', 'MEC-0072', 'gate_closure_time', ST26, 'PDF p.22 (Table 4)',
     'Bid deadline every day by 12:00 (gate opens on Market Gateway from 11:00 the Thursday before).')
cite('market_info', 'MEC-0072', 'notes', ST26, 'PDF p.22 (Table 4)', 'Friday 12:00 cut-off for Saturday to Monday delivery; Piclo timings may differ.')
cite('market_info', 'MEC-0072', 'notes', DD, 'PDF p.12',
     'Four 4-hour windows: night 00:00-04:00, morning 08:00-12:00, afternoon 12:00-16:00, evening 16:00-20:00.')

# ------------------------------------------------------------------ TECHNICAL edits
TE_EDITS = []
for m in ('MEC-0068', 'MEC-0070', 'MEC-0072'):
    TE_EDITS.append((m, 'min_capacity_mw', '', '0'))
for m in ('MEC-0068', 'MEC-0070'):
    TE_EDITS.append((m, 'dispatcher', '', 'operator'))
    TE_EDITS.append((m, 'dispatch_method', '', 'operator_instruction'))
TE_EDITS.append(('MEC-0068', 'notes', '', 'Instruction is sent through the Flexible Power Portal API in response to real-time conditions; the provider delivers as soon as possible after it (SRC-0011 PDF p.15; deck PDF p.13 "mandatory 15 minute API dispatch signal"). min_capacity_mw 0 records that NGED sets no contractual minimum capacity (SRC-0011 PDF p.7).'))
TE_EDITS.append(('MEC-0070', 'notes', '', 'Utilisation is instructed through the API the day before (SRC-0011 PDF p.15), with an optional 15 minute API signal (deck PDF p.14). min_capacity_mw 0 records that NGED sets no contractual minimum capacity (SRC-0011 PDF p.7).'))
TE_EDITS.append(('MEC-0072', 'notes', '', 'By default an accepted SU trade is utilised without further instruction; a provider may schedule its own operation and then receives an API instruction 15 minutes ahead (SRC-0011 PDF p.15), so dispatcher and dispatch_method are left blank (proposal Q6). min_capacity_mw 0 records that NGED sets no contractual minimum capacity (SRC-0011 PDF p.7).'))
for m in ('MEC-0068', 'MEC-0070', 'MEC-0072'):
    cite('technical', m, 'min_capacity_mw', ST26, 'PDF p.7', 'No contractual minimum capacity threshold, so assets at low voltage can take part. Stored as 0.', conf='medium')
cite('technical', 'MEC-0068', 'dispatcher', ST26, 'PDF p.15 (section 2.3.1)', 'NGED issues utilisation instructions via the API.')
cite('technical', 'MEC-0068', 'dispatch_method', ST26, 'PDF p.15 (section 2.3.1)', 'Instruction via API in response to real-time network conditions.')
cite('technical', 'MEC-0070', 'dispatcher', ST26, 'PDF p.15 (section 2.3.1)', 'NGED decides utilisation and instructs day ahead via the API.')
cite('technical', 'MEC-0070', 'dispatch_method', ST26, 'PDF p.15 (section 2.3.1)', 'Instruction via API the day before.')
cite('technical', 'MEC-0068', 'notes', DD, 'PDF p.13', 'OU: 15 min ahead of delivery, mandatory API dispatch signal.')
cite('technical', 'MEC-0070', 'notes', DD, 'PDF p.14', 'SAOU: day-ahead notice with optional 15 minute API dispatch signal.')
cite('technical', 'MEC-0072', 'notes', ST26, 'PDF p.15 (section 2.3.1)', 'Default: utilised once the trade is accepted; optional API instruction 15 minutes ahead.')

# ------------------------------------------------------------------ ELIGIBILITY
EL = []
_e = [250]


def elg(m, ptype, s, loc, note, conditions, conf='medium'):
    eid = 'ELG-%06d' % _e[0]
    _e[0] += 1
    EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role='provider', applies='yes',
                   conditions=conditions, notes='', record_status='proposed'))
    cite('eligibility', eid, 'applies', s, loc, note, conf=conf)


for m, tag in (('MEC-0068', 'OU_15'), ('MEC-0070', 'SAOU_DA'), ('MEC-0072', 'SU')):
    cond = 'No contractual minimum capacity; assets connected at low voltage can take part (SRC-0011 PDF p.7).'
    elg(m, 'generation', ST26, 'PDF p.7 and p.14', tag + ' includes Generation Turn Up / Turn Down (DTD/GTU, DTU/GTD).', cond)
    elg(m, 'demand', ST26, 'PDF p.7 and p.14', tag + ' includes Demand Turn Down / Turn Up (DTD/GTU, DTU/GTD).', cond)

# ------------------------------------------------------------------ PARAMETER_VALUES
PV = []
_p = [250]


def pv(m, parameter, qualifier, value, unit, vfrom, vto, as_of, status, s, loc, note, sub='', conf='high'):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sub, parameter=parameter, qualifier=qualifier,
                   value=value, unit=unit, valid_from=vfrom, valid_to=vto, as_of_date=as_of, value_status=status,
                   source_id=s, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', s, loc, note, conf=conf)


GR = ('Grace factor and multiplier as stated in the April 2026 statement (aligned settlement mechanics; the rules sit in the '
      'Flexibility Market Rule on verification and settlement, not read here).')
for m, tag, g, mult in (('MEC-0072', 'SU', '5', '3'), ('MEC-0070', 'SAOU_DA', '5', '3'), ('MEC-0068', 'OU_15', '10', '2')):
    pv(m, 'utilisation_grace_factor', tag + ' utilisation payments', g, 'percent', '2026-04-01', '2027-03-31', '2026-04-01',
       'final', ST26, 'PDF p.6', GR)
    pv(m, 'performance_multiplier', tag + ' utilisation payments', mult, 'multiplier', '2026-04-01', '2027-03-31', '2026-04-01',
       'final', ST26, 'PDF p.6',
       'Utilisation payment reduced by this many percent for each 1 percent of under-delivery. ' + GR)
pv('MEC-0072', 'target_capacity', 'anticipated peak requirement, DTD/GTU zones (48 zones), to be procured via the short-term market',
   '686.75', 'mw', '2026-04-01', '2027-03-31', '2026-04-01', 'forecast', ST26, 'PDF p.14 (Table 3)',
   'Total peak capacity of the zonal requirements listed for 2026/27 (forecast utilisation 23,716.24 MWh).', sub='SUB-000025')
pv('MEC-0072', 'target_capacity', 'anticipated peak requirement, DTU/GTD zones (28 zones), to be procured via the short-term market',
   '173.29', 'mw', '2026-04-01', '2027-03-31', '2026-04-01', 'forecast', ST26, 'PDF p.14 (Table 3)',
   'Total peak capacity of the DTU/GTD zonal requirements for 2026/27 (forecast utilisation 8,474.28 MWh).', sub='SUB-000150')
RPN = '2025/26 delivery year; from the May 2026 report Table 1 (total peak contracted).'
SUNOTE = (' Prior years show a dash. SU_SPP (3.24 MW prior years, 3.24 MW in year) and SU_SEP (1.66 MW in year) are separate '
          'lines the report does not define, so they are not stored (R-141).')
for m, q, v, note in (('MEC-0067', 'contracted in prior years', '93.47', 'Dynamic, ' + RPN),
                      ('MEC-0067', 'contracted in the reporting year', '0.02', 'Dynamic, ' + RPN),
                      ('MEC-0070', 'contracted in prior years', '30.88', 'SAOU_DA, ' + RPN),
                      ('MEC-0070', 'contracted in the reporting year', '29.67', 'SAOU_DA, ' + RPN),
                      ('MEC-0068', 'contracted in prior years', '17.71', 'OU_15, ' + RPN),
                      ('MEC-0068', 'contracted in the reporting year', '55.88', 'OU_15, ' + RPN),
                      ('MEC-0072', 'contracted in the reporting year', '10.06', 'SU, ' + RPN + SUNOTE)):
    pv(m, 'capacity_procured', q, v, 'mw', '2025-04-01', '2026-03-31', '2026-05-01', 'final', RP26, 'PDF p.6 (Table 1)', note)

# ------------------------------------------------------------------ MILESTONES
MS = []
_m = [120]


def mil(m, sub, mtype, date, prec, dstat, s, loc, note, conf='high'):
    mid = 'MIL-%06d' % _m[0]
    _m[0] += 1
    MS.append(dict(milestone_id=mid, mechanism_id=m, sub_market_id=sub, milestone_type=mtype, milestone_date=date,
                   date_precision=prec, date_status=dstat, source_id=s, notes=note, record_status='proposed'))
    cite('milestone', mid, '*', s, loc, note, conf=conf)


mil('MEC-0072', 'SUB-000025', 'launched', '2026-03-01', 'month', 'actual', ST26, 'PDF p.17 (section 2.4.1)',
    'The day-ahead short-term market launched in March 2026, after testing; the 2025/26 report says it started in a small number of zones alongside week ahead.')
mil('MEC-0072', 'SUB-000026', 'closed', '2026-04-01', 'month', 'actual', RP26, 'PDF p.22 (section 2.3)',
    'Week-ahead procurement was fully retired from April 2026 (first day of the month stored).')
mil('MEC-0070', 'SUB-000023', 'results_published', '2026-01-26', 'day', 'actual', RP26, 'PDF p.21 (Table 4)',
    'Long-term trade awards announced on 26 January 2026 (the 2025/26 calendar; delivery from April 2026).')
for m in ('MEC-0067', 'MEC-0069', 'MEC-0071'):
    mil(m, '', 'closed', '2029-01-01', 'year', 'planned', RP26, 'PDF p.37',
        'The report says NGED is still dispatching non-standard long-term legacy products "which will cease in 2029" (year stored as 1 January). It does not name them; the legacy ENA products (Sustain, Secure, Dynamic, Restore) are the non-standard ones.',
        conf='medium')

# ------------------------------------------------------------------ RELATIONSHIPS
REL = [dict(relationship_id='REL-0120', from_mechanism_id='MEC-0068', to_mechanism_id='MEC-0070', relationship_type='coupled_with',
            source_id=RP26, notes='NGED does not tender OU_15 on its own: whenever it procures SAOU_DA it also procures the equivalent OU_15 volume (PDF p.38).',
            record_status='proposed'),
       dict(relationship_id='REL-0121', from_mechanism_id='MEC-0068', to_mechanism_id='MEC-0072', relationship_type='coupled_with',
            source_id=RP26, notes='NGED does not tender OU_15 on its own: whenever it procures SU it also procures the equivalent OU_15 volume (PDF p.38).',
            record_status='proposed')]
for r in REL:
    cite('mechanism_relationship', r['relationship_id'], '*', RP26, 'PDF p.38',
         'OU_15 is an additional product attached to the main one (SAOU_DA or SU) in each zone. coupled_with is the closest existing type (joint procurement), see proposal Q8.',
         conf='medium')

# ------------------------------------------------------------------ ROLES (confirmations only)
for rid, what in (('MOR-000111', 'NGED Market Gateway (registration, qualification, contracting, trading)'),
                  ('MOR-000112', 'Piclo, partnered since 2024 as a second route into the markets'),
                  ('MOR-000113', 'Flexible Power Portal (dispatch, performance monitoring, settlement)'),
                  ('MOR-000119', 'NGED Market Gateway'), ('MOR-000120', 'Piclo'), ('MOR-000121', 'Flexible Power Portal'),
                  ('MOR-000127', 'NGED Market Gateway'), ('MOR-000128', 'Piclo'), ('MOR-000129', 'Flexible Power Portal')):
    cite('mechanism_org_role', rid, '*', ST26, 'PDF p.6 (section 2.2)', 'April 2026 statement confirms: ' + what + '. No change.')
for rid in ('MOR-000110', 'MOR-000118', 'MOR-000126'):
    cite('mechanism_org_role', rid, '*', ST26, 'PDF p.4-6', 'National Grid DSO, part of NGED, runs the flexibility procurement. No change.')


# ------------------------------------------------------------------ write main drafts
def mk(table, rows):
    write(os.path.join(HERE, table + '.csv'), header(table), rows)


mk('SOURCES', SOURCES)
mk('CITATIONS', CITS)
mk('SUB_MARKET', SUB_NEW)
mk('ELIGIBILITY', EL)
mk('PARAMETER_VALUES', PV)
mk('MILESTONE', MS)
mk('MECHANISM_RELATIONSHIP', REL)
mk('LK_PRICING_RULE', LK_PRICING_RULE)
mk('LK_UNIT', LK_UNIT)
mk('LK_PARAMETER', LK_PARAMETER)


def mke(name, keyname, rows):
    write(os.path.join(HERE, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


mke('MECHANISM', 'mechanism_id', MECH_EDITS)
mke('SUB_MARKET', 'sub_market_id', SUB_EDITS)
mke('MARKET_INFO', 'mechanism_id', MI_EDITS)
mke('TECHNICAL', 'mechanism_id', TE_EDITS)

# ------------------------------------------------------------------ optional/ (one folder per option; each is applied on top of the main drafts)
OPTS = {
    'ou15_up': ('MECHANISM_edits', ['mechanism_id', 'field', 'old_value', 'new_value'], [('MEC-0068', 'direction', 'both', 'up')],
                dict(citation_id='CIT-003902', table_name='mechanism', record_key='MEC-0068', field_name='direction', source_id=DD,
                     locator='PDF p.13', support='supports', confidence='medium',
                     quote_or_note='The October 2025 deck lists OU as Demand Turn Down / Generation Turn Up only (up).')),
    'su_trading_period': ('MARKET_INFO_edits', ['mechanism_id', 'field', 'old_value', 'new_value'],
                          [('MEC-0072', 'min_trading_period_minutes', '', '240'), ('MEC-0072', 'max_trading_period_minutes', '', '240')],
                          dict(citation_id='CIT-003903', table_name='market_info', record_key='MEC-0072', field_name='min_trading_period_minutes',
                               source_id=DD, locator='PDF p.12', support='supports', confidence='low',
                               quote_or_note='Four 4-hour service windows; whether a trade is one 4-hour block is not stated.')),
    'restore_closed': ('MECHANISM_edits', ['mechanism_id', 'field', 'old_value', 'new_value'],
                       [('MEC-0069', 'status', 'live', 'closed'), ('MEC-0069', 'status_as_of', '', TODAY)],
                       dict(citation_id='CIT-003901', table_name='mechanism', record_key='MEC-0069', field_name='status', source_id=RP26,
                            locator='PDF p.6 (Table 1)', support='supports', confidence='low',
                            quote_or_note='Restore has no volume in any column and is not on the 2026/27 list; this does not prove the product has ended.')),
    'su_da_contract_length': ('SUB_MARKET_edits', ['sub_market_id', 'field', 'old_value', 'new_value'],
                              [('SUB-000025', 'contract_length_band', '', 'le_day'), ('SUB-000025', 'max_contract_length', '', 'P1D')],
                              dict(citation_id='CIT-003900', table_name='sub_market', record_key='SUB-000025', field_name='max_contract_length',
                                   source_id=ST26, locator='PDF p.22 (Table 4)', support='supports', confidence='low',
                                   quote_or_note='Table 4 gives one delivery day per bid cycle for Tuesday to Friday, but one Friday bid covers Saturday to Monday, so a single-day contract is not certain.')),
}
for name, (fn, hdr, rows, cit) in OPTS.items():
    os.makedirs(os.path.join(OPT, name), exist_ok=True)
    write(os.path.join(OPT, name, fn + '.csv'), hdr, rows)
    write(os.path.join(OPT, name, 'CITATIONS.csv'), header('CITATIONS'), [cit])

print('CIT last', CITS[-1]['citation_id'], 'ELG', _e[0] - 1, 'PAR', _p[0] - 1, 'MIL', _m[0] - 1)
