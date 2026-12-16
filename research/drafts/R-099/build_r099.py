"""Build the R-099 drafts (re-check the unconfirmed statuses; R-006 remainder; core-field citations).

Writes drafts to research/drafts/R-099/ (apply_research.py format) and alternatives to research/drafts/R-099/optional/<option>/.
Reads CSV/ only for old values; never writes to CSV/.
Run:  python -I research/drafts/R-099/build_r099.py
"""
import csv
import os
import shutil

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


MECH = {r['mechanism_id']: r for r in read('MECHANISM')}
DESC = {r['mechanism_id']: r['summary_paragraph'] for r in read('DESCRIPTION')}
MIL = {r['milestone_id']: r for r in read('MILESTONE')}
REL = {r['relationship_id']: r for r in read('MECHANISM_RELATIONSHIP')}

# ---------------------------------------------------------------- SOURCES
NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in '
              'site content; copies for own use only. Facts and links only; text paraphrased.')
NOREUSE = 'No reuse statement read. Facts and links only; text paraphrased.'
OGL = 'Open Government Licence v3.0 (cover page). Facts may be reused with attribution.'
S = []


def src(sid, title, pub, url, doc_type, ver, notes, terms, stype='primary'):
    S.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type=stype, doc_type=doc_type,
                  version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=terms))


src('SRC-1000', 'NESO Technology Stakeholder Focus Group, 14 May 2026 (slides)', 'ORG-0001',
    'https://www.neso.energy/document/381836/download', 'other', '2026-05-14 (meeting date; file created 15 May 2026)',
    'PDF p.5 "ASDP Migration & Decommissioning (Non-BM Services Only)": OFR and STOR retired and replaced by Quick Reserve and '
    'Slow Reserve; Dynamic Response and MW Dispatch migrated from the Ancillary Services Dispatch Platform to the Open Balancing '
    'Platform; each of the four OBP services is labelled "Service Live". Slide read as an image and as text.', NESO_TERMS)
src('SRC-1001', 'NESO Markets, Balancing and Dispatch: A Summer System Update, Q&A document (November 2026)', 'ORG-0001',
    'https://www.neso.energy/document/389511/download', 'other', '2026-11 (cover date "November 2026"; file created 2 November 2026)',
    'PDF p.3 (DFS and LCM section): NESO has transitioned LCM activity into DFS rather than develop LCM as a standalone service; '
    '"LCM has been merged into DFS from 7 October 26 to create a single coherent route to market" accessing margin and constraint '
    'actions. Answers to questions raised at the summer event. The LCM web page (SRC-0036) still uses the future tense.', NESO_TERMS)
src('SRC-1002', 'Preparing for upcoming changes in the N2EX Market (Nord Pool support article)', 'ORG-0011',
    'https://support.nordpoolgroup.com/support/solutions/articles/8000130426-preparing-for-upcoming-changes-in-the-n2ex-market',
    'webpage', '2026-10-23 (last updated; modified 26 October 2026)',
    'At a glance and implementation timeline: N2EX day-ahead market time unit changes on 6 April 2027 (delivery 7 April; 30-minute '
    'products added in GB) and N2EX Intraday Auctions N2EX IDA1 and IDA2 from 20 April 2027 (delivery 21 April); "the existing GB '
    'Half-Hourly Intraday Auction (GB HHA)" is replaced by N2EX IDA1 (gate closure 15:30 CET D-1, delivery 00:00-24:00 CET); the '
    'GB HHA code GB_HH_1 and CASS market code NPGBHHA are kept only for historical data. The article does not mention the GB '
    'continuous market.', 'Page carries Nord Pool copyright; no reuse statement found. Facts and links only; text paraphrased.')
src('SRC-1003', 'Nord Pool Market Monthly Report, June 2026', 'ORG-0011',
    'https://www.nordpoolgroup.com/49fce6/globalassets/trading-and-services/nord-pool-market-monthly-report-june-2026.pdf',
    'other', '2026-07-09 (file created)',
    'PDF p.2-4: day-ahead volume 74.7 TWh with GB 24 percent; intraday continuous 19.4 TWh with the distribution shown as '
    'Continental 80 percent, Nordics 18 percent, Baltics 2 percent (no GB share); intraday auctions 1.3 TWh with GB 44 percent. '
    'Monthly report with headline volumes only (no GB-specific product text).',
    'Page footer carries Nord Pool copyright; no reuse statement found. Facts and links only; no volume series copied (D15).')
src('SRC-1004', 'EEX Press Release: EEX Group Monthly Volumes, September 2026', 'ORG-0012',
    'https://www.eex.com/en/newsroom/detail?tx_news_pi1%5Baction%5D=detail&tx_news_pi1%5Bcontroller%5D=News&tx_news_pi1%5Bnews%5D=15685&cHash=174cd5b4f5d4afa086a1f395c4e2778e',
    'webpage', '2026-10-07 (page date)',
    'Highlights list: in September EEX launched its Renewable Energy Futures (TBx power, hourly and weekend block futures) and '
    'trading started in the first week with 1.8 GWh traded in September. The text does not name the GB TB2 contract separately.',
    NOREUSE)
