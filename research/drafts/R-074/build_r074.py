"""Build the R-074 drafts (SOURCES, CITATIONS, TECHNICAL_edits, MARKET_INFO, TECHNICAL, ELIGIBILITY)."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))


def hdr(t):
    return next(csv.reader(open(f'{ROOT}/CSV/{t}.csv', encoding='utf-8-sig')))


def write(name, header, rows):
    with open(f'{HERE}/{name}', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(header)
        w.writerows(rows)


TERMS = ("NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site content; "
         "copies for own use only. Facts and links only; definitions are paraphrased.")


def src(i, title, url, dt, ver, notes):
    return [i, title, 'ORG-0001', url, 'primary', dt, ver, '2026-11-30', '', notes, TERMS]


sources = [
    src('SRC-0280', 'Response Services Service Terms (effective 31 July 2026)', 'https://www.neso.energy/document/384606/download', 'service_terms', '2026-07-31 (effective)',
        'Service terms for DC, DM and DR. PDF p.35-36: minimum contracted quantity 1 MW, delivery duration 15/30/60 minutes. PDF p.38-39: maximum initiation time, maximum time to full delivery, lag upper bound tolerance and ramp time upper bound for each service. PDF p.45 (Schedule 3): availability payment per settlement period, price in GBP/MW/h, quantity x 0.5. Listed on the NESO Dynamic Services page.'),
    src('SRC-0281', 'Dynamic Response Services: Provider Guidance, v14 (June 2026)', 'https://www.neso.energy/document/276606/download', 'other', '2026-06 (v14)',
        'Guidance that defers to the Service Terms in a conflict. PDF p.6 overview: 1 MW minimum and 100 MW maximum per response unit, automatic activation, BM and non-BM, aggregation within a GSP Group, payment for availability only. PDF p.14 Table 4: lag and ramp limits for DC, DM, DR including ramp rate lower bound (2, 2, 0.125 per second). PDF p.38: reason codes DCL/DCH/DML/DMH/DRL/DRH.'),
    src('SRC-0282', 'Static FFR Service Terms (effective 31 July 2026)', 'https://www.neso.energy/document/384301/download', 'service_terms', '2026-07-31 (effective)',
        'Service terms for Static FFR. PDF p.7 para 7: Availability Payments. PDF p.11-12: demand and generation profile of a Static FFR Unit (response by reducing demand is allowed). PDF p.20: Maximum Response Period 1800 s (30 minutes). PDF p.23 (Schedule 3): settlement value per Settlement Period, price in GBP/MW/h, quantity x 0.5.'),
    src('SRC-0283', 'Mandatory Frequency Response (MFR) FAQ (NESO), last updated 16 January 2025', 'https://www.neso.energy/document/352396/download', 'other', '2025-01-16',
        'Word document linked from the NESO MFR page. Sections: What is LFSM (default mode, not an ancillary service, not instructed); What is FSM (instructed, paid, holding price from the monthly FRPS submission); What is MFR (P/S/H and P/H combinations, reason codes); How is MFR paid (holding payment, response energy payment, monthly price submission). No page numbers; cite by section heading.'),
    src('SRC-0284', 'CUSC Section 4: Balancing Services, v1.33 (8 December 2025)', 'https://www.neso.energy/document/91361/download', 'rulebook', '2025-12-08 (v1.33)',
        'PDF p.5-8: para 4.1.3 Frequency Response (Mode A, instruction by NESO, Mandatory Services Agreement, holding payments and response energy payments). PDF p.16: para 4.1.3.13 monthly submission of holding payment rates for BM Units. A later version may exist; check the NESO CUSC documents page.'),
    src('SRC-0285', 'Mandatory Frequency Response Prices, October 2026 (NESO spreadsheet)', 'https://www.neso.energy/document/276961/download', 'dataset', '2026-10 (file dated 2026-10-12)',
        'One sheet per year (2007 to 2026); one row per BM Unit; columns Primary, Secondary and High Frequency prices in GBP/MW/h for each month. Shows the unit of the monthly holding price. Linked as "current Mandatory Frequency Response Prices" on the NESO MFR page. No price values stored (not in scope).'),
    src('SRC-0286', 'The Serviced Grid Code, Issue 6 Revision 33 (European Connection Conditions)', 'https://www.neso.energy/document/362676/download', 'rulebook', '2025-06-11 (Issue 6 Rev 33)',
        'Serviced Grid Code text as a single PDF. PDF p.98: ECC.8.1 System Ancillary Services, Part 1(b): frequency control by means of frequency sensitive generation (ECC.6.3.7 and BC3.5.1) is a required capability for Type C and D Power Generating Modules. CC.8.1 (Connection Conditions) was not found in this file. An older revision; the latest is Issue 6 Revision 48 (3 November 2026), a separate download.'),
]
write('SOURCES.csv', hdr('SOURCES'), sources)

cit = []


def c(table, key, field, s, loc, sup, conf, note):
    cit.append([table, key, field, s, loc, sup, conf, note])


DC = ['MEC-0001', 'MEC-0002', 'MEC-0003', 'MEC-0004', 'MEC-0005', 'MEC-0006']
dyn = {'MEC-0001': ('DC', 'High'), 'MEC-0002': ('DC', 'Low'), 'MEC-0003': ('DM', 'High'), 'MEC-0004': ('DM', 'Low'),
       'MEC-0005': ('DR', 'High'), 'MEC-0006': ('DR', 'Low')}
code = {'MEC-0001': 'DCH', 'MEC-0002': 'DCL', 'MEC-0003': 'DMH', 'MEC-0004': 'DML', 'MEC-0005': 'DRH', 'MEC-0006': 'DRL'}
for m in DC:
    svc, hl = dyn[m]
    c('mechanism', m, 'name', 'SRC-0047', 'PDF p.21 (defined terms: Dynamic Containment, Moderation, Regulation)', 'supports', 'high', f'The rules name {svc} as a service with a high and a low frequency variant ({svc}-H, {svc}-L).')
    c('mechanism', m, 'acronym', 'SRC-0281', 'PDF p.38 (Tables 15-16, reason codes)', 'supports', 'high', f'The re-arm code {code[m]} is the service-specific code for {svc} {hl}; the acronym matches.')
    c('mechanism', m, 'mechanism_class', 'SRC-0120', 'Whole page (service description)', 'supports', 'medium', 'NESO presents DC, DM and DR as services it procures to control system frequency; fits so_ancillary_service.')
    c('mechanism', m, 'category', 'SRC-0120', 'Whole page (service description)', 'supports', 'medium', 'Page sits under Frequency Response Services and describes automatic frequency-controlled response; fits frequency_response.')
    c('mechanism', m, 'jurisdiction', 'SRC-0046', 'PDF p.8 (auction design: locational granularity)', 'supports', 'medium', 'The EAC clears response products for the GB synchronous area, so the service is GB-only.')
    c('mechanism', m, 'commodity', 'SRC-0280', 'PDF p.9-10 (defined terms: Active Power Output and/or Demand)', 'supports', 'medium', 'Response is a change in active power output or demand.')
    c('market_info', m, 'gate_closure_offset_days', 'SRC-0047', 'PDF p.18 (defined terms: Auction Closing Time)', 'supports', 'high', 'Closing time is 14:00 on the EFA Day immediately before the Service Day, so offset -1.')
    c('market_info', m, 'co_optimised', 'SRC-0046', 'PDF p.4 and p.11 (section 4 Co-optimisation)', 'supports', 'high', 'The EAC algorithm clears Reserve and Response products together (co-optimised procurement).')
    c('market_info', m, 'min_settlement_period_minutes', 'SRC-0280', 'PDF p.45 (Schedule 3 formula, factor 0.5 per Settlement Period)', 'supports', 'medium', 'The availability payment uses a factor of 0.5 hour per Settlement Period; the half-hour length itself comes from the BSC, not restated here.')
    c('market_info', m, 'max_settlement_period_minutes', 'SRC-0280', 'PDF p.45 (Schedule 3 formula, factor 0.5 per Settlement Period)', 'supports', 'medium', 'As for the minimum.')
    c('market_info', m, 'availability_payment', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'high', 'Guidance states payments are for availability only.')
    c('market_info', m, 'utilisation_payment', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'high', 'Payments are for availability only, so there is no separate utilisation payment.')
    c('market_info', m, 'availability_payment_unit', 'SRC-0280', 'PDF p.45 (Schedule 3: Market Clearing Price in GBP/MW/h)', 'supports', 'high', 'The clearing price used for the availability payment is in GBP per MW per hour.')
    T = 'technical'
    c(T, m, 'max_initiation_time_s', 'SRC-0280', 'PDF p.37-38 (parameter table: TiMAX)', 'supports', 'high', 'Maximum initiation time is 0.5 s for DC and DM and 2 s for DR (0.5 s when stacked).')
    c(T, m, 'max_time_to_full_delivery_s', 'SRC-0280', 'PDF p.38 (parameter table: TdMAX)', 'supports', 'high', 'Maximum time to full delivery is 1 s for DC and DM and 10 s for DR.')
    c(T, m, 'lag_upper_bound_tolerance_s', 'SRC-0280', 'PDF p.38 (parameter table: lag upper bound tolerance)', 'supports', 'high', '0.05 s for DC and DM; not applicable to DR.')
    c(T, m, 'ramp_time_upper_bound_s', 'SRC-0280', 'PDF p.39 (parameter table: ramp time upper bound)', 'supports', 'high', '0.5 s for DC and DM, 8 s for DR (equals TdMAX minus TiMAX).')
    c(T, m, 'ramp_rate_lower_bound_pu_per_s', 'SRC-0281', 'PDF p.14 (Table 4: ramp rate lower bound)', 'supports', 'high', 'Table 4 gives 2 per second for DC and DM and 0.125 per second for DR (full contracted quantity per second).')
    c(T, m, 'delivery_duration_minutes', 'SRC-0280', 'PDF p.36 (parameter table: delivery duration Tsus)', 'supports', 'high', '15 minutes for DC, 30 for DM, 60 for DR.')
    c(T, m, 'min_capacity_mw', 'SRC-0280', 'PDF p.35-36 (contracted quantity: minimum 1 MW)', 'supports', 'high', 'Minimum contracted quantity 1 MW for each service.')
    c(T, m, 'max_capacity_mw', 'SRC-0047', 'PDF p.23 (defined terms: Maximum Sell Size, 100 MW unless NESO notifies otherwise)', 'supports', 'high', 'Maximum offered quantity is 100 MW per response product unless notified.')
    c(T, m, 'max_capacity_mw', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'high', 'Guidance states 100 MW maximum per response unit.')
    c(T, m, 'aggregation_level', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'high', 'Aggregation allowed when assets sit behind the same GSP Group.')
    c(T, m, 'dispatcher', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'medium', 'Activation is automatic; NESO only sends disarm and re-arm instructions, so the provider is self-responding.')
    c(T, m, 'dispatch_method', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'high', 'Automatic activation is required from the asset.')
    c(T, m, 'pre_fault', 'SRC-0047', 'PDF p.21 (defined terms: Dynamic Containment, Moderation, Regulation)', 'supports', 'high', 'DC is defined as post-fault; DM and DR as pre-fault.')
    c(T, m, 'post_fault', 'SRC-0047', 'PDF p.21 (defined terms: Dynamic Containment, Moderation, Regulation)', 'supports', 'high', 'DC is defined as post-fault; DM and DR as pre-fault.')

for k, m in enumerate(DC):
    base = k * 6 + 1
    texts = [('bmu', 'Participation is open to BM-registered assets.'), ('non_bmu', 'Participation is open to non-BM registered assets.'),
             ('generation', 'Automatic activation is required from generation, demand or energy-limited assets.'),
             ('demand', 'Automatic activation is required from generation, demand or energy-limited assets.'),
             ('storage', 'Energy-limited (for example battery) assets are named as providers.')]
    for j, (pt, note) in enumerate(texts):
        c('eligibility', f'ELG-{base + j:06d}', 'applies', 'SRC-0281', 'PDF p.6 (overview of the services)', 'supports', 'high', note)
    c('eligibility', f'ELG-{base + 5:06d}', 'applies', 'SRC-0280', 'PDF p.9-10 and p.14 (no supplier class in the terms)', 'context', 'low',
      'The service terms and procurement rules set eligibility by asset (BM Unit or non-BM, generation, demand, energy limited) and by registered participant; neither names electricity suppliers as excluded or included. The stored value no is not supported.')

for m, nm in (('MEC-0007', 'LFSM'), ('MEC-0008', 'FSM')):
    c('mechanism', m, 'name', 'SRC-0283', 'Sections What is LFSM / What is FSM', 'supports', 'high', f"NESO's MFR FAQ names and defines {nm} as one of the two Grid Code frequency response modes.")
    c('mechanism', m, 'acronym', 'SRC-0283', 'Section What is Mandatory Frequency Response', 'supports', 'medium', f"MFR is the mandatory service; {nm} is the mode. The bracketed form is the database's own label.")
    c('mechanism', m, 'category', 'SRC-0121', 'Whole page', 'supports', 'medium', 'Page is in the Frequency Response Services section.')
    c('mechanism', m, 'jurisdiction', 'SRC-0283', 'Introduction', 'supports', 'medium', "NESO's obligation is to manage frequency on the GB transmission system.")
    c('mechanism', m, 'commodity', 'SRC-0121', 'Opening paragraph', 'supports', 'high', 'Frequency Response is an automatic change in active power output in response to frequency change.')
c('mechanism', 'MEC-0007', 'mechanism_class', 'SRC-0121', 'Opening paragraph and Technical requirements', 'supports', 'medium', 'The obligation is set by the Grid Code and the connection agreement, so NESO requires it; fits the class definition (procures or requires).')
c('mechanism', 'MEC-0007', 'mechanism_class', 'SRC-0283', 'Section What is LFSM', 'context', 'medium', 'The FAQ says LFSM is not an ancillary service in the Grid Code sense and is not instructed. The class label so_ancillary_service may need review (question in the proposal).')
c('mechanism', 'MEC-0008', 'mechanism_class', 'SRC-0121', 'Opening paragraph and Technical requirements', 'supports', 'medium', 'MFR under FSM is paid under the Mandatory Services Agreement; fits so_ancillary_service.')
c('mechanism', 'MEC-0008', 'mechanism_class', 'SRC-0286', 'PDF p.98 (ECC.8.1 Part 1(b))', 'supports', 'medium', 'Frequency control by frequency sensitive generation (ECC.6.3.7, BC3.5.1) is listed as a System Ancillary Service. The Grid Code list does not separate LFSM from FSM, so it does not by itself decide which mode earns the holding payment; the CUSC 4.1.3 instruction and the NESO FAQ do.')
c('mechanism', 'MEC-0007', 'direction', 'SRC-0283', 'Section What is LFSM (LFSM-O and LFSM-U)', 'supports', 'high', 'LFSM covers a response to high frequency (LFSM-O, reduce output) and to low frequency (LFSM-U), so both directions.')
c('mechanism', 'MEC-0008', 'direction', 'SRC-0121', 'Technical requirements (categories of response)', 'supports', 'high', 'MFR categories are primary and secondary (low frequency) and high frequency response, so both directions.')
c('technical', 'MEC-0007', 'dispatcher', 'SRC-0283', 'Section What is LFSM', 'supports', 'high', 'LFSM is the default mode and is not explicitly instructed; the unit responds on its own.')
c('technical', 'MEC-0007', 'dispatch_method', 'SRC-0283', 'Section What is LFSM', 'supports', 'high', 'LFSM requires automatic changes in active power during high or low frequency events.')

c('market_info', 'MEC-0008', 'availability_payment', 'SRC-0284', 'PDF p.8 (para 4.1.3.8: payments are Holding Payments and Response Energy Payments); PDF p.16 (para 4.1.3.13)', 'supports', 'high', 'Mode A Frequency Response payments for a BM Unit instructed under 4.1.3.4 comprise a holding payment (set from the monthly submitted rates). Mode A is the Mandatory Services Agreement service that the FAQ equates with FSM.')
c('market_info', 'MEC-0008', 'availability_payment', 'SRC-0283', 'Sections What is FSM and How is MFR paid', 'supports', 'high', 'FSM is the paid, instructed mode; the holding price is whatever the generator submitted through FRPS. LFSM is not an ancillary service and is not instructed.')
c('market_info', 'MEC-0008', 'availability_payment_unit', 'SRC-0285', 'Sheets by year, column headers (Primary, Secondary, High Frequency prices)', 'supports', 'high', 'Monthly holding prices per BM Unit are published in GBP/MW/h.')
c('market_info', 'MEC-0008', 'availability_payment_unit', 'SRC-0283', 'Section How is MFR paid', 'context', 'medium', 'The FAQ labels the holding payment as GBP per hour (the payment, not the price rate); the price rate is per MW per hour.')
c('market_info', 'MEC-0008', 'utilisation_payment', 'SRC-0284', 'PDF p.8 (para 4.1.3.9A Response Energy Payment)', 'supports', 'high', 'A response energy payment rewards the energy actually delivered, which is a utilisation payment.')
c('market_info', 'MEC-0008', 'utilisation_payment_unit', 'SRC-0283', 'Section How is MFR paid (response energy payment, GBP/MWh)', 'supports', 'high', 'FAQ gives the response energy payment in GBP per MWh.')
c('market_info', 'MEC-0008', 'co_optimised', 'SRC-0121', 'Submitted Data section', 'supports', 'medium', 'Holding prices are submitted monthly by generators; the service is not cleared in a daily auction, so co-optimisation does not apply (as decided for MEC-0007 in R-087).')
c('market_info', 'MEC-0008', 'notes', 'SRC-0284', 'PDF p.7-8 (paras 4.1.3.4, 4.1.3.8)', 'supports', 'high', 'Instruction by NESO and the two payment components are in CUSC 4.1.3.')
c('technical', 'MEC-0008', 'dispatcher', 'SRC-0284', 'PDF p.7 (para 4.1.3.4: NESO may at any time instruct a User)', 'supports', 'high', 'NESO instructs the BM Unit to provide Mode A Frequency Response in a permitted combination of primary, secondary and high frequency response.')
c('technical', 'MEC-0008', 'dispatch_method', 'SRC-0283', 'Section What is MFR (instructed by reason codes via EDL)', 'supports', 'high', 'MFR is instructed with reason codes sent through the Electronic Despatch Logger; the unit then responds automatically to frequency.')

M = 'MEC-0009'
c('mechanism', M, 'name', 'SRC-0168', 'Page title and opening text', 'supports', 'high', 'NESO names the service Static Firm Frequency Response (SFFR).')
c('mechanism', M, 'acronym', 'SRC-0168', 'Page title', 'supports', 'high', 'The page uses the acronym SFFR.')
c('mechanism', M, 'mechanism_class', 'SRC-0168', 'Whole page', 'supports', 'medium', 'NESO procures SFFR as a response service; fits so_ancillary_service.')
c('mechanism', M, 'category', 'SRC-0168', 'Page section Frequency Response Services', 'supports', 'medium', 'Page is in the Frequency Response Services section.')
c('mechanism', M, 'jurisdiction', 'SRC-0255', 'PDF p.20 (auction design: locational granularity GB synchronous area)', 'supports', 'medium', 'The auction covers the GB synchronous area.')
c('mechanism', M, 'commodity', 'SRC-0255', 'PDF p.7 (performance monitoring: active power measurement)', 'supports', 'medium', 'Delivery is checked by active power measurement after the frequency trigger.')
c('mechanism', M, 'direction', 'SRC-0255', 'PDF p.6 (technical parameters: direction positive)', 'supports', 'medium', 'Direction is stated as positive, meaning an increase in output (the service acts below the 49.65 Hz trigger).')
c('market_info', M, 'gate_closure_offset_days', 'SRC-0255', 'PDF p.21 (auction timing table: closes 11:00 D-1)', 'supports', 'high', 'Auction closes the day before the Service Day.')
c('market_info', M, 'min_settlement_period_minutes', 'SRC-0282', 'PDF p.23 (Schedule 3: quantity x 0.5 per Settlement Period)', 'supports', 'medium', 'Half-hour factor per Settlement Period; the length itself is from the BSC.')
c('market_info', M, 'max_settlement_period_minutes', 'SRC-0282', 'PDF p.23 (Schedule 3: quantity x 0.5 per Settlement Period)', 'supports', 'medium', 'As for the minimum.')
c('market_info', M, 'availability_payment', 'SRC-0282', 'PDF p.7 (para 7.1 Availability Payments)', 'supports', 'high', 'The service terms provide an Availability Payment per contract.')
c('market_info', M, 'utilisation_payment', 'SRC-0282', 'PDF p.7 and p.23 (Availability Payments, Schedule 3 only)', 'supports', 'medium', 'The only payment in the terms is the Availability Payment; no utilisation payment is described.')
c('market_info', M, 'availability_payment_unit', 'SRC-0282', 'PDF p.23 (Schedule 3: Market Clearing Price in GBP/MW/h)', 'supports', 'high', 'Clearing price used for the availability payment is in GBP per MW per hour.')
c('technical', M, 'max_time_to_full_delivery_s', 'SRC-0255', 'PDF p.6 (technical parameters: time to full delivery up to 30 s)', 'supports', 'high', 'Full contracted output within 30 seconds of the trigger.')
c('technical', M, 'delivery_duration_minutes', 'SRC-0282', 'PDF p.20 (defined terms: Maximum Response Period 1800 s)', 'supports', 'high', 'Output is sustained for 1800 seconds (30 minutes) after the trigger.')
c('technical', M, 'delivery_duration_minutes', 'SRC-0255', 'PDF p.6 (technical parameters: maximum response period 30 minutes)', 'supports', 'high', 'Guidance gives 30 minutes.')
c('technical', M, 'min_capacity_mw', 'SRC-0050', 'PDF p.7 (para 8.4.5: offered quantity not less than 0.1 MW)', 'supports', 'high', 'Minimum offered quantity 0.1 MW.')
c('technical', M, 'min_capacity_mw', 'SRC-0255', 'PDF p.6 (technical parameters: minimum contract size 0.1 MW)', 'supports', 'high', 'Guidance gives 0.1 MW.')
c('technical', M, 'max_capacity_mw', 'SRC-0050', 'PDF p.20 (defined terms: Maximum Sell Size, 100 MW unless notified)', 'contradicts', 'high', 'The stored value not_applicable is contradicted: the rules cap the contracted quantity of a Static FFR Unit at 100 MW unless NESO notifies otherwise. The correction to 100 is drafted.')
c('technical', M, 'max_capacity_mw', 'SRC-0050', 'PDF p.20 (defined terms: Maximum Sell Size, 100 MW unless notified)', 'supports', 'high', 'New value 100 MW (see the contradicting citation for the old value).')
c('technical', M, 'aggregation_level', 'SRC-0255', 'PDF p.7 (technical parameters: aggregation allowed, nationally)', 'supports', 'high', 'Aggregation is allowed anywhere in GB.')
c('technical', M, 'dispatcher', 'SRC-0255', 'PDF p.6 (technical parameters: dispatch mechanism is frequency trigger breach)', 'supports', 'high', 'A relay trips at the trigger frequency; nobody instructs delivery.')
c('technical', M, 'dispatch_method', 'SRC-0255', 'PDF p.6 (technical parameters: dispatch mechanism)', 'supports', 'high', 'Dispatch is by the frequency trigger (49.65 Hz at present).')
c('technical', M, 'pre_fault', 'SRC-0255', 'PDF p.4 (introduction: post-fault delivery)', 'supports', 'high', 'SFFR is post-fault delivery.')
c('technical', M, 'post_fault', 'SRC-0255', 'PDF p.4 (introduction: post-fault delivery)', 'supports', 'high', 'SFFR provides post-fault delivery when frequency passes below the trigger.')
c('eligibility', 'ELG-000037', 'applies', 'SRC-0255', 'PDF p.6 (provider eligibility: Non-BM and BM units)', 'supports', 'high', 'Both BM and non-BM units are eligible.')
c('eligibility', 'ELG-000038', 'applies', 'SRC-0255', 'PDF p.6 (provider eligibility: Non-BM and BM units)', 'supports', 'high', 'Both BM and non-BM units are eligible.')
c('eligibility', 'ELG-000039', 'applies', 'SRC-0282', 'PDF p.11 (para 15.2: generation profile of the unit)', 'supports', 'medium', 'The terms describe the unit by its generation or demand profile.')
c('eligibility', 'ELG-000040', 'applies', 'SRC-0282', 'PDF p.12 (response by reducing demand)', 'supports', 'medium', 'The terms provide for delivering response by reducing demand.')
c('eligibility', 'ELG-000041', 'applies', 'SRC-0255', 'PDF p.34 (state of energy: providers managing energy limited assets)', 'supports', 'medium', 'Guidance addresses providers managing energy limited assets.')

newelg = [('ELG-000063', 'MEC-0007', 'bmu', 'yes', 'SRC-0283', 'Section What is LFSM (the BMU should be operating in LFSM)', 'supports', 'high', 'NESO states a BMU should be in LFSM unless instructed otherwise.'),
          ('ELG-000064', 'MEC-0007', 'generation', 'yes', 'SRC-0283', 'Section What is LFSM (applies to Generators owning Power Stations of any size)', 'supports', 'high', 'LFSM applies to generators of Type A to D power generating modules.'),
          ('ELG-000065', 'MEC-0007', 'storage', 'yes', 'SRC-0283', 'Section What is LFSM (Electricity Storage Modules in export mode)', 'supports', 'high', 'LFSM-O applies to Electricity Storage Modules when exporting.'),
          ('ELG-000066', 'MEC-0008', 'bmu', 'yes', 'SRC-0283', 'Section What is MFR (providers of MFR are BMUs)', 'supports', 'high', 'NESO states MFR providers are Balancing Mechanism Units.'),
          ('ELG-000067', 'MEC-0008', 'generation', 'yes', 'SRC-0283', 'Section What is FSM (Large Power Stations; Generators with Type C or D modules)', 'supports', 'high', 'FSM applies to Large Power Stations and to Type C and D generators.')]
for e in newelg:
    c('eligibility', e[0], 'applies', e[4], e[5], e[6], e[7], e[8])

rows = [[f'CIT-{1430 + i:06d}'] + r for i, r in enumerate(cit)]
print(len(rows))
write('CITATIONS.csv', hdr('CITATIONS'), rows)

MH = hdr('MARKET_INFO')
r = {h: '' for h in MH}
r.update(mechanism_id='MEC-0008', co_optimised='not_applicable', availability_payment='yes', utilisation_payment='yes',
         availability_payment_unit='gbp_per_mw_h', utilisation_payment_unit='gbp_per_mwh', record_status='proposed',
         notes='NESO instructs the unit into Frequency Sensitive Mode; payment has a holding component set from monthly generator price submissions and a response energy component (CUSC 4.1.3).')
write('MARKET_INFO.csv', MH, [[r[h] for h in MH]])
TH = hdr('TECHNICAL')
r = {h: '' for h in TH}
r.update(mechanism_id='MEC-0008', dispatcher='operator', dispatch_method='operator_instruction', record_status='proposed')
write('TECHNICAL.csv', TH, [[r[h] for h in TH]])
EH = hdr('ELIGIBILITY')
out = []
for e in newelg:
    r = {h: '' for h in EH}
    r.update(eligibility_id=e[0], mechanism_id=e[1], participant_type=e[2], participation_role='provider', applies=e[3], record_status='proposed')
    out.append([r[h] for h in EH])
write('ELIGIBILITY.csv', EH, out)
write('TECHNICAL_edits.csv', ['mechanism_id', 'field', 'old_value', 'new_value'], [['MEC-0009', 'max_capacity_mw', 'not_applicable', '100']])
print(len(cit), 'citations')
