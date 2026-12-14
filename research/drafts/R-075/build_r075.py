"""Build the R-075 drafts (cite and verify the NESO reserve rows MEC-0010..0018).

Writes the drafts in research/drafts/R-075/ (apply_research.py format) and research/drafts/R-075/optional/.
Reads CSV/ only to take headers and check old values; never writes to CSV/.
Run:  python research/drafts/R-075/build_r075.py
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)


def read(name):
    with open(os.path.join(CSVD, name + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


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


NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in '
              'site content; copies for own use only. Facts and links only; definitions are paraphrased.')
TODAY = '2026-12-14'

# ---------------------------------------------------------------- SOURCES
S = {}


def src(sid, title, url, doc_type, ver, notes):
    S[sid] = dict(source_id=sid, title=title, publisher='ORG-0001', url=url, source_type='primary', doc_type=doc_type,
                  version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=NESO_TERMS)


D = 'https://www.neso.energy/document/%s/download'
src('SRC-0287', 'Retired Reserve services (NESO web page)',
    'https://www.neso.energy/industry-information/balancing-services/reserve-services/retired-reserve-services',
    'webpage', '2026-12-14 (page read)',
    'Index page of reserve services that have ended. States in the past tense that the Fast reserve service and the '
    'Short term operating reserve (STOR) service have now ceased. Closes the OFR cessation date (17 April 2026) that the '
    'Fast reserve page (SRC-0149) gave only as scheduled.')
src('SRC-0288', 'Slow Reserve Go-Live Notice (designation notice for SR go-live date, 16 March 2026)', D % 378736,
    'other', '2026-03-16',
    'One-page notice under the Slow Reserve Procurement Rules v1.0. PDF p.1: the first Auction Opening Time is '
    'designated as 17 March 2026 and the SR Go-Live Date is 31 March 2026, for delivery in the Service Day starting '
    '23:00 that day.')
src('SRC-0289', 'Quick Reserve Guidance Document, version 5 (April 2026)', D % 365006, 'other', '2026-04 (v5)',
    'Guidance that defers to the Service Terms and Procurement Rules in a conflict. PDF p.4: QR can be dispatched pre- '
    'and post-fault. PDF p.6-7: technical parameters (positive and negative, 1 MW minimum, BM and non-BM, time to full '
    'delivery up to 1 minute, notice to start ramping 0 minutes, aggregation allowed per GSP group, BOA or OBP '
    'dispatch). PDF p.14-16: single co-optimised daily auction, closed double-sided, uniform price, GB synchronous '
    'area, gate closure 14:00 D-1. PDF p.27: Service Day begins 23:00. PDF p.35: 30-minute Settlement Period.')
src('SRC-0290', 'Slow Reserve (SR) Service Terms, version 1.0 (effective 31 March 2026)', D % 369916, 'service_terms',
    '2026-03-31 (effective)',
    'PDF p.32 (Schedule 2, service parameters): time to full delivery including ramping and notice not greater than 15 '
    'minutes, minimum activation period up to 30 minutes, recovery period up to 60 minutes, minimum ramp rate 100 '
    'percent per 15 minutes. PDF p.33-34 (Schedules 3-4): availability payment = quantity x clearing price x 0.5 per '
    'Settlement Period; utilisation payment = energy x utilisation rate. PDF p.31: utilisation price in GBP/MWh.')
src('SRC-0291', 'Slow Reserve Procurement Rules, version 1.0 (14 October 2025)', D % 369921, 'rulebook',
    '2025-10-14 (v1.0)',
    'PDF p.7: Offered Quantity an integer of at least 1 MW and not above the Maximum Sell Size. PDF p.10: auction '
    'algorithm maximises Market Welfare. PDF p.18: Auction Closing Time 14:00 on the day before the Service Day. PDF '
    'p.23: Maximum Sell Size 300 MW unless notified. PDF p.26: SR Window is each consecutive 30-minute period from '
    '23:00; Service Day is each 24-hour period from 23:00.')
src('SRC-0292', 'Slow Reserve Guidance Document, version 2 (April 2026)', D % 375811, 'other', '2026-04 (v2)',
    'Guidance that defers to the Service Terms and Procurement Rules. PDF p.4: SR is post-fault upward and downward '
    'reserve, typically dispatched post-fault; manual dispatch by NESO control room. PDF p.6-7: technical parameters '
    '(1 MW minimum, BM and non-BM, up to 15 minutes to full delivery, notice to start ramping up to 14 minutes, '
    'aggregation per GSP group). PDF p.13: transitional linked windows for Positive Slow Reserve only. PDF p.17-18: '
    'BR, QR, SR, DC, DM and DR procured in one co-optimised daily auction, closed double-sided, gate closure 14:00 D-1.')
src('SRC-0293', 'Balancing Reserve (BR) Service Terms, version 2.0 (effective 29 October 2025)', D % 369846,
    'service_terms', '2025-10-29 (effective)',
    'PDF p.10: availability payment per Contracted Service Window; energy utilisation payments per Bid Offer '
    'Acceptance under the BSC. PDF p.21 (Schedule 2): notice period not greater than 2 minutes from the BOA, delivery of '
    'the instructed volume within 10 minutes of the BOA, dispatch in 1 MW increments. PDF p.22 (Schedule 3): '
    'availability payment = quantity x clearing price x 0.5.')
src('SRC-0294', 'Balancing Reserve (BR) Procurement Rules, version 3.0 (effective 31 March 2026)', D % 378251,
    'rulebook', '2026-03-31 (effective)',
    'PDF p.4: a BR Unit must be a Primary or Secondary BM Unit (a supplier may use Additional BM Units, not Base BM '
    'Units). PDF p.7: Offered Quantity at least 1 MW. PDF p.8: auction maximises Market Welfare. PDF p.16: Auction Closing Time 14:00 on the day before the Service Day. PDF p.17: bid price in GBP/MW/h. PDF p.18: a BR Service Window is each of the '
    '48 Settlement Periods of a Service Day. PDF p.20: Market Welfare aggregates the Response, QR, SR and BR products '
    '(co-optimisation). PDF p.24: Service Day is each 24-hour period from 23:00.')
src('SRC-0295', 'Balancing Reserve Guidance Document, version 7 (June 2026)', D % 303546, 'other', '2026-06 (v7)',
    'Guidance that defers to the Service Terms and Procurement Rules. PDF p.6: BR can be dispatched pre- and post-fault; '
    'co-optimised with other Reserve and Response products since Ofgem approval in October 2025. PDF p.8: positive '
    '(upward) and negative (downward) flexibility, 1 MW minimum, BM Units only, response up to 10 minutes, dispatch by '
    'BOA. PDF p.9: notice to start ramping 2 minutes. PDF p.17: closed double-sided auction.')
src('SRC-0296', 'STOR Auction Rules, version 1.0 (effective 1 April 2021)', D % 189891, 'rulebook',
    '2021-04-01 (v1.0)',
    'Rules for the daily STOR day-ahead auction. PDF p.5: bid price in GBP/MW/h and Contracted MW an integer of at least '
    '3 MW. PDF p.6: Market Clearing Price is the highest offered price of the accepted bids, and is the availability '
    'price for all accepted bids for that service day. Superseded in practice: NESO stopped STOR procurement after the '
    'auction of 30 March 2026.')
src('SRC-0297', 'STOR Participation Guidance Document (NGESO, April 2021 auction design)', D % 189926, 'other',
    '2021-04 (auction go-live version)',
    'PDF p.2: operational day 05.00 to 05.00 and the optional windows. PDF p.3: service parameters (3 MW minimum, BM '
    'and non-BM, respond within 20 minutes, sustain two hours, recovery up to 1200 minutes, availability payments over '
    'committed windows, utilisation payments, dispatch via BM or PAS). PDF p.6: daily auction opens 05:00 D-8, closes '
    '05:00 D-1, results 06:00 D-1, pay-as-cleared availability price.')
src('SRC-0298', 'Fast Reserve Tender Rules and Standard Contract Terms, Issue 4 (effective 25 March 2019)', D % 134361,
    'rulebook', '2019-03-25 (Issue 4)',
    'PDF p.14: mandatory capability requirements: start within 2 minutes of instruction at 25 MW per minute or more, '
    'sustain for at least 15 minutes, cease within 2 minutes, at least 25 MW (singly or in aggregate). PDF p.13, p.25, '
    'p.70: Optional Availability Fee and Optional Energy Fee are payment rates set in the framework agreement. '
    'Historic: Optional Fast Reserve has ceased (SRC-0287).')
src('SRC-0299', 'MW Dispatch Service Participation Guidance Document, UK Power Networks (South Eastern Coast region)',
    D % 300496, 'other', '2024-12 (published 5 Dec 2024)',
    'PDF p.4: service manages transmission pre-fault thermal constraints; requires export to be reduced to zero (0.05 MW '
    'deadband), minimum 1 MW installed capacity, response time set by capacity (Table 1). PDF p.5: utilisation rate '
    'revised daily by 16:00 for the next Trading Day, which runs 05:00 to 04:59:59. PDF p.9: payment is a pay-as-bid '
    'utilisation payment only, no other payment. PDF p.24: price entered in GBP/MWh in the Single Market Platform. The '
    'NGED variant (2023 guidance, not cited here) states a 2-minute response time.')

# ---------------------------------------------------------------- citations
C = []   # (table, key, field, src, locator, support, conf, note)


def cite(t, k, f, s, loc, note, support='supports', conf='high'):
    C.append((t, k, f, s, loc, support, conf, note))


QR = ['MEC-0010', 'MEC-0011']
SR = ['MEC-0012', 'MEC-0013']
BR = ['MEC-0014', 'MEC-0015']
PN = {'MEC-0010': ('Positive', 'up', 'PQR', 'increase', 'headroom'), 'MEC-0011': ('Negative', 'down', 'NQR', 'reduce', 'footroom'),
      'MEC-0012': ('Positive', 'up', 'PSR', 'increase', 'headroom'), 'MEC-0013': ('Negative', 'down', 'NSR', 'reduce', 'footroom'),
      'MEC-0014': ('Positive', 'up', 'PBR', 'increase', 'headroom'), 'MEC-0015': ('Negative', 'down', 'NBR', 'reduce', 'footroom')}

# ---- QR (MEC-0010, 0011) ----
for k in QR:
    w, d, ac, v, hf = PN[k]
    cite('mechanism', k, 'name', 'SRC-0128', 'Page text (two types of Quick Reserve)',
         f'NESO names {w} Quick Reserve ({ac}) as one of the two Quick Reserve products.')
    cite('mechanism', k, 'acronym', 'SRC-0128', 'Page text (two types of Quick Reserve)',
         f'The page gives the acronym {ac}; the guidance product codes agree.')
    cite('mechanism', k, 'mechanism_class', 'SRC-0128', 'Page text (service description)',
         'NESO buys and operates Quick Reserve to balance supply and demand; fits so_ancillary_service.', conf='medium')
    cite('mechanism', k, 'category', 'SRC-0128', 'Page text (service section Reserve Services)',
         'The page sits under Reserve Services and describes a frequency-stabilising reserve; fits category reserve.', conf='medium')
    cite('mechanism', k, 'jurisdiction', 'SRC-0289', 'PDF p.15 (auction design: locational granularity)',
         'The auction covers the GB synchronous area, so the service is GB-only.', conf='medium')
    cite('mechanism', k, 'commodity', 'SRC-0289', 'PDF p.4 (summary: headroom and footroom flexibility)',
         'QR is upward (headroom) and downward (footroom) flexibility in output or demand, i.e. active power.', conf='medium')
    cite('mechanism', k, 'direction', 'SRC-0289', 'PDF p.4 and p.6 (summary; technical parameters)',
         f'{w} Quick Reserve is {"upward" if d == "up" else "downward"} flexibility ({hf}); direction is stated as positive and negative.')
    cite('market_info', k, 'gate_closure_offset_days', 'SRC-0048', 'PDF p.17 (defined term: Auction Closing Time)',
         'Closing time is 14:00 on the day before the Service Day, so offset -1.')
    cite('market_info', k, 'gate_closure_time', 'SRC-0048', 'PDF p.17 (defined term: Auction Closing Time)',
         'Closing time is 14:00.')
    cite('market_info', k, 'min_settlement_period_minutes', 'SRC-0289', 'PDF p.35 (performance monitoring: 30-minute Settlement Period)',
         'The guidance refers to the contracted 30-minute Settlement Period.')
    cite('market_info', k, 'max_settlement_period_minutes', 'SRC-0289', 'PDF p.35 (performance monitoring: 30-minute Settlement Period)',
         'As for the minimum.')
    cite('market_info', k, 'delivery_window_start', 'SRC-0048', 'PDF p.25 (defined term: Service Day)',
         'A Service Day is each 24-hour period commencing at 23.00, so delivery windows start at 23:00.')
    cite('market_info', k, 'delivery_window_end', 'SRC-0048', 'PDF p.25 (defined term: Service Day)',
         'The 24-hour period from 23.00 ends at 23:00 the next day.')
    cite('market_info', k, 'delivery_window_end_offset_days', 'SRC-0048', 'PDF p.25 (defined term: Service Day)',
         'The Service Day ends at 23:00 on the following day, so the end offset is 1.')
    cite('market_info', k, 'availability_payment', 'SRC-0049', 'PDF p.33 (Schedule 3: QR availability payments)',
         'An availability payment is calculated per contracted service period from the clearing price.')
    cite('market_info', k, 'utilisation_payment', 'SRC-0049', 'PDF p.34 (Schedule 4: QR utilisation payments)',
         'A utilisation payment is calculated from the energy delivered and the utilisation price.')
    cite('market_info', k, 'availability_payment_unit', 'SRC-0049', 'PDF p.33 (Schedule 3: Market Clearing Price x 0.5 per Settlement Period)',
         'The clearing price is quoted in GBP per MW per hour (the procurement rules give the buy and sell price in GBP/MW/h).')
    cite('market_info', k, 'utilisation_payment_unit', 'SRC-0289', 'PDF p.60 (settlement example: GBP45/MWh utilisation price)',
         'The worked example prices utilisation in GBP per MWh of energy delivered.', conf='medium')
    cite('technical', k, 'max_initiation_time_s', 'SRC-0289', 'PDF p.7 (technical parameters cont.: notice to start ramping)',
         'Notice to start ramping is 0 minutes, so the corrected value is 0 s; the full response is due within 1 minute of the instructed start time (old value 300 s: see the contradicts citation).')
    cite('technical', k, 'max_time_to_full_delivery_s', 'SRC-0049', 'PDF p.32 (Schedule 2: response time to full delivery)',
         'Response time to full delivery including ramping is not greater than 1 minute from the start time in the instruction.')
    cite('technical', k, 'min_capacity_mw', 'SRC-0048', 'PDF p.7 (para 9.3.3: Offered Quantity an integer of at least 1 MW)',
         'Minimum offered quantity 1 MW.')
    cite('technical', k, 'max_capacity_mw', 'SRC-0048', 'PDF p.22 (defined term: Maximum Sell Size)',
         'Maximum Sell Size is 300 MW unless NESO notifies otherwise.')
    cite('technical', k, 'dispatch_method', 'SRC-0289', 'PDF p.6 (technical parameters: dispatch mechanism)',
         'Dispatch is by BOA for BM units and by an OBP dispatch instruction for non-BM units, i.e. by instruction.')
    cite('technical', k, 'pre_fault', 'SRC-0289', 'PDF p.4 (summary)',
         'The guidance says QR can be dispatched in both pre- and post-fault operation.')
    cite('technical', k, 'post_fault', 'SRC-0289', 'PDF p.4 (summary)',
         'The guidance says QR can be dispatched in both pre- and post-fault operation.')
    cite('technical', k, 'notes', 'SRC-0289', 'PDF p.6 (technical parameters: dispatch mechanism)',
         'BOAs for BM units; OBP dispatch instruction for non-BM units (matches the stored note).')
    cite('eligibility', {'MEC-0010': 'ELG-000042', 'MEC-0011': 'ELG-000044'}[k], 'applies', 'SRC-0289', 'PDF p.6 (technical parameters: provider eligibility)',
         'Provider eligibility is BM and non-BM units with control or system telephony in the contracted windows (BM unit: yes).')
    cite('eligibility', {'MEC-0010': 'ELG-000043', 'MEC-0011': 'ELG-000045'}[k], 'applies', 'SRC-0289', 'PDF p.6 (technical parameters: provider eligibility)',
         'Non-BM units are eligible.')

# ---- SR (MEC-0012, 0013) ----
for k in SR:
    w, d, ac, v, hf = PN[k]
    cite('mechanism', k, 'name', 'SRC-0169', 'Page text (Positive and Negative Slow Reserve)',
         f'NESO names {w} Slow Reserve ({ac}).')
    cite('mechanism', k, 'acronym', 'SRC-0169', 'Page text (Positive and Negative Slow Reserve)',
         f'The page uses {ac}.')
    cite('mechanism', k, 'mechanism_class', 'SRC-0169', 'Page text (service description)',
         'NESO buys Slow Reserve to restore energy balance after a loss event; fits so_ancillary_service.', conf='medium')
    cite('mechanism', k, 'category', 'SRC-0169', 'Page position (Reserve Services)',
         'The page sits under Reserve Services; fits category reserve.', conf='medium')
    cite('mechanism', k, 'jurisdiction', 'SRC-0292', 'PDF p.17 (auction design: locational granularity)',
         'The auction covers the GB synchronous area, so the service is GB-only.', conf='medium')
    cite('mechanism', k, 'commodity', 'SRC-0169', 'Page text (open to any technology)',
         'The service is open to any technology able to provide a net change in demand or generation of at least 1 MW: active power.', conf='medium')
    cite('mechanism', k, 'direction', 'SRC-0292', 'PDF p.4 (summary: upwards headroom and downwards footroom)',
         f'{w} Slow Reserve is {"upward (headroom)" if d == "up" else "downward (footroom)"} flexibility.')
    cite('market_info', k, 'market_structure', 'SRC-0291', 'PDF p.6 (para 8: Buy Orders submitted by NESO)',
         'NESO is the only buyer: it submits the Buy Orders that the auction matches with Sell Orders.', conf='medium')
    cite('market_info', k, 'gate_closure_offset_days', 'SRC-0291', 'PDF p.18 (defined term: Auction Closing Time)',
         'Closing time is 14:00 on the day before the Service Day, so offset -1.')
    cite('market_info', k, 'gate_closure_time', 'SRC-0291', 'PDF p.18 (defined term: Auction Closing Time)', 'Closing time is 14:00.')
    cite('market_info', k, 'min_trading_period_minutes', 'SRC-0291', 'PDF p.26 (defined term: SR Window)',
         'An SR Window is each 30-minute period from 23:00 and an SR Contract covers one window. Linked windows apply for Positive SR in a transition (see note).')
    cite('market_info', k, 'max_trading_period_minutes', 'SRC-0291', 'PDF p.26 (defined term: SR Window)', 'As for the minimum.')
    cite('market_info', k, 'min_settlement_period_minutes', 'SRC-0290', 'PDF p.33 (Schedule 3: x 0.5 per Settlement Period)',
         'The availability formula uses a half-hour factor per Settlement Period; the 30-minute length is from the BSC.', conf='medium')
    cite('market_info', k, 'max_settlement_period_minutes', 'SRC-0290', 'PDF p.33 (Schedule 3: x 0.5 per Settlement Period)', 'As for the minimum.', conf='medium')
    cite('market_info', k, 'delivery_window_start', 'SRC-0291', 'PDF p.26 (defined term: Service Day)',
         'A Service Day is each 24-hour period from 23.00, so delivery windows start at 23:00.')
    cite('market_info', k, 'delivery_window_end', 'SRC-0291', 'PDF p.26 (defined term: Service Day)', 'The period ends at 23:00 the next day.')
    cite('market_info', k, 'delivery_window_end_offset_days', 'SRC-0291', 'PDF p.26 (defined term: Service Day)', 'End is on the following day, offset 1.')
    cite('market_info', k, 'auction_type', 'SRC-0292', 'PDF p.17 (auction design: closed double-sided auction)',
         'The single daily auction is described as a closed double-sided auction.')
    cite('market_info', k, 'pricing_rule', 'SRC-0292', 'PDF p.17 (auction design: uniform clearing price per product per window)',
         'One uniform clearing price per product and service window: pay-as-clear.')
    cite('market_info', k, 'market_objective', 'SRC-0291', 'PDF p.10 (para 10.1.1: maximising Market Welfare)',
         'The auction algorithm matches orders with the objective of maximising Market Welfare.')
    cite('market_info', k, 'co_optimised', 'SRC-0292', 'PDF p.17-18 (BR, QR, SR, DC, DM, DR in one co-optimised auction)',
         'Slow Reserve is cleared in the same simultaneous co-optimised auction as response, Quick Reserve and Balancing Reserve.')
    cite('market_info', k, 'availability_payment', 'SRC-0290', 'PDF p.33 (Schedule 3: SR availability payments)', 'An availability payment is calculated per contracted service period.')
    cite('market_info', k, 'utilisation_payment', 'SRC-0290', 'PDF p.34 (Schedule 4: SR utilisation payments)', 'A utilisation payment is calculated from energy delivered and the utilisation rate.')
    cite('market_info', k, 'availability_payment_unit', 'SRC-0290', 'PDF p.33 (Schedule 3: Market Clearing Price x 0.5)',
         'The clearing price is in GBP per MW per hour (procurement rules: price in GBP/MW/h).', conf='medium')
    cite('market_info', k, 'utilisation_payment_unit', 'SRC-0290', 'PDF p.31 (defined terms: price in GBP/MWh)',
         'The Service Terms define the declared utilisation price in GBP per MWh.')
    cite('technical', k, 'max_initiation_time_s', 'SRC-0292', 'PDF p.7 (technical parameters cont.: notice to start ramping up to 14 minutes)',
         'Notice to start ramping is up to 14 minutes (840 s); the Service Terms cap notice plus ramping at 15 minutes.', conf='medium')
    cite('technical', k, 'max_time_to_full_delivery_s', 'SRC-0290', 'PDF p.32 (Schedule 2: response time to full delivery)',
         'Time to full delivery including all ramping and notice is not greater than 15 minutes (900 s).')
    cite('technical', k, 'min_capacity_mw', 'SRC-0291', 'PDF p.7 (para 9.3.3: Offered Quantity at least 1 MW)', 'Minimum offered quantity 1 MW.')
    cite('technical', k, 'max_capacity_mw', 'SRC-0291', 'PDF p.23 (defined term: Maximum Sell Size)', 'Maximum Sell Size is 300 MW unless NESO notifies otherwise.')
    cite('technical', k, 'aggregation_level', 'SRC-0292', 'PDF p.7 (technical parameters cont.: aggregation)', 'Aggregation is allowed per GSP group.')
    cite('technical', k, 'dispatcher', 'SRC-0292', 'PDF p.4 (summary: manual dispatch by NESO control room)', 'Capacity is dispatched manually by NESO control room engineers.')
    cite('technical', k, 'dispatch_method', 'SRC-0292', 'PDF p.6 (technical parameters: dispatch mechanism)', 'BOAs for BM units; OBP dispatch instruction for non-BM units.')
    cite('technical', k, 'pre_fault', 'SRC-0292', 'PDF p.4 (summary: typically dispatched post-fault)',
         'The guidance says SR will typically be dispatched in post-fault scenarios; it does not say that pre-fault dispatch is excluded, so the value no is only partly supported.', conf='low')
    cite('technical', k, 'post_fault', 'SRC-0292', 'PDF p.4 (summary: post-fault upward and downward reserve)', 'SR is post-fault reserve.', conf='medium')
    cite('eligibility', None, 'applies', 'SRC-0292', 'PDF p.6 (technical parameters: provider eligibility)',
         'BM and non-BM units with control or system telephony are eligible.')

# ---- BR (MEC-0014, 0015) ----
for k in BR:
    w, d, ac, v, hf = PN[k]
    cite('mechanism', k, 'name', 'SRC-0295', 'PDF p.6 and p.8 (Positive and Negative Balancing Reserve)', f'NESO names {w} Balancing Reserve as one of two services.')
    cite('mechanism', k, 'acronym', 'SRC-0292', 'PDF p.17 (product codes PBR and NBR)', f'The auction product code is {ac}.', conf='medium')
    cite('mechanism', k, 'mechanism_class', 'SRC-0147', 'Page text (service description)',
         'NESO buys Balancing Reserve (Regulating Reserve) to correct energy imbalances; fits so_ancillary_service.', conf='medium')
    cite('mechanism', k, 'category', 'SRC-0147', 'Page position (Reserve Services)', 'The page sits under Reserve Services; fits category reserve.', conf='medium')
    cite('mechanism', k, 'jurisdiction', 'SRC-0295', 'PDF p.17 (auction design: GB synchronous area)', 'The auction covers the GB synchronous area.', conf='medium')
    cite('mechanism', k, 'commodity', 'SRC-0147', 'Page text (headroom and footroom)',
         'Headroom is capacity to increase output and footroom capacity to decrease it: active power.', conf='medium')
    cite('mechanism', k, 'direction', 'SRC-0295', 'PDF p.8 (technical parameters: direction)',
         f'{w} Balancing Reserve is {"upwards" if d == "up" else "downwards"} flexibility.')
    cite('market_info', k, 'market_structure', 'SRC-0294', 'PDF p.5 (para 7: Buy Orders submitted by NESO)', 'NESO is the only buyer in the auction.', conf='medium')
    cite('market_info', k, 'gate_closure_offset_days', 'SRC-0294', 'PDF p.16 (defined term: Auction Closing Time)', 'Closing time is 14:00 on the day before the Service Day, offset -1.')
    cite('market_info', k, 'gate_closure_time', 'SRC-0294', 'PDF p.16 (defined term: Auction Closing Time)', 'Closing time is 14:00.')
    cite('market_info', k, 'min_trading_period_minutes', 'SRC-0294', 'PDF p.18 (defined term: BR Service Window = each of 48 Settlement Periods)',
         'A BR Service Window is one of 48 Settlement Periods in a day, i.e. 30 minutes.', conf='medium')
    cite('market_info', k, 'max_trading_period_minutes', 'SRC-0294', 'PDF p.18 (defined term: BR Service Window)', 'As for the minimum.', conf='medium')
    cite('market_info', k, 'min_settlement_period_minutes', 'SRC-0293', 'PDF p.22 (Schedule 3: x 0.5 per window)', 'The availability formula uses a half-hour factor; the 30-minute length is from the BSC.', conf='medium')
    cite('market_info', k, 'max_settlement_period_minutes', 'SRC-0293', 'PDF p.22 (Schedule 3: x 0.5 per window)', 'As for the minimum.', conf='medium')
    cite('market_info', k, 'delivery_window_start', 'SRC-0294', 'PDF p.24 (defined term: Service Day)', 'A Service Day is each 24-hour period from 23.00.')
    cite('market_info', k, 'delivery_window_end', 'SRC-0294', 'PDF p.24 (defined term: Service Day)', 'The period ends at 23:00 the next day.')
    cite('market_info', k, 'delivery_window_end_offset_days', 'SRC-0294', 'PDF p.24 (defined term: Service Day)', 'End is on the following day, offset 1.')
    cite('market_info', k, 'auction_type', 'SRC-0295', 'PDF p.17 (auction design: closed double-sided)', 'The daily auction is closed and double-sided.')
    cite('market_info', k, 'pricing_rule', 'SRC-0294', 'PDF p.17 (defined term: Market Clearing Price per product and window)', 'One Market Clearing Price per Auction Product and BR Service Window: pay-as-clear.')
    cite('market_info', k, 'market_objective', 'SRC-0294', 'PDF p.8 (para 9.1.1: maximising Market Welfare)', 'The algorithm maximises Market Welfare.')
    cite('market_info', k, 'co_optimised', 'SRC-0294', 'PDF p.20 (defined term: Market Welfare across Response, QR, SR)',
         'Market Welfare adds the welfare of the response, QR and SR products to the BR orders: the products are cleared together.')
    cite('market_info', k, 'availability_payment', 'SRC-0293', 'PDF p.10 (BR availability payments) and p.22 (Schedule 3)', 'An availability payment is made per Contracted Service Window.')
    cite('market_info', k, 'utilisation_payment', 'SRC-0293', 'PDF p.10 (energy utilisation payments)', 'Energy is paid per Bid Offer Acceptance under the BSC.')
    cite('market_info', k, 'availability_payment_unit', 'SRC-0294', 'PDF p.17 (defined term: Bid Price in GBP/MW/h)', 'Bid and clearing prices are in GBP per MW per hour.')
    cite('technical', k, 'max_initiation_time_s', 'SRC-0293', 'PDF p.21 (Schedule 2: notice period)', 'Notice period is not greater than 2 minutes from the Bid-Offer Acceptance (120 s).')
    cite('technical', k, 'max_time_to_full_delivery_s', 'SRC-0293', 'PDF p.21 (Schedule 2: response time)', 'Instructed volume must be delivered within 10 minutes of the BOA, including ramping and notice (600 s).')
    cite('technical', k, 'min_capacity_mw', 'SRC-0294', 'PDF p.7 (para 8.3.3: Offered Quantity at least 1 MW)', 'Minimum offered quantity 1 MW.')
    cite('technical', k, 'dispatcher', 'SRC-0295', 'PDF p.6 (summary: manual dispatch by NESO control engineers)', 'Capacity is dispatched manually by NESO.')
    cite('technical', k, 'dispatch_method', 'SRC-0295', 'PDF p.8 (technical parameters: dispatch mechanism)', 'Dispatch is by Bid Offer Acceptance to contracted BM units.')
    cite('technical', k, 'pre_fault', 'SRC-0295', 'PDF p.6 (summary)', 'BR can be dispatched in both pre- and post-fault operation.')
    cite('technical', k, 'post_fault', 'SRC-0295', 'PDF p.6 (summary)', 'BR can be dispatched in both pre- and post-fault operation.')
    cite('eligibility', None, 'applies', 'SRC-0294', 'PDF p.4 (para 5.1.1: BR Unit must be a Primary or Secondary BM Unit)', 'Only BM Units can be BR Units (applies yes for bmu, no for non_bmu).')

# ---- STOR (MEC-0016) ----
k = 'MEC-0016'
cite('mechanism', k, 'name', 'SRC-0148', 'Page title and opening text', 'NESO names the service Short term operating reserve (STOR).')
cite('mechanism', k, 'acronym', 'SRC-0148', 'Page title', 'The page uses the acronym STOR.')
cite('mechanism', k, 'mechanism_class', 'SRC-0148', 'Page text (service description)', 'NESO bought STOR as additional active power; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0148', 'Page position (Reserve Services)', 'The page sat under Reserve Services; fits category reserve.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0148', 'Page text (providers connected to the transmission or distribution network)', 'NESO procured STOR from providers connected to the GB networks.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0148', 'Opening text', 'STOR provided additional active power from generation or demand reduction.')
cite('market_info', k, 'market_structure', 'SRC-0296', 'PDF p.6 (para 8: NESO assesses bids against its requirement)', 'NESO is the only buyer; it matches bids against its published STOR requirement.', conf='medium')
cite('market_info', k, 'gate_closure_offset_days', 'SRC-0297', 'PDF p.6 (auction timing: close at 05:00 on D-1)', 'The daily auction closes the day before the service day, offset -1.')
cite('market_info', k, 'gate_closure_time', 'SRC-0297', 'PDF p.6 (auction timing: close at 05:00 on D-1)', 'Auction close is at 05:00.')
cite('market_info', k, 'delivery_window_start', 'SRC-0297', 'PDF p.2 (operational day 05.00 to 05.00)', 'The operational day starts at 05:00.')
cite('market_info', k, 'delivery_window_end', 'SRC-0297', 'PDF p.2 (operational day 05.00 to 05.00)', 'The operational day ends at 05:00 the next day.')
cite('market_info', k, 'delivery_window_end_offset_days', 'SRC-0297', 'PDF p.2 (operational day 05.00 to 05.00)', 'End is on the following day, offset 1.')
cite('market_info', k, 'pricing_rule', 'SRC-0296', 'PDF p.6 (para 8.8: Market Clearing Price is the highest accepted price)', 'All accepted bids earn one clearing price: pay-as-clear.')
cite('market_info', k, 'availability_payment', 'SRC-0297', 'PDF p.3 (payments over the committed windows)', 'Availability payments are made over the committed windows.')
cite('market_info', k, 'utilisation_payment', 'SRC-0297', 'PDF p.3 (utilisation payment when dispatched)', 'A utilisation payment is made when the unit is dispatched.')
cite('market_info', k, 'availability_payment_unit', 'SRC-0296', 'PDF p.5 (para 5.5.3: bid price in GBP/MW/h)', 'The bid price, which sets the availability price, is in GBP per MW per hour.')
cite('technical', k, 'max_time_to_full_delivery_s', 'SRC-0297', 'PDF p.3 (service parameters: respond within a maximum of 20 minutes)', 'A STOR unit must respond to an instruction within 20 minutes (1200 s).')
cite('technical', k, 'delivery_duration_minutes', 'SRC-0297', 'PDF p.3 (service parameters: sustain for a minimum of two hours)', 'The response must be sustained for at least two hours (120 min).')
cite('technical', k, 'min_capacity_mw', 'SRC-0296', 'PDF p.5 (para 5.5.5: Contracted MW at least 3 MW)', 'Minimum 3 MW.')
cite('technical', k, 'dispatcher', 'SRC-0148', 'Page text (STOR dispatch)', 'NESO instructs: via the Balancing Mechanism for BM providers, via PAS for non-BM.')
cite('technical', k, 'dispatch_method', 'SRC-0148', 'Page text (STOR dispatch)', 'Dispatch is by instruction through the BM or PAS.')
cite('eligibility', None, 'applies', 'SRC-0148', 'Page text (who can provide: BM and non-BM; any technology)', 'Both BM and non-BM participants, and any technology able to increase generation or reduce demand by 3 MW.')

# ---- OFR (MEC-0017) ----
k = 'MEC-0017'
cite('mechanism', k, 'status', 'SRC-0287', 'Page text (Fast reserve: has now ceased)', 'NESO states that the Fast reserve service has now ceased: status closed.')
cite('mechanism', k, 'status_as_of', 'SRC-0287', 'Page read 2026-12-14', 'Date the closure statement was read.')
cite('mechanism', k, 'name', 'SRC-0149', 'Page text (Optional Fast Reserve service)', 'NESO names the Optional Fast Reserve (OFR) service.')
cite('mechanism', k, 'acronym', 'SRC-0149', 'Page text', 'The page uses OFR.')
cite('mechanism', k, 'mechanism_class', 'SRC-0149', 'Page text (service description)', 'NESO secured fast reserve to control frequency; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0149', 'Page position (Reserve Services)', 'Fits category reserve.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0149', 'Page text (generators on transmission and distribution networks)', 'Service bought by NESO from providers on the GB networks.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0149', 'Page text (delivery of active power)', 'Fast reserve is delivery of active power by raising output or cutting demand.')
cite('market_info', k, 'availability_payment', 'SRC-0149', 'Page text (payments)', 'Providers receive an availability fee in GBP per hour.')
cite('market_info', k, 'utilisation_payment', 'SRC-0149', 'Page text (payments)', 'Providers receive a utilisation payment in GBP per MWh.')
cite('market_info', k, 'availability_payment_unit', 'SRC-0149', 'Page text (availability fee in GBP/hour)', 'The fee is stated in GBP per hour (not per MW), new unit code gbp_per_h.')
cite('market_info', k, 'utilisation_payment_unit', 'SRC-0149', 'Page text (utilisation payment in GBP/MWh)', 'Utilisation is paid in GBP per MWh of energy delivered.')
cite('technical', k, 'max_initiation_time_s', 'SRC-0149', 'Page text (technical requirements: start within two minutes)', 'Delivery must start within two minutes of the instruction (120 s); the 2019 contract terms agree.')
cite('technical', k, 'min_capacity_mw', 'SRC-0298', 'PDF p.14 (capability: not less than 25 MW)', 'Minimum 25 MW, singly or in aggregate; the web page agrees.')
cite('technical', k, 'delivery_duration_minutes', 'SRC-0298', 'PDF p.14 (capability: sustain for at least 15 minutes)', 'Delivery must be sustainable for at least 15 minutes.')
cite('technical', k, 'dispatcher', 'SRC-0149', 'Page text (how providers will be dispatched)', 'Dispatched electronically by NESO: through the BM for BM providers, PAS for non-BM.')
cite('technical', k, 'dispatch_method', 'SRC-0149', 'Page text (how providers will be dispatched)', 'Dispatch is by instruction.')
cite('eligibility', None, 'applies', 'SRC-0149', 'Page text (who can provide this service)', 'Open to BM and non-BM providers: generators, storage and aggregated demand-side response.')

# ---- MW Dispatch (MEC-0018) ----
k = 'MEC-0018'
cite('mechanism', k, 'name', 'SRC-0150', 'Page title', 'NESO names the service Megawatt Dispatch (MW Dispatch).')
cite('mechanism', k, 'mechanism_class', 'SRC-0150', 'Page text (transmission constraint management service)', 'A NESO service that manages transmission constraints; fits so_ancillary_service.', conf='medium')
cite('mechanism', k, 'category', 'SRC-0299', 'PDF p.4 (service manages pre-fault thermal constraints)', 'The guidance calls it a service to manage transmission pre-fault thermal constraints; fits thermal_constraint.', conf='medium')
cite('mechanism', k, 'jurisdiction', 'SRC-0150', 'Page text (NESO with NGED and UKPN)', 'Run with GB distribution network operators.', conf='medium')
cite('mechanism', k, 'commodity', 'SRC-0299', 'PDF p.4 (reduce real power export to zero)', 'The service curtails real (active) power export.')
cite('mechanism', k, 'direction', 'SRC-0299', 'PDF p.4 (turn to zero)', 'Providers turn down: reduce export to zero on instruction.')
cite('market_info', k, 'gate_closure_offset_days', 'SRC-0299', 'PDF p.5 (utilisation rate revised daily by 16:00 for the next Trading Day)', 'Price revision deadline is the day before the Trading Day (not an auction gate).', conf='medium')
cite('market_info', k, 'gate_closure_time', 'SRC-0299', 'PDF p.5 (revisions by 16:00)', 'Deadline 16:00.', conf='medium')
cite('market_info', k, 'delivery_window_start', 'SRC-0299', 'PDF p.5 (Trading Day 05:00:00 to 04:59:59)', 'Trading Day starts at 05:00.')
cite('market_info', k, 'delivery_window_end', 'SRC-0299', 'PDF p.5 (Trading Day)', 'Trading Day ends at 05:00 the next day (04:59:59).')
cite('market_info', k, 'delivery_window_end_offset_days', 'SRC-0299', 'PDF p.5 (Trading Day)', 'End is on the following day, offset 1.')
cite('market_info', k, 'availability_payment', 'SRC-0299', 'PDF p.9 (no other payment)', 'Only a utilisation payment is made, so no availability payment.')
cite('market_info', k, 'utilisation_payment', 'SRC-0299', 'PDF p.9 (pay as bid utilisation payment)', 'A utilisation payment for curtailed energy.')
cite('market_info', k, 'utilisation_payment_unit', 'SRC-0299', 'PDF p.24 (price in GBP/MWh)', 'The utilisation price is entered in GBP per MWh.', conf='medium')
cite('market_info', k, 'notes', 'SRC-0299', 'PDF p.5 and p.9', 'Price update deadline, Trading Day and pay-as-bid utilisation payment.')
cite('technical', k, 'min_capacity_mw', 'SRC-0299', 'PDF p.4 (minimum 1 MW installed capacity)', 'Minimum 1 MW installed capacity.')
cite('technical', k, 'dispatcher', 'SRC-0299', 'PDF p.4 (NESO instructs via the DNO control equipment)', 'NESO issues the dispatch instruction (relayed through the DNO).')
cite('technical', k, 'dispatch_method', 'SRC-0299', 'PDF p.4 (instructions via control equipment)', 'Dispatch is by instruction.')
cite('technical', k, 'pre_fault', 'SRC-0299', 'PDF p.4 (pre-fault thermal constraints)', 'The service manages pre-fault thermal constraints.')
cite('eligibility', None, 'applies', 'SRC-0299', 'PDF p.4 (turn generation to zero)', 'Providers are generation (batteries reduce their generation); applies yes for generation.', conf='medium')

# ---------------------------------------------------------------- new / edited cells
# MARKET_INFO new rows
MI = header('MARKET_INFO')
mi_rows = []


def mi(k, **kw):
    r = {h: '' for h in MI}
    r['mechanism_id'] = k
    r.update(kw)
    r['record_status'] = 'proposed'
    mi_rows.append(r)


EAC = dict(market_structure='single_buyer', gate_closure_offset_days='-1', gate_closure_time='14:00',
           min_trading_period_minutes='30', max_trading_period_minutes='30', min_settlement_period_minutes='30',
           max_settlement_period_minutes='30', delivery_window_start='23:00', delivery_window_end='23:00',
           delivery_window_end_offset_days='1', auction_type='sealed_double_sided', pricing_rule='pay_as_clear',
           market_objective='maximise_social_welfare', co_optimised='yes', availability_payment='yes',
           utilisation_payment='yes', availability_payment_unit='gbp_per_mw_h')
SRNOTE = ('Positive Slow Reserve windows from 06:00 to 10:30, 10:30 to 15:00 and 15:00 to 21:00 are linked into blocks '
          'for an initial transitional period of unspecified length (Linking Notice of 24 February 2026); the stored '
          'trading period is the base 30-minute window.')
mi('MEC-0012', utilisation_payment_unit='gbp_per_mwh', notes=SRNOTE, **EAC)
mi('MEC-0013', utilisation_payment_unit='gbp_per_mwh', **EAC)
BRK = dict(EAC)
for k in BR:
    mi(k, **BRK)
mi('MEC-0016', market_structure='single_buyer', gate_closure_offset_days='-1', gate_closure_time='05:00',
   delivery_window_start='05:00', delivery_window_end='05:00', delivery_window_end_offset_days='1',
   pricing_rule='pay_as_clear', availability_payment='yes', utilisation_payment='yes',
   availability_payment_unit='gbp_per_mw_h')
mi('MEC-0017', availability_payment='yes', utilisation_payment='yes', availability_payment_unit='gbp_per_h',
   utilisation_payment_unit='gbp_per_mwh')
mi('MEC-0018', gate_closure_offset_days='-1', gate_closure_time='16:00', delivery_window_start='05:00',
   delivery_window_end='05:00', delivery_window_end_offset_days='1', availability_payment='no',
   utilisation_payment='yes', utilisation_payment_unit='gbp_per_mwh',
   notes='The gate closure shown is the daily deadline for revising the utilisation rate for the next Trading Day, '
         'not an auction. Utilisation is paid at the provider\'s own rate (pay as bid).')
# citation for the SR note
cite('market_info', 'MEC-0012', 'notes', 'SRC-0292', 'PDF p.13 (linked windows and maximum utilisation period)',
     'Positive SR only; three linked blocks (morning 06:00-10:30, midday 10:30-15:00, evening 15:00-21:00) for an initial transitional period.')
# SR/BR/STOR/OFR/MWD market_info needs a citation for each stored value; the loops above cover them.
# The BR rows have no utilisation unit (BSC bid-offer price; unit not stated in the BR documents).

# MARKET_INFO edits (QR existing rows)
mi_edits = []
for k in QR:
    mi_edits += [(k, 'delivery_window_start', '', '23:00'), (k, 'delivery_window_end', '', '23:00'),
                 (k, 'delivery_window_end_offset_days', '', '1'), (k, 'availability_payment_unit', '', 'gbp_per_mw_h'),
                 (k, 'utilisation_payment_unit', '', 'gbp_per_mwh')]

# TECHNICAL new rows
TE = header('TECHNICAL')
te_rows = []


def te(k, **kw):
    r = {h: '' for h in TE}
    r['mechanism_id'] = k
    r.update(kw)
    r['record_status'] = 'proposed'
    te_rows.append(r)


for k in BR:
    te(k, max_initiation_time_s='120', max_time_to_full_delivery_s='600', min_capacity_mw='1', dispatcher='operator',
       dispatch_method='operator_instruction', pre_fault='yes', post_fault='yes')
te('MEC-0016', max_time_to_full_delivery_s='1200', delivery_duration_minutes='120', min_capacity_mw='3',
   dispatcher='operator', dispatch_method='operator_instruction')
te('MEC-0017', max_initiation_time_s='120', delivery_duration_minutes='15', min_capacity_mw='25',
   dispatcher='operator', dispatch_method='operator_instruction')
te('MEC-0018', min_capacity_mw='1', dispatcher='operator', dispatch_method='operator_instruction', pre_fault='yes')

# TECHNICAL edits: correction + fill existing rows
te_edits = []
for k in QR:
    te_edits += [(k, 'max_initiation_time_s', '300', '0'), (k, 'max_capacity_mw', '', '300')]
for k in SR:
    te_edits += [(k, 'max_initiation_time_s', '', '840'), (k, 'max_time_to_full_delivery_s', '', '900'),
                 (k, 'min_capacity_mw', '', '1'), (k, 'max_capacity_mw', '', '300'),
                 (k, 'aggregation_level', '', 'gsp_group'), (k, 'dispatcher', '', 'operator'),
                 (k, 'dispatch_method', '', 'operator_instruction')]
# QR max_initiation citation: the correction. add a contradicts citation for the old value
for k in QR:
    cite('technical', k, 'max_initiation_time_s', 'SRC-0289', 'PDF p.7 (technical parameters cont.: notice to start ramping 0 minutes)',
         'The stored 300 s is contradicted: the guidance gives a notice to start ramping of 0 minutes (300 s equals the five-minute Minimum Activation Period, a different parameter). New value 0.',
         support='contradicts')

# ELIGIBILITY new rows
EL = header('ELIGIBILITY')
el_rows = []
n = 68


def el(k, ptype, applies, note_key):
    global n
    eid = f'ELG-{n:06d}'
    n += 1
    el_rows.append({'eligibility_id': eid, 'mechanism_id': k, 'participant_type': ptype, 'participation_role': 'provider',
                    'applies': applies, 'record_status': 'proposed'})
    return eid


ELG = {}
for k in SR:
    ELG[(k, 'bmu')] = el(k, 'bmu', 'yes', 0)
    ELG[(k, 'non_bmu')] = el(k, 'non_bmu', 'yes', 0)
for k in BR:
    ELG[(k, 'bmu')] = el(k, 'bmu', 'yes', 0)
    ELG[(k, 'non_bmu')] = el(k, 'non_bmu', 'no', 0)
for pt in ('bmu', 'non_bmu', 'generation', 'demand'):
    ELG[('MEC-0016', pt)] = el('MEC-0016', pt, 'yes', 0)
for pt in ('bmu', 'non_bmu', 'generation', 'storage', 'demand'):
    ELG[('MEC-0017', pt)] = el('MEC-0017', pt, 'yes', 0)
ELG[('MEC-0018', 'generation')] = el('MEC-0018', 'generation', 'yes', 0)

# replace the placeholder eligibility citations (key None) by one per new row
newC = []
for c in C:
    if c[0] == 'eligibility' and c[1] is None:
        continue
    newC.append(c)
C = newC
ELG_CITE = {
    'MEC-0012': ('SRC-0292', 'PDF p.6 (technical parameters: provider eligibility)', 'high', 'BM and non-BM units with control or system telephony are eligible.'),
    'MEC-0013': ('SRC-0292', 'PDF p.6 (technical parameters: provider eligibility)', 'high', 'BM and non-BM units with control or system telephony are eligible.'),
    'MEC-0014': ('SRC-0295', 'PDF p.8 (technical parameters: provider eligibility)', 'high', 'Only BM Units can provide BR: bmu yes, non_bmu no.'),
    'MEC-0015': ('SRC-0295', 'PDF p.8 (technical parameters: provider eligibility)', 'high', 'Only BM Units can provide BR: bmu yes, non_bmu no.'),
    'MEC-0016': ('SRC-0148', 'Page text (who can provide STOR)', 'high', 'Both BM and non-BM participants, any technology able to increase generation or reduce demand by at least 3 MW.'),
    'MEC-0017': ('SRC-0149', 'Page text (who can provide this service)', 'high', 'Open to BM and non-BM providers: generators, storage and aggregated demand-side response.'),
    'MEC-0018': ('SRC-0299', 'PDF p.4 (turn generation output to zero)', 'medium', 'Providers reduce generation to zero; batteries reduce their generation only.'),
}
for (k, pt), eid in ELG.items():
    s, loc, conf, note = ELG_CITE[k]
    cite('eligibility', eid, 'applies', s, loc, note, conf=conf)

# MECHANISM edits (OFR closure)
mech_edits = [('MEC-0017', 'status', 'live', 'closed'), ('MEC-0017', 'status_as_of', '', TODAY)]

# MILESTONE
MS = header('MILESTONE')
ms_rows = []
for i, k in enumerate(SR):
    ms_rows.append({'milestone_id': f'MIL-{46 + i:06d}', 'mechanism_id': k, 'milestone_type': 'launched',
                    'milestone_date': '2026-03-31', 'date_precision': 'day', 'date_status': 'actual', 'source_id': 'SRC-0288',
                    'notes': 'SR Go-Live Date designated by NESO: the market rules first include Slow Reserve products on 31 March 2026, for delivery from the Service Day starting 23:00 that day; first auction opening 17 March 2026.',
                    'record_status': 'proposed'})
ms_edits = [('MIL-000004', 'date_status', 'planned', 'actual'),
            ('MIL-000004', 'source_id', 'SRC-0149', 'SRC-0287'),
            ('MIL-000004', 'notes',
             'OFR scheduled to cease at 23:00 (NESO page; originally due December 2025, extended to support the transition); replaced by Quick Reserve. The page states the scheduled time; the cessation itself was not independently confirmed. date_status planned (human decision 2026-11-24) until a source confirms the closure.',
             'OFR was due to cease at 23:00 on 17 April 2026 (originally December 2025, extended to support the Quick Reserve transition; SRC-0149). NESO\'s Retired Reserve services page (read 2026-12-14) states the Fast reserve service has now ceased (SRC-0287).')]

# RELATIONSHIPS
RL = header('MECHANISM_RELATIONSHIP')
rl_rows = []
rid = 46


def rel(a, b, typ, s, note):
    global rid
    rl_rows.append({'relationship_id': f'REL-{rid:04d}', 'from_mechanism_id': a, 'to_mechanism_id': b,
                    'relationship_type': typ, 'source_id': s, 'notes': note, 'record_status': 'proposed'})
    rid += 1


for k in QR:
    rel(k, 'MEC-0017', 'replaces', 'SRC-0149', 'NESO Fast reserve page: OFR has been replaced by Quick Reserve. Valid dates left blank (the page gives the OFR cessation date, not a start of replacement).')
resp = ['MEC-%04d' % i for i in range(1, 7)]
pairs = []
for r_ in resp:
    for k in SR + BR:
        pairs.append((r_, k))
for q in QR:
    for k in SR + BR:
        pairs.append((q, k))
pairs += [(SR[0], SR[1]), (BR[0], BR[1])]
for s_ in SR:
    for b_ in BR:
        pairs.append((s_, b_))
for a, b in pairs:
    assert a < b
    involves_br = a in BR or b in BR
    s_ = 'SRC-0294' if involves_br else 'SRC-0292'
    note = ('Both are cleared in NESO\'s single daily co-optimised auction. ' +
            ('BR Procurement Rules v3 (PDF p.20) define Market Welfare across the Response, QR, SR and BR products.' if involves_br
             else 'Slow Reserve guidance v2 (PDF p.17-18) lists DC, DM, DR, BR, QR and SR as procured in one simultaneous co-optimised auction.'))
    rel(a, b, 'co_optimised_with', s_, note)

# LK_UNIT
lk_unit = [{'code': 'gbp_per_h', 'label': 'GBP/h',
            'definition': 'Pounds sterling per hour of availability for a unit, not scaled by MW.', 'source_id': 'SRC-0149'}]

# ---------------------------------------------------------------- write
def put(name, hdr_name, rows):
    write(os.path.join(HERE, name + '.csv'), header(hdr_name), rows)


write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), [S[k] for k in sorted(S)])
put('MARKET_INFO', 'MARKET_INFO', mi_rows)
put('TECHNICAL', 'TECHNICAL', te_rows)
put('ELIGIBILITY', 'ELIGIBILITY', el_rows)
put('MILESTONE', 'MILESTONE', ms_rows)
put('MECHANISM_RELATIONSHIP', 'MECHANISM_RELATIONSHIP', rl_rows)
put('LK_UNIT', 'LK_UNIT', lk_unit)


def edits(name, key, rows):
    write(os.path.join(HERE, name + '_edits.csv'), [key, 'field', 'old_value', 'new_value'], [list(r) for r in rows])


edits('MECHANISM', 'mechanism_id', mech_edits)
edits('MARKET_INFO', 'mechanism_id', mi_edits)
edits('TECHNICAL', 'mechanism_id', te_edits)
edits('MILESTONE', 'milestone_id', ms_edits)

# optional: ramp rate lower bounds (derived from stated minimum ramp), human decision
opt = [('MEC-0010', 'ramp_rate_lower_bound_pu_per_s', 'not_applicable', '0.0166667'),
       ('MEC-0011', 'ramp_rate_lower_bound_pu_per_s', 'not_applicable', '0.0166667'),
       ('MEC-0012', 'ramp_rate_lower_bound_pu_per_s', '', '0.00111111'),
       ('MEC-0013', 'ramp_rate_lower_bound_pu_per_s', '', '0.00111111')]
write(os.path.join(OPT, 'TECHNICAL_pre_fault_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [['MEC-0012', 'pre_fault', 'no', 'unknown'], ['MEC-0013', 'pre_fault', 'no', 'unknown']])
write(os.path.join(OPT, 'TECHNICAL_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], [list(r) for r in opt])

# ---------------------------------------------------------------- citations ids
first = 1727
CH = header('CITATIONS')
rows = []
for i, c in enumerate(C):
    t, k, f, s, loc, sup, conf, note = c
    rows.append({'citation_id': f'CIT-{first + i:06d}', 'table_name': t, 'record_key': k, 'field_name': f,
                 'source_id': s, 'locator': loc, 'support': sup, 'confidence': conf, 'quote_or_note': note})
# optional citations for ramp rate (kept in optional/)
write(os.path.join(HERE, 'CITATIONS.csv'), CH, rows)
print('citations', len(rows), 'last', rows[-1]['citation_id'])
if len(rows) > 273:
    print('TOO MANY CITATIONS', len(rows))
    sys.exit(1)