src('SRC-1005', 'EEX Renewable Energy Hedging webinar slides, 17 September 2026 (TBx futures)', 'ORG-0012',
    'https://www.eex.com/fileadmin/EEX/Markets/Power_Derivates_Market/Power_Renewables/20260917_EEX_-_TBx_Webinar.pdf',
    'other', '2026-09-17 (agenda date; file created 21 September 2026)',
    'PDF p.7 table "TBx Futures: Products, Markets, Maturities": column "Live 21 September 2026" with GB TB2 on the 2-hour, '
    'two 60-minute MTU basis against the EPEX GB 60-minute day-ahead auction, maturities current plus 9 months, 11 quarters, 6 years.',
    NOREUSE)
src('SRC-1006', 'ICE Futures Europe Circular 26/138: Correction Circular, Introduction of JKM LNG Options, LNG Freight Balmo '
    'Futures and UK Base Electricity Options Contracts', 'ORG-0013', 'https://www.ice.com/publicdocs/circulars/26138.pdf',
    'other', '2026-09-03',
    'Corrects Circular 26/136 (28 August 2026): ICE Futures Europe intends to admit the contracts to trading, first trading date '
    'Monday 28 September 2026. Contract table includes UBL (UK Base Electricity Options) and UBS (UK Base Electricity 1xSeason '
    'Options), market type UK Electricity. Specifications are in Circulars 26/012 and 26/013 (not read).', NOREUSE)
src('SRC-1007', 'ICE news release: ICE Launches New JKM LNG (Platts) Options, LNG Balmo Freight Futures and U.K. Electricity '
    'Options', 'ORG-0013',
    'https://s2.q4cdn.com/154085107/files/doc_news/ICE-Launches-New-JKM-LNG-Platts-Options-LNG-Balmo-Freight-Futures-and-U-K--Electricity-Options-in-an-Expansion-of-Global-Natural-Gas--V2PVG.pdf',
    'other', '2026-09-29',
    'Press release (London, Amsterdam and New York, Business Wire): ICE "today announced the launch of" JKM LNG options, LNG '
    'Balmo freight futures and U.K. base electricity options; "introduces new U.K. base electricity options". Names '
    'U.K. base electricity options generically; the 1xSeason option is named only in the circulars.', NOREUSE)
src('SRC-1008', 'ICE Clear Europe Circular C26/058: Introduction of Clearing for additional ICE Futures Europe and ICE Futures US '
    'Energy Division Contracts', 'ORG-0075', 'https://www.ice.com/publicdocs/clear_europe/circulars/C26058.pdf',
    'other', '2026-09-03',
    'Clearing members are told the listed contracts, including UBL UK Base Electricity Options and UBS UK Base Electricity '
    '1xSeason Options, will be available for trading and clearing on Monday 28 September 2026.', NOREUSE)
src('SRC-1009', 'Statutory Security of Supply Report 2026 (HC 785)', 'ORG-0007',
    'https://assets.publishing.service.gov.uk/media/6b181b6d8f1d95dc3c1041b8/SSSR_2026.pdf', 'other',
    '2026-12 (ordered to be printed 9 December 2026)',
    'PDF p.31 (printed p.24, "Liquidity in the GB wholesale power market"): Ofgem monitoring shows total traded volumes '
    '(exchange and over the counter) of nearly 290 TWh in January to March 2026 and 212 TWh in April to June 2026; footnote 48 '
    'defines over-the-counter trading as directly between counterparties, unlike exchange trading. No split into OTC physical '
    'and OTC financial.', OGL)
src('SRC-1010', 'Northern Powergrid Distribution Flexibility Services Procurement Report 2025-26 (May 2026)', 'ORG-0016',
    'https://www.ofgem.gov.uk/transparency-document/electricity-distribution-standard-licence-condition-31e-flexibility-procurement-reports-and-supporting-data-2025-2026',
    'other', '2026-05',
    'Read from the Ofgem SLC31E procurement reports 2025 to 2026 ZIP (https://www.ofgem.gov.uk/sites/default/files/2026-06/'
    'Procurement-reports-2025-2026.zip, file "Distribution Flexibility Services Procurement Report 2025-26.pdf", 28 pages; '
    'Ofgem page published 22 June 2026). PDF p.6: NPg will procure Flex Advance on a business-as-usual basis in 2026/27. PDF p.9: '
    'Flex Advance launched at the February 2026 Flexibility Strategy webinar; 80 percent paid up front, 20 percent at '
    'utilisation, with clawback; NPg "sought and have obtained a derogation" for the settlement arrangements. Does not report a '
    'Flex Advance tender result.', NOREUSE)
src('SRC-1011', 'Distribution Flexibility Service Procurement Report for SP Distribution PLC and SP Manweb PLC (May 2026)',
    'ORG-0017', 'https://www.spenergynetworks.co.uk/userfiles/file/SPEN_2026_C31E_Procurement_Report.pdf', 'other', '2026-05',
    'The SPEN URL returns HTTP 403 to automated clients; read from the Ofgem SLC31E procurement reports 2025 to 2026 ZIP '
    '(file "SPEN 2026 C31E Procurement Report May 26 Submitted.pdf", 20 pages). PDF p.7: in 2025/26 the "Operational Utilisation '
    '& Variable Availability" category for the 33 kV product had a 53 MW peak requirement, tendered and contracted in full, with '
    '28 MWh dispatched. The category is a combined product, not plain OU.', NOREUSE)

