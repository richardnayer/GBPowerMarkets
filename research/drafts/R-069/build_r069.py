"""Build the R-069 drafts (DSO details for Northern Powergrid, MEC-0075..0082) in apply_research.py format.

Writes research/drafts/R-069/ and research/drafts/R-069/optional/. Reads CSV/ only for headers; never writes to CSV/.
Run:  python research/drafts/R-069/build_r069.py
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


TERMS = 'terms not checked in this run (R-019).'
ST, ITT, ST25, PD = 'SRC-0012', 'SRC-0550', 'SRC-0551', 'SRC-0026'
SU, SM_WA, FA, OUT = 'MEC-0075', 'MEC-0077', 'MEC-0080', 'MEC-0082'
FAMS = [SU, SM_WA, FA, OUT]

# ------------------------------------------------------------------ SOURCES
SOURCES = [
    dict(source_id=ITT, title='Flexibility Services NPg26308: Scope and Specification (Northern Powergrid planned-outage tender, June 2026)',
         publisher='ORG-0016',
         url='https://piclo-so-docs.s3.eu-west-2.amazonaws.com/Northern+Powergrid+/06.2026/Document+2+-+Scope+and+Specification.pdf',
         source_type='primary', doc_type='other', version_or_date='2026-06', accessed_date=TODAY, archive_url='',
         notes='NPg invitation-to-tender document hosted by Piclo (8 pages). PDF p.2: one HV zone, up to 3 MW, SAOU with 15-minute dispatch, delivery 29 June to 24 July 2026. PDF p.3: asset eligibility (dispatchable assets; intermittent solar PV and wind not eligible unless paired with a battery). PDF p.4: payment calculations. PDF p.6-7: flexibility needs table with fixed availability price, maximum utilisation price, anticipated dispatch rate and service windows. PDF p.8: minimum 10 kW per zone, half-hourly metering.',
         reuse_terms=TERMS),
    dict(source_id=ST25, title='Distribution Flexibility Services Procurement Statement 2025-26 (Northern Powergrid, v2)',
         publisher='ORG-0016',
         url='https://www.northernpowergrid.com/sites/default/files/assets/Distribution%20Flexibility%20Services%20Procurement%20Statement%202025-26%20v2.pdf',
         source_type='primary', doc_type='other', version_or_date='2025-04', accessed_date=TODAY, archive_url='',
         notes='Previous-year NPg statement (25 pages). PDF p.6: SU in the Summer tender, OUSA (SAOU with week-ahead dispatch) in monthly month-ahead tenders in Autumn and Winter 2025/26; dispatch and settlement then on the "Flexible Power platform", with a platform tender under way. PDF p.10 Table 5: use of the standard products.',
         reuse_terms=TERMS),
]

# ------------------------------------------------------------------ CITATIONS helper
CITS = []
_n = [4500]


def cite(t, k, f, s, loc, note, support='supports', conf='high'):
    assert _n[0] < 4900
    CITS.append(dict(citation_id='CIT-%06d' % _n[0], table_name=t, record_key=k, field_name=f, source_id=s,
                     locator=loc, support=support, confidence=conf, quote_or_note=note))
    _n[0] += 1


# ------------------------------------------------------------------ LOOKUPS (new codes)
LK_PARAMETER = [
    dict(code='upfront_payment_share', label='Up-front payment share',
         definition='The share of the forecast flexibility value that a buyer pays to the provider up front, when the assets are built, with the rest paid at utilisation (Northern Powergrid FlexAdvance: 80 percent up front, 20 percent at utilisation, with a clawback for under-delivery).',
         source_id=ST),
    dict(code='fixed_availability_price', label='Fixed availability price',
         definition='An availability price set by the buyer in the invitation to tender, which bidders accept rather than bid (Northern Powergrid planned-outage tender, June 2026: GBP 38/MWh).',
         source_id=ITT),
    dict(code='anticipated_dispatch_rate', label='Anticipated dispatch rate',
         definition='The share of the availability volume in a zone that the buyer expects to dispatch across all delivery weeks, used to compare bids on effective price. It is not a guarantee of dispatch to any bidder (Northern Powergrid, SAOU).',
         source_id=ITT),
]

# ------------------------------------------------------------------ MECHANISM edits
MECH_EDITS = []
for m in FAMS:
    MECH_EDITS.append((m, 'direction', 'both', 'up'))
for m in (SU, SM_WA, OUT):
    MECH_EDITS.append((m, 'status_as_of', '', TODAY))
# MEC-0080 FlexAdvance: status_as_of not set (no source shows the derogation approved or a tender held), see proposal Q5

DIRNOTE = ('Every NPg sub-market and requirement table in the 2026/27 statement is for demand turn down and generation '
           'turn up (DTD/GTU), which is `up` here.')
cite('mechanism', SU, 'direction', ST, 'PDF p.13 (Table 6) and p.16 (Figure 2)', 'LV reinforcement optimisation with SU is DTD/GTU only. ' + DIRNOTE)
cite('mechanism', SM_WA, 'direction', ST, 'PDF p.11 (Table 4), p.12 (Table 5) and p.16 (Figure 2)', 'HV SAOU_WA is DTD/GTU only. ' + DIRNOTE)
cite('mechanism', FA, 'direction', ST, 'PDF p.11 (Table 4) and p.16 (Figure 2)', 'FlexAdvance (Sub-markets 6 and 7) is DTD/GTU only. ' + DIRNOTE)
cite('mechanism', OUT, 'direction', ST, 'PDF p.14 (Table 7) and p.16 (Figure 2)',
     'Planned-outage SAOU_15 is DTD/GTU; two outage locations (Low Spennymoor, Toronto) are generation turn-up only. ' + DIRNOTE)
cite('mechanism', OUT, 'direction', ITT, 'PDF p.6-7', 'The June 2026 tender is for generation turn up (including battery discharge) and/or demand turn down.', conf='medium')
cite('mechanism', SU, 'status', ST, 'PDF p.6-8 and p.13 (Table 6)',
     'NPg plans to buy SU for LV zones in all its 2026/27 tenders (13 distribution substations); this is a plan, not a record of tenders held.', conf='medium')
cite('mechanism', SM_WA, 'status', ST, 'PDF p.8 and p.11 (Table 4)',
     'NPg plans to buy SAOU with week-ahead dispatch for HV zones in 2026/27 (Sub-markets 3, 4 and 5), subject to change proposal FLX CP003 (otherwise it runs the VAOU week-ahead variant as if it were SAOU_WA).',
     conf='medium')
cite('mechanism', SM_WA, 'status', ST25, 'PDF p.6 and p.10 (Table 5)',
     'In 2025/26 NPg already bought SAOU with week-ahead dispatch (then called OUSA) in monthly tenders.', support='context', conf='medium')
cite('mechanism', OUT, 'status', ITT, 'PDF p.2 and p.7',
     'A second planned-outage tender (NPg26308, 29 June to 24 July 2026, up to 3 MW, SAOU_15) was published in June 2026, so the product is in use.')
cite('mechanism', OUT, 'status', ST, 'PDF p.8 and p.14 (Table 7)', 'April 2026 tender for up to 27 MW at six outage locations.')
cite('mechanism', FA, 'status', ST, 'PDF p.3 footnote 1 and p.9 (Figure 1)',
     'FlexAdvance procurement is subject to approval of the requested derogation from the Flexibility Market Rules. No source read reports that it was approved or that a tender was held, so `live` is not confirmed and status_as_of is left blank.',
     support='context', conf='low')

# ------------------------------------------------------------------ SUB_MARKET
OLD32 = ('R-008 Change 3 is on hold: this line may be NPg Sub-Market 2 (LV SU, month ahead). Grouped as labelled (SA OU-WA); '
         'move it to the NPg SU family if Change 3 is accepted.')
OLD40 = 'R-008: NPg defines no Sub-Market 9. A further tender round of Sub-Market 8, or a duplicate.'
OLD41 = 'R-008: NPg defines no Sub-Market 10. A further tender round of Sub-Market 8, or a duplicate.'
SUB_EDITS = [
    # Sub-market 2 is LV SU month ahead (Figure 2): move the row to the SU family
    ('SUB-000032', 'mechanism_id', 'MEC-0077', SU),
    ('SUB-000032', 'legacy_mechanism_id', 'MEC-0076', ''),
    ('SUB-000032', 'name', '2) Reinforcement optimisation HV SAOU-WA winter+1 ahead', '2) Reinforcement optimisation LV SU month ahead'),
    ('SUB-000032', 'notes', OLD32,
     'NPg Sub-market 2: low-voltage Scheduled Utilisation, procured month ahead in monthly tenders (October to February) for delivery in the following month; short-term tenders accept only operational assets with a valid MPAN (SRC-0012 PDF p.16, p.21, p.29). Moved from the SA OU-WA family because Figure 2 shows this sub-market is SU; the earlier label was a mis-keyed copy of Sub-market 3 (this row came from the old, merged row MEC-0076, so legacy_mechanism_id is cleared: validator X20 needs it to point at a row merged into the family). SUB-000031 ("LV - SU Month Ahead") looks like an older catalogue name for the same sub-market (R-014).'),
    ('SUB-000032', 'contract_length_band', '', 'week_to_month'),
    ('SUB-000032', 'direction', '', 'up'),
    ('SUB-000032', 'procurement_lead_time', '', 'P1M'),
    ('SUB-000032', 'procurement_frequency', '', 'monthly'),
    ('SUB-000032', 'status_as_of', '', TODAY),
    # Sub-market 1
    ('SUB-000028', 'direction', '', 'up'),
    ('SUB-000028', 'procurement_frequency', '', 'annual'),
    ('SUB-000028', 'status_as_of', '', TODAY),
    ('SUB-000028', 'notes', '', 'NPg Sub-market 1: low-voltage SU procured winter ahead, in the July long-term tender, for delivery in Autumn/Winter 2026/27 (13 distribution substations, 0.765 MW in total) (SRC-0012 PDF p.13, p.16, p.21).'),
    # Sub-markets 3 to 7
    ('SUB-000033', 'direction', '', 'up'),
    ('SUB-000033', 'procurement_frequency', '', 'annual'),
    ('SUB-000033', 'status_as_of', '', TODAY),
    ('SUB-000033', 'notes', '', 'NPg Sub-market 3: HV SAOU with week-ahead dispatch, winter+1 ahead, i.e. delivery in 2027/28; tendered in the July long-term tender (SRC-0012 PDF p.11, p.16, p.21).'),
    ('SUB-000034', 'direction', '', 'up'),
    ('SUB-000034', 'procurement_frequency', '', 'annual'),
    ('SUB-000034', 'status_as_of', '', TODAY),
    ('SUB-000034', 'notes', '', 'NPg Sub-market 4: HV SAOU with week-ahead dispatch, winter ahead, i.e. delivery in 2026/27; tendered in the July long-term tender (SRC-0012 PDF p.11, p.16, p.21).'),
    ('SUB-000035', 'direction', '', 'up'),
    ('SUB-000035', 'procurement_lead_time', '', 'P1M'),
    ('SUB-000035', 'procurement_frequency', '', 'monthly'),
    ('SUB-000035', 'status_as_of', '', TODAY),
    ('SUB-000035', 'notes', '', 'NPg Sub-market 5: HV SAOU with week-ahead dispatch, month ahead, for delivery in 2026/27; monthly tenders from October 2026 to February 2027 for delivery from November to March (SRC-0012 PDF p.11, p.16, p.21). In 2025/26 the same pattern ran under the name OUSA (SRC-0551 PDF p.6).'),
    ('SUB-000037', 'direction', '', 'up'),
    ('SUB-000037', 'procurement_frequency', '', 'monthly'),
    ('SUB-000037', 'notes', '', 'NPg Sub-market 6: FlexAdvance (SU variant with an 80 percent up-front payment), winter+1 ahead, i.e. delivery in 2027/28; tendered each month from July 2026 to March 2027 in parallel with SAOU_WA for the same zone, with SAOU_WA bids accepted first (SRC-0012 PDF p.9, p.11, p.21, p.29). Procurement depends on a derogation from the Flexibility Market Rules (p.3).'),
    ('SUB-000038', 'direction', '', 'up'),
    ('SUB-000038', 'procurement_frequency', '', 'monthly'),
    ('SUB-000038', 'notes', '', 'NPg Sub-market 7: FlexAdvance, winter ahead, i.e. delivery in 2026/27; tendered monthly from July to September 2026 (Table 9) in parallel with SAOU_WA for the same zone (SRC-0012 PDF p.9, p.11, p.21, p.29). Procurement depends on a derogation from the Flexibility Market Rules (p.3).'),
    # Sub-market 8
    ('SUB-000039', 'direction', '', 'up'),
    ('SUB-000039', 'procurement_lead_time', '', 'P56D'),
    ('SUB-000039', 'procurement_frequency', '', 'ad_hoc'),
    ('SUB-000039', 'status_as_of', '', TODAY),
    ('SUB-000039', 'notes', '', 'NPg Sub-market 8: HV SAOU with 15-minute dispatch to cover planned outages, procured about 8 weeks ahead; tender timing follows each outage, starting with an April 2026 tender (27 MW, six locations in the Northeast; SRC-0012 PDF p.14, p.17, p.21). A second tender, NPg26308, covered one zone (Tanfield-Spennymoor) for 29 June to 24 July 2026 (SRC-0550). Dispatch is within day and instructions are issued by telephone (SRC-0012 PDF p.10).'),
    # legacy-named rows: flag the overlap with the eight 2026/27 sub-markets, no other change
    ('SUB-000029', 'notes', '', 'Catalogue name that overlaps Sub-market 1 (LV SU, winter ahead) of the 2026/27 statement (SRC-0012 PDF p.16); the statement does not use this name. Kept until the Elexon catalogue can be checked (R-014).'),
    ('SUB-000030', 'notes', '', 'Catalogue name that overlaps Sub-market 3 of the 2026/27 statement (winter+1 ahead, HV, SAOU_WA or FlexAdvance) (SRC-0012 PDF p.16); the statement does not use this name or an SU variant at HV. Kept until the Elexon catalogue can be checked (R-014).'),
    ('SUB-000031', 'notes', '', 'Catalogue name that overlaps Sub-market 2 (LV SU, month ahead; SUB-000032) of the 2026/27 statement (SRC-0012 PDF p.16). Kept until the Elexon catalogue can be checked (R-014).'),
    ('SUB-000036', 'notes', '', 'Catalogue name that overlaps Sub-market 5 (HV SAOU, month ahead; SUB-000035) of the 2026/27 statement (SRC-0012 PDF p.16). Kept until the Elexon catalogue can be checked (R-014).'),
    ('SUB-000040', 'notes', OLD40, OLD40 + ' Figure 2 of the 2026/27 statement lists eight sub-markets and none is numbered 9 (SRC-0012 PDF p.16). Kept until the Elexon catalogue can be checked (R-014).'),
    ('SUB-000041', 'notes', OLD41, OLD41 + ' Figure 2 of the 2026/27 statement lists eight sub-markets and none is numbered 10 (SRC-0012 PDF p.16). Kept until the Elexon catalogue can be checked (R-014).'),
]
# SUB-000037/038 (FlexAdvance): status_as_of left blank for the same reason as MEC-0080.

F2 = 'PDF p.16 (Figure 2)'
BAND = {'SUB-000028': ('Month < x <= Year', 'month_to_year', 'Sub-market 1'), 'SUB-000032': ('Week < x <= Month', 'week_to_month', 'Sub-market 2'),
        'SUB-000033': ('Month < x <= Year', 'month_to_year', 'Sub-market 3'), 'SUB-000034': ('Month < x <= Year', 'month_to_year', 'Sub-market 4'),
        'SUB-000035': ('Week < x <= Month', 'week_to_month', 'Sub-market 5'), 'SUB-000037': ('Month < x <= Year', 'month_to_year', 'Sub-market 6'),
        'SUB-000038': ('Month < x <= Year', 'month_to_year', 'Sub-market 7'), 'SUB-000039': ('Week < x <= Month', 'week_to_month', 'Sub-market 8')}
for sid, (lab, code, nm) in BAND.items():
    cite('sub_market', sid, 'contract_length_band', ST, F2, 'Figure 2 gives NPg %s an auction contract length of "%s" (code %s); the actual minimum and maximum lengths are not stated.' % (nm, lab, code))
    cite('sub_market', sid, 'direction', ST, F2 + ' and Tables 4, 6, 7', '%s: direction of service DTD/GTU, which is `up`.' % nm)
cite('sub_market', 'SUB-000032', 'mechanism_id', ST, F2,
     'Figure 2: Sub-market 2 is LV SU procuring month ahead (flexibility product SU, zone "Reinforcement deferral LV CMZs"), so it belongs to the SU family, not SA OU-WA.')
cite('sub_market', 'SUB-000032', 'legacy_mechanism_id', ST, F2, 'Cleared because the row now belongs to the SU family (MEC-0075) and MEC-0076 was merged into MEC-0077; the lineage is kept in the notes and the change log.', support='context', conf='medium')
cite('sub_market', 'SUB-000032', 'name', ST, F2 + ' and PDF p.13 (Table 6)', 'Submarket 2 for SU for month ahead delivery in 2026/27.')
cite('sub_market', 'SUB-000032', 'notes', ST, 'PDF p.21 (Table 9) and p.29',
     'Month-ahead tenders run monthly (tender Oct 2026 to Feb 2027 for delivery Nov 2026 to Mar 2027); only category 1 (operational, MPAN) assets may be bid into short-term tenders.')
cite('sub_market', 'SUB-000032', 'procurement_lead_time', ST, F2, 'Sub-market 2 is described as "procuring month ahead"; P1M follows that label.', conf='medium')
cite('sub_market', 'SUB-000032', 'procurement_frequency', ST, 'PDF p.21 (Table 9, Table 10)', 'Tenders for this sub-market take place each month from October to February.')
cite('sub_market', 'SUB-000035', 'procurement_lead_time', ST, F2, 'Sub-market 5 is described as "procuring month ahead"; P1M follows that label.', conf='medium')
cite('sub_market', 'SUB-000035', 'procurement_frequency', ST, 'PDF p.21 (Table 9, Table 10)', 'SAOU_WA month-ahead tenders take place each month from October to February (ITT published 1st, bids close 12th, awards 19th, indicative).')
cite('sub_market', 'SUB-000035', 'notes', ST25, 'PDF p.6 and p.10 (Table 5)', 'In 2025/26 monthly month-ahead tenders in Autumn and Winter used SAOU with week-ahead dispatch, named OUSA.', support='context', conf='medium')
for sid in ('SUB-000028', 'SUB-000033', 'SUB-000034'):
    cite('sub_market', sid, 'procurement_frequency', ST, 'PDF p.21 (Table 9)', 'Long-term winter-ahead and winter+1-ahead requirements are tendered once, in July.')
    cite('sub_market', sid, 'notes', ST, 'PDF p.11, p.13, p.16, p.21', 'Sub-market definition and July tender (Tables 4, 6, 9 and Figure 2).')
for sid in ('SUB-000037', 'SUB-000038'):
    cite('sub_market', sid, 'procurement_frequency', ST, 'PDF p.9 (Figure 1) and p.21 (Table 9)', 'FlexAdvance is tendered each month from July 2026 to March 2027.')
    cite('sub_market', sid, 'notes', ST, 'PDF p.9, p.11, p.29', 'FlexAdvance definition, parallel competition with SAOU_WA and acceptance priority (SAOU first).')
for sid in ('SUB-000028', 'SUB-000032', 'SUB-000033', 'SUB-000034', 'SUB-000035'):
    cite('sub_market', sid, 'status_as_of', ST, 'PDF p.7-8 and p.16', 'The April 2026 statement plans this sub-market for 2026/27; this is a plan, not a record of tenders held.', conf='medium')
cite('sub_market', 'SUB-000039', 'procurement_lead_time', ST, 'PDF p.14 (Table 7)', 'Sub-market 8 is for SAOU delivery "approx. 8 weeks ahead"; stored as P56D (the validator does not accept week durations).', conf='medium')
cite('sub_market', 'SUB-000039', 'procurement_frequency', ST, 'PDF p.17 and p.21 (Table 9)', 'Outage tenders follow the plans for each outage: an April 2026 tender and at least two further ones.', conf='medium')
cite('sub_market', 'SUB-000039', 'status_as_of', ITT, 'PDF p.2', 'The June 2026 outage tender (NPg26308) shows the sub-market running.')
cite('sub_market', 'SUB-000039', 'notes', ST, 'PDF p.10 and p.14 (Table 7)', 'Dispatch within day by telephone; six outage locations in the April tender.')
cite('sub_market', 'SUB-000039', 'notes', ITT, 'PDF p.2 and p.7', 'Second planned-outage tender: one 11 kV zone, 29 June to 24 July 2026.')
for sid, ov in (('SUB-000029', 'SU, winter ahead'), ('SUB-000030', 'winter+1 ahead'), ('SUB-000031', 'month ahead'), ('SUB-000036', 'month ahead'),
                ('SUB-000040', 'Sub-market 9'), ('SUB-000041', 'Sub-market 10')):
    cite('sub_market', sid, 'notes', ST, F2, 'The 2026/27 statement lists eight sub-markets (numbers 1 to 8) and none matches this catalogue name or number (%s).' % ov,
         support='context', conf='medium')

# ------------------------------------------------------------------ MARKET_INFO
MI_EDITS = []
MI_NEW = []
for m in (SU, SM_WA, OUT):
    MI_EDITS.append((m, 'market_structure', '', 'single_buyer'))
SUNOTE = ('NPg is the only buyer; tenders run on Piclo Flex. For SU and FlexAdvance NPg publishes a guide price, the maximum utilisation price it will pay '
          'in a zone, set as available budget divided by forecast MWh (SRC-0012 PDF p.18). Bids can be split into parts of at least 10 kW and can limit the '
          'runtime inside the service window (PDF p.19). Service windows are set per zone and are not stored. Indicative monthly cycle: invitation to tender on the 1st, bids close on '
          'the 12th, awards on the 19th (PDF p.21). Short-term (month-ahead) tenders accept only operational assets with a valid MPAN; long-term tenders accept '
          'both categories, with operational assets ranked first (PDF p.29). The statement does not say whether accepted bids are paid as bid or at a clearing price, so pricing_rule is left blank.')
WANOTE = ('Payment is for availability (GBP/MW/h) and utilisation; bidders set each price freely, and NPg publishes an available budget, an anticipated dispatch rate and a '
          'maximum effective price (MEP = budget / (availability MWh + anticipated utilisation MWh)) as a ceiling (SRC-0012 PDF p.18). Bids are compared on effective price, which blends the availability '
          'price, the utilisation price and the anticipated dispatch rate; dispatch decisions use the utilisation price (PDF p.31). Availability is set at trade and utilisation is confirmed week ahead (PDF p.8, p.15). '
          'Long-term tenders run in July, month-ahead tenders monthly from October to February (PDF p.21). The week-ahead variant depends on change proposal FLX CP003, expected to be decided by June 2026 (p.8). pricing_rule is left blank (not stated).')
FANOTE = ('FlexAdvance is NPg\'s own SU variant: requirements are set at trade award and payment is for utilisation only, but NPg pays 80 percent of the forecast flexibility value up front, '
          'when the assets are built, and 20 percent at utilisation, with a reconciliation that can claw payment back for under-delivery (SRC-0012 PDF p.9). Monthly tenders from July 2026 to March 2027; bidders send a '
          'development plan for the assets and are credit checked for the up-front amount (PDF p.9, p.19). It runs as a parallel competition with SAOU_WA in July and SAOU_WA bids are accepted first (PDF p.29). '
          'Procurement is subject to a derogation from the Flexibility Market Rules (PDF p.3). Like SU it has a guide price. No FMR-PD variant exists for it.')
OUTNOTE = ('Planned-outage support: NPg pays availability and utilisation, procured about eight weeks ahead, with a "maximum effective price" ceiling (SRC-0012 PDF p.14, p.18). In the June 2026 tender (NPg26308) the availability price was fixed by NPg at GBP 38/MWh '
           'and the maximum utilisation price was GBP 2,000/MWh (SRC-0550 PDF p.7; stored as parameter values). Service windows were 11:00-13:30 and 16:30-19:30 on weekdays in that tender (not stored: several windows). Dispatch is within day by telephone, not through the platform (SRC-0012 PDF p.10). pricing_rule is left blank (not stated).')
MI_EDITS += [(SU, 'notes', '', SUNOTE), (SM_WA, 'notes', '', WANOTE), (OUT, 'notes', '', OUTNOTE)]
MI_NEW.append(dict(mechanism_id=FA, market_structure='single_buyer', availability_payment='no', utilisation_payment='yes',
                   utilisation_payment_unit='gbp_per_mwh', notes=FANOTE, record_status='proposed'))
for m in (SU, SM_WA, OUT):
    cite('market_info', m, 'market_structure', ST, F2, 'Figure 2 names the system operator (NPg) as the single buyer of every sub-market.', conf='medium')
cite('market_info', FA, '*', ST, 'PDF p.3 footnote 1, p.9 (Figure 1), p.16 (Figure 2)',
     'FlexAdvance: SU variant, utilisation-only payment (no availability payment), 80 percent up front and 20 percent at utilisation.')
cite('market_info', FA, 'availability_payment', ST, 'PDF p.9 (Figure 1)', 'There is no availability payment.')
cite('market_info', FA, 'utilisation_payment', ST, 'PDF p.9 (Figure 1)', 'Payment is based on utilisation; the settlement calculation is as for the standard product.')
cite('market_info', FA, 'utilisation_payment_unit', ST, 'PDF p.15 (Table 8) and p.18', 'Utilisation is priced in GBP/MWh (guide price per MWh); the settlement calculation follows the standard SU product.', conf='medium')
cite('market_info', FA, 'market_structure', ST, F2, 'NPg is the single buyer.', conf='medium')
cite('market_info', SU, 'notes', ST, 'PDF p.18-19, p.21, p.29', 'Guide price, bid splitting (10 kW minimum), monthly cycle and category 1 asset rule.')
cite('market_info', SM_WA, 'notes', ST, 'PDF p.8, p.15, p.18, p.21, p.31', 'Payment structure, MEP, effective price, week-ahead dispatch and tender timetable.')
cite('market_info', SM_WA, 'notes', PD, 'Table 3 (SA OU-WA column) and amendment record', 'FMR-PD v4.2 defines the SA OU-WA variant; the statement refers to FLX CP003 as pending.', support='context', conf='medium')
cite('market_info', OUT, 'notes', ST, 'PDF p.10, p.14, p.18', 'Eight-week-ahead outage tenders, MEP ceiling and telephone dispatch.')
cite('market_info', OUT, 'notes', ITT, 'PDF p.7', 'June 2026 tender table: fixed availability price GBP 38/MWh, maximum utilisation price GBP 2,000/MWh, windows 11:00-13:30 and 16:30-19:30 Monday to Friday.')
cite('market_info', FA, 'notes', ST, 'PDF p.3, p.9, p.19, p.29', 'Up-front payment, clawback, development plan, credit check and parallel competition with SAOU_WA.')

# ------------------------------------------------------------------ TECHNICAL
TE_EDITS = []
TE_NEW = []
for m in (SU, SM_WA, OUT):
    TE_EDITS.append((m, 'min_capacity_mw', '', '0.01'))
for m in (SM_WA, OUT):
    TE_EDITS.append((m, 'dispatcher', '', 'operator'))
    TE_EDITS.append((m, 'dispatch_method', '', 'operator_instruction'))
MINN = 'min_capacity_mw 0.01 is the 10 kW minimum bid capacity (SRC-0012 PDF p.19; for planned outages, 10 kW per zone in SRC-0550 PDF p.8); it is not a minimum asset size.'
TE_EDITS += [
    (SU, 'notes', '', 'For SU, dispatch is fixed when the contract is made, so there are no later dispatch decisions and dispatcher and dispatch_method are left blank (SRC-0012 PDF p.10). ' + MINN),
    (SM_WA, 'notes', '', 'NPg decides utilisation after trade award and instructs it a week ahead, ranking available flexibility by cost and effectiveness (SRC-0012 PDF p.8, p.10, p.15). Instructions go through Piclo Flex. ' + MINN),
    (OUT, 'notes', '', 'Dispatch is within day and instructions are issued by telephone, not through Piclo Flex (SRC-0012 PDF p.10). In the June 2026 tender the DER must be half-hourly metered; dispatchable assets only, so intermittent solar PV and wind are not eligible unless a battery provides the turn-up (SRC-0550 PDF p.3, p.8). ' + MINN),
]
TE_NEW.append(dict(mechanism_id=FA, min_capacity_mw='0.01', notes='Dispatch is fixed when the contract is made (SU variant), so dispatcher and dispatch_method are left blank (SRC-0012 PDF p.9-10). ' + MINN, record_status='proposed'))
for m in (SU, SM_WA, OUT, FA):
    cite('technical', m, 'min_capacity_mw', ST, 'PDF p.19', 'Bidders can split capacity into smaller volumes provided each bid is at least 10 kW; stored as 0.01 MW.', conf='medium')
cite('technical', OUT, 'min_capacity_mw', ITT, 'PDF p.8', 'Capacity available must be at least 10 kW per zone (aggregate for an aggregation of assets).', conf='medium')
for m in (SM_WA, OUT):
    cite('technical', m, 'dispatcher', ST, 'PDF p.10', 'NPg makes dispatch decisions after trade award for SAOU and issues the instructions.')
    cite('technical', m, 'dispatch_method', ST, 'PDF p.10', 'Dispatch by instruction from NPg (week ahead for SAOU_WA; within day by telephone for outage support).')
cite('technical', SU, 'notes', ST, 'PDF p.10', 'For SU dispatch is determined at contracting; there are no subsequent dispatch decisions.')
cite('technical', SM_WA, 'notes', ST, 'PDF p.8, p.10, p.15', 'Week-ahead dispatch instructions after trade award.')
cite('technical', OUT, 'notes', ST, 'PDF p.10', 'Outage-support dispatch is within day by telephone.')
cite('technical', OUT, 'notes', ITT, 'PDF p.3 and p.8', 'Dispatchable assets only; solar PV and wind not eligible unless paired with a battery; half-hourly metering.')
cite('technical', FA, '*', ST, 'PDF p.9-10', 'FlexAdvance is an SU variant; dispatch is set at contract.', conf='medium')

# ------------------------------------------------------------------ ELIGIBILITY
EL = []
_e = [350]


def elg(m, ptype, s, loc, note, conditions, conf='medium'):
    eid = 'ELG-%06d' % _e[0]
    _e[0] += 1
    EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role='provider', applies='yes',
                   conditions=conditions, notes='', record_status='proposed'))
    cite('eligibility', eid, 'applies', s, loc, note, conf=conf)
    return eid


BASE = 'Providers qualify through the Piclo Dynamic Procurement System and sign the standard contract (SRC-0012 PDF p.19).'
SHORT = ' Short-term tenders accept only operational assets with a valid MPAN (SRC-0012 PDF p.29).'
for m, tag, extra in ((SU, 'SU', SHORT), (SM_WA, 'SAOU_WA', SHORT), (FA, 'FlexAdvance', ''), (OUT, 'SAOU_15', '')):
    g = elg(m, 'generation', ST, 'PDF p.7', 'NPg seeks active power services through generation turn up, demand turn down or battery discharge (%s).' % tag, BASE + extra)
    d = elg(m, 'demand', ST, 'PDF p.7', 'NPg seeks active power services through generation turn up, demand turn down or battery discharge (%s).' % tag, BASE + extra)
    elg(m, 'storage', ST, 'PDF p.7', 'Battery discharge is one of the accepted routes (%s).' % tag, BASE + extra)
    if m == OUT:
        for r in EL:
            if r['eligibility_id'] == g:
                r['conditions'] += ' Only dispatchable generation: intermittent solar PV and wind are not eligible unless paired with a battery that provides the turn-up (SRC-0550 PDF p.3, June 2026 tender).'
            if r['eligibility_id'] == d:
                r['conditions'] += ' At two outage locations (Low Spennymoor, Toronto) the requirement is generation turn-up or battery discharge only, so demand turn-down is not accepted there (SRC-0012 PDF p.14).'
        cite('eligibility', g, 'conditions', ITT, 'PDF p.3', 'Intermittent generation not eligible unless coupled with a battery (June 2026 outage tender).', conf='medium')
        cite('eligibility', d, 'conditions', ST, 'PDF p.14 (Table 7 footnote)', 'Low Spennymoor and Toronto outage requirements must be met by generation turn-up.', conf='medium')

# ------------------------------------------------------------------ PARAMETER_VALUES
PV = []
_p = [350]


def pv(m, parameter, qualifier, value, unit, vfrom, vto, as_of, status, s, loc, note, sub='', conf='high'):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sub, parameter=parameter, qualifier=qualifier,
                   value=value, unit=unit, valid_from=vfrom, valid_to=vto, as_of_date=as_of, value_status=status,
                   source_id=s, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', s, loc, note, conf=conf)


Y26 = ('2026-04-01', '2027-03-31', '2026-04-01')
Y27 = ('2027-04-01', '2028-03-31', '2026-04-01')
pv(SU, 'target_capacity', 'LV requirements tendered in 2026/27 (Sub-markets 1 and 2), 13 distribution substations', '0.765', 'mw', *Y26,
   'forecast', ST, 'PDF p.13 (Table 6)', 'Total anticipated LV requirement for delivery in 2026/27; anticipated and subject to revision before each tender (PDF p.8).')
for m, tagq in ((SM_WA, 'HV requirements tendered through SAOU_WA (Sub-markets 3, 4, 5)'), (FA, 'HV requirements tendered through FlexAdvance (Sub-markets 6, 7)')):
    par = ' The same requirement is tendered in parallel through SAOU_WA and FlexAdvance, so the two rows are not additive.'
    pv(m, 'target_capacity', tagq + ', delivery 2026/27', '11.006', 'mw', *Y26, 'forecast', ST, 'PDF p.11 (Table 4)',
       'Total of the 10 primary-substation zone requirements for 2026/27 (four depend on new connections).' + par)
    pv(m, 'target_capacity', tagq + ', delivery 2027/28', '17.378', 'mw', *Y27, 'forecast', ST, 'PDF p.11 (Table 4)',
       'Total of the zone requirements for 2027/28 (winter+1 ahead).' + par)
pv(SM_WA, 'target_capacity', 'HV requirement signposted for 2028/29, not yet tendered (24 locations)', '38.810', 'mw', '2028-04-01', '2029-03-31', '2026-04-01',
   'forecast', ST, 'PDF p.12 (Table 5)', 'Potential future requirement signposted through NPg\'s Open Data Portal and Piclo, not yet tendered.')
pv(SM_WA, 'target_capacity', 'HV requirement signposted for 2029/30, not yet tendered (24 locations)', '53.790', 'mw', '2029-04-01', '2030-03-31', '2026-04-01',
   'forecast', ST, 'PDF p.12 (Table 5)', 'Potential future requirement signposted through NPg\'s Open Data Portal and Piclo, not yet tendered.')
pv(OUT, 'target_capacity', 'planned-outage requirements tendered for 2026/27 (six locations)', '27.0', 'mw', *Y26, 'forecast', ST, 'PDF p.14 (Table 7)',
   'Total of the six outage zone requirements for 2026/27 (the April 2026 tender); requirements are anticipated and may change.', sub='SUB-000039')
pv(OUT, 'target_capacity', 'planned-outage requirements for 2027/28 (two locations)', '11.0', 'mw', *Y27, 'forecast', ST, 'PDF p.14 (Table 7)',
   'Skerneside 3.0 MW and Toronto 8.0 MW in March to May 2027.', sub='SUB-000039')
pv(FA, 'upfront_payment_share', 'share of forecast flexibility value paid when the assets are built', '80', 'percent', *Y26, 'final', ST, 'PDF p.9 (Figure 1)',
   'NPg pays 80 percent of the forecast flexibility value up front and the remaining 20 percent at utilisation, with a clawback for under-delivery.')
T = ('2026-06-29', '2026-07-24', '2026-06-02')
Q = 'Tanfield-Spennymoor, tender NPg26308 (SAOU_15)'
pv(OUT, 'fixed_availability_price', Q, '38', 'gbp_per_mwh', *T, 'final', ITT, 'PDF p.7 (Table 1)',
   'Fixed availability price set by NPg in the invitation to tender; stated in GBP/MWh in the source, not GBP/MW/h.', sub='SUB-000039')
pv(OUT, 'price_cap', Q + ', maximum utilisation price', '2000', 'gbp_per_mwh', *T, 'final', ITT, 'PDF p.7 (Table 1)',
   'Maximum utilisation price NPg will accept in this tender.', sub='SUB-000039')
pv(OUT, 'anticipated_dispatch_rate', Q, '5.26', 'percent', *T, 'final', ITT, 'PDF p.7 (Table 1)',
   'Anticipated dispatch rate 0.0526, stored as a percentage; not a guarantee of dispatch to any bidder (PDF p.6).', sub='SUB-000039')
pv(OUT, 'budget', Q + ', "probability based spend" in the tender table', '10223.98', 'gbp', *T, 'final', ITT, 'PDF p.7 (Table 1)',
   'The tender table column is headed "Probability Based Spend"; it is not defined further, so reading it as the tender budget is medium confidence.', sub='SUB-000039', conf='medium')
pv(OUT, 'target_capacity', Q + ', 2 MW in the morning window and 3 MW in the afternoon window', '3', 'mw', *T, 'final', ITT, 'PDF p.2 and p.7 (Table 1)',
   'Up to 3 MW at one 11 kV zone, Monday to Friday, windows 11:00-13:30 (2 MW) and 16:30-19:30 (3 MW); the larger window is stored.', sub='SUB-000039')

# ------------------------------------------------------------------ MILESTONES
MS = []
_m = [160]


def mil(m, sub, mtype, date, prec, dstat, s, loc, note, conf='high'):
    mid = 'MIL-%06d' % _m[0]
    _m[0] += 1
    MS.append(dict(milestone_id=mid, mechanism_id=m, sub_market_id=sub, milestone_type=mtype, milestone_date=date,
                   date_precision=prec, date_status=dstat, source_id=s, notes=note, record_status='proposed'))
    cite('milestone', mid, '*', s, loc, note, conf=conf)


mil(OUT, 'SUB-000039', 'auction_held', '2026-04-01', 'month', 'planned', ST, 'PDF p.8 (section 2) and p.14 (Table 7)',
    'NPg planned to tender in April 2026 for up to 27 MW of planned-outage support at six locations (the statement is a plan; no outcome was read).', conf='medium')
mil(FA, '', 'auction_held', '2026-07-01', 'month', 'planned', ST, 'PDF p.9 (Figure 1) and p.21 (Table 9)',
    'First monthly FlexAdvance tender planned for July 2026 (tenders each month to March 2027); procurement is subject to a derogation, and no source read confirms the tender was held.', conf='medium')

# ------------------------------------------------------------------ RELATIONSHIPS
REL = [dict(relationship_id='REL-0160', from_mechanism_id=FA, to_mechanism_id=SU, relationship_type='variant_of', source_id=ST,
            notes='FlexAdvance is NPg\'s own variant of the standard SU product: same service requirements set at trade award and utilisation-only payment, but with an 80 percent up-front payment (PDF p.3, p.9).',
            record_status='proposed'),
       dict(relationship_id='REL-0161', from_mechanism_id=SM_WA, to_mechanism_id=FA, relationship_type='coupled_with', source_id=ST,
            notes='NPg tenders each HV reinforcement requirement simultaneously through FlexAdvance and SAOU_WA; in the July tender SAOU_WA bids are accepted first, then FlexAdvance bids fill any gap (PDF p.8, p.29).',
            record_status='proposed')]
cite('mechanism_relationship', 'REL-0160', '*', ST, 'PDF p.3 footnote 1, p.9 (Figure 1)', 'FlexAdvance is described as a variant of the standard Scheduled Utilisation product.')
cite('mechanism_relationship', 'REL-0161', '*', ST, 'PDF p.8 and p.29', 'Parallel competitions for SAOU_WA and FlexAdvance in one zone; coupled_with is the closest existing relationship type (parallel procurement, see proposal Q8).', conf='medium')

# ------------------------------------------------------------------ ROLES (confirmations only)
for rid in ('MOR-000138', 'MOR-000144', 'MOR-000153', 'MOR-000159'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.16 (Figure 2)', 'NPg is shown as system operator and buyer for every sub-market. No change.')
for rid in ('MOR-000139', 'MOR-000145', 'MOR-000154', 'MOR-000160'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.10, p.17, p.19', 'April 2026 statement confirms: Piclo Flex hosts tenders, prequalification (Dynamic Procurement System) and bidding. No change.')
for rid in ('MOR-000140', 'MOR-000146', 'MOR-000155'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.10', 'April 2026 statement confirms: Piclo Flex is used for dispatch and settlement (an end-to-end platform). No change.')
cite('mechanism_org_role', 'MOR-000140', '*', ST25, 'PDF p.6',
     'The 2025/26 statement says dispatch and settlement then ran on the "Flexible Power platform" while a platform tender was under way, so the Piclo Flex dispatch role is current for 2026/27 and may not hold for 2025/26. No change made.',
     support='context', conf='medium')
cite('mechanism_org_role', 'MOR-000160', '*', ST, 'PDF p.10',
     'Outage-support dispatch (MEC-0082) is within day by telephone, so there is no dispatch_platform role for it; none is added.', support='context')


# ------------------------------------------------------------------ write main drafts
def mk(table, rows):
    write(os.path.join(HERE, table + '.csv'), header(table), rows)


mk('SOURCES', SOURCES)
mk('CITATIONS', CITS)
mk('MARKET_INFO', MI_NEW)
mk('TECHNICAL', TE_NEW)
mk('ELIGIBILITY', EL)
mk('PARAMETER_VALUES', PV)
mk('MILESTONE', MS)
mk('MECHANISM_RELATIONSHIP', REL)
mk('LK_PARAMETER', LK_PARAMETER)


def mke(name, keyname, rows):
    write(os.path.join(HERE, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


mke('MECHANISM', 'mechanism_id', MECH_EDITS)
mke('SUB_MARKET', 'sub_market_id', SUB_EDITS)
mke('MARKET_INFO', 'mechanism_id', MI_EDITS)
mke('TECHNICAL', 'mechanism_id', TE_EDITS)

# ------------------------------------------------------------------ optional/ (each folder applies on top of the main drafts)
EDH = ['mechanism_id', 'field', 'old_value', 'new_value']
CH = header('CITATIONS')
LEG = ('SUB-000029', 'SUB-000030', 'SUB-000031', 'SUB-000036', 'SUB-000040', 'SUB-000041')
OPTS = {
    'keep_direction_both': [
        ('MECHANISM_edits', EDH, [(m, 'direction', 'up', 'both') for m in FAMS]),
        ('CITATIONS', CH, [dict(citation_id='CIT-004900', table_name='mechanism', record_key=SU, field_name='direction', source_id=ST,
                                locator='PDF p.16', support='context', confidence='medium',
                                quote_or_note='Keeps the earlier unsourced `both`; the 2026/27 statement shows only DTD/GTU (up) services for NPg.')])],
    'flexadvance_planned': [
        ('MECHANISM_edits', EDH, [(FA, 'status', 'live', 'planned'), (FA, 'status_as_of', '', TODAY)]),
        ('CITATIONS', CH, [dict(citation_id='CIT-004901', table_name='mechanism', record_key=FA, field_name='status', source_id=ST,
                                locator='PDF p.3 footnote 1', support='supports', confidence='low',
                                quote_or_note='FlexAdvance procurement is subject to a derogation; no source read shows it approved or a tender held, so `planned` is the cautious reading.')])],
    'deprecate_legacy_submarkets': [
        ('SUB_MARKET_edits', ['sub_market_id', 'field', 'old_value', 'new_value'], [(s, 'record_status', 'draft', 'deprecated') for s in LEG]),
        ('CITATIONS', CH, [dict(citation_id='CIT-%06d' % (4910 + i), table_name='sub_market', record_key=s, field_name='record_status', source_id=ST,
                                locator='PDF p.16 (Figure 2)', support='context', confidence='low',
                                quote_or_note='Figure 2 lists eight sub-markets, none matching this catalogue name or number; deprecating rests on name matching only, so the Elexon catalogue should confirm (R-014).')
                           for i, s in enumerate(LEG)])],
}
for name, parts in OPTS.items():
    os.makedirs(os.path.join(OPT, name), exist_ok=True)
    for fn, hdr, rows in parts:
        write(os.path.join(OPT, name, fn + '.csv'), hdr, rows)
print('CIT last', CITS[-1]['citation_id'], 'ELG', _e[0] - 1, 'PAR', _p[0] - 1, 'MIL', _m[0] - 1)
