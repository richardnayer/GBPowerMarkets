"""Build the R-073 drafts (DSO details for UK Power Networks, MEC-0110..0111) in apply_research.py format.

Writes research/drafts/R-073/ and research/drafts/R-073/optional/. Reads CSV/ only for headers; never writes to CSV/.
Run:  python research/drafts/R-073/build_r073.py
Page numbers are PDF pages. SRC-0016 = UKPN Flexibility Services Procurement Statement, March 2026 (document page = PDF page - 2).
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'
ST = 'SRC-0016'    # UKPN statement March 2026
PG = 'SRC-0800'    # UKPN Participation Guidance V1.2 (May 2025, Tender Round 12)
WB = 'SRC-0801'    # UKPN Day-Ahead Launch Webinar slides, 27 March 2024
SAOU, SU, LTSU_SUB, SAOU_SUB, SUDA_SUB = 'MEC-0110', 'MEC-0111', 'SUB-000065', 'SUB-000063', 'SUB-000064'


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
_n = [7000]


def cite(t, k, f, s, loc, note, support='supports', conf='high', store=None):
    store = CITS if store is None else store
    cid = 'CIT-%06d' % _n[0]
    _n[0] += 1
    store.append(dict(citation_id=cid, table_name=t, record_key=k, field_name=f, source_id=s, locator=loc,
                      support=support, confidence=conf, quote_or_note=note))


# ------------------------------------------------------------------ SOURCES
SOURCES = [
    dict(source_id=PG, title='Participation Guidance V1.2 (UK Power Networks DSO flexibility, Tender Round 12)', publisher='ORG-0021',
         url='https://files.dso.ukpowernetworks.co.uk/app/uploads/2024/10/Participation-Guidance-V1.2.pdf', source_type='primary', doc_type='service_terms',
         version_or_date='2025-05', accessed_date=TODAY, archive_url='',
         notes='25-page PDF; version table (PDF p.3): v1.0 April 2024, v1.1 October 2024 (Tender Round 11), v1.2 May 2025 (Tender Round 12). Covers LT-SU, SAOU and DA-SU: product table (p.5), minimum technical requirements (p.7), eligibility of planned assets (p.12), day-ahead process and market rules with 10:00 / 12:00 / 13:30 timings and pay-as-bid (p.13-14), long-term bidding rules and clearing (p.14-15), payment and the 5 percent grace factor / multiplier 3 (p.17-19), baselines (p.20-21). Later versions may exist (the March 2026 statement says baselines and settlement are being aligned to Elexon rules).',
         reuse_terms='terms not checked in this run (R-019).'),
    dict(source_id=WB, title='Day-Ahead Launch Webinar slides, 27 March 2024 (UK Power Networks DSO and EPEX SPOT)', publisher='ORG-0021',
         url='https://files.dso.ukpowernetworks.co.uk/app/uploads/2024/04/Day-Ahead-Webinar-Slides-27.03.24.pdf', source_type='primary', doc_type='other',
         version_or_date='2024-03-27', accessed_date=TODAY, archive_url='',
         notes='26-page slide PDF. Slide 7: long-term (bi-annual) and day-ahead products and the 10 kW / 30 minute minimum; slide 10: launch timeline (day-ahead auctions begin April 2024); slide 12: day-ahead auction timings (competitions by 10:00, pay-as-bid, offers and gate closure 12:00, awards by 13:30); slide 25: day-ahead tenders from end April 2024. Superseded in detail by SRC-0800 and SRC-0016.',
         reuse_terms='terms not checked in this run (R-019).'),
]

LK_MARKET_OBJECTIVE = [dict(code='minimise_procurement_cost', label='Minimise procurement cost',
                            definition='A single buyer clears its auction by choosing the accepted offers that meet the required volume at the lowest total cost, rejecting offers above a maximum price; there are no buy-side bids, so the objective is not social welfare (UK Power Networks long-term and day-ahead flexibility auctions).',
                            source_id=ST)]
LK_PARAMETER = [dict(code='fixed_price', label='Fixed price',
                     definition='A price the buyer sets in advance and pays as stated, which providers accept rather than bid (UK Power Networks: a fixed price per kW per year for flexibility at low-voltage constraints, currently around GBP 70/kW/year). Use the unit for the basis.',
                     source_id=ST)]

# ------------------------------------------------------------------ MECHANISM edits
MECH_EDITS = [(SAOU, 'status_as_of', '', TODAY), (SU, 'status_as_of', '', TODAY)]
cite('mechanism', SAOU, 'status', ST, 'PDF p.6 (products list) and p.23-24 (Appendix C)',
     'SAOU is one of the three products UKPN says it continues to procure in 2026/27 (LTSU, SAOU, day-ahead SU), with no new products planned.')
cite('mechanism', SU, 'status', ST, 'PDF p.6 (products list) and p.23-24 (Appendix C)',
     'Scheduled Utilisation is procured both through long-term tenders (LTSU) and in day-ahead auctions in 2026/27.')
cite('mechanism', SAOU, 'direction', PG, 'PDF p.7 (section 3.1)',
     'The guidance allows both directions (reduced imports or increased exports in demand-constrained zones; increased imports or reduced exports in generation-constrained zones), so `both` is supported for the family.', conf='medium')
cite('mechanism', SU, 'direction', ST, 'PDF p.3 (executive summary)',
     'Day-ahead SU auctions cover demand reduction and generation turn-up and also demand turn-up and generation turn-down, so the family is both-ways.')
cite('mechanism', SAOU, 'standard_variant', ST, 'PDF p.23-24 (Appendix C)',
     'Appendix C shows UKPN SAOU with industry-standard parameters: availability and utilisation payments, availability fixed at trade and not changeable, utilisation instructed operationally day ahead, no maximum response time. Fits FMR-PD SA OU-DA.')
cite('mechanism', SU, 'standard_variant', ST, 'PDF p.23-24 (Appendix C)',
     'Appendix C shows UKPN SU (day ahead and long-term) as the industry-standard utilisation-only product, prices set at trade, no response time. Fits FMR-PD SU.')

# ------------------------------------------------------------------ SUB_MARKET edits
SUB_EDITS = [
    (SAOU_SUB, 'external_code', '', 'SAOU'),
    (SAOU_SUB, 'direction', '', 'up'),
    (SAOU_SUB, 'procurement_frequency', '', 'seasonal'),
    (SAOU_SUB, 'status_as_of', '', TODAY),
    (SAOU_SUB, 'notes', '', 'Contracts are awarded in the long-term tenders (two a year, April and October). The provider commits availability in contracted seasons and windows and is paid an availability fee; utilisation is confirmed in the day-ahead auctions, where SAOU holders may lower their utilisation price up to an agreed cap (SRC-0016 PDF p.6, p.8; SRC-0800 PDF p.6). The "Day Ahead" in the name refers to that day-ahead utilisation instruction. Bids must be for whole service windows and delivery seasons, summer and winter are independent bids, and a portfolio may bid for SAOU or LTSU but not both (SRC-0800 PDF p.14-15). TR14 contracts address constraints up to Winter 2027/28 (SRC-0016 PDF p.6). No minimum or maximum contract length is stated, so none is stored. Direction up follows the 2026/27 statement (long-term tenders cover demand reduction and generation turn-up, PDF p.3); the guidance also allows generation-constrained zones (SRC-0800 PDF p.7).'),
    (SUDA_SUB, 'external_code', '', 'SU'),
    (SUDA_SUB, 'direction', '', 'both'),
    (SUDA_SUB, 'procurement_lead_time', '', 'P1D'),
    (SUDA_SUB, 'procurement_frequency', '', 'daily'),
    (SUDA_SUB, 'contract_length_band', '', 'le_day'),
    (SUDA_SUB, 'max_contract_length', '', 'P1D'),
    (SUDA_SUB, 'status_as_of', '', TODAY),
    (SUDA_SUB, 'notes', '', 'Daily utilisation-only auction on Localflex for delivery the next day: UKPN publishes requirements by 10:00, providers submit one offer (MW and GBP/MWh) per portfolio per half-hourly period until 12:00, and results are confirmed by 13:30 (SRC-0016 PDF p.13; SRC-0800 PDF p.13-14). Only operational assets may take part (SRC-0800 PDF p.12). From 2026/27 the auctions also cover demand turn-up and generation turn-down in areas with abundant distributed generation (SRC-0016 PDF p.3); that is why direction is both. More than 500 auctions and over 11 GWh dispatched since April 2024 across 68 zones (PDF p.6, p.8). The 12:00 gate closure is from the May 2025 guidance and the March 2024 webinar; the 2026 statement confirms only the 10:00 and 13:30 times.'),
    (LTSU_SUB, 'external_code', '', 'LTSU'),
    (LTSU_SUB, 'direction', '', 'up'),
    (LTSU_SUB, 'procurement_frequency', '', 'seasonal'),
    (LTSU_SUB, 'status_as_of', '', TODAY),
    (LTSU_SUB, 'notes', '', 'Long-term Scheduled Utilisation: the provider commits to reduce demand (or increase generation) in contracted windows and is paid only a utilisation fee, with no regular dispatch instruction (SRC-0016 PDF p.6; SRC-0800 PDF p.5-6). Introduced in October 2024 (Tender Round 11) to replace Peak Reduction (SRC-0800 PDF p.3). For low-voltage constraints UKPN sets a fixed price per kW rather than taking bids (SRC-0016 PDF p.14; see PARAMETER_VALUES). Awarded in the same two tenders a year as SAOU. A performance factor with a 5 percent grace factor and multiplier 3 applies to the utilisation payment (SRC-0800 PDF p.19). The example bid assessment in Appendix B shows contract rows one winter at a time (1 December to 11 March); no contract length is stated, so none is stored.'),
]
cite('sub_market', SAOU_SUB, 'external_code', ST, 'PDF p.6', 'UKPN abbreviates the product SAOU, defined as contracts awarded in long-term tenders with utilisation confirmed in day-ahead auctions.')
cite('sub_market', SAOU_SUB, 'direction', ST, 'PDF p.3 (executive summary)', 'The long-term tenders cover demand reduction and generation turn-up (up).', conf='medium')
cite('sub_market', SAOU_SUB, 'direction', PG, 'PDF p.7 (section 3.1)', 'The guidance also allows generation-constrained zones (increased imports or reduced exports, down), so `up` is the 2026/27 tender scope rather than a permanent limit.', support='context', conf='low')
cite('sub_market', SAOU_SUB, 'procurement_frequency', ST, 'PDF p.3 and p.6', 'Two long-term tenders a year, launching in April and October (TR14 April 2026, TR15 October 2026); the guidance says biannual, Spring and Autumn (SRC-0800 PDF p.4).')
cite('sub_market', SAOU_SUB, 'status_as_of', ST, 'PDF p.6', 'SAOU is listed as a product procured in 2026/27.')
cite('sub_market', SAOU_SUB, 'notes', ST, 'PDF p.3, p.6, p.8, p.23-24', 'Long-term award, availability commitment, day-ahead utilisation and price reduction up to a cap, TR14 horizon.')
cite('sub_market', SAOU_SUB, 'notes', PG, 'PDF p.6, p.7, p.14-15', 'Whole-window and whole-season bids, summer and winter independent, one product per portfolio.')
cite('sub_market', SUDA_SUB, 'external_code', ST, 'PDF p.6', 'UKPN abbreviates the day-ahead product SU: "Scheduled Utilisation (Day-Ahead) [SU]".')
cite('sub_market', SUDA_SUB, 'direction', ST, 'PDF p.3 (executive summary)', 'Utilisation-only day-ahead auctions cover demand reduction, generation turn-up, demand turn-up and generation turn-down.')
cite('sub_market', SUDA_SUB, 'procurement_lead_time', ST, 'PDF p.6 and p.13', 'Day-ahead auction: the provider agrees to deliver for the following day; requirements by 10:00, decisions by 13:30 on the day before.')
cite('sub_market', SUDA_SUB, 'procurement_frequency', ST, 'PDF p.3 and p.8', 'More than 500 daily auctions held; "regular day-ahead auctions" continue.', conf='medium')
cite('sub_market', SUDA_SUB, 'contract_length_band', ST, 'PDF p.6', 'The provider agrees to deliver flexibility for the following day, so the delivery contract lasts one day or less (offers are per half-hourly period).', conf='medium')
cite('sub_market', SUDA_SUB, 'max_contract_length', ST, 'PDF p.6', 'Contracts are awarded in a day-ahead auction for delivery the following day.', conf='medium')
cite('sub_market', SUDA_SUB, 'status_as_of', ST, 'PDF p.6, p.8', 'Day-ahead SU is procured in 2026/27 and described as continuing in the same way.')
cite('sub_market', SUDA_SUB, 'notes', ST, 'PDF p.3, p.6, p.8, p.13', 'Auction timings, scope including DTU and GTD, volumes since April 2024.')
cite('sub_market', SUDA_SUB, 'notes', PG, 'PDF p.12-14', 'Only operational assets in day-ahead; one offer per portfolio per half-hourly period; gate closure 12:00.')
cite('sub_market', SUDA_SUB, 'notes', WB, 'slide 12', 'March 2024 launch webinar: competitions by 10:00 (pay-as-bid), offers and gate closure 12:00, awards by 13:30.')
cite('sub_market', LTSU_SUB, 'external_code', ST, 'PDF p.6', 'UKPN abbreviates the product LTSU: "(Long-Term) Scheduled Utilisation [LTSU]".')
cite('sub_market', LTSU_SUB, 'direction', ST, 'PDF p.3 (executive summary)', 'The long-term tenders cover demand reduction and generation turn-up (up).', conf='medium')
cite('sub_market', LTSU_SUB, 'procurement_frequency', ST, 'PDF p.3 and p.6', 'Two long-term tenders a year, launching in April and October.')
cite('sub_market', LTSU_SUB, 'status_as_of', ST, 'PDF p.6', 'LTSU is listed as a product procured in 2026/27.')
cite('sub_market', LTSU_SUB, 'notes', ST, 'PDF p.6, p.14, p.22', 'LTSU definition, LV fixed price, Appendix B contract rows.')
cite('sub_market', LTSU_SUB, 'notes', PG, 'PDF p.3, p.5-6, p.19', 'Introduced October 2024 replacing Peak Reduction; utilisation fee only; performance factor 5 percent grace and multiplier 3.')

# ------------------------------------------------------------------ MARKET_INFO edits
MI_EDITS = []
for m in (SAOU, SU):
    MI_EDITS += [(m, 'market_structure', '', 'single_buyer'), (m, 'co_optimised', '', 'yes'), (m, 'market_objective', '', 'minimise_procurement_cost')]
    cite('market_info', m, 'market_structure', ST, 'PDF p.12 and p.19',
         'UKPN is the only buyer: it publishes needs on Localflex, assesses offers against value, volume and budget and awards its standard contract.')
    cite('market_info', m, 'co_optimised', ST, 'PDF p.3 (executive summary)',
         'The day-ahead market is cleared automatically by published logic that co-optimises day-ahead bids with the availability contracts from the long-term auctions (SAOU) and with LTSU.', conf='medium')
    cite('market_info', m, 'market_objective', ST, 'PDF p.19 (Assessment of Competitive Bidding)',
         'Day-ahead SU clears each half-hourly period by minimising the cost of meeting the required capacity, rejecting offers above the maximum price.', conf='medium' if m == SAOU else 'high')
    cite('market_info', m, 'market_objective', PG, 'PDF p.15 (Long-term Awards)',
         'Long-term auctions are cleared for the entire block by minimising the cost of meeting the required capacity; offers above the maximum price are rejected.')
MI_EDITS += [
    (SU, 'gate_closure_offset_days', '', '-1'),
    (SU, 'gate_closure_time', '', '12:00'),
    (SU, 'min_trading_period_minutes', '', '30'),
    (SU, 'max_trading_period_minutes', '', '30'),
    (SU, 'pricing_rule', '', 'pay_as_bid'),
]
cite('market_info', SU, 'gate_closure_offset_days', PG, 'PDF p.13-14 (section 5.1)', 'Day-ahead offers can be submitted or changed up to gate closure at 12:00 on the day before delivery.', conf='medium')
cite('market_info', SU, 'gate_closure_time', PG, 'PDF p.13-14 (section 5.1)', 'Gate closure 12:00 (12pm) for day-ahead offers, May 2025 guidance. The March 2024 launch webinar says the same (slide 12). The March 2026 statement gives only the 10:00 publication and 13:30 decision times (p.13), so the current 12:00 is not re-confirmed.', conf='medium')
cite('market_info', SU, 'gate_closure_time', WB, 'slide 12', 'Offers and changes allowed up to 12:00 gate closure; awards by 13:30.', conf='medium')
cite('market_info', SU, 'min_trading_period_minutes', ST, 'PDF p.19 (Assessment of Competitive Bidding)', 'The day-ahead auction is cleared for each half-hourly market period.', conf='medium')
cite('market_info', SU, 'min_trading_period_minutes', PG, 'PDF p.14 (market rules)', 'One offer is allowed per portfolio per half-hourly market period.', conf='medium')
cite('market_info', SU, 'pricing_rule', PG, 'PDF p.13 (Figure 3)', 'The day-ahead competitions are labelled pay-as-bid.', conf='medium')
cite('market_info', SU, 'pricing_rule', WB, 'slide 12', 'Competitions published by 10:00 (pay-as-bid).', conf='medium')
cite('market_info', SU, 'pricing_rule', ST, 'PDF p.14 (Pricing Strategy)', 'For LV constraints in long-term tenders UKPN sets a fixed price per kW instead of taking bids, so pay-as-bid does not cover every part of this family (see notes).', support='context', conf='medium')
NOTE_SAOU = ('SAOU awards are made in two long-term tenders a year on EPEX SPOT Localflex (TR14 launched April 2026, TR15 October 2026; SRC-0016 PDF p.3-6, p.14). Offers are assessed on value, volume and budget with site-specific ceiling prices set from the value of deferred reinforcement (PDF p.12, p.14); the long-term tender is cleared by minimising cost, rejecting offers above the maximum price and bids under 10 kW (SRC-0800 PDF p.15). A provider may bid SAOU or LTSU for a portfolio, not both (SRC-0800 PDF p.15). The utilisation part is cleared with the other day-ahead bids, and SAOU and day-ahead SU are dispatched in order of increasing utilisation price (SRC-0016 PDF p.8, p.14). The availability fee is paid for all periods available and is reduced by a monthly performance factor (SRC-0800 PDF p.18). Whether long-term offers are paid as bid is not stated, so pricing_rule is left blank. Availability payment unit: the guidance gives GBP/MW/h (SRC-0800 PDF p.5), but Appendix C of the March 2026 statement shows GBP/MWh (PDF p.23), which looks like a slip; the FMR-PD value is kept. UKPN also runs ad hoc tenders for planned outages (pre- or post-fault) and a voltage-management trial; these use the same products and have no row (R-170).')
NOTE_SU = ('Long-term (LTSU) and day-ahead SU share this family. Day-ahead: requirements published by 10:00, offers per portfolio per half-hourly period until 12:00, awards by 13:30 the day before delivery (SRC-0800 PDF p.13-14; SRC-0016 PDF p.13). Pay-as-bid is the guidance label for the day-ahead competitions; long-term offers are assessed on value, volume and budget, and for LV constraints UKPN sets a fixed price per kW (SRC-0016 PDF p.14). Day-ahead offers must be at least 10 kW, with one offer per portfolio per half-hourly period. Trading period 30 minutes is the day-ahead offer period; the long-term product has no such block. UKPN is trialling SU to manage voltage excursions on the LV network (PDF p.10). Settlement uses metered half-hourly data against a baseline, with over-delivery unpaid (SRC-0800 PDF p.17-18).')
MI_EDITS += [(SAOU, 'notes', '', NOTE_SAOU), (SU, 'notes', '', NOTE_SU)]
cite('market_info', SAOU, 'notes', ST, 'PDF p.3-6, p.8, p.14, p.23', 'Tender cycle, assessment, ceiling prices, availability unit discrepancy.')
cite('market_info', SAOU, 'notes', PG, 'PDF p.5, p.15, p.18', 'Whole-product choice per portfolio, clearing rules, availability performance factor, GBP/MW/h unit.')
cite('market_info', SU, 'notes', ST, 'PDF p.10, p.13, p.14', 'Day-ahead timings, LV fixed price, voltage-management trial.')
cite('market_info', SU, 'notes', PG, 'PDF p.13-14, p.17-18', 'Day-ahead rules, settlement on metered data, over-delivery unpaid.')
cite('market_info', SAOU, 'availability_payment_unit', PG, 'PDF p.5 (Table 1) and p.6 (section 2.4)', 'Availability Fee in GBP/MW/h: supports the stored unit.')
cite('market_info', SAOU, 'availability_payment_unit', ST, 'PDF p.23 (Appendix C)', 'Appendix C lists the availability payment unit as GBP/MWh (the same table gives that for the industry-standard column), which conflicts with FMR-PD and the guidance; probably a slip, stored value kept.', support='contradicts', conf='low')
cite('market_info', SAOU, 'utilisation_payment_unit', PG, 'PDF p.5 (Table 1)', 'Utilisation Fee in GBP/MWh.')
cite('market_info', SU, 'utilisation_payment_unit', PG, 'PDF p.5 (Table 1)', 'Utilisation Fee in GBP/MWh for LTSU and day-ahead SU.')
cite('market_info', SAOU, 'availability_payment', PG, 'PDF p.5-6, p.17 (Table 3)', 'SAOU pays an availability fee and a utilisation fee.')
cite('market_info', SU, 'availability_payment', PG, 'PDF p.17 (Table 3)', 'LTSU and day-ahead SU have only a utilisation fee.')

# ------------------------------------------------------------------ TECHNICAL edits
TE_EDITS = []
for m in (SAOU, SU):
    TE_EDITS += [(m, 'min_capacity_mw', '', '0.01'), (m, 'delivery_duration_minutes', '', '30'),
                 (m, 'dispatcher', '', 'operator'), (m, 'dispatch_method', '', 'operator_instruction')]
    cite('technical', m, 'min_capacity_mw', PG, 'PDF p.5 (Table 1) and p.7 (section 3.2)', 'The flexible capacity contracted from a portfolio must be at least 10 kW (0.01 MW); this can be aggregated across several DER in one zone, so it is a minimum bid, not a minimum asset size.')
    cite('technical', m, 'min_capacity_mw', ST, 'PDF p.13 (Table 1) and p.23-24 (Appendix C)', 'The statement repeats 10 kW as the minimum flexible capacity and minimum aggregate unit size.')
    cite('technical', m, 'delivery_duration_minutes', PG, 'PDF p.7 (section 3.2)', 'Maximum run time contracted from a portfolio must be at least 30 minutes; a minimum, not a fixed delivery duration.', conf='medium')
    cite('technical', m, 'delivery_duration_minutes', ST, 'PDF p.13 and p.24 (Appendix C)', 'Minimum run time 30 minutes; minimum utilisation time 30 mins in Appendix C.', conf='medium')
    cite('technical', m, 'dispatcher', ST, 'PDF p.8-9', 'Dispatch is carried out by UKPN DSO Operations in its control room, with decisions on which portfolio to dispatch automated in day-ahead clearing.', conf='medium')
    cite('technical', m, 'dispatch_method', ST, 'PDF p.9', 'UKPN communicates dispatch instructions to providers by email or an API; providers can integrate with a Localflex API.', conf='medium')
    cite('technical', m, 'max_time_to_full_delivery_s', ST, 'PDF p.23 (Appendix C)', 'Appendix C gives maximum response time N/A for both products: confirms the stored not_applicable.')
TE_EDITS.append((SAOU, 'notes', '', 'Availability is requested by UKPN and accepted at trade, cannot be refined or changed afterwards, and utilisation is instructed operationally day ahead (SRC-0016 PDF p.23). Utilisation is continuous with no response time and no payment during response (PDF p.23). min_capacity_mw 0.01 is the 10 kW minimum portfolio capacity per zone (SRC-0800 PDF p.7), and delivery_duration_minutes 30 is the minimum run time, not a fixed duration. Baselines are technology based: zero baseline for storage and schedulable generation, recent history (average of four eligible days) for commercial demand response, fixed profiles for home EVs and heat pumps (SRC-0800 PDF p.20-21). Time-variable availability volumes are not allowed (SRC-0016 PDF p.23).'))
TE_EDITS.append((SU, 'notes', '', 'Utilisation is fixed at trade: a long-term contract sets the windows, and a day-ahead auction award is instructed the day before (SRC-0016 PDF p.23-24). Time-variable utilisation volumes are allowed and partial utilisation instruction is possible (PDF p.24). Day-ahead baselines include last observation or meter-before/after for intermittent generation, zero baseline for storage and schedulable generation turn-up, recent history for commercial demand response (SRC-0800 PDF p.20-21). min_capacity_mw 0.01 is the 10 kW minimum portfolio capacity per zone; delivery_duration_minutes 30 is the minimum run time.'))
cite('technical', SAOU, 'notes', ST, 'PDF p.23', 'Appendix C availability and utilisation parameters for SAOU.')
cite('technical', SAOU, 'notes', PG, 'PDF p.20-21', 'Baseline methodology table.')
cite('technical', SU, 'notes', ST, 'PDF p.23-24', 'Appendix C parameters for SU.')
cite('technical', SU, 'notes', PG, 'PDF p.20-21', 'Baseline methodology table.')

# ------------------------------------------------------------------ ELIGIBILITY
EL = []
_e = [600]
for m in (SAOU, SU):
    if m == SAOU:
        cond = ("Pre-qualified (company checks, Flexibility Services framework agreement, asset registration on Localflex) and connected at or below the zone's maximum connection voltage; portfolio of at least 10 kW and 30 minutes in one zone. Operational assets are eligible; planned or speculative capacity is capped at the higher of 1 MW per provider per tender or three times existing operational capacity in the zone (since TR12; SRC-0800 PDF p.12; SRC-0016 PDF p.7).")
    else:
        cond = ("Pre-qualified (company checks, framework agreement, asset registration on Localflex) and connected at or below the zone's maximum connection voltage; portfolio of at least 10 kW and 30 minutes in one zone. Day-ahead auctions accept only operational assets; long-term (LTSU) also accepts planned assets up to the higher of 1 MW per provider per tender or three times existing operational capacity in the zone (SRC-0800 PDF p.12).")
    for ptype, note in (('generation', 'A DER may be a generator, storage or demand asset or a combination at one site (SRC-0800 PDF p.6); the day-ahead auctions also cover generation turn-down (SRC-0016 PDF p.3).'),
                        ('demand', 'Demand assets (EVs, heat pumps, commercial demand response, energy efficiency) take part; day-ahead auctions also cover demand turn-up (SRC-0800 PDF p.6, p.20-21; SRC-0016 PDF p.3).'),
                        ('storage', 'Storage is named as an eligible DER type and has its own baseline (SRC-0800 PDF p.6, p.20).')):
        eid = 'ELG-%06d' % _e[0]
        _e[0] += 1
        EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role='provider', applies='yes',
                       conditions=cond, notes='', record_status='proposed'))
        cite('eligibility', eid, 'applies', PG, 'PDF p.6, p.7, p.12', note)
        cite('eligibility', eid, 'conditions', PG, 'PDF p.7, p.8, p.12', 'Minimum portfolio size, connection voltage and planned-asset rules.')
        cite('eligibility', eid, 'conditions', ST, 'PDF p.7 and p.12', 'The 2026/27 statement confirms the planned-asset limit (higher of 1 MW per provider per tender or three times operational capacity, applied since TR12) and says IDNO-connected assets are not covered by the automated connectivity checks.')

# ------------------------------------------------------------------ PARAMETER_VALUES
PV = []
_p = [800]


def pv(m, sub, parameter, qual, value, unit, note, src, loc, asof='', conf='high'):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    PV.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sub, parameter=parameter, qualifier=qual, value=value, unit=unit,
                   valid_from='', valid_to='', as_of_date=asof, value_status='final', source_id=src, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', src, loc, note, conf=conf)


GRACE_NOTE = 'Performance factor on the {what}: no reduction down to 95 percent of the requested energy delivered (5 percent grace factor), then a penalisation multiplier of 3 (the guidance writes "3% Penalisation Multiplier"; its Figure 5 and 8 curves fall to zero near 62 percent delivered, which matches 3). Over-delivery is not paid. May 2025 guidance (Tender Round 12); the settlement rules sit in the standard agreement, not read (R-169).'
SAOU_WHAT = 'SAOU availability fee, derived monthly from energy delivered against energy requested'
pv(SAOU, SAOU_SUB, 'utilisation_grace_factor', 'SAOU availability payments (monthly performance factor)', '5', 'percent', GRACE_NOTE.format(what=SAOU_WHAT), PG, 'PDF p.18 (Figure 5)', asof='2025-05-01')
pv(SAOU, SAOU_SUB, 'performance_multiplier', 'SAOU availability payments (monthly performance factor)', '3', 'multiplier', GRACE_NOTE.format(what=SAOU_WHAT), PG, 'PDF p.18 (Figure 5)', asof='2025-05-01', conf='medium')
pv(SU, LTSU_SUB, 'utilisation_grace_factor', 'LTSU utilisation payments', '5', 'percent', GRACE_NOTE.format(what='long-term SU utilisation payment'), PG, 'PDF p.19 (Figure 8)', asof='2025-05-01')
pv(SU, LTSU_SUB, 'performance_multiplier', 'LTSU utilisation payments', '3', 'multiplier', GRACE_NOTE.format(what='long-term SU utilisation payment'), PG, 'PDF p.19 (Figure 8)', asof='2025-05-01', conf='medium')
pv(SU, LTSU_SUB, 'fixed_price', 'LV constraints; "currently around"', '70', 'gbp_per_kw_year',
   'For flexibility tendered to address LV network constraints through LTSU, UKPN sets a fixed price per kW rather than taking bids: currently around GBP 70/kW/year, calculated from the deferral of LV reinforcement projects and an estimate of the average flexibility volume required. As stated in the March 2026 statement; the value is approximate.',
   ST, 'PDF p.14 (Pricing Strategy)', asof='2026-03-01', conf='medium')

# ------------------------------------------------------------------ MILESTONES
MS = []
_m = [270]


def ms(m, sub, mtype, date, prec, status, src, note, loc, conf='high'):
    mid = 'MIL-%06d' % _m[0]
    _m[0] += 1
    MS.append(dict(milestone_id=mid, mechanism_id=m, sub_market_id=sub, milestone_type=mtype, milestone_date=date, date_precision=prec,
                   date_status=status, source_id=src, notes=note, record_status='proposed'))
    cite('milestone', mid, '*', src, loc, note, conf=conf)


ms(SU, SUDA_SUB, 'launched', '2024-04-01', 'month', 'actual', ST,
   'UKPN day-ahead SU auctions began in April 2024 (first day of the month stored): the statement counts dispatch through day-ahead utilisation since April 2024, and the launch webinar (27 March 2024) put the first auctions at end April 2024 (SRC-0801 slides 10 and 25).',
   'PDF p.6 ("Since April 2024")', conf='medium')
ms(SU, LTSU_SUB, 'launched', '2024-10-01', 'month', 'actual', PG,
   'Long-term Scheduled Utilisation was introduced in October 2024 (Tender Round 11, guidance v1.1) to replace Peak Reduction.', 'PDF p.3 (version table) and p.5 (footnote 1)')
# ------------------------------------------------------------------ RELATIONSHIPS
REL = [dict(relationship_id='REL-0260', from_mechanism_id=SAOU, to_mechanism_id=SU, relationship_type='co_optimised_with', source_id=ST,
            notes='The day-ahead market is cleared automatically by published logic that co-optimises across day-ahead bids and the availability contracts from long-term auctions; SAOU and SU utilisation are dispatched together in order of increasing utilisation price (PDF p.3, p.8, p.14; SRC-0800 PDF p.6).',
            record_status='proposed')]
cite('mechanism_relationship', 'REL-0260', '*', ST, 'PDF p.3, p.8, p.14', 'Co-optimised day-ahead clearing across SAOU availability contracts and day-ahead SU bids.', conf='medium')
cite('mechanism_relationship', 'REL-0260', '*', PG, 'PDF p.6 (section 2.4)', 'SAOU utilisation is cleared along with the other day-ahead bids; long-term holders can lower utilisation prices to compete.')

# ------------------------------------------------------------------ ROLE confirmations (no change)
for rid, what in (('MOR-000240', 'UKPN as operator of SAOU'), ('MOR-000242', 'UKPN as operator of SU')):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.3-4, p.12', what + ': UK Power Networks DSO sets the requirements, runs the tenders and awards the standard contract. No change.')
for rid, what in (('MOR-000241', 'SAOU'), ('MOR-000243', 'SU')):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.3, p.12', f'EPEX SPOT Localflex runs the long-term and day-ahead tenders for {what}. No change.')
    cite('mechanism_org_role', rid, '*', WB, 'slide 11-12', 'Localflex covers registration, bidding, contract management and settlement; payments are made directly by UKPN. No change.')


# ------------------------------------------------------------------ write main drafts
def mk(table, rows):
    write(os.path.join(HERE, table + '.csv'), header(table), rows)


def mke(name, keyname, rows):
    write(os.path.join(HERE, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


mk('SOURCES', SOURCES)
mk('LK_MARKET_OBJECTIVE', LK_MARKET_OBJECTIVE)
mk('LK_PARAMETER', LK_PARAMETER)
mk('CITATIONS', CITS)
mk('ELIGIBILITY', EL)
mk('PARAMETER_VALUES', PV)
mk('MILESTONE', MS)
mk('MECHANISM_RELATIONSHIP', REL)
mke('MECHANISM', 'mechanism_id', MECH_EDITS)
mke('SUB_MARKET', 'sub_market_id', SUB_EDITS)
mke('MARKET_INFO', 'mechanism_id', MI_EDITS)
mke('TECHNICAL', 'mechanism_id', TE_EDITS)
print('CIT last', CITS[-1]['citation_id'], 'ELG', _e[0] - 1, 'PAR', _p[0] - 1, 'MIL', _m[0] - 1)

# ------------------------------------------------------------------ optional/
_n[0] = 7450


def opt(name, files, cits):
    os.makedirs(os.path.join(OPT, name), exist_ok=True)
    for fn, (hdr, rows) in files.items():
        write(os.path.join(OPT, name, fn + '.csv'), hdr, rows)
    write(os.path.join(OPT, name, 'CITATIONS.csv'), header('CITATIONS'), cits)


c1 = []
cite('mechanism', SAOU, 'direction', ST, 'PDF p.3 (executive summary)',
     'The 2026/27 long-term tenders (SAOU and LTSU) cover demand reduction and generation turn-up only; demand turn-up and generation turn-down are added only in the utilisation-only day-ahead auctions. So SAOU is up-only in 2026/27. The guidance (SRC-0800 PDF p.7) still describes generation-constrained zones, so this is the 2026/27 scope.', conf='medium', store=c1)
opt('mec0110_direction_up', {'MECHANISM_edits': (['mechanism_id', 'field', 'old_value', 'new_value'], [(SAOU, 'direction', 'both', 'up')])}, c1)

c2 = []
dw = dict(window_id='DWN-000100', mechanism_id=SAOU, sub_market_id=SAOU_SUB, window_name='Example service window (Appendix B bid assessment)', start_time='07:00', end_time='20:30',
          end_offset_days='', days_applicable='', valid_from='2021-12-01', valid_to='2026-03-11', source_id=ST,
          notes='Service window shown for every bid in the Appendix B worked example (the Secure SAOU service at one zone, winters 1 December to 11 March, 2021/22 to 2025/26). Windows are set per tender and zone, so this is an example, not a standard window.', record_status='proposed')
cite('delivery_window', 'DWN-000100', '*', ST, 'PDF p.22 (Appendix B)', 'Every bid row in the worked example has service window 07:00 to 20:30 and service dates 1 December to 11 March each winter.', conf='low', store=c2)
opt('example_service_window', {'DELIVERY_WINDOW': (header('DELIVERY_WINDOW'), [dw])}, c2)

# TR14/TR15 planned milestones: option only (the planned dates have mostly passed; the X25 validator warns; R-168 will check actuals)
c3 = []
MS3 = []
_save_cits, _save_n = CITS, _n[0]
for rnd, opened, ores_d in (('TR14', '2026-07-01', '2026-09-01'), ('TR15', '2026-12-01', '2027-03-01')):
    for mech, sub in ((SAOU, SAOU_SUB), (SU, LTSU_SUB)):
        for mtype, d, text in (('auction_held', opened, f'{rnd} long-term tender competition (open and close) planned for {opened[:7]} in the March 2026 statement timetable; actual dates not checked (R-168). The statement says TR14 will procure a combination of SAOU and LTSU and does not split TR15 by product.'),
                               ('results_published', ores_d, f'{rnd} competition results planned for {ores_d[:7]} in the March 2026 statement timetable; actual date not checked (R-168).')):
            mid = 'MIL-%06d' % (272 + len(MS3))
            MS3.append(dict(milestone_id=mid, mechanism_id=mech, sub_market_id=sub, milestone_type=mtype, milestone_date=d, date_precision='month',
                            date_status='planned', source_id=ST, notes=text, record_status='proposed'))
            cite('milestone', mid, '*', ST, 'PDF p.14 (Table 2)', text, conf='medium', store=c3)
opt('tr_round_milestones', {'MILESTONE': (header('MILESTONE'), MS3)}, c3)
print('opt CIT last', _n[0] - 1)