# ---------------------------------------------------------------- CITATIONS
C = []
n = [9000]


def cit(table, key, field, sid, loc, support, conf, note):
    C.append(dict(citation_id='CIT-%06d' % n[0], table_name=table, record_key=key, field_name=field, source_id=sid,
                  locator=loc, support=support, confidence=conf, quote_or_note=note))
    n[0] += 1


def mech(key, field, sid, loc, support, conf, note):
    cit('mechanism', key, field, sid, loc, support, conf, note)


# --- MEC-0018 Megawatt Dispatch (status blank -> live)
mech('MEC-0018', 'status', 'SRC-1000', 'PDF p.5 (ASDP migration slide)', 'supports', 'high',
     'NESO slide of 14 May 2026 shows MW Dispatch migrated from the Ancillary Services Dispatch Platform to the Open Balancing '
     'Platform and labelled "Service Live" (the same slide marks Quick Reserve, Dynamic Response and Slow Reserve live).')
mech('MEC-0018', 'status_as_of', 'SRC-1000', 'PDF p.5', 'supports', 'medium',
     'Date the source was read (2026-12-16); the slide is dated 14 May 2026, and no later source was found that changes it.')
cit('description', 'MEC-0018', 'summary_paragraph', 'SRC-1000', 'PDF p.5', 'supports', 'high',
    'MW Dispatch is shown as a live service on NESO\'s Open Balancing Platform after migration from the Ancillary Services Dispatch Platform.')
cit('description', 'MEC-0018', 'summary_paragraph', 'SRC-0150', 'Page text (RDPs with NGED and UKPN)', 'supports', 'high',
    'Regional development programmes with NGED and UKPN; alternative route for DER alongside the Balancing Mechanism.')

# --- MEC-0019 LCM (live -> closed)
mech('MEC-0019', 'status', 'SRC-1001', 'PDF p.3 (DFS and LCM section, two answers)', 'supports', 'high',
     'NESO\'s November 2026 Q&A says LCM activity has been transitioned into DFS and "LCM has been merged into DFS from 7 October 26": '
     'the standalone service is no longer being run or developed.')
mech('MEC-0019', 'status_as_of', 'SRC-1001', 'PDF p.3', 'supports', 'medium',
     'Date the source was read (2026-12-16); the document is dated November 2026.')
mech('MEC-0019', 'status', 'SRC-0036', 'Whole page, re-read 2026-12-16', 'context', 'low',
     'The LCM page itself still says "from 7 October 2026 DFS will replace the LCM" in the future tense and has not been updated; '
     'the Q&A (SRC-1001) is the later statement of what happened.')
cit('description', 'MEC-0019', 'summary_paragraph', 'SRC-1001', 'PDF p.3', 'supports', 'high',
    'LCM merged into DFS from 7 October 2026; DFS now offers zonal procurement and bidirectional flexibility.')
cit('milestone', 'MIL-000007', 'date_status', 'SRC-1001', 'PDF p.3', 'supports', 'high',
    'A post-date NESO document reports the merger as done from 7 October 2026, so the closed milestone is now actual.')
cit('milestone', 'MIL-000007', 'source_id', 'SRC-1001', 'PDF p.3', 'supports', 'high',
    'Source changed from the future-tense DFS page (SRC-0160) to the November 2026 NESO Q&A.')
cit('mechanism_relationship', 'REL-0043', 'notes', 'SRC-1001', 'PDF p.3', 'supports', 'high',
    'Confirms DFS now accesses both margin and constraint actions; LCM merged into it from 7 October 2026.')

# --- MEC-0033 / 0034 OTC
for k, nm, term in (('MEC-0033', 'name', 'OTC Physical'), ('MEC-0034', 'name', 'OTC Financial')):
    mech(k, nm, 'SRC-0041', 'PDF p.11 (para 2.13)', 'supports', 'medium',
         'Ofgem\'s power market liquidity call for input distinguishes "%s" trades; the row name is a descriptive form of that term.' % term)
    mech(k, 'mechanism_class', 'SRC-1009', 'PDF p.31, footnote 48', 'supports', 'high',
         'Over-the-counter trading is defined as taking place directly between counterparties, unlike exchange trading where the '
         'exchange is counterparty to every trade: bilateral trading, class otc_bilateral.')
    mech(k, 'category', 'SRC-0041', 'PDF p.4 (para 1, liquidity of GB power market)', 'supports', 'medium',
         'The paper measures liquidity of electricity trading (energy) across OTC and exchange venues; category energy is the '
         'database grouping.')
    mech(k, 'jurisdiction', 'SRC-0041', 'PDF p.4 (title and scope: GB power market)', 'supports', 'medium',
         'The call for input is about the GB power market, with OTC volumes taken from GB power trading data.')
mech('MEC-0033', 'commodity', 'SRC-0041', 'PDF p.11 (para 2.13)', 'supports', 'medium',
     'OTC Physical trades are those with physical delivery of the commodity, here electricity (active power).')
mech('MEC-0033', 'status', 'SRC-1009', 'PDF p.31 (Ofgem monitoring bullets)', 'supports', 'medium',
     'Ofgem\'s most recent monitoring counts total traded volumes "exchange and over the counter" for January to June 2026 (nearly 290 TWh '
     'then 212 TWh): OTC trading is still part of the GB power market. The report does not split OTC physical from financial, and '
     'Ofgem\'s OTC data covers physical trades (SRC-0041 p.11), so the support for the physical row is medium.')
