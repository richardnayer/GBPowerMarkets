"""Build the R-072 drafts (DSO details for SSEN Distribution, MEC-0104..0109, plus the missing services) in apply_research.py format.

Writes research/drafts/R-072/ and research/drafts/R-072/optional/. Reads CSV/ only for headers; never writes to CSV/.
Run:  python research/drafts/R-072/build_r072.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'
ST = 'SRC-0015'    # SSEN 2026/27 Procurement Statement (March 2026); PDF pages = single pages of the 32-page PDF
RP = 'SRC-0750'    # SSEN Procurement Report 2025/26 (April 2026), 31 PDF pages
TM = 'SRC-0751'    # SSEN Standard Agreement for Flexibility Services v3.0 with SSEN Service Terms (July 2026), 65 PDF pages
PC = 'SRC-0752'    # SSEN Flexible Power payment calculations v0.2 (4 May 2023), 8 PDF pages
PD = 'SRC-0026'
FP = 'ORG-0014'    # Flexible Power (existing dispatch platform org used on the SSEN role rows)
SSEN = 'ORG-0020'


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


CITS = []
_n = [6500]


def cite(t, k, f, s, loc, note, support='supports', conf='high', store=None):
    store = CITS if store is None else store
    cid = 'CIT-%06d' % _n[0]
    _n[0] += 1
    store.append(dict(citation_id=cid, table_name=t, record_key=k, field_name=f, source_id=s, locator=loc,
                      support=support, confidence=conf, quote_or_note=note))


FAM = ['MEC-0104', 'MEC-0105', 'MEC-0107', 'MEC-0109']
ABBR = {'MEC-0104': 'OU', 'MEC-0105': 'SAOU (DA)', 'MEC-0107': 'SU', 'MEC-0109': 'VAOU (WA)'}
NEW_ROW_STATUS = 'proposed'

# ------------------------------------------------------------------ SOURCES (3 new)
SRCS = [
    dict(source_id=RP, title='SSEN Distribution Flexibility Services Procurement Report 2026 (covering 2025/26)', publisher=SSEN,
         url='https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/slc31e-reports--statements/slc31e--ssen-2025-26-flexibility-services-procurement-report.pdf',
         source_type='primary', doc_type='other', version_or_date='2026-04', accessed_date=TODAY, archive_url='',
         notes='31 PDF pages, SLC 31E report for 1 April 2025 to 31 March 2026, read in full in R-072. PDF p.5-9: procurement summary, bidding rounds (Tables 2 to 4), non-standard services (LMA Interim Payment, extended legacy contracts in Table 5, Western Isles stability tender) and Table 6 (contracted MW and dispatched MWh per service and licence area). PDF p.12: planned versus actual timetable. The SSEN site resets some automated connections; the download worked with HTTP/1.1.',
         reuse_terms='terms not checked in this run (R-019).'),
    dict(source_id=TM, title='SSEN Standard Agreement for Flexibility Services v3.0: SSEN Service Terms (July 2026)', publisher=SSEN,
         url='https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/service-documentation/std-agreement-for-flex-services-ver-3.0--ssen-service-terms_july-26.pdf',
         source_type='primary', doc_type='service_terms', version_or_date='2026-07', accessed_date=TODAY, archive_url='',
         notes='65 PDF pages: overarching agreement with general terms (April 2024) and SSEN service terms. PDF p.31-32 Table 1 (products: SU, VAOU week ahead and day ahead, OU, SAOU day ahead, Emergency Flex; availability agreement period, request response period, instruction notice, tariffs, dispatch mode); PDF p.40-48 service windows, requirements, payments and Table 2 (grace factors and performance multipliers); PDF p.53-57 requests, instructions, baselines, service failure; PDF p.59-60 bidding. The date comes from the file name ("service terms_july-26"); the PDF itself carries no issue date.',
         reuse_terms='terms not checked in this run (R-019).'),
    dict(source_id=PC, title='SSEN Flexible Power - Payment Calculations (version 0.2, 4 May 2023)', publisher=SSEN,
         url='https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/service-documentation/ssen-flexible-power---payment-calculations.pdf',
         source_type='primary', doc_type='other', version_or_date='2023-05-04', accessed_date=TODAY, archive_url='',
         notes='8 PDF pages. Payment rules for the legacy Sustain, Secure, Dynamic and Restore services on the Flexible Power platform: PDF p.3 section 1.1 (Secure and Dynamic pay availability and utilisation; Sustain and Restore pay utilisation only), section 2.1 availability payments (GBP per MW per hour, 30-minute settlement periods), section 2.2 utilisation payments (GBP per MWh, 1-minute settlement periods), PDF p.5-6 monthly reconciliation of availability payments. Older than the 2026 terms; the parameter values it mentions sit in the service terms.',
         reuse_terms='terms not checked in this run (R-019).'),
]

# ------------------------------------------------------------------ lookup additions
LKP = [dict(code='availability_grace_factor', label='Availability grace factor',
            definition='The margin of under-delivery against agreed availability capacity that a DNO tolerates before reducing an availability payment, as a percentage (SSEN SAOU and VAOU: 5 percent in its July 2026 service terms).',
            source_id=TM)]
LKU = [dict(code='gbp_per_household', label='GBP per household',
            definition='Pounds sterling paid once for each participating household (SSEN Load Managed Area Interim Payment).', source_id=RP)]
VARH = header('LK_DSO_PRODUCT_VARIANT')
LKV = [dict(code='ssen_lma_interim_payment', label='LMA Interim Payment (SSEN, non-standard)',
            definition='SSEN non-standard service that pays a flat amount per household when its supplier replaces a radio tele-switch meter in a Load Managed Area with a smart meter, to keep the load diversity the switch signal provided; not an FMR-PD product, which pay per kWh or per kW per hour. The nearest standard product is recorded as SU only because the validator requires one (inferred and weak: both pay no availability fee and fix the payment at trade).',
            source_id=RP, external_code='LMA Interim Payment', product_code='', product_fit='non_standard', payment_structure='not_applicable',
            availability_refinement='not_applicable', max_response_time_min='not_applicable', utilisation_instruction_timing='not_applicable', nearest_product_code='su')]

# ------------------------------------------------------------------ MECHANISM (2 new rows + edits)
MECH = []
MECH_EDITS = [('MEC-0105', 'status_as_of', '', TODAY), ('MEC-0107', 'status_as_of', '', TODAY), ('MEC-0109', 'status_as_of', '', TODAY)]
for m in ('MEC-0105', 'MEC-0107', 'MEC-0109'):
    cite('mechanism', m, 'status', ST, 'PDF p.6 (section 2.1.1) and p.8 (Figure 6)',
         '%s is one of the four standard products SSEN lists for 2026/27 and appears in its 2026/27 bidding plan (Figure 6).' % ABBR[m])
    cite('mechanism', m, 'status_as_of', ST, 'PDF p.6 and p.8', 'The March 2026 statement lists the product for 2026/27 tenders.')
cite('mechanism', 'MEC-0104', 'status', ST, 'PDF p.6 (section 2.1.1) and p.11 (Table 5)',
     'OU (2 minutes) is in SSEN\'s 2026/27 product list, said to be procured where post-fault requirements are identified, but the same page says SSEN is not currently procuring post-fault services and Table 5 shows no planned OU procurement in either licence area. `live` is therefore not confirmed and status_as_of is not set (proposal Q2).',
     support='context', conf='low')
cite('mechanism', 'MEC-0104', 'status', RP, 'PDF p.6 (Table 2), p.9 (Table 6)',
     'In 2025/26 SSEN requested OU in September 2025 (three EHV requirements; 15 MW peak requested, 45 MW total) and contracted 0 MW; Table 6 shows 0 MW OU contracted in both licence areas.', support='context', conf='medium')
for m in FAM:
    cite('mechanism', m, 'direction', ST, 'PDF p.27 (Appendix 3)',
         'SSEN\'s month-ahead scheduling example is framed as a need for generation turn up or demand turn down, but the statement states no direction for its products. `both` is not supported either way and is left as it is (option direction_up).', support='context', conf='low')

MECH.append(dict(mechanism_id='MEC-0140', name='SSEN Load Managed Area (LMA) Interim Payment (non-standard)', acronym='', mechanism_class='dso_flexibility',
                 category='thermal_constraint', jurisdiction='gb', status='live', status_as_of=TODAY, commodity='active_power',
                 direction='', standard_variant='ssen_lma_interim_payment',
                 notes='Non-enduring, non-standard service in the SHEPD Load Managed Area (SSEN statement section 2.1.2). Direction left blank: the payment is per household for switching meter, not for a turn-up or turn-down.',
                 record_status=NEW_ROW_STATUS))
cite('mechanism', 'MEC-0140', '*', ST, 'PDF p.7 (section 2.1.2, LMA Interim Payment)',
     'SSEN describes the LMA Interim Payment as a non-enduring, non-standard flexibility service that pays a flat amount for homes whose RTS meter is switched to a suitably configured smart meter; procured in 2025/26 with an option to extend in 2026/27.')
cite('mechanism', 'MEC-0140', '*', RP, 'PDF p.8 (section 2.2.4)',
     'Two tenders in 2025/26; three energy suppliers bid and all were accepted; a non-standard service was used because the standard services pay per kWh or kW/h, not a flat rate per household.')
cite('mechanism', 'MEC-0140', 'status', ST, 'PDF p.7 and p.31 (Appendix 4)',
     'Service procured in 2025/26 with the option to extend into 2026/27 if still needed; the 2026/27 timetable shows LMA Flexibility procurement in April, July and October 2026 and January 2027.', conf='medium')
cite('mechanism', 'MEC-0140', 'category', ST, 'PDF p.7 (section 2.1.2)',
     'Purpose is to avoid a rise in peak consumption and sudden demand changes on the LV network as the RTS signal is wound down; thermal_constraint is the nearest database category (medium).', conf='medium')
cite('mechanism', 'MEC-0140', 'standard_variant', RP, 'PDF p.8',
     'Non-standard because standard services pay per kWh or kW/h and not per household; new variant code ssen_lma_interim_payment.')
cite('mechanism', 'MEC-0140', 'direction', ST, 'PDF p.7', 'No turn-up or turn-down direction is stated for this service, so direction is left blank.', support='context', conf='medium')
cite('mechanism', 'MEC-0140', 'commodity', ST, 'PDF p.7', 'The service concerns coordination of electric space and water heating load (active power demand) on the LV network.', conf='medium')

MECH.append(dict(mechanism_id='MEC-0141', name='SSEN Secure (legacy ENA product)', acronym='', mechanism_class='dso_flexibility',
                 category='thermal_constraint', jurisdiction='gb', status='live', status_as_of=TODAY, commodity='active_power',
                 direction='', standard_variant='legacy_secure',
                 notes='The March 2026 statement names it "Legacy-Secure" (section 2.3.1) and plans to move legacy non-standard contracts to standard OU from 2026/27 (section 2.1.2).',
                 record_status=NEW_ROW_STATUS))
cite('mechanism', 'MEC-0141', '*', ST, 'PDF p.7 (Legacy Services) and p.12 (section 2.3.1)',
     'SSEN holds legacy non-standard contracts, some dating from 2022 or earlier, and plans to move them to standard OU from 2026/27; its planned self-declaration module covers availability for VAOU-WA and "Legacy-Secure" services.')
cite('mechanism', 'MEC-0141', 'status', RP, 'PDF p.8 (Table 5) and p.9 (Table 6)',
     'Secure contracts were extended in 2025/26 (1.95 MW) and Secure was dispatched in 2025/26 in both licence areas; the 2026/27 statement says legacy contracts are being transitioned, so `live` means still running under existing contracts.', conf='medium')
cite('mechanism', 'MEC-0141', 'standard_variant', RP, 'PDF p.8-9', 'The report lists Secure with Sustain, Dynamic and Restore as legacy services; the existing code legacy_secure fits.', conf='medium')
cite('mechanism', 'MEC-0141', 'direction', ST, 'PDF p.12', 'No direction is given for Secure; left blank.', support='context', conf='medium')
cite('mechanism', 'MEC-0141', 'category', RP, 'PDF p.8-9', 'The sources do not name the constraint type for Secure; thermal_constraint follows the other SSEN family rows (medium-low).', support='context', conf='low')

# ------------------------------------------------------------------ DESCRIPTION (2 new rows)
DESC = [
    dict(mechanism_id='MEC-0140', summary_paragraph=(
        'SSEN Distribution\'s northern network includes a Load Managed Area, where electric space and water heating has been switched by the radio tele-switching service so that heaters do not all come on together. '
        'With that signal being wound down, SSEN set up a non-enduring, non-standard Interim Payment that pays a flat amount per participating household when its supplier replaces an RTS meter with a smart meter that can reproduce the load diversity. '
        'SSEN held two tenders in 2025/26, received bids from three energy suppliers and accepted all of them; its report gives a flat GBP 120 per household as the payment tendered. '
        'It sits outside the standard FMR-PD products because those pay per kWh or kW per hour, and SSEN says it may extend the service in 2026/27 if still needed.'), record_status=NEW_ROW_STATUS),
    dict(mechanism_id='MEC-0141', summary_paragraph=(
        'Secure is one of the four active power products the Energy Networks Association defined before the 2024 alignment, in which the network operator buys in advance the ability to call on a pre-agreed change in a provider\'s import or export. '
        'SSEN\'s March 2026 statement calls its remaining contracts "Legacy-Secure" and plans to move legacy non-standard contracts to the standard Operational Utilisation product from 2026/27. '
        'Its 2025/26 report shows 1.95 MW of Secure extended in the north of Scotland (SHEPD) and Secure instructions in both licence areas. '
        'Under SSEN\'s older payment rules, Secure pays an availability fee for each accepted availability window and a utilisation fee for energy delivered, with availability payments reconciled each month against delivery. '
        'The database does not map it to one FMR-PD variant.'), record_status=NEW_ROW_STATUS),
]
cite('description', 'MEC-0140', 'summary_paragraph', ST, 'PDF p.7 (section 2.1.2)', 'RTS wind-down, flat payment for homes that switch to a configured smart meter, non-enduring, option to extend in 2026/27.')
cite('description', 'MEC-0140', 'summary_paragraph', RP, 'PDF p.8 (section 2.2.4)', 'Two tenders, three supplier bids all accepted, GBP 120 per household flat payment, non-standard because standard services pay per kWh or kW/h.')
cite('description', 'MEC-0141', 'summary_paragraph', ST, 'PDF p.7 (Legacy Services) and p.12', 'Legacy contracts and the plan to transition them to OU from 2026/27; self-declaration module names Legacy-Secure.')
cite('description', 'MEC-0141', 'summary_paragraph', RP, 'PDF p.8-9', '1.95 MW Secure extended in 2025/26 (Table 5); Secure instructions in both licence areas in 2025/26 (Table 6).')
cite('description', 'MEC-0141', 'summary_paragraph', PC, 'PDF p.3 (section 1.1, 2.1, 2.2) and p.5 (section 2.5)', 'Secure pays availability (GBP per MW per hour, per accepted window) and utilisation (GBP per MWh) with monthly reconciliation of availability payments.')

# ------------------------------------------------------------------ MARKET_INFO
COMMON = ('SSEN is the only buyer: it runs bidding rounds on ElectronConnect and evaluates bids on price alone (SRC-0015 PDF p.17). Bids are stacked by price; for a product with both availability and utilisation fees a comparator price, availability price plus utilisation price times a utilisation weighting factor, is used for the stack (PDF p.17; the factor is not stated). '
          'The statement does not say whether accepted bids are paid as bid or at a clearing price, so pricing_rule is left blank. Results: long-term rounds within 30 days, SAOU (DA) the day after the round closes, day-ahead rounds at the end of the week, normally Friday (PDF p.17). '
          'Each tender carries an expected budget = availability hours x capacity x (availability price + utilisation price x forecast utilisation factor), prices in a 2020/21 base inflated to the current year (PDF p.17, p.23). ')
MI_EDITS = []
MI_NEW = []
for m in FAM:
    MI_EDITS.append((m, 'market_structure', '', 'single_buyer'))
    cite('market_info', m, 'market_structure', ST, 'PDF p.14 (section 3.1), p.16-17 (sections 3.4-3.8)',
         'SSEN procures through ElectronConnect, makes the award decisions and signs overarching and call-off contracts with providers; it is the only buyer.')
    cite('market_info', m, 'pricing_rule', ST, 'PDF p.17 (sections 3.6 and 3.8)',
         'Bids are stacked by price and accepted up to the volume needed ("rejected if above the accepted price"), but the statement does not say whether payment is the bid or one accepted price, so no pricing_rule is stored.', support='context', conf='low')
    cite('market_info', m, 'pricing_rule', TM, 'PDF p.59-60 (Annex 2, sections 2.3, 3.5)',
         'Acceptance is based on bid pricing and effectiveness analysis; the platform builds a single price stack across providers for the whole contract length. Payment basis (as bid or clearing) is not stated.', support='context', conf='low')
    cite('market_info', m, 'notes', ST, 'PDF p.17 and p.23', 'Price-only evaluation, comparator price, result publication timings, expected budget formula.')
    cite('market_info', m, 'availability_payment', TM, 'PDF p.32 (Table 1, Tariffs row)',
         ('%s pays %s (service terms Table 1).' % (ABBR[m], 'availability and utilisation' if m in ('MEC-0105', 'MEC-0109') else 'utilisation only')))
    cite('market_info', m, 'utilisation_payment', TM, 'PDF p.32 (Table 1, Tariffs row) and p.46-47 (section 4)',
         'Utilisation payment is per MWh delivered (section 4.3.2); availability payment is per MW per hour of agreed capacity (4.4.2).', conf='high')
MI_EDITS.append(('MEC-0104', 'notes', '', COMMON + 'OU is instructed manually at least two minutes ahead by phone or email and carries the highest grace factor and the lowest performance multiplier (SRC-0751 PDF p.41, p.48). It is in the 2026/27 product list but no OU volume is planned (SRC-0015 PDF p.6, p.11): the statement says OU is procured where post-fault requirements are identified, while also saying SSEN is not currently procuring post-fault services. In 2025/26 OU was tendered in September 2025 and 0 MW was contracted (SRC-0750 PDF p.6, p.9). OU is not in the 2026/27 tendering plan (Figure 6).'))
MI_EDITS.append(('MEC-0105', 'notes', '', COMMON + 'The provider commits to being available in set service windows and SSEN commits to pay for availability (SRC-0751 PDF p.40, section 3.4). The statement says long-term rounds use SAOU for within-year and month-ahead requirements and that SSEN will offer SAOU for within-year needs to give availability certainty at trade (PDF p.4, p.13), but Figure 6 shows SAOU (DA) only in the monthly short-term rounds, and SSEN is reviewing how it uses VAOU and SAOU in long-term markets (PDF p.6). Availability is not refined by the provider: SSEN manages SAOU availability itself (PDF p.12).'))
MI_EDITS.append(('MEC-0107', 'notes', '', COMMON + 'Utilisation is fixed at trade (SRC-0751 PDF p.32, section 3.5). SU covers day-ahead requirements and, for HV and LV zones, requirements a season ahead (SRC-0015 PDF p.4, p.6, p.10-11). Day-ahead bidding rounds are held as required from September to March (PDF p.3, p.8); the 2025/26 pilot opened bidding at 10:00, closed at 12:00 and cleared by 13:30 for dispatch the next day (SRC-0750 PDF p.7).'))
MI_EDITS.append(('MEC-0109', 'notes', '', COMMON + 'The provider agrees availability at month ahead and SSEN issues utilisation instructions a week ahead; SSEN asks for availability at least five working days ahead and the provider replies within five working days (SRC-0751 PDF p.31-32, section 8.3). SSEN is building a self-declaration module in 2026/27 so providers can refine their own VAOU-WA availability, replacing the manual email exchange and pro-rata dispatch (SRC-0015 PDF p.12). The product is used for EHV requirements one to three years ahead (PDF p.6, Figure 5) and SSEN is reviewing its use against SAOU for long-term markets (PDF p.6).'))
for m in FAM:
    cite('market_info', m, 'notes', TM, 'PDF p.31-32 (Table 1), p.40-41, p.53', 'Service description, notice periods and instruction method for %s.' % ABBR[m])
cite('market_info', 'MEC-0109', 'notes', ST, 'PDF p.6 (Figure 5) and p.12', 'Long-term EHV timeline of one to three years; self-declaration module for VAOU-WA availability.')
cite('market_info', 'MEC-0105', 'notes', ST, 'PDF p.4, p.8, p.12, p.13', 'SAOU used for within-year and month-ahead; Figure 6 shows it in the monthly short-term rounds only; SSEN manages SAOU availability.', conf='medium')
cite('market_info', 'MEC-0105', 'notes', ST, 'PDF p.6', 'SSEN is reviewing VAOU and SAOU use in long-term markets; the long-term product mix may change in 2026/27.')
cite('market_info', 'MEC-0107', 'notes', RP, 'PDF p.7', 'Day-ahead pilot timings in 2025/26: open 10:00, close 12:00, cleared by 13:30 for dispatch the next day.', conf='medium')
cite('market_info', 'MEC-0104', 'notes', RP, 'PDF p.6 and p.9', 'OU tendered in September 2025 and 0 MW contracted in 2025/26.', conf='medium')

# new market_info rows
MI_NEW.append(dict(mechanism_id='MEC-0140', market_structure='single_buyer', availability_payment='not_applicable', utilisation_payment='not_applicable',
                   notes=('SSEN tenders the service and energy suppliers bid; three suppliers bid in 2025/26 and all were accepted (SRC-0750 PDF p.8). Payment is a flat amount per participating household when its supplier switches an RTS meter to a smart meter (GBP 120 per household as tendered, stored as a parameter value); there is no availability or utilisation payment. '
                          'The 2026/27 timetable shows LMA Flexibility procurement in April, July and October 2026 and January 2027 (SRC-0015 PDF p.31); the statement says the option to extend in 2026/27 depends on whether SSEN still needs the service (PDF p.7). The pricing rule is not stated. The platform and the tender documents were not found (SSEN tender notices on Find a Tender returned 403 to automated reads, R-166).'),
                   record_status=NEW_ROW_STATUS))
MI_NEW.append(dict(mechanism_id='MEC-0141', market_structure='single_buyer', availability_payment='yes', utilisation_payment='yes',
                   availability_payment_unit='gbp_per_mw_h', utilisation_payment_unit='gbp_per_mwh',
                   notes=('Legacy contracts: SSEN extended Secure contracts in 2025/26 rather than retender them as standard services (SRC-0750 PDF p.8). Under SSEN\'s older payment rules availability is paid per MW per hour for each accepted availability window and utilisation per MWh, and availability payments are reconciled each month against delivery (SRC-0752 PDF p.3-5). '
                          'SSEN says it will manage this availability through a self-declaration module in 2026/27 (SRC-0015 PDF p.12) and plans to transition legacy non-standard contracts to OU (PDF p.7). The July 2026 service terms no longer list Secure (SRC-0751 PDF p.31).'),
                   record_status=NEW_ROW_STATUS))
cite('market_info', 'MEC-0140', 'availability_payment', RP, 'PDF p.8', 'Payment is a flat rate per household, so there is no availability or utilisation payment (not_applicable).', conf='medium')
cite('market_info', 'MEC-0140', 'market_structure', RP, 'PDF p.8', 'SSEN held tenders and suppliers bid for contracts; SSEN is the only buyer.', conf='medium')
cite('market_info', 'MEC-0140', 'notes', ST, 'PDF p.7 and p.31', 'Extension option for 2026/27 and the quarterly LMA Flexibility procurement entries in Appendix 4.', conf='medium')
cite('market_info', 'MEC-0140', 'notes', RP, 'PDF p.8', 'Two tenders, three accepted supplier bids, GBP 120 per household.')
cite('market_info', 'MEC-0141', 'availability_payment', PC, 'PDF p.3 (sections 1.1, 2.1)', 'Secure and Dynamic have two payments, availability and utilisation.')
cite('market_info', 'MEC-0141', 'availability_payment_unit', PC, 'PDF p.3-4 (section 2.1)', 'Availability cost is a price per MW per hour for each accepted availability window.')
cite('market_info', 'MEC-0141', 'utilisation_payment_unit', PC, 'PDF p.4 (section 2.2)', 'Utilisation cost is a price per MWh, settled per minute of utilisation.')
cite('market_info', 'MEC-0141', 'market_structure', ST, 'PDF p.14', 'SSEN contracts and pays providers; it is the only buyer.', conf='medium')
cite('market_info', 'MEC-0141', 'notes', RP, 'PDF p.8', 'Legacy contracts extended in 2025/26 rather than retendered.')
cite('market_info', 'MEC-0141', 'notes', PC, 'PDF p.3-5', 'Payment structure and monthly reconciliation for Secure.')
cite('market_info', 'MEC-0141', 'notes', TM, 'PDF p.31', 'Table 1 of the July 2026 service terms lists SU, VAOU, OU, SAOU and Emergency Flex, not Secure.', support='context', conf='medium')

# ------------------------------------------------------------------ TECHNICAL
TE_EDITS = []
TE_NEW = []
for m, resp in (('MEC-0104', 'Utilisation instructions are issued manually, by phone or email, at least two minutes ahead (SRC-0751 PDF p.32, p.41); 2 minutes is also the FMR-PD OU-2 response time already stored.'),
                ('MEC-0105', 'Availability is committed at trade and utilisation is instructed the day before, dispatched through Flexible Power API V2 (SRC-0751 PDF p.31-32, p.40).'),
                ('MEC-0109', 'SSEN requests availability at least five working days ahead (provider replies within five working days) and issues utilisation instructions one week ahead; the availability agreement period is five weeks; dispatch is through Flexible Power by API or email notification (SRC-0751 PDF p.31-32, p.53).')):
    TE_EDITS.append((m, 'dispatcher', '', 'operator'))
    TE_EDITS.append((m, 'dispatch_method', '', 'operator_instruction'))
    TE_EDITS.append((m, 'notes', '', resp))
    cite('technical', m, 'dispatcher', TM, 'PDF p.53-54 (sections 8.4.1, 8.4.3)', 'Only SSEN issues Utilisation Instructions, via Flexible Power or directly from the control room; providers may not deliver without one.')
    cite('technical', m, 'dispatch_method', TM, 'PDF p.32 (Table 1, Current mode of Dispatch row) and p.53-54', 'Utilisation is instructed by SSEN through Flexible Power (API or email) or by phone and email.')
    cite('technical', m, 'notes', TM, 'PDF p.31-32, p.40-41, p.53', 'Notice and response periods and dispatch mode for %s.' % ABBR[m])
TE_EDITS.append(('MEC-0107', 'notes', '', 'Utilisation is fixed when the trade is agreed (instruction notification period "at trade"), dispatched through Flexible Power (SRC-0751 PDF p.31-32, section 3.5), so dispatcher and dispatch_method are left blank, as for NGED and SPEN SU. min_capacity_mw is blank: the statement and service terms state no minimum size (a baseline is mandatory before bidding in day-ahead markets, SRC-0015 PDF p.16).'))
cite('technical', 'MEC-0107', 'notes', TM, 'PDF p.31-32 and p.40', 'SU instruction at trade; dispatch through Flexible Power.')
cite('technical', 'MEC-0107', 'notes', ST, 'PDF p.16 (Table 7)', 'Baseline must be submitted before bidding in day-ahead markets but not for long-term bidding or SAOU (DA).', conf='medium')
cite('technical', 'MEC-0107', 'dispatcher', TM, 'PDF p.32', 'SU instruction timing is "at trade"; no separate instruction, so dispatcher and method stay blank.', support='context', conf='medium')
TE_NEW.append(dict(mechanism_id='MEC-0141', dispatcher='operator', dispatch_method='operator_instruction',
                   notes=('Utilisation follows an instruction from SSEN (SRC-0752 PDF p.3, section 2.2). Response times, direction and capacity limits are not stated in the sources read. Legacy Secure availability is currently refined by email and will move to the planned Flexible Power self-declaration module (SRC-0015 PDF p.12).'),
                   record_status=NEW_ROW_STATUS))
cite('technical', 'MEC-0141', 'dispatcher', PC, 'PDF p.3 (definition of Utilisation) and p.4 (section 2.2)', 'Utilisation is the response following a Utilisation Instruction from the Company (SSEN).', conf='medium')
cite('technical', 'MEC-0141', 'dispatch_method', PC, 'PDF p.2', 'The payment calculations apply to providers integrated with the Flexible Power platform, where instructions are issued.', conf='medium')
cite('technical', 'MEC-0141', 'notes', ST, 'PDF p.12 (section 2.3.1)', 'Previous manual availability refinement; self-declaration module planned for VAOU-WA and Legacy-Secure.')

# ------------------------------------------------------------------ SUB_MARKET edits
SUB_EDITS = [
    ('SUB-000057', 'notes', '', 'OU is not in the 2026/27 tendering plan (SRC-0015 PDF p.8, Figure 6); in 2025/26 three EHV OU requirements were in the September 2025 long-term round and 0 MW was contracted (SRC-0750 PDF p.6, p.9). The "long-term" label has no support for OU in 2026/27.'),
    ('SUB-000058', 'notes', '', 'The statement says long-term rounds use SAOU for within-year and month-ahead requirements (SRC-0015 PDF p.4), but Figure 6 shows only VAOU and SU in the May, September and January long-term rounds and SAOU (DA) in the monthly short-term rounds (PDF p.8). SSEN is reviewing the VAOU and SAOU mix for long-term markets (PDF p.6).'),
    ('SUB-000059', 'procurement_frequency', '', 'monthly'),
    ('SUB-000059', 'procurement_lead_time', '', 'P1M'),
    ('SUB-000059', 'status_as_of', '', TODAY),
    ('SUB-000059', 'notes', '', 'Monthly short-term SAOU (DA) bidding rounds from September 2026 to March 2027 (SRC-0015 PDF p.8, Figure 6); eight monthly rounds ran from August 2025 to March 2026 (SRC-0750 PDF p.7). Month-ahead rounds cover a forecast shortfall for the coming month (SRC-0015 PDF p.4). Results are published the day after the round closes (PDF p.17). The lead time P1M follows the "month ahead" label. Baseline is not required before bidding for SAOU (DA) (PDF p.16).'),
    ('SUB-000060', 'procurement_frequency', '', 'ad_hoc'),
    ('SUB-000060', 'procurement_lead_time', '', 'P1D'),
    ('SUB-000060', 'status_as_of', '', TODAY),
    ('SUB-000060', 'notes', '', 'Day-ahead SU covers the next day\'s forecast shortfall; rounds are held as required between September and March (SRC-0015 PDF p.3, p.5, p.8). SSEN launched day-ahead markets in November 2025, the second DSO to do so, and describes them as a pilot to scale and move to business as usual in 2026/27 (SRC-0015 PDF p.3, p.18; SRC-0750 PDF p.7, p.13). Pilot timings in 2025/26: open 10:00, close 12:00, cleared by 13:30 for dispatch the next day; 16 rounds ran in 2025/26 (SRC-0750 PDF p.7). Results at the end of the week of the tender, normally Friday (SRC-0015 PDF p.17). A baseline is mandatory before bidding (PDF p.16). The 2025/26 day-ahead rounds in Table 4 of the report were SAOU (DA) zones.'),
    ('SUB-000061', 'status_as_of', '', TODAY),
    ('SUB-000061', 'notes', '', 'SU is bought in the long-term rounds (May, September and January) for HV and LV requirements a season ahead of need (SRC-0015 PDF p.4, p.8, p.10-11); the requirement table is by season (winter, autumn/spring, summer; Table 4). Figure 6 labels it "SU (MA)", which the statement does not define; the text says "season ahead", which this row follows.'),
    ('SUB-000062', 'status_as_of', '', TODAY),
    ('SUB-000062', 'notes', '', 'VAOU (WA) is bought in the long-term rounds (May, September and January) for EHV requirements one to three years ahead of need, with requirements listed up to 2029/30 (SRC-0015 PDF p.6 Figure 5, p.8, p.10). The third round (January) adds new EHV requirements for delivery in 2029/30 and new LV requirements for 2027/28 (PDF p.8). SSEN is reviewing the VAOU and SAOU mix for long-term markets (PDF p.6).'),
]
for sid, loc, note in (('SUB-000057', 'PDF p.6, p.8', 'OU absent from Figure 6; 2025/26 OU round and 0 MW contracted.'),
                       ('SUB-000058', 'PDF p.4, p.6, p.8', 'Text puts SAOU in long-term rounds; Figure 6 does not.'),
                       ('SUB-000059', 'PDF p.4, p.8, p.17', 'Monthly SAOU (DA) short-term rounds, month-ahead shortfall, results next day.'),
                       ('SUB-000060', 'PDF p.3, p.5, p.8, p.16-18', 'Day-ahead SU rounds as required September to March, launch and pilot status, results timing, baseline.'),
                       ('SUB-000061', 'PDF p.4, p.8, p.10-11', 'SU a season ahead for HV/LV; seasonal requirement table; Figure 6 label SU (MA).'),
                       ('SUB-000062', 'PDF p.6, p.8, p.10', 'VAOU (WA) EHV 1-3 years ahead; long-term rounds; mix under review.')):
    sup = 'context' if sid in ('SUB-000057', 'SUB-000058') else 'supports'
    cite('sub_market', sid, 'notes', ST, loc, note, support=sup, conf='medium' if sid in ('SUB-000061', 'SUB-000058', 'SUB-000057') else 'high')
cite('sub_market', 'SUB-000057', 'status', ST, 'PDF p.6, p.8, p.11', 'OU has no planned 2026/27 tender or volume (Table 5 dash; Figure 6); `live` unconfirmed.', support='context', conf='low')
cite('sub_market', 'SUB-000059', 'procurement_frequency', ST, 'PDF p.8 (Figure 6) and p.31 (Appendix 4)', 'Short-term bidding is shown every month from September to March.')
cite('sub_market', 'SUB-000059', 'procurement_lead_time', ST, 'PDF p.4', 'Month-ahead bidding rounds tender SAOU for the coming month\'s shortfall.', conf='medium')
cite('sub_market', 'SUB-000059', 'status_as_of', ST, 'PDF p.8', 'SAOU (DA) is in the 2026/27 short-term bidding plan.')
cite('sub_market', 'SUB-000060', 'procurement_frequency', ST, 'PDF p.3 and p.8', 'Short-term and day-ahead rounds are held as required September to March; no fixed cycle is stated, so ad_hoc.', conf='medium')
cite('sub_market', 'SUB-000060', 'procurement_lead_time', ST, 'PDF p.5', 'Day-ahead rounds procure SU to cover forecast shortfall for the following day.')
cite('sub_market', 'SUB-000060', 'status_as_of', ST, 'PDF p.8', 'SU (DA) is in the 2026/27 day-ahead bidding plan.')
cite('sub_market', 'SUB-000061', 'status_as_of', ST, 'PDF p.8', 'SU (MA) is in the 2026/27 long-term bidding rounds.', conf='medium')
cite('sub_market', 'SUB-000062', 'status_as_of', ST, 'PDF p.8', 'VAOU (WA) is in the 2026/27 long-term bidding rounds.')
for sid in ('SUB-000057', 'SUB-000058', 'SUB-000059', 'SUB-000060', 'SUB-000061', 'SUB-000062'):
    cite('sub_market', sid, 'contract_length_band', ST, 'PDF p.4-8', 'The statement gives no contract length for this sub-market; band and min/max length stay blank (FMR-SMD or SSEN tender documents not read, R-165).', support='context', conf='low')

# ------------------------------------------------------------------ ELIGIBILITY
EL = []
_e = [550]


def elig(m, ptype, role, applies, cond, loc, note, srcs=((ST, None),), conf='medium'):
    eid = 'ELG-%06d' % _e[0]
    _e[0] += 1
    EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role=role, applies=applies,
                   conditions=cond, notes='', record_status='proposed'))
    cite('eligibility', eid, 'applies', ST if srcs is None else srcs[0][0], loc, note, conf=conf)
    return eid


for m in FAM:
    cond = ('Providers register on ElectronConnect, pass the standard pre-qualification questionnaire, sign the overarching agreement and register and validate assets before bidding. Long-term markets accept non-energised assets (consented or under development); short-term and day-ahead markets need energised, operational assets, mandatory Flexible Power API V2 and payment-system set-up before bidding (SRC-0015 PDF p.15-16, Table 7).')
    for ptype, note, src, loc in (
            ('generation', 'Service terms accept exporting generators and storage assets that can change export or import on instruction.', TM, 'PDF p.41 (section 3.7, items 2-3)'),
            ('demand', 'The service delivers a reduction or increase in import; SSEN\'s scheduling example is a demand turn down or generation turn up need.', TM, 'PDF p.41 (section 3.7 item 3) and SRC-0015 PDF p.27'),
            ('storage', 'Service terms name storage assets alongside exporting generators.', TM, 'PDF p.41 (section 3.7 item 2)')):
        eid = 'ELG-%06d' % _e[0]
        _e[0] += 1
        EL.append(dict(eligibility_id=eid, mechanism_id=m, participant_type=ptype, participation_role='provider', applies='yes',
                       conditions=cond, notes='', record_status='proposed'))
        cite('eligibility', eid, 'applies', src, loc, note, conf='medium' if ptype != 'generation' else 'high')
        cite('eligibility', eid, 'conditions', ST, 'PDF p.15-16 (sections 3.2-3.5, Table 7)', 'Pre-qualification, overarching agreement, asset registration and, for short-term markets, energised assets and API V2.')

eid = 'ELG-%06d' % _e[0]; _e[0] += 1
EL.append(dict(eligibility_id=eid, mechanism_id='MEC-0140', participant_type='supplier', participation_role='provider', applies='yes',
               conditions='Energy suppliers tender for the flat payment and receive it when they switch a customer\'s RTS meter in a designated Load Managed Area to an appropriately configured smart meter (SRC-0750 PDF p.8; SRC-0015 PDF p.7).',
               notes='', record_status='proposed'))
cite('eligibility', eid, 'applies', RP, 'PDF p.8 (section 2.2.4)', 'Bids came from three energy suppliers and all were accepted; the supplier switches the meter and receives the payment.')
for ptype in ('generation', 'demand'):
    eid = 'ELG-%06d' % _e[0]; _e[0] += 1
    EL.append(dict(eligibility_id=eid, mechanism_id='MEC-0141', participant_type=ptype, participation_role='provider', applies='yes',
                   conditions='Providers with legacy contracts integrated with the Flexible Power platform (SRC-0752 PDF p.2). Payments make no difference between generator sites and demand-reduction sites (PDF p.4).',
                   notes='', record_status='proposed'))
    cite('eligibility', eid, 'applies', PC, 'PDF p.4 (section 2.2)', 'The payment calculation treats generator sites and demand-reduction sites alike, so both can hold Secure contracts.', conf='medium')

# ------------------------------------------------------------------ PARAMETER_VALUES
PV = []
_p = [750]


def pv(m, sub, param, qual, value, unit, src, loc, note, vf='', vt='', asof='', status='final', conf='high', tech='', store=None, pstore=None, cstore=None):
    st = PV if pstore is None else pstore
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    st.append(dict(parameter_value_id=pid, mechanism_id=m, sub_market_id=sub, parameter=param, qualifier=qual, value=value, unit=unit,
                   valid_from=vf, valid_to=vt, as_of_date=asof, value_status=status, source_id=src, notes=note, record_status='proposed'))
    cite('parameter_values', pid, 'value', src, loc, note, conf=conf, store=cstore)
    return pid


TERMS_NOTE = 'SSEN service terms (version labelled July 2026), Table 2, payment calculation parameter values; applied through the Standardised DNO Settlement Methodology. The service terms carry no validity dates.'
for m, ug, ag, pm in (('MEC-0107', '5', None, '3'), ('MEC-0105', '5', '5', '3'), ('MEC-0109', '5', '5', '3'), ('MEC-0104', '10', None, '2')):
    pv(m, '', 'utilisation_grace_factor', '%s utilisation payments' % ABBR[m], ug, 'percent', TM, 'PDF p.48 (Table 2)', TERMS_NOTE, asof='2026-07-01')
    if ag:
        pv(m, '', 'availability_grace_factor', '%s availability payments' % ABBR[m], ag, 'percent', TM, 'PDF p.48 (Table 2)', TERMS_NOTE, asof='2026-07-01')
    pv(m, '', 'performance_multiplier', '%s' % ABBR[m], pm, 'multiplier', TM, 'PDF p.48 (Table 2)', TERMS_NOTE, asof='2026-07-01')

PLAN = 'Planned procurement for 2026/27 from Table 5 (flexibility needs summary by product); SSEN says requirements may change as data and projections are updated (SRC-0015 PDF p.6, p.11).'
for m, sub, lic, v in (('MEC-0109', '', 'SEPD (central southern England)', '21.94'), ('MEC-0109', '', 'SHEPD (north of Scotland)', '15.72'),
                       ('MEC-0105', '', 'SEPD (central southern England)', '5.55'), ('MEC-0105', '', 'SHEPD (north of Scotland)', '1.17'),
                       ('MEC-0107', '', 'SEPD (central southern England)', '5.7'), ('MEC-0107', '', 'SHEPD (north of Scotland)', '2.42')):
    pv(m, sub, 'target_capacity', '%s, %s; planned procurement for 2026/27 (all rounds)' % (ABBR[m], lic), v, 'mw', ST, 'PDF p.11 (Table 5)', PLAN,
       vf='2026-04-01', vt='2027-03-31', asof='2026-03-01', status='forecast')

REP = 'Total contracted for 2025/26 per Table 6 of the procurement report (licence area and service type).'
for m, sub, lic, svc, v in (('MEC-0109', 'SUB-000062', 'SEPD', 'VAOU (WA)', '44.61'), ('MEC-0109', 'SUB-000062', 'SHEPD', 'VAOU (WA)', '9.66'),
                            ('MEC-0105', '', 'SEPD', 'SAOU (DA)', '1.75'),
                            ('MEC-0107', 'SUB-000061', 'SEPD', 'SU', '0.00256'), ('MEC-0107', 'SUB-000061', 'SHEPD', 'SU', '0.13'),
                            ('MEC-0107', 'SUB-000060', 'SEPD', 'SU (DA)', '4.10'),
                            ('MEC-0104', 'SUB-000057', 'SEPD', 'OU', '0'), ('MEC-0104', 'SUB-000057', 'SHEPD', 'OU', '0')):
    conf = 'high' if m in ('MEC-0109', 'MEC-0105', 'MEC-0104') else 'medium'
    nt = REP + (' The report\'s "SU" and "SU (DA)" lines are mapped to the season-ahead and day-ahead sub-markets (medium).' if m == 'MEC-0107' else '')
    pv(m, sub, 'capacity_procured', '%s, %s; contracted for 2025/26' % (lic, svc), v, 'mw', RP, 'PDF p.9 (Table 6)', nt,
       vf='2025-04-01', vt='2026-03-31', asof='2026-04-01', status='final', conf=conf)

pv('MEC-0140', '', 'rate', 'flat payment per participating household when the supplier switches an RTS meter to a smart meter; the price suppliers tendered in 2025/26', '120', 'gbp_per_household', RP, 'PDF p.8 (section 2.2.4)',
   'The report says suppliers tendered for a flat payment of GBP 120 per participating household; it does not say whether all three accepted bids were at that price or whether it is a cap, so the value is stored as the tendered rate.', asof='2026-04-01', conf='medium')
pv('MEC-0141', '', 'capacity_procured', 'SHEPD (north of Scotland); Secure contracts extended in 2025/26', '1.95', 'mw', RP, 'PDF p.8 (Table 5) and p.9 (Table 6)',
   'Table 5 gives 1.95 MW of Secure extended in 2025/26 and Table 6 shows 1.95 MW Secure contracted in SHEPD and 0 MW in SEPD, although Secure was instructed in SEPD too (1,953.925 MWh availability and 493.06 MWh utilisation).',
   vf='2025-04-01', vt='2026-03-31', asof='2026-04-01', status='final')

# ------------------------------------------------------------------ MILESTONES
MS = []
cite('milestone', 'MIL-000240', '*', RP, 'PDF p.7 (section 2.2.3) and p.12 (Table 8) and p.13', 'SSEN commenced day-ahead markets in November 2025, the second DSO to do so (statement PDF p.3 repeats this); the report calls it a pilot and Table 8 gives November 2025 as the actual day-ahead start.', conf='medium')
cite('milestone', 'MIL-000240', '*', ST, 'PDF p.3 and p.18', 'SSEN became the second DSO to launch day-ahead markets; the pilot is to scale and move to business as usual in 2026/27.', conf='medium')
MS.append(dict(milestone_id='MIL-000240', mechanism_id='MEC-0107', sub_market_id='SUB-000060', milestone_type='launched', milestone_date='2025-11-01',
               date_precision='month', date_status='actual', source_id=RP,
               notes='SSEN launched its day-ahead markets (a pilot) in November 2025. The 2025/26 day-ahead rounds in the report\'s Table 4 were SAOU (DA) zones, while the 2026/27 plan lists SU (DA); the market launched, not one product.',
               record_status='proposed'))

# ------------------------------------------------------------------ ROLES
ROLES = []
_r = [750]


def role(m, org, rl, platform, src, note):
    rid = 'MOR-%06d' % _r[0]
    _r[0] += 1
    ROLES.append(dict(role_id=rid, mechanism_id=m, sub_market_id='', org_id=org, role=rl, platform_code=platform, valid_from='', valid_to='',
                      source_id=src, notes=note, record_status='proposed'))
    return rid


r1 = role('MEC-0140', SSEN, 'operator', '', RP, 'SSEN runs the LMA Interim Payment tenders and pays the suppliers (SRC-0750 PDF p.8).')
cite('mechanism_org_role', r1, '*', RP, 'PDF p.8 (section 2.2.4)', 'SSEN held the two tenders and signed three providers.', conf='high')
r2 = role('MEC-0141', SSEN, 'operator', '', RP, 'SSEN holds and pays the legacy Secure contracts (SRC-0750 PDF p.8-9).')
cite('mechanism_org_role', r2, '*', RP, 'PDF p.8-9', 'SSEN extended its legacy contracts in 2025/26 and reports their dispatch.', conf='high')
r3 = role('MEC-0141', FP, 'dispatch_platform', 'flexible_power', PC, 'Legacy Secure payments are calculated for providers integrated with Flexible Power (SRC-0752 PDF p.2); SSEN also plans a Flexible Power self-declaration module for Legacy-Secure availability (SRC-0015 PDF p.12).')
cite('mechanism_org_role', r3, '*', PC, 'PDF p.2', 'The payment calculations apply where a provider is integrated with the Flexible Power platform.', conf='medium')
cite('mechanism_org_role', r3, '*', ST, 'PDF p.12', 'Self-declaration module in Flexible Power for VAOU-WA and Legacy-Secure.', conf='medium')

# confirmations on existing role rows
for rid in ('MOR-000222', 'MOR-000225', 'MOR-000231', 'MOR-000237'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.14 (section 3.1) and p.26 (Appendix 2)', 'SSEN runs the procurement; March 2026 statement confirms the operator role. No change.')
for rid in ('MOR-000223', 'MOR-000226', 'MOR-000232', 'MOR-000238'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.14-15 and p.26 (Appendix 2)', 'ElectronConnect hosts registration, pre-qualification, contracting and bidding. No change.')
for rid in ('MOR-000224', 'MOR-000227', 'MOR-000233', 'MOR-000239'):
    cite('mechanism_org_role', rid, '*', ST, 'PDF p.14 and p.26 (Appendix 2)', 'Delivery and settlement run on the Flexible Power platform. No change.')
    cite('mechanism_org_role', rid, '*', TM, 'PDF p.32 (Table 1)', 'Table 1 lists Flexible Power as the dispatch mode for SU, VAOU (WA) and SAOU (DA) (OU and VAOU (DA) by email and phone).', conf='medium')

# ------------------------------------------------------------------ write main drafts
def mk(table, rows):
    write(os.path.join(HERE, table + '.csv'), header(table), rows)


def mke(name, keyname, rows, folder=HERE):
    write(os.path.join(folder, name + '_edits.csv'), [keyname, 'field', 'old_value', 'new_value'], rows)


mk('SOURCES', SRCS)
# LK_PARAMETER availability_grace_factor was added by the R-071 apply (2026-12-15), so no LK_PARAMETER draft is written here
write(os.path.join(HERE, 'LK_UNIT.csv'), header('LK_UNIT'), LKU)
write(os.path.join(HERE, 'LK_DSO_PRODUCT_VARIANT.csv'), VARH, LKV)
mk('MECHANISM', MECH)
mk('DESCRIPTION', DESC)
mk('MARKET_INFO', MI_NEW)
mk('TECHNICAL', TE_NEW)
mk('ELIGIBILITY', EL)
mk('PARAMETER_VALUES', PV)
mk('MILESTONE', MS)
mk('MECHANISM_ORG_ROLE', ROLES)
mk('CITATIONS', CITS)
mke('MECHANISM', 'mechanism_id', MECH_EDITS)
mke('SUB_MARKET', 'sub_market_id', SUB_EDITS)
mke('MARKET_INFO', 'mechanism_id', MI_EDITS)
mke('TECHNICAL', 'mechanism_id', TE_EDITS)
print('CIT last', CITS[-1]['citation_id'], 'ELG', _e[0] - 1, 'PAR', _p[0] - 1, 'MOR', _r[0] - 1)

# ------------------------------------------------------------------ optional/
_n[0] = 6900
_p[0] = 780
_e[0] = 585
_r[0] = 780


def opt(name, files, cits):
    d = os.path.join(OPT, name)
    for fn, (hdr, rows) in files.items():
        write(os.path.join(d, fn + '.csv'), hdr, rows)
    write(os.path.join(d, 'CITATIONS.csv'), header('CITATIONS'), cits)


ME = ['mechanism_id', 'field', 'old_value', 'new_value']
SE = ['sub_market_id', 'field', 'old_value', 'new_value']

# 1. OU-2 suspended
c = []
cite('mechanism', 'MEC-0104', 'status', ST, 'PDF p.6 (section 2.1.1) and p.11 (Table 5)',
     'OU is listed for 2026/27 but procured only if post-fault needs are identified; SSEN says it is not currently procuring post-fault services and Table 5 shows no planned OU volume; the 2025/26 OU round contracted 0 MW (SRC-0750 PDF p.6, p.9). `suspended` (not procuring, may resume) is the nearest code; medium-low confidence.', conf='low', store=c)
opt('ou2_suspended', {'MECHANISM_edits': (ME, [('MEC-0104', 'status', 'live', 'suspended'), ('MEC-0104', 'status_as_of', '', TODAY)])}, c)

# 2. direction up
c = []
for m in FAM:
    cite('mechanism', m, 'direction', ST, 'PDF p.27 (Appendix 3, month ahead)',
         'SSEN\'s scheduling example describes a need for generation turn up or demand turn down; this is an example process, not a product direction, and no table gives DTU/GTD. `up` is medium-low confidence.', conf='low', store=c)
opt('direction_up', {'MECHANISM_edits': (ME, [(m, 'direction', 'both', 'up') for m in FAM])}, c)

# 3. day-ahead trial
c = []
cite('sub_market', 'SUB-000060', 'status', ST, 'PDF p.18 (section 4.1)',
     'SSEN describes its day-ahead markets as a pilot with plans to scale and transition to business as usual in 2026/27; the report says the pilot markets are limited (SRC-0750 PDF p.13). `trial` fits, though the 2026/27 plan lists day-ahead rounds each month September to March (medium).', conf='medium', store=c)
opt('day_ahead_trial', {'SUB_MARKET_edits': (SE, [('SUB-000060', 'status', 'live', 'trial')])}, c)

# 4. legacy Dynamic and Restore
c = []
MECH4 = []
DESC4 = []
MI4 = []
EL4 = []
PV4 = []
ROLE4 = []
for mid, name, var, pay, txt in (
        ('MEC-0142', 'SSEN Dynamic (legacy ENA product)', 'legacy_dynamic', 'both',
         'Dynamic is an ENA product defined before the 2024 alignment in which the network operator buys in advance the ability to call on a change in output after a network fault. SSEN\'s 2025/26 report lists it among legacy services extended that year (1.95 MW in the north of Scotland) and shows no Dynamic instructions. It is not in SSEN\'s 2026/27 product list, and SSEN plans to transition legacy non-standard contracts to Operational Utilisation. Under SSEN\'s older payment rules Dynamic pays availability and utilisation.'),
        ('MEC-0143', 'SSEN Restore (legacy ENA product)', 'legacy_restore', 'util',
         'Restore is an ENA product defined before the 2024 alignment in which, after a loss of supply, the provider stays off supply or reconnects with less demand or more generation so that supplies can be restored faster. SSEN\'s 2025/26 report lists it among legacy services extended that year (1.95 MW in the north of Scotland) and shows no Restore instructions. It is not in SSEN\'s 2026/27 product list, and SSEN plans to transition legacy non-standard contracts to Operational Utilisation. Under SSEN\'s older payment rules Restore pays utilisation only.')):
    MECH4.append(dict(mechanism_id=mid, name=name, mechanism_class='dso_flexibility', category='thermal_constraint', jurisdiction='gb', status='live', status_as_of=TODAY,
                      commodity='active_power', direction='', standard_variant=var,
                      notes='Legacy contract extended in 2025/26; direction left blank (not stated). Statement section 2.1.2 plans to transition legacy non-standard contracts to OU.', record_status='proposed'))
    cite('mechanism', mid, '*', RP, 'PDF p.8 (Table 5) and p.9 (Table 6)', '1.95 MW extended in 2025/26 and contracted in SHEPD; no instructions in 2025/26.', store=c)
    cite('mechanism', mid, 'status', ST, 'PDF p.7 (Legacy Services)', 'Legacy non-standard contracts still run and are planned to move to standard OU from 2026/27.', conf='medium', store=c)
    cite('mechanism', mid, 'category', RP, 'PDF p.8-9', 'Constraint type not stated for this legacy product; thermal_constraint follows the other SSEN rows.', support='context', conf='low', store=c)
    DESC4.append(dict(mechanism_id=mid, summary_paragraph=txt, record_status='proposed'))
    cite('description', mid, 'summary_paragraph', RP, 'PDF p.8-9', 'Extended legacy contract volume and instruction volumes.', store=c)
    cite('description', mid, 'summary_paragraph', PC, 'PDF p.3 (section 1.1)', 'Payment structure under the older SSEN rules.', store=c)
    MI4.append(dict(mechanism_id=mid, market_structure='single_buyer', availability_payment='yes' if pay == 'both' else 'no', utilisation_payment='yes',
                    availability_payment_unit='gbp_per_mw_h' if pay == 'both' else '', utilisation_payment_unit='gbp_per_mwh',
                    notes='Legacy contract extended in 2025/26 rather than retendered as a standard service (SRC-0750 PDF p.8). Payment rules: SRC-0752 PDF p.3-4.', record_status='proposed'))
    cite('market_info', mid, 'availability_payment', PC, 'PDF p.3 (section 1.1)', 'Dynamic: availability and utilisation payments; Restore: utilisation only.', store=c)
    cite('market_info', mid, 'utilisation_payment_unit', PC, 'PDF p.4 (section 2.2) and p.7 (section 3.1)', 'Utilisation cost is a price per MWh.', conf='medium', store=c)
    cite('market_info', mid, 'market_structure', ST, 'PDF p.14', 'SSEN contracts and pays providers.', conf='medium', store=c)
    ROLE4.append(dict(role_id='MOR-%06d' % _r[0], mechanism_id=mid, sub_market_id='', org_id=SSEN, role='operator', platform_code='', valid_from='', valid_to='',
                      source_id=RP, notes='SSEN holds the legacy contract (SRC-0750 PDF p.8).', record_status='proposed'))
    cite('mechanism_org_role', 'MOR-%06d' % _r[0], '*', RP, 'PDF p.8', 'SSEN extended the legacy contracts in 2025/26.', store=c)
    _r[0] += 1
    PV4.append(dict(parameter_value_id='PAR-%06d' % _p[0], mechanism_id=mid, parameter='capacity_procured', qualifier='SHEPD (north of Scotland); extended in 2025/26', value='1.95', unit='mw',
                    valid_from='2025-04-01', valid_to='2026-03-31', as_of_date='2026-04-01', value_status='final', source_id=RP,
                    notes='Table 5 (volume extended in 2025/26) and Table 6 (contracted, SHEPD).', record_status='proposed'))
    cite('parameter_values', 'PAR-%06d' % _p[0], 'value', RP, 'PDF p.8 (Table 5) and p.9 (Table 6)', '1.95 MW extended and contracted in SHEPD in 2025/26.', store=c)
    _p[0] += 1
    for ptype in ('generation', 'demand'):
        EL4.append(dict(eligibility_id='ELG-%06d' % _e[0], mechanism_id=mid, participant_type=ptype, participation_role='provider', applies='yes',
                        conditions='Providers with legacy contracts integrated with the Flexible Power platform (SRC-0752 PDF p.2); no difference between generator and demand-reduction sites in payment (PDF p.4).',
                        notes='', record_status='proposed'))
        cite('eligibility', 'ELG-%06d' % _e[0], 'applies', PC, 'PDF p.4', 'Payment treats generator and demand-reduction sites alike.', conf='medium', store=c)
        _e[0] += 1
opt('legacy_dynamic_restore', {'MECHANISM': (header('MECHANISM'), MECH4), 'DESCRIPTION': (header('DESCRIPTION'), DESC4), 'MARKET_INFO': (header('MARKET_INFO'), MI4),
                               'ELIGIBILITY': (header('ELIGIBILITY'), EL4), 'PARAMETER_VALUES': (header('PARAMETER_VALUES'), PV4), 'MECHANISM_ORG_ROLE': (header('MECHANISM_ORG_ROLE'), ROLE4)}, c)

# 5. Emergency Flex
c = []
LKV5 = [dict(code='ssen_emergency_flex', label='Emergency Flex (SSEN, non-standard)',
             definition='SSEN opt-in, last-resort service: at short notice SSEN instructs every opted-in provider in a region to deliver at the same time, on a 15-minute notification, paid at a fixed rate linked to the Interruption Incentive Scheme rather than a bid price; not an FMR-PD product.',
             source_id=TM, external_code='Emergency Flex', product_code='', product_fit='non_standard', payment_structure='not_applicable',
             availability_refinement='not_applicable', max_response_time_min='not_applicable', utilisation_instruction_timing='not_applicable', nearest_product_code='ou')]
MECH5 = [dict(mechanism_id='MEC-0144', name='SSEN Emergency Flex (non-standard)', mechanism_class='dso_flexibility', category='thermal_constraint', jurisdiction='gb',
              status='live', status_as_of=TODAY, commodity='active_power', direction='', standard_variant='ssen_emergency_flex',
              notes='Opt-in service in SSEN\'s July 2026 service terms; direction left blank (not stated).', record_status='proposed')]
cite('mechanism', 'MEC-0144', '*', TM, 'PDF p.31-32 (Table 1) and p.45-46 (section 3.10.2)',
     'Emergency Flex is an opt-in, last-resort service: at short notice SSEN instructs all opted-in providers in the region to deliver at the same time; it is a bespoke fixed-rate Operational Utilisation with a 15-minute notification window.', store=c)
cite('mechanism', 'MEC-0144', 'status', TM, 'PDF p.31-32', 'Listed in Table 1 of the July 2026 service terms; whether it has been used or tendered is not stated, so `live` means "offered in the current terms" (medium).', conf='medium', store=c)
cite('mechanism', 'MEC-0144', 'category', TM, 'PDF p.45', 'Described as a last resort for network emergencies; the constraint type is not stated (thermal_constraint is the database default, low).', support='context', conf='low', store=c)
cite('mechanism', 'MEC-0144', 'standard_variant', TM, 'PDF p.45', 'Bespoke payment of an OU with a 15-minute notification window; new variant code ssen_emergency_flex.', store=c)
DESC5 = [dict(mechanism_id='MEC-0144', summary_paragraph=(
    'Emergency Flex is an opt-in, last-resort service in SSEN Distribution\'s July 2026 service terms. Providers opt in when they accept the terms of the overarching agreement, with no tender; at short notice SSEN may instruct all opted-in providers in a region to deliver the service at the same time, on a 15-minute notification. '
    'It is described as a bespoke Operational Utilisation paid at a fixed rate equal to the Interruption Incentive Scheme payment for the solutions delivered by domestic metering points and sites not owned by the provider, derived by applying 12.5 percent to the weekly customer interruption costs. '
    'The terms do not say whether it has been used.'), record_status='proposed')]
cite('description', 'MEC-0144', 'summary_paragraph', TM, 'PDF p.32 (Table 1) and p.45-46 (section 3.10.2)', 'Opt-in, 15-minute notification, fixed rate linked to IIS, 12.5 percent of weekly customer interruption costs.', store=c)
MI5 = [dict(mechanism_id='MEC-0144', market_structure='single_buyer', pricing_rule='fixed_price', availability_payment='no', utilisation_payment='yes',
            notes='No tender: providers opt in by the deadline for accepting the overarching agreement terms; payment is set by SSEN, equal to the IIS payment for domestic-MPAN and non-provider-owned sites, derived by applying 12.5 percent to the weekly customer interruption costs; instruction by email or phone (SRC-0751 PDF p.32, p.45-46). The payment unit is not stated, so utilisation_payment_unit is blank.',
            record_status='proposed')]
cite('market_info', 'MEC-0144', 'pricing_rule', TM, 'PDF p.32 (Table 1, Tariffs: "Utilisation (Fixed Rate)") and p.45-46', 'Fixed-rate payment set by SSEN.', store=c)
cite('market_info', 'MEC-0144', 'utilisation_payment', TM, 'PDF p.32', 'Tariff is utilisation at a fixed rate; no availability payment.', store=c)
cite('market_info', 'MEC-0144', 'market_structure', TM, 'PDF p.45', 'SSEN instructs opted-in providers; it is the only buyer.', conf='medium', store=c)
cite('market_info', 'MEC-0144', 'notes', TM, 'PDF p.45-46', 'Opt-in route, payment basis, instruction mode.', store=c)
TE5 = [dict(mechanism_id='MEC-0144', max_time_to_full_delivery_s='900', dispatcher='operator', dispatch_method='operator_instruction',
            notes='Utilisation instruction notification period is 15 minutes, by email and phone (SRC-0751 PDF p.32); the 900 seconds follows the 15-minute notification and the terms\' description of a 15-minute Operational Utilisation.', record_status='proposed')]
cite('technical', 'MEC-0144', 'max_time_to_full_delivery_s', TM, 'PDF p.32 (Table 1) and p.45', '15-minute utilisation instruction notification; the terms call it an OU with a 15-minute notification window (medium: notice is not strictly a response time).', conf='medium', store=c)
cite('technical', 'MEC-0144', 'dispatcher', TM, 'PDF p.32 and p.53', 'SSEN instructs all opted-in providers; email and phone.', store=c)
cite('technical', 'MEC-0144', 'dispatch_method', TM, 'PDF p.32 and p.53', 'Instruction by email and phone.', store=c)
ROLE5 = [dict(role_id='MOR-%06d' % _r[0], mechanism_id='MEC-0144', sub_market_id='', org_id=SSEN, role='operator', platform_code='', valid_from='', valid_to='',
              source_id=TM, notes='SSEN is the Company under the service terms.', record_status='proposed')]
cite('mechanism_org_role', 'MOR-%06d' % _r[0], '*', TM, 'PDF p.45', 'SSEN instructs and pays the service.', store=c)
_r[0] += 1
PV5 = [dict(parameter_value_id='PAR-%06d' % _p[0], mechanism_id='MEC-0144', parameter='rate',
            qualifier='share of the weekly customer interruption cost used to set the weekly Emergency Flex payment for domestic-MPAN and non-provider-owned sites', value='12.5', unit='percent',
            as_of_date='2026-07-01', value_status='final', source_id=TM,
            notes='Payment is equivalent to the Interruption Incentive Scheme payment, derived by applying 12.5 percent to weekly customer interruption costs (service terms version labelled July 2026).', record_status='proposed')]
cite('parameter_values', 'PAR-%06d' % _p[0], 'value', TM, 'PDF p.45-46 (section 3.10.2)', '12.5 percent applied to weekly customer interruption costs.', store=c)
_p[0] += 1
opt('emergency_flex', {'LK_DSO_PRODUCT_VARIANT': (VARH, LKV5), 'MECHANISM': (header('MECHANISM'), MECH5), 'DESCRIPTION': (header('DESCRIPTION'), DESC5),
                       'MARKET_INFO': (header('MARKET_INFO'), MI5), 'TECHNICAL': (header('TECHNICAL'), TE5),
                       'MECHANISM_ORG_ROLE': (header('MECHANISM_ORG_ROLE'), ROLE5), 'PARAMETER_VALUES': (header('PARAMETER_VALUES'), PV5)}, c)
print('opt CIT last', _n[0] - 1)