mech('MEC-0033', 'status_as_of', 'SRC-1009', 'PDF p.31', 'supports', 'medium',
     'Date the source was read (2026-12-16); the report is dated December 2026 and covers volumes to June 2026.')
mech('MEC-0034', 'direction', 'SRC-0041', 'PDF p.11 (para 2.13-2.14)', 'supports', 'medium',
     'OTC Financial trades do not lead to physical delivery and act as a hedge against spot prices, so no delivery direction: '
     'not_applicable.')
mech('MEC-0034', 'status', 'SRC-0041', 'PDF p.11 (para 2.14)', 'context', 'low',
     'December 2023: OTC Financial trading had been negligible next to OTC Physical but had grown considerably in recent years. A '
     '2023 statement; no 2026 source separates OTC financial trading, so `live` is left as it is and no status_as_of is set.')
mech('MEC-0034', 'status', 'SRC-1009', 'PDF p.31', 'context', 'low',
     'December 2026 report counts OTC volumes together with exchange volumes and does not say whether any are financial.')

# --- MEC-0035 / 0037 ICE options
for k, sid, code, nm in (('MEC-0035', 'SRC-0850', 'UBS', 'UK Base Electricity 1xSeason Options'),
                         ('MEC-0037', 'SRC-0226', 'UBL', 'UK Base Electricity Options')):
    mech(k, 'category', sid, 'Product page breadcrumb "Energy > Electricity" (read 2026-12-16)', 'supports', 'medium',
         'ICE files the %s under Energy > Electricity; category energy is the database grouping.' % nm)
    mech(k, 'jurisdiction', sid, 'Product page ("Trading hub: UK Grid"); specification (non-UK business day rule)', 'supports', 'medium',
         'ICE gives the hub as UK Grid and tests business days against UK holidays; the underlying future is delivered in Great Britain '
         '(GB delivery notifications in the UBL specification, SRC-0010), so jurisdiction gb.')
    mech(k, 'status', 'SRC-1006', 'Contract table, row %s' % code, 'supports', 'high',
         'ICE Futures Europe circular of 3 September 2026 sets the first trading date of %s at 28 September 2026.' % nm)
    mech(k, 'status', 'SRC-1008', 'Table of ICE Futures Europe contracts, code %s' % code, 'supports', 'medium',
         'ICE Clear Europe circular of the same date: the contract will be available for trading and clearing from 28 September 2026 '
         '(a schedule, so medium).')
    mech(k, 'status', 'SRC-1007', 'Paragraphs 2-3', 'supports' if k == 'MEC-0037' else 'context',
         'high' if k == 'MEC-0037' else 'medium',
         'ICE\'s release of 29 September 2026 announces the launch of "U.K. base electricity options"%s.'
         % ('' if k == 'MEC-0037' else '; it does not name the 1xSeason option, which the circulars list with the same date'))
    mech(k, 'status_as_of', sid, 'Product page and specification, read 2026-12-16 (specification dated 16 December 2026)',
         'supports', 'medium',
         'Date the source was read (2026-12-16): the ICE specification PDF is generated with that date and still lists the contract.')
    cit('description', k, 'summary_paragraph', 'SRC-1006', 'Contract table, row %s' % code, 'supports', 'high',
        'The options were first admitted to trading on 28 September 2026.')
for k, code in (('MEC-0035', 'UBS'), ('MEC-0037', 'UBL')):
    pass

# --- MEC-0054 EEX GB TB2
mech('MEC-0054', 'status', 'SRC-1004', 'Highlights list (TBx launch)', 'supports', 'medium',
     'EEX\'s September 2026 volume release says the TBx power futures were launched in September and trading began in the first '
     'week (1.8 GWh in September); it does not name GB TB2 separately.')
mech('MEC-0054', 'status', 'SRC-1005', 'PDF p.7 (table, "Live 21 September 2026")', 'supports', 'medium',
     'EEX\'s webinar table shows GB TB2 as one of the TBx contracts live from 21 September 2026.')
cit('description', 'MEC-0054', 'summary_paragraph', 'SRC-1004', 'Highlights list', 'supports', 'medium',
    'TBx futures launched in September 2026 and trading started in the first week.')
cit('milestone', 'MIL-000036', 'date_status', 'SRC-1004', 'Highlights list', 'supports', 'medium',
    'EEX reports the launch of the TBx suite in September 2026 with trading in the first week; GB TB2 is in the suite (SRC-1005 p.7, SRC-0228 p.9).')
cit('milestone', 'MIL-000036', 'date_status', 'SRC-1005', 'PDF p.7', 'supports', 'medium',
    'GB TB2 listed as live from 21 September 2026 in a deck dated 17 September (file created 21 September).')
cit('milestone', 'MIL-000036', 'source_id', 'SRC-1004', 'Highlights list', 'supports', 'medium',
    'Source moved from the pre-launch customer notice (SRC-0216, now context) to the post-launch volume release.')

# --- MEC-0063 GB Half Hour Auction
mech('MEC-0063', 'status', 'SRC-1002', 'At a glance; implementation timeline; Member preparation', 'supports', 'high',
     'Nord Pool (23 October 2026) refers to "the existing GB Half-Hourly Intraday Auction (GB HHA)", to be replaced by N2EX IDA1 on '
     '20 April 2027 (delivery 21 April): running now, with a planned replacement.')
mech('MEC-0063', 'status', 'SRC-1003', 'PDF p.4 (Intraday Auctions, distribution)', 'context', 'medium',
     'June 2026 intraday auction volume of 1.3 TWh shows GB with a 44 percent share; the report does not name the GB product.')
mech('MEC-0063', 'status_as_of', 'SRC-1002', 'Article read 2026-12-16', 'supports', 'high',
     'Date the source was read (2026-12-16); article last updated 23 October 2026.')
mech('MEC-0063', 'name', 'SRC-1002', 'At a glance', 'context', 'medium',
     'Nord Pool\'s 2026 article calls it the "GB Half-Hourly Intraday Auction (GB HHA)"; the 2024 Day-ahead Regulations (SRC-0220) put it '
     'in the day-ahead rulebook. The row name stays GB Half Hour Auction (the support article title).')
cit('description', 'MEC-0063', 'summary_paragraph', 'SRC-1002', 'Implementation timeline', 'supports', 'high',
    'Replacement by N2EX IDA1 from 20 April 2027; GB HHA codes kept only for history.')
cit('milestone', 'MIL-000360', '*', 'SRC-1002', 'Implementation timeline; Member preparation', 'supports', 'medium',
    'N2EX Intraday Auctions go live on 20 April 2027 (delivery 21 April) and "one of which will replace the existing GB Half-Hourly '
    'Intraday Auction"; HHA is discontinued with it. The last HHA auction date is not stated, so the go-live date is used and the milestone is planned.')

# --- MEC-0066 Nord Pool GB continuous (unconfirmed)
mech('MEC-0066', 'status', 'SRC-1003', 'PDF p.3 (Intraday Continuous distribution)', 'context', 'low',
     'June 2026 intraday continuous volume (19.4 TWh) is split Continental 80 percent, Nordics 18 percent, Baltics 2 percent: no GB '
     'share is shown. This does not show the GB market closed (GB could be inside a region), so `live` is left, no status_as_of set.')
mech('MEC-0066', 'status', 'SRC-1002', 'Whole article', 'context', 'low',
     'Nord Pool\'s October 2026 article on GB changes covers the N2EX day-ahead and intraday auctions only and never mentions a GB continuous market.')

# --- MEC-0069 NGED Restore (no status evidence; core fields)
mech('MEC-0069', 'name', 'SRC-0043', 'PDF p.6 (Table 1, product column)', 'supports', 'medium',
     'NGED lists Restore in its product table, in a group it calls legacy ENA products (PDF p.5); the row name adds the owner and "legacy".')
mech('MEC-0069', 'mechanism_class', 'SRC-0043', 'PDF p.5-6 (section 2.1)', 'supports', 'high',
     'A distribution flexibility product reported by a DNO under Standard Licence Condition 31E: dso_flexibility.')
mech('MEC-0069', 'jurisdiction', 'SRC-0043', 'PDF p.6 (licence-area rows of the zone table)', 'supports', 'high',
     'Reported by NGED for its Great Britain licence areas (East and West Midlands, South West, South Wales).')
mech('MEC-0069', 'commodity', 'SRC-0043', 'PDF p.6 (Table 1 headings, MW)', 'supports', 'medium',
     'Capacities reported in MW, the active power basis of the table.')
mech('MEC-0069', 'category', 'SRC-0043', 'PDF p.5-6', 'context', 'low',
     'Restore is a post-fault restoration product in the ENA definition (SRC-0029 p.9), so `thermal_constraint` is a project-wide DSO '
     'default rather than something this source states (proposal question).')
mech('MEC-0069', 'status', 'SRC-0043', 'PDF p.6 (Table 1), re-read in the Ofgem-hosted copy 2026-12-16', 'context', 'low',
     'Every Restore column in Table 1 (prior-year contracts, forecast, tendered, contracted, unmet) is blank, and the 2026/27 '
     'statement does not list the product: no source shows Restore in use, so `live` is not confirmed and status_as_of stays blank.')

# --- MEC-0080 NPg FlexAdvance (live, supported)
mech('MEC-0080', 'name', 'SRC-1010', 'PDF p.9 (Introducing our new product: Flex Advance)', 'supports', 'medium',
     'NPg\'s own report names the product "Flex Advance"; the row adds the owner and "(non-standard)" to separate it from the standard variants.')
mech('MEC-0080', 'mechanism_class', 'SRC-1010', 'PDF p.2-6 (executive summary, section 2)', 'supports', 'high',
     'A flexibility service procured by a DNO and reported under SLC31E: dso_flexibility.')
mech('MEC-0080', 'category', 'SRC-0012', 'PDF p.8-9 (HV reinforcement optimisation, FlexAdvance sub-markets)', 'supports', 'medium',
     'FlexAdvance is tendered to defer HV reinforcement of constrained substations (demand turn down or generation turn up): network '
     'constraint management, thermal_constraint in the database grouping.')
mech('MEC-0080', 'jurisdiction', 'SRC-0012', 'PDF p.1-3 (licence areas Northeast and Yorkshire)', 'supports', 'high',
     'Procured by Northern Powergrid in its Great Britain licence areas.')
mech('MEC-0080', 'commodity', 'SRC-0012', 'PDF p.9 (Figure 1) and p.29 (MW requirements)', 'supports', 'medium',
     'Requirements and bids are in MW of demand turn down or generation turn up.')
mech('MEC-0080', 'status', 'SRC-1010', 'PDF p.6 and p.9', 'supports', 'medium',
     'NPg launched Flex Advance in February 2026, says it "sought and have obtained a derogation" for its settlement arrangements (the '
     'condition stated in the April 2026 statement) and will procure it on a business-as-usual basis in 2026/27. The report gives no '
     'Flex Advance tender result, so the planned July 2026 tender (MIL-000161) is not confirmed.')
mech('MEC-0080', 'status_as_of', 'SRC-1010', 'PDF p.6 and p.9', 'supports', 'medium',
     'Date the source was read (2026-12-16); the report is dated May 2026, so the status is as at that date.')
cit('description', 'MEC-0080', 'summary_paragraph', 'SRC-1010', 'PDF p.9', 'supports', 'high',
    'NPg reports that the derogation for the settlement arrangements has been obtained.')

# --- MEC-0089 SPEN OU-15
mech('MEC-0089', 'name', 'SRC-0013', 'PDF p.8 (product definitions) and p.7 (product table)', 'supports', 'medium',
     'SPEN defines the Operational Utilisation product; the "15 min (OU-15)" part of the row name is the ENA/FMR variant label used by '
     'the database (the statement gives no 15-minute response time, R-070).')
mech('MEC-0089', 'mechanism_class', 'SRC-0013', 'PDF p.1-8', 'supports', 'high',
     'A flexibility product in a DNO\'s SLC31E procurement statement: dso_flexibility.')
mech('MEC-0089', 'jurisdiction', 'SRC-0013', 'PDF p.2-3 (SP Distribution and SP Manweb licence areas)', 'supports', 'high',
     'Procured by SP Energy Networks for its Great Britain licence areas (southern and central Scotland; North Wales, Merseyside, Cheshire and North Shropshire).')
mech('MEC-0089', 'category', 'SRC-0013', 'PDF p.8 (Operational Utilisation definition)', 'supports', 'medium',
     'OU is used to keep the distribution network secure where regulatory funding does not allow availability payments: network '
     'constraint management, thermal_constraint in the database grouping.')
mech('MEC-0089', 'commodity', 'SRC-0013', 'PDF p.7-8 (MW requirements)', 'supports', 'medium',
     'Requirements and capacities are in MW.')
mech('MEC-0089', 'direction', 'SRC-0013', 'PDF p.8', 'context', 'low',
     'No SPEN source read gives a direction for Operational Utilisation; `both` is unsourced and left as it is.')
mech('MEC-0089', 'status', 'SRC-1011', 'PDF p.7 (2025/26 table and commentary)', 'context', 'medium',
     'SPEN procured and dispatched an "Operational Utilisation & Variable Availability" product at 33 kV in 2025/26 (53 MW, 28 MWh). '
     'This is the combined product, not plain 15-minute OU, and the 2026/27 statement (SRC-0013) lists only Scheduled Utilisation and '
     'OU plus Scheduled Availability, so `live` is not confirmed for this row and status_as_of stays blank.')

# --- MEC-0104 SSEN OU-2
mech('MEC-0104', 'name', 'SRC-0015', 'PDF p.6 (section 2.1.1: "Operational Utilisation (OU) - 2 mins")', 'supports', 'high',
     'SSEN lists OU with a 2-minute response in its 2026/27 product list; the row name is the ENA OU-2 variant label.')
mech('MEC-0104', 'mechanism_class', 'SRC-0015', 'PDF p.6', 'supports', 'high',
     'A flexibility product in a DNO\'s SLC31E procurement statement: dso_flexibility.')
mech('MEC-0104', 'jurisdiction', 'SRC-0015', 'PDF p.4 (SHEPD and SEPD licence areas)', 'supports', 'high',
     'Procured by SSEN Distribution for its Great Britain licence areas (north of Scotland; central southern England).')
mech('MEC-0104', 'category', 'SRC-0015', 'PDF p.6-7 (post-fault and constraint requirements)', 'supports', 'medium',
     'OU is procured where a network requirement for fast response is identified; network constraint management in the database grouping.')
mech('MEC-0104', 'commodity', 'SRC-0015', 'PDF p.6 and p.11 (MW requirements)', 'supports', 'medium',
     'Requirements and capacities are in MW.')
mech('MEC-0104', 'direction', 'SRC-0015', 'PDF p.6', 'context', 'low',
     'The statement gives no direction for OU; `both` is unsourced and left as it is (R-072 Q3).')
mech('MEC-0104', 'status', 'SRC-0750', 'PDF p.6 (Table 2), p.9 (Table 6)', 'context', 'medium',
     'Re-read: SSEN requested OU in September 2025 and contracted 0 MW in both licence areas; the 2026/27 statement lists OU but not '
     'currently procuring post-fault services, so no source shows a contract or a tender and status_as_of stays blank.')

# --- new milestones
MH = header('MILESTONE')
M = []


def mil(mid, mec, mtype, date, prec, dstat, sid, note):
    M.append(dict(milestone_id=mid, mechanism_id=mec, sub_market_id='', milestone_type=mtype, milestone_date=date,
                  date_precision=prec, date_status=dstat, source_id=sid, notes=note, record_status='proposed',
                  last_verified_date='', last_verified_by=''))


mil('MIL-000360', 'MEC-0063', 'closed', '2027-04-20', 'day', 'planned', 'SRC-1002',
    'Nord Pool will replace the existing GB Half-Hourly Intraday Auction with N2EX IDA1, going live on 20 April 2027 (delivery 21 April '
    '2027); the HHA codes are then kept only for historical data. The last HHA auction date is not stated: the replacement go-live date is '
    'stored, as planned.')
mil('MIL-000361', 'MEC-0035', 'launched', '2026-09-28', 'day', 'actual', 'SRC-1006',
    'First trading date of the UK Base Electricity 1xSeason Options (UBS) on ICE Futures Europe, after an earlier delay (Circular 26/034, '
    'not read; Circular 26/136 of 28 August 2026 gave the revised date, 26/138 corrected the table). ICE\'s release of 29 September 2026 '
    'announces the launch of UK base electricity options without naming the season option.')
mil('MIL-000362', 'MEC-0037', 'launched', '2026-09-28', 'day', 'actual', 'SRC-1006',
    'First trading date of the UK Base Electricity Options (UBL) on ICE Futures Europe, after an earlier delay; ICE announced the launch '
    'of UK base electricity options on 29 September 2026 (SRC-1007).')
cit('milestone', 'MIL-000361', '*', 'SRC-1006', 'Contract table row UBS', 'supports', 'high',
    'First trading date 28 September 2026; ICE Clear Europe circular C26/058 gives the same date for clearing.')
cit('milestone', 'MIL-000361', '*', 'SRC-1007', 'Paragraphs 2-3', 'context', 'medium',
    'Launch announced generically as "U.K. base electricity options"; the 1xSeason option is not named in the release.')
cit('milestone', 'MIL-000362', '*', 'SRC-1006', 'Contract table row UBL', 'supports', 'high',
    'First trading date 28 September 2026.')
cit('milestone', 'MIL-000362', '*', 'SRC-1007', 'Paragraphs 2-3', 'supports', 'high',
    'ICE announces the launch of U.K. base electricity options on 29 September 2026.')

# ---------------------------------------------------------------- EDITS
E = []


def edit(mid, field, old, new):
    E.append((mid, field, old, new))


def me(mid, field, new):
    edit(mid, field, MECH[mid][field], new)


me('MEC-0018', 'status', 'live')
me('MEC-0018', 'status_as_of', TODAY)
me('MEC-0019', 'status', 'closed')
me('MEC-0019', 'status_as_of', TODAY)
me('MEC-0033', 'status_as_of', TODAY)
me('MEC-0034', 'record_status', 'proposed')
me('MEC-0035', 'status_as_of', TODAY)
me('MEC-0037', 'status_as_of', TODAY)
me('MEC-0063', 'status_as_of', TODAY)
me('MEC-0066', 'record_status', 'proposed')
me('MEC-0069', 'record_status', 'proposed')
me('MEC-0080', 'status_as_of', TODAY)
me('MEC-0089', 'record_status', 'proposed')
me('MEC-0104', 'record_status', 'proposed')

DE = []


def de(mid, new):
    DE.append((mid, 'summary_paragraph', DESC[mid], new))


def rep(mid, old_part, new_part):
    t = DESC[mid]
    assert old_part in t, (mid, old_part)
    return t.replace(old_part, new_part)


de('MEC-0018', rep('MEC-0018', 'It is being developed through regional programmes with NGED in south west England and UKPN on the south-east coast, and is designed to sit alongside the Balancing Mechanism rather than replace it.',
                   'It grew out of regional programmes with NGED in south west England and UKPN on the south-east coast, and sits alongside the Balancing Mechanism rather than replacing it. NESO\'s May 2026 stakeholder slides show it migrated to the Open Balancing Platform and live.'))
de('MEC-0019', rep('MEC-0019', 'and has announced that the Demand Flexibility Service is to replace it from 7 October 2026.',
                   'and in November 2026 reported that LCM activity has been merged into the Demand Flexibility Service from 7 October 2026, so it no longer runs as a standalone service.'))
de('MEC-0054', rep('MEC-0054', "EEX's notice of 11 September 2026 confirms 21 September 2026 as the go-live date for the TB futures suite.",
                   "EEX's notice of 11 September 2026 confirmed 21 September 2026 as the go-live date for the TB futures suite, and its September 2026 volume release reports the suite launched with trading from the first week."))
de('MEC-0063', DESC['MEC-0063'].rstrip() + " Nord Pool's October 2026 notice says it will be replaced by the N2EX IDA1 intraday auction on 20 April 2027.")
de('MEC-0080', rep('MEC-0080', 'The statement makes procurement subject to approval of a derogation from the Flexibility Market Rules on standard products.',
                   "The statement made procurement subject to approval of a derogation from the Flexibility Market Rules on standard products; NPg's May 2026 report says the derogation has been obtained."))
de('MEC-0035', DESC['MEC-0035'].rstrip() + ' ICE Futures Europe first admitted it to trading on 28 September 2026.')
de('MEC-0037', DESC['MEC-0037'].rstrip() + ' ICE Futures Europe first admitted it to trading on 28 September 2026.')
cit('description', 'MEC-0035', 'summary_paragraph', 'SRC-1006', 'Contract table row UBS', 'supports', 'high',
    'First trading date 28 September 2026.')
cit('description', 'MEC-0037', 'summary_paragraph', 'SRC-1006', 'Contract table row UBL', 'supports', 'high',
    'First trading date 28 September 2026.')

ME = [  # milestone edits
    ('MIL-000007', 'date_status', MIL['MIL-000007']['date_status'], 'actual'),
    ('MIL-000007', 'source_id', MIL['MIL-000007']['source_id'], 'SRC-1001'),
    ('MIL-000007', 'notes', MIL['MIL-000007']['notes'],
     'NESO stopped procuring constraint actions through the Local Constraint Market when DFS took over on 7 October 2026. NESO\'s '
     'November 2026 Q&A (SRC-1001) says LCM has been merged into DFS from that date; the NESO web pages (SRC-0036, SRC-0160) still '
     'use the future tense.'),
    ('MIL-000036', 'date_status', MIL['MIL-000036']['date_status'], 'actual'),
    ('MIL-000036', 'source_id', MIL['MIL-000036']['source_id'], 'SRC-1004'),
    ('MIL-000036', 'notes', MIL['MIL-000036']['notes'],
     'EEX confirmed on 11 September 2026 (SRC-0216) that the TB power futures suite would go live on 21 September 2026. EEX\'s September '
     '2026 volume release (SRC-1004) reports the TBx futures launched in September with trading from the first week; its webinar '
     '(SRC-1005 p.7) shows GB TB2 live from 21 September 2026; the current specification lists the contract (SRC-0228 p.9).'),
]
RE = [('REL-0043', 'notes', REL['REL-0043']['notes'],
       'NESO\'s November 2026 Q&A (SRC-1001): LCM has been merged into DFS from 7 October 2026, so DFS now accesses both margin and '
       'constraint actions. The NESO page and Q3 2026 review (SRC-0160, SRC-0308) describe the first phase as selected Scottish '
       'constraint management actions, with further constraints to follow in a phased rollout.')]


def write_edits(folder, name, first, rows):
    write(os.path.join(folder, name + '.csv'), [first, 'field', 'old_value', 'new_value'], rows)


if os.path.isdir(os.path.join(HERE, 'approved')):
    pass
write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), S)
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), C)
write(os.path.join(HERE, 'MILESTONE.csv'), MH, M)
write_edits(HERE, 'MECHANISM_edits', 'mechanism_id', E)
write_edits(HERE, 'DESCRIPTION_edits', 'mechanism_id', DE)
write_edits(HERE, 'MILESTONE_edits', 'milestone_id', ME)
write_edits(HERE, 'MECHANISM_RELATIONSHIP_edits', 'relationship_id', RE)

# ---------------------------------------------------------------- OPTIONS (full-file alternates, drop-in replacements)
# lcm_keep_live: LCM stays live (status_as_of set), MIL-000007 and REL-0043 untouched
o = os.path.join(OPT, 'lcm_keep_live')
write_edits(o, 'MECHANISM_edits', 'mechanism_id',
            [e for e in E if not (e[0] == 'MEC-0019' and e[1] == 'status')])
write_edits(o, 'MILESTONE_edits', 'milestone_id', [e for e in ME if e[0] != 'MIL-000007'])
write_edits(o, 'MECHANISM_RELATIONSHIP_edits', 'relationship_id', [])
write_edits(o, 'DESCRIPTION_edits', 'mechanism_id', [d for d in DE if d[0] != 'MEC-0019'])
_drop = {('milestone', 'MIL-000007'), ('mechanism_relationship', 'REL-0043'), ('description', 'MEC-0019')}
_c = [dict(c, support='context') if (c['table_name'], c['record_key'], c['field_name'], c['source_id']) ==
       ('mechanism', 'MEC-0019', 'status', 'SRC-1001') else c
      for c in C if (c['table_name'], c['record_key']) not in _drop]
write(os.path.join(o, 'CITATIONS.csv'), header('CITATIONS'), _c)
# no_hha_closed_milestone: no planned closed milestone for the Half Hour Auction
o = os.path.join(OPT, 'no_hha_closed_milestone')
write(os.path.join(o, 'MILESTONE.csv'), MH, [m for m in M if m['milestone_id'] != 'MIL-000360'])
write(os.path.join(o, 'CITATIONS.csv'), header('CITATIONS'), [c for c in C if c['record_key'] != 'MIL-000360'])
# ubs_launch_planned: 1xSeason option launch kept planned (the release does not name it)
o = os.path.join(OPT, 'ubs_launch_planned')
write(os.path.join(o, 'MILESTONE.csv'), MH,
      [dict(m, date_status='planned') if m['milestone_id'] == 'MIL-000361' else m for m in M])

# approved/ = main drafts (no option applied; the main session may overlay an option folder)
ap = os.path.join(HERE, 'approved')
if os.path.isdir(ap):
    shutil.rmtree(ap)
os.makedirs(ap)
for fn in sorted(os.listdir(HERE)):
    if fn.endswith('.csv'):
        shutil.copy(os.path.join(HERE, fn), os.path.join(ap, fn))
print('approved/ built')
