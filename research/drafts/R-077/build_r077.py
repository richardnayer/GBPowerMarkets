"""Build the R-077 drafts (cite and verify the wholesale auction and continuous rows, MEC-0057..0066).

Writes drafts to research/drafts/R-077/ (apply_research.py format) and alternatives to research/drafts/R-077/optional/.
Reads CSV/ only for headers and old values; never writes to CSV/.
Run:  python research/drafts/R-077/build_r077.py
"""
import csv
import os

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


TODAY = '2026-12-15'
LOCAL = '2026-12-14'            # date the human saved the local copies
IDS = ['MEC-%04d' % i for i in range(57, 67)]
MECH = {r['mechanism_id']: r for r in read('MECHANISM')}
MI = {r['mechanism_id']: r for r in read('MARKET_INFO')}
TECH = {r['mechanism_id']: r for r in read('TECHNICAL')}
DESC = {r['mechanism_id']: r for r in read('DESCRIPTION')}
PAR = {r['parameter_value_id']: r for r in read('PARAMETER_VALUES')}
ORD = {(r['mechanism_id'], r['order_type']): r['order_type_id'] for r in read('ORDER_TYPES')}

# ---------------------------------------------------------------- SOURCES
S = []


def src(sid, title, pub, url, doc_type, ver, acc, notes, terms):
    S.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=doc_type,
                  version_or_date=ver, accessed_date=acc, archive_url='', notes=notes, reuse_terms=terms))


NP_TERMS = 'Every page carries "Copyright Nord Pool AS"; no reuse statement found. Facts and links only; text paraphrased.'
src('SRC-0400', 'EPEX SPOT Auctions: Block parameters (GB, SDAC, CH and local intraday auctions)', 'ORG-0010',
    'https://www.epexspot.com/sites/default/files/download_center_files/EPEX%20SPOT_Power%20Spot%20Auctions_Block%20Parameters.pdf',
    'contract_spec', '2023-12-13 (last update printed on the cover)', LOCAL,
    'Read from a local copy (research/manual_sources/, saved 14 December 2026; epexspot.com blocks automated reads). '
    'PDF p.2: GB 60 min day-ahead; p.3: GB 30 min day-ahead; p.6: GB 30 min intraday auctions (IDA1 and IDA2, labelled '
    '"New" where the day-ahead pages say "Current"). Gives classic block size and counts, big block size (60 min auction), '
    'linked-family, exclusive-group and loop-family limits. Row for the 30 min day-ahead page checked against a page image.',
    'No reuse statement in the document; epexspot.com says its market-data content is for internal use (see SRC-0401). '
    'Facts and links only.')
src('SRC-0401', 'EPEX SPOT Market Results page: Auction, Day-Ahead, GB DAA 1 (60\'), GB, delivery 15 December 2026', 'ORG-0010',
    'https://www.epexspot.com/en/market-results', 'dataset', '2026-12-14 (page printed; page header: last update 14 December 2026, 10:39 CET/CEST)',
    LOCAL,
    'Read from a local copy (PDF print of the page). Shows the GB DAA 1 (60\') hourly auction result for delivery on '
    '15 December 2026 (buy and sell volume per hour, hourly prices, baseload and peakload index). Price and volume values '
    'are not stored (D15: high-frequency results are out of scope). Used only as evidence that the auction ran.',
    'Page footer: "Content of this site only to be used for internal reasons. Commercial usage is only allowed after '
    'explicit approval of EPEX." Facts and links only; no results data copied.')
src('SRC-0402', 'SEMOpx Operating Procedures (DAM, IDA, IDC), version 9.0', 'ORG-0045',
    'https://www.semopx.com/sites/semopx/files/2025-04/SEMOpx%20Operating%20Procedures%20V9.0.docx', 'rulebook',
    '2025-04-07 (version 9.0; includes SPX_02_24 removal of the Second Auction Process)', LOCAL,
    'Read from a local copy (docx, saved 14 December 2026). Para A.2.4.4 table: IDA-1 order book closes 17:30 D-1 for 48 '
    'half-hour periods 23:00 to 23:00, IDA-2 closes 08:00 D for 24 periods 11:00 to 23:00, both coupled with the GB region; '
    'IDA-3 is local. Schedule A.3 (intraday auction specification): 30-minute trading periods, 0.1 MW volume increment, '
    'results from 18:00 (IDA-1) and 08:30 (IDA-2). Chapter C: orders matched at one auction price. No time zone label in '
    'the document; the times agree with Nord Pool\'s UK-time product specification (SRC-0403).',
    'Document carries SEMOpx branding; no reuse statement found. Facts and links only.')
src('SRC-0403', 'Nord Pool Product Specifications, GB Market (effective 18 April 2023)', 'ORG-0011',
    'https://www.nordpoolgroup.com/497dea/globalassets/download-center/rules-and-regulations/product-specifications-gb-18.04.23.pdf',
    'contract_spec', '2023-04-18 (effective date)', TODAY,
    'PDF p.3 (1.2): all times are UK time. p.5 (2.1): intraday continuous, trade lot 0.1 MW, tick GBP 0.01/MWh, order types '
    'limit, immediate-or-cancel, fill-or-kill. p.6-9 (2.2-2.4): half-hour, 1 h, 2 h, 4 h and day products; trading ends 15 '
    'minutes before a half hour. p.10 (3.1) GB Auction: gate closure 09:50 GMT/BST, hourly orders, block limit 900 MW, price '
    'limits GBP -500 to 4000. p.15 (4.1) Half-hourly Auction: gate closure 14:30, block limit 900 MW. p.20 (5.1) SEM-GB IDA1 '
    '17:30 and IDA2 08:00, limits GBP -500 to 3000, delivery schedules from 23:00 (IDA2 from 11:00). The newest GB '
    'specification found on nordpoolgroup.com; later versions may exist.',
    NP_TERMS)
src('SRC-0404', 'About the GB Half Hour Auction (Nord Pool support article)', 'ORG-0011',
    'https://support.nordpoolgroup.com/support/solutions/articles/8000077433-about-the-gb-half-hour-auction', 'webpage',
    '2022-07-26 (last modified)', TODAY,
    'Daily auction, physical delivery the next day; gate closure 15:30 CET, results within 5 minutes; curve, block and '
    'exclusive-group orders. 15:30 CET is 14:30 UK time, the time in the product specification (SRC-0403).',
    'No statement found (see SRC-0006).')
src('SRC-0405', 'About the N2EX Day Ahead Auction (Nord Pool support article)', 'ORG-0011',
    'https://support.nordpoolgroup.com/support/solutions/articles/8000088463-about-the-n2ex-day-ahead-auction', 'webpage',
    '2022-07-26 (last modified)', TODAY,
    'Daily auction, physical delivery the next day; gate closure 09:50 GMT (10:50 CET), results by 10:00 GMT; curve, block, '
    'linked, spread and exclusive-group orders; the North Sea Link (NO2) was added to the auction in September 2021 (contract '
    'code N2EX_DA_2; delivery from 1 October 2021).',
    'No statement found (see SRC-0006).')

# ---------------------------------------------------------------- ORGANISATIONS
ORGS = [dict(org_id='ORG-0045', name='SEMOpx Power Exchange', short_name='SEMOpx', org_type='exchange', parent_org_id='',
             url='https://www.semopx.com/', valid_from='', valid_to='', predecessor_org_id='', registry_id='',
             source_id='SRC-0402',
             notes='Runs the day-ahead, intraday auction and intraday continuous markets of the Single Electricity Market; its '
                   'Operating Procedures (SRC-0402) describe the SEM side of the coupled SEM-GB intraday auctions IDA-1 and IDA-2. '
                   'Offices in Dublin and Belfast (page footer, SRC-0223). Ownership is not stated in the sources read.',
             record_status='proposed', last_verified_date='', last_verified_by='')]

# ---------------------------------------------------------------- CITATIONS
CIT = []
cn = [3000]


def c(table, key, field, src_id, loc, support, conf, note):
    CIT.append(dict(citation_id='CIT-%06d' % cn[0], table_name=table, record_key=key, field_name=field, source_id=src_id,
                    locator=loc, support=support, confidence=conf, quote_or_note=note))
    cn[0] += 1


def cs(table, key, field, src_id, loc, conf, note):
    c(table, key, field, src_id, loc, 'supports', conf, note)


# ---------------------------------------------------------------- MECHANISM edits and citations
MEC_E = []      # (key, field, old, new)


def medit(key, field, new):
    old = MECH[key][field]
    MEC_E.append((key, field, old, new))


# status_as_of refreshed where a source was read again
medit('MEC-0059', 'status_as_of', LOCAL)
medit('MEC-0064', 'status_as_of', LOCAL)
medit('MEC-0065', 'status_as_of', LOCAL)
medit('MEC-0060', 'acronym', "GB DAA 2 (30')")
medit('MEC-0062', 'notes',
      "Nord Pool's rulebook and product specification call this auction the GB Auction (contract code N2EX_DA_2); the row "
      "keeps the N2EX name that Nord Pool's support article still uses.")

# --- EPEX (SRC-0400, SRC-0401, SRC-0219 existing)
EP = {'MEC-0057': ('p.6', 'EPEX SPOT Intraday GB 30min Auctions (IDA1 & IDA2)'),
      'MEC-0058': ('p.6', 'EPEX SPOT Intraday GB 30min Auctions (IDA1 & IDA2)'),
      'MEC-0059': ('p.2', 'EPEX SPOT Day-Ahead GB 60min Auction'),
      'MEC-0060': ('p.3', 'EPEX SPOT Day-Ahead GB 30min Auction')}
for k, (pg, title) in EP.items():
    cs('mechanism', k, 'name', 'SRC-0400', 'PDF ' + pg + ' (page heading)', 'medium',
       'EPEX lists the product as "%s"; the row name is a shortened form of it.' % title)
    cs('mechanism', k, 'mechanism_class', 'SRC-0400', 'PDF ' + pg + ' (title: "Power Spot Auctions")', 'high',
       'An EPEX SPOT auction with a daily order book (classic and smart block orders): an exchange auction.')
    cs('mechanism', k, 'jurisdiction', 'SRC-0400', 'PDF ' + pg, 'medium', 'The product is the "GB" market area of EPEX SPOT.')
    cs('mechanism', k, 'category', 'SRC-0400', 'PDF ' + pg, 'medium', 'Spot power (energy) auction; block orders are in MW.')
    cs('mechanism', k, 'commodity', 'SRC-0400', 'PDF ' + pg, 'medium', 'Spot power; block sizes in MW (active power).')
cs('mechanism', 'MEC-0057', 'acronym', 'SRC-0219', 'Intraday tables (GB IDA1 price line), as in CIT-001012', 'medium',
   'EPEX labels the first GB intraday auction IDA1.')
c('mechanism', 'MEC-0058', 'acronym', 'SRC-0400', 'PDF p.6', 'supports', 'medium',
  'The page names the GB intraday auctions "IDA1 & IDA2"; the row has no acronym, none is added.') if False else None
cs('mechanism', 'MEC-0059', 'acronym', 'SRC-0401', 'Page breadcrumb "Auction > Day-Ahead > GB DAA 1 (60\') > GB"', 'high',
   "EPEX's own market-results page calls the 60-minute GB day-ahead auction GB DAA 1 (60').")
cs('mechanism', 'MEC-0060', 'acronym', 'SRC-0219', 'Day-ahead table (GB 30min Day-Ahead auction DAA2), as in CIT-001018', 'medium',
   'EPEX labels the 30-minute GB day-ahead auction DAA2, so the stored "GB DAA 1 (30\')" is a copy of the 60-minute label. '
   'Correction proposed (question 2).')
c('mechanism', 'MEC-0060', 'acronym', 'SRC-0401', 'Page breadcrumb', 'context', 'medium',
  "On EPEX's results page DAA 1 is the 60-minute auction, so DAA 1 cannot also be the 30-minute auction.")
cs('mechanism', 'MEC-0059', 'status', 'SRC-0401', 'Page content (GB DAA 1 (60\'), delivery 15 December 2026)', 'high',
   'EPEX published GB DAA 1 (60\') results for delivery on 15 December 2026 on 14 December 2026: the auction is running.')
cs('mechanism', 'MEC-0059', 'status_as_of', 'SRC-0401', 'Page header ("Last update: 14 December 2026")', 'high',
   'Date the results page was printed.')
cs('mechanism', 'MEC-0059', 'direction', 'SRC-0401', 'Table columns Buy Volume and Sell Volume', 'medium',
   'The auction has buy and sell volumes in every hour, so it is two-sided.')

# --- Nord Pool and SEMOpx
NPCLASS = {
    'MEC-0062': ('SRC-0403', 'PDF p.10 (3.1)', 'GB Auction', 'exchange_auction',
                 'Orders are submitted until gate closure and then matched by the auction method of the Day-ahead Market Regulations.'),
    'MEC-0063': ('SRC-0403', 'PDF p.15 (4.1)', 'Half-hourly Auction', 'exchange_auction',
                 'Orders are submitted until closure of the auction and then matched by the auction method.'),
    'MEC-0064': ('SRC-0403', 'PDF p.20 (5.1)', 'SEM-GB Intraday Auctions (IDA1)', 'exchange_auction',
                 'Auction method: orders submitted until closure, then matched by the auction method.'),
    'MEC-0065': ('SRC-0403', 'PDF p.20 (5.1)', 'SEM-GB Intraday Auctions (IDA2)', 'exchange_auction',
                 'Auction method: orders submitted until closure, then matched by the auction method.'),
    'MEC-0066': ('SRC-0403', 'PDF p.5 (2.1)', 'Intraday Market', 'exchange_continuous',
                 'Continuous trading: transactions are matched automatically when concurring orders are registered.'),
}
for k, (sid, loc, nm, cls, note) in NPCLASS.items():
    cs('mechanism', k, 'mechanism_class', sid, loc, 'high', note)
    for fld in (('jurisdiction', 'category') if k in ('MEC-0062', 'MEC-0063', 'MEC-0066') else ('category',)):
        cs('mechanism', k, fld, sid, 'PDF p.3 (1.1, 1.2) and ' + loc, 'high' if fld == 'jurisdiction' else 'medium',
           'The specification is the "GB Market" specification; the contracts are energy contracts in MW and GBP/MWh.')
    cs('mechanism', k, 'commodity', sid, loc, 'medium', 'Trade lot in MW and tick in GBP/MWh: electrical energy (active power).')
    cs('mechanism', k, 'direction', 'SRC-0220', 'Section 2.2.2', 'medium',
       'Each order is a bid (buy) or an offer (sell): two-sided. The Intraday Market Regulations (SRC-0224) rank buy and sell orders in the same way.')
cs('mechanism', 'MEC-0062', 'name', 'SRC-0405', 'Article title and text', 'high', 'Nord Pool still calls the GB hourly auction the N2EX Day Ahead Auction.')
cs('mechanism', 'MEC-0062', 'notes', 'SRC-0220', 'Section 1.2', 'high',
   'The rulebook says trading is by means of the GB Auction and the Half-hourly Auction.')
cs('mechanism', 'MEC-0062', 'notes', 'SRC-0403', 'PDF p.10-11 (3.1, 3.2)', 'high',
   'The product specification calls it the GB Auction; the contract code prefix is N2EX_DA_2.')
cs('mechanism', 'MEC-0063', 'name', 'SRC-0404', 'Article title and text', 'high', 'Nord Pool calls it the GB Half Hour auction (Half-hourly Auction in the rulebook).')
cs('mechanism', 'MEC-0064', 'name', 'SRC-0403', 'PDF p.20 (5.1)', 'medium', 'The specification calls these auctions SEM-GB Intraday Auctions, IDA1 and IDA2.')
cs('mechanism', 'MEC-0065', 'name', 'SRC-0403', 'PDF p.20 (5.1)', 'medium', 'The specification calls these auctions SEM-GB Intraday Auctions, IDA1 and IDA2.')
cs('mechanism', 'MEC-0064', 'acronym', 'SRC-0403', 'PDF p.20 (5.1)', 'high', 'Gate closure "IDA1 - 17:30"; contract code SEM-GB-ID1.')
cs('mechanism', 'MEC-0065', 'acronym', 'SRC-0403', 'PDF p.20 (5.1)', 'high', 'Gate closure "IDA2 - 08:00"; contract code SEM-GB-ID2.')
cs('mechanism', 'MEC-0066', 'name', 'SRC-0403', 'PDF p.5 (2.1)', 'medium', 'Nord Pool calls it the Intraday Market (continuous trading); GB is the market area of the specification.')
cs('mechanism', 'MEC-0063', 'status', 'SRC-0220', 'Sections 1.2, 3.2, 7.4', 'low',
   'The GB day-ahead rulebook effective 13 May 2024 provides the Half-hourly Auction and a cancellation rule for it. It is the newest rulebook found; no 2026 evidence that the auction still runs (R-099).')
cs('mechanism', 'MEC-0066', 'status', 'SRC-0224', 'Section 2.1.3', 'low',
   'The September 2025 Intraday Market Regulations quote GB order prices in GBP per MWh for continuous trading, so GB continuous trading was in the rulebook in September 2025. No 2026 evidence on volumes (R-099).')
cs('mechanism', 'MEC-0064', 'status', 'SRC-0223', 'Local copy of the page, p.1 (How it works)', 'high',
   'SEMOpx page read again on 14 December 2026: IDA-1 and IDA-2 are coupled with the GB bidding area through Moyle and EWIC.')
cs('mechanism', 'MEC-0065', 'status', 'SRC-0223', 'Local copy of the page, p.1 (How it works)', 'high',
   'SEMOpx page read again on 14 December 2026: IDA-1 and IDA-2 are coupled with the GB bidding area through Moyle and EWIC.')
cs('mechanism', 'MEC-0064', 'status_as_of', 'SRC-0223', 'Local copy printed 14 December 2026', 'high', 'Date the SEMOpx page was printed.')
cs('mechanism', 'MEC-0065', 'status_as_of', 'SRC-0223', 'Local copy printed 14 December 2026', 'high', 'Date the SEMOpx page was printed.')
cs('mechanism', 'MEC-0064', 'status', 'SRC-0402', 'Para A.2.4.4 table', 'high', 'Version 9.0 (April 2025) still lists IDA-1 as a coupled SEM-GB auction.')
cs('mechanism', 'MEC-0065', 'status', 'SRC-0402', 'Para A.2.4.4 table', 'high', 'Version 9.0 (April 2025) still lists IDA-2 as a coupled SEM-GB auction.')

# ---------------------------------------------------------------- MARKET_INFO edits and a new row
MI_E = []


def miedit(key, field, new):
    MI_E.append((key, field, MI[key].get(field, ''), new))


BRO = 'SRC-0194'
BRO_LOC = 'Trading brochure July 2024, as read in R-004 batch 4 (see CIT-0009%s)'
# EPEX IDA: gate closure from the brochure, corroborated by SEMOpx and Nord Pool for the same coupled auctions
for k, off, t, cit_desc in (('MEC-0057', '-1', '17:30', '48'), ('MEC-0058', '0', '08:00', '49')):
    miedit(k, 'gate_closure_offset_days', off)
    miedit(k, 'gate_closure_time', t)
    miedit(k, 'gate_closure_time_zone', 'Europe/London')
    for f in ('gate_closure_offset_days', 'gate_closure_time', 'gate_closure_time_zone'):
        cs('market_info', k, f, BRO, BRO_LOC % cit_desc + '; the brochure labels the time GMT/BST', 'medium',
           'The brochure shows the GB IDA order book closing at %s (GMT/BST), UK local time. The brochure was not re-read in this run; the value is the one already cited for the summary (CIT-0009%s).' % (t, cit_desc))
    c('market_info', k, 'gate_closure_time', 'SRC-0402', 'Para A.2.4.4 table', 'context', 'medium',
      'The SEM-GB IDA run by SEMOpx closes at the same time (%s); the same coupled auction, not the EPEX order book.' % t)
for k in ('MEC-0057', 'MEC-0058'):
    miedit(k, 'notes', "Trading period: 30-minute contracts (EPEX block-parameter sheet for the GB 30min intraday auctions). "
                       "Gate closure is from EPEX's July 2024 brochure and agrees with the SEM-GB IDA times in SEMOpx's procedures.")
    for f in ('min_trading_period_minutes', 'max_trading_period_minutes'):
        cs('market_info', k, f, 'SRC-0400', 'PDF p.6 (page title "Intraday GB 30min Auctions")', 'high',
           'The GB intraday auctions are 30-minute auctions.')
        cs('market_info', k, f, 'SRC-0402', 'Schedule A.3 (Trading Period duration)', 'medium',
           'Context: the SEM-GB intraday auctions use 30-minute trading periods.') if False else None
for k, t in (('MEC-0059', '60'), ('MEC-0060', '30')):
    for f in ('min_trading_period_minutes', 'max_trading_period_minutes'):
        cs('market_info', k, f, 'SRC-0400', 'PDF p.%s (page title)' % ('2' if k == 'MEC-0059' else '3'), 'high',
           'The page is for the GB %s min auction.' % t)
    miedit(k, 'notes', "Trading period: %s-minute contracts (EPEX block-parameter sheet). Gate closure is from EPEX's July 2024 brochure." % t)
for k, cid in (('MEC-0059', '50'), ('MEC-0060', '51')):
    for f in ('gate_closure_offset_days', 'gate_closure_time', 'gate_closure_time_zone'):
        cs('market_info', k, f, BRO, BRO_LOC % cid, 'medium',
           'Gate closure and its GMT label as cited for the summary (CIT-0009%s); the brochure was not re-read in this run. '
           'Time zone left as GMT (R-061).' % cid)
for k in EP:
    cs('market_info', k, 'notes', 'SRC-0400', 'PDF ' + EP[k][0], 'high', 'Product page title gives the contract length.')
    cs('market_info', k, 'notes', BRO, 'Trading brochure July 2024 (CIT-0009%s)' % {'MEC-0057': '48', 'MEC-0058': '49', 'MEC-0059': '50', 'MEC-0060': '51'}[k], 'medium', 'Gate closure as cited for the summary.')
# MEC-0060 correction: 09:20 was copied from MEC-0059
miedit('MEC-0060', 'gate_closure_time', '15:30')
c('market_info', 'MEC-0060', 'gate_closure_time', BRO, 'Local GB 30 min Day-Ahead Auction section (CIT-000951); correction of the stored 09:20', 'supports', 'medium',
  'The 30-minute auction runs at 15:30 GMT with results from 15:45 GMT, after the 60-minute auction. The stored 09:20 was the 60-minute time.')
c('market_info', 'MEC-0059', 'status', 'SRC-0401', 'Page header', 'context', 'medium',
  'Results page shows the update at 10:39 CET (09:39 UK) on the day before delivery, consistent with the 09:20 close.') if False else None

# --- Nord Pool N2EX (MEC-0062) and Half-hourly (MEC-0063)
for k, gt, tp, spec_loc, art in (('MEC-0062', '09:50', 60, 'PDF p.10 (3.1)', 'SRC-0405'),
                                 ('MEC-0063', '14:30', 30, 'PDF p.15 (4.1)', 'SRC-0404')):
    miedit(k, 'gate_closure_time_zone', 'Europe/London')
    miedit(k, 'delivery_window_start', '23:00')
    miedit(k, 'delivery_window_end', '23:00')
    miedit(k, 'delivery_window_end_offset_days', '1')
    for f, note in (('gate_closure_time', 'Gate closure %s GMT/BST.' % gt),
                    ('gate_closure_time_zone', 'The specification labels gate closure GMT/BST and says all times are UK time (p.3, 1.2): Europe/London.'),
                    ('gate_closure_offset_days', 'Orders are submitted until gate closure; the delivery day follows (support article: delivery the next day, d+1).')):
        cs('market_info', k, f, 'SRC-0403', spec_loc, 'high', note)
    cs('market_info', k, 'gate_closure_time', art, 'Introduction', 'high',
       'Article gives %s (%s CET), which is %s UK time.' % ('09:50 GMT' if k == 'MEC-0062' else '15:30 CET', '10:50' if k == 'MEC-0062' else '15:30', gt))
    cs('market_info', k, 'gate_closure_offset_days', art, 'Introduction', 'high', 'Physical delivery the following day (d+1).')
    for f in ('min_trading_period_minutes', 'max_trading_period_minutes', 'min_settlement_period_minutes', 'max_settlement_period_minutes'):
        cs('market_info', k, f, 'SRC-0403',
           spec_loc + (' and delivery schedule p.12' if k == 'MEC-0062' else ' and delivery schedule p.16'),
           'high' if 'trading' in f else 'medium',
           ('Orders are for a delivery hour (hourly orders); cash settlement is per delivery period (p.3, 1.3 and 3.1).' if k == 'MEC-0062'
            else 'Orders are for a delivery half-hour; cash settlement is per half-hour delivery period (p.15, 4.1).'))
    for f in ('delivery_window_start', 'delivery_window_end', 'delivery_window_end_offset_days'):
        cs('market_info', k, f, 'SRC-0403', 'Delivery schedule ' + ('p.12' if k == 'MEC-0062' else 'p.16'), 'high',
           'The first delivery period starts at 23:00 and the last ends at 23:00 next day (EFA day cycle). The stored 00:00 to 24:00 is corrected (question 3).')
    cs('market_info', k, 'delivery_window_start', 'SRC-0220', 'Section 2.2.6', 'high',
       'Each day-ahead price calculation relates to the following day starting from 23:00 UK time.')
    cs('market_info', k, 'market_structure', 'SRC-0220', 'Sections 1.2-1.3', 'medium',
       'Many participants submit orders to the auction and are matched against each other: multilateral.')
    cs('market_info', k, 'auction_type', 'SRC-0220', 'Sections 1.3 and 2.4.1', 'medium',
       'Orders are collected until gate closure (later orders void) and stacked after it; a closed, one-round, two-sided auction.')
    cs('market_info', k, 'pricing_rule', 'SRC-0220', 'Section 4.1.3', 'high',
       'All transactions for a delivery period are matched at the one day-ahead price for that period.')
    cs('market_info', k, 'market_objective', 'SRC-0220', 'Section 4.3(a)', 'high', 'The algorithm maximises social welfare.')
    cs('technical', k, 'min_capacity_mw', 'SRC-0403', spec_loc, 'medium', 'Trade lot 0.1 MW (the smallest tradable volume).')
miedit('MEC-0062', 'notes',
       "Nord Pool's rulebook calls this the GB Auction (contract code N2EX_DA_2). Since September 2021 the auction has also "
       "cleared flows between GB and Norway's NO2 area over the North Sea Link (support article); the rulebook's welfare "
       "objective counts the NO2-GB congestion rent.")
cs('market_info', 'MEC-0062', 'notes', 'SRC-0405', 'North Sea Link section', 'high', 'North Sea Link and NO2 added to the auction in September 2021 (product code N2EX_DA_2).')
cs('market_info', 'MEC-0062', 'notes', 'SRC-0220', 'Sections 4.3(a) and 7.2', 'high', 'Welfare includes congestion rent between NO2 and GB; the rulebook has NO2-GB decoupling rules.')
miedit('MEC-0063', 'notes',
       "Nord Pool's rulebook calls this the Half-hourly Auction (contract code GB_HH_1). Nord Pool's support article gives gate "
       "closure as 15:30 CET, which is 14:30 UK time.")
cs('market_info', 'MEC-0063', 'notes', 'SRC-0403', 'PDF p.15-16 (4.1, 4.2)', 'high', 'Half-hourly Auction; contract code prefix GB_HH_1; gate closure 14:30.')
cs('market_info', 'MEC-0063', 'notes', 'SRC-0404', 'Introduction', 'high', 'Gate closure 15:30 CET.')

# --- SEM-GB IDA1 / IDA2 (MEC-0064, MEC-0065)
for k, st, en, gt, off, resp in (('MEC-0064', '23:00', '23:00', '17:30', '-1', '18:00'),
                                 ('MEC-0065', '11:00', '23:00', '08:00', '0', '08:30')):
    miedit(k, 'gate_closure_time_zone', 'Europe/London')
    miedit(k, 'max_trading_period_minutes', '30')
    miedit(k, 'max_settlement_period_minutes', '30')
    miedit(k, 'delivery_window_start', st)
    miedit(k, 'delivery_window_end', en)
    if k == 'MEC-0064':
        miedit(k, 'delivery_window_end_offset_days', '1')
    for f in ('gate_closure_time', 'gate_closure_offset_days'):
        cs('market_info', k, f, 'SRC-0402', 'Para A.2.4.4 table', 'high',
           'Order book closes %s (%s) for trading periods %s to %s.' % (gt, 'D-1' if off == '-1' else 'D', st, en))
        cs('market_info', k, f, 'SRC-0403', 'PDF p.20 (5.1)', 'high', 'Gate closure %s GMT/BST.' % gt)
        cs('market_info', k, f, 'SRC-0223', 'Local copy p.2 (Order Book timelines)', 'high', 'Order book closure %s.' % gt)
    cs('market_info', k, 'gate_closure_time_zone', 'SRC-0403', 'PDF p.3 (1.2) and p.20 (5.1)', 'high',
       'Times are UK time (GMT/BST). Nord Pool\'s support article gives 18:30 CET / 09:00 CET (SRC-0060), the same instants.')
    c('market_info', k, 'gate_closure_time', 'SRC-0060', 'Article text', 'context', 'medium',
      'Gate closure %s CET, one hour later than the UK-time value: consistent. The earlier lead of 17:55/08:25 is not in any source read; '
      'the local SEMOpx page shows auction start and order-book close as the same time (R-077 lead b).' % ('18:30' if k == 'MEC-0064' else '09:00'))
    for f in ('min_trading_period_minutes', 'max_trading_period_minutes'):
        cs('market_info', k, f, 'SRC-0402', 'Schedule A.3 (Trading Period duration)', 'high', 'Trading period duration 30 minutes.')
        cs('market_info', k, f, 'SRC-0223', 'Local copy p.1', 'high', 'The trading period of each intraday auction is 30 minutes.')
    for f in ('min_settlement_period_minutes', 'max_settlement_period_minutes'):
        cs('market_info', k, f, 'SRC-0403', 'PDF p.20 (5.1, cash settlement)', 'medium',
           'Settlement calculations are per half-hour delivery period. The stored maximum of 60 is corrected to 30.')
    for f in ('delivery_window_start', 'delivery_window_end') + (('delivery_window_end_offset_days',) if k == 'MEC-0064' else ()):
        cs('market_info', k, f, 'SRC-0402', 'Para A.2.4.4 table', 'high', 'Trading periods cover %s to %s.' % (st, en))
        cs('market_info', k, f, 'SRC-0403', 'PDF p.20-21 (delivery schedule)', 'high',
           'IDA%s starts at %s UK time; the stored value was Nord Pool\'s CET text (correction, question 3).' % (k[-1] == '5' and '2' or '1', st))
    cs('market_info', k, 'market_structure', 'SRC-0402', 'Chapter C', 'medium', 'Many exchange members submit orders to a coupled auction.')
    cs('market_info', k, 'pricing_rule', 'SRC-0402', 'Chapter C (rules for matching orders)', 'high',
       'In-merit orders are accepted at the one auction price for each trading period; marginal orders at the auction price.')
    cs('market_info', k, 'market_objective', 'SRC-0403', 'PDF p.20 (5.1 quotation method)', 'medium',
       'Matched by the auction method of the Day-ahead Market Regulations - GB Market (welfare maximised, section 4.3).')
    cs('market_info', k, 'market_objective', 'SRC-0220', 'Section 4.3(a)', 'medium', 'Social welfare is maximised.')
    cs('market_info', k, 'auction_type', 'SRC-0402', 'Para A.2.4.1 and Chapter C', 'medium',
       'Once the order book closes orders cannot be changed or cancelled; the orders are matched together once.') if False else None
    cs('technical', k, 'min_capacity_mw', 'SRC-0403', 'PDF p.20 (5.1)', 'medium', 'Trade lot 0.1 MW.')
for k in ('MEC-0064', 'MEC-0065'):
    cs('market_info', k, 'auction_type', 'SRC-0402', 'Para A.2.4.1', 'medium',
       'After closure orders cannot be modified or cancelled and are binding; one matching for all orders: a closed two-sided auction.')
# trading-period closure for MEC-0064/65 max period decided above; delivery_window_end_offset for 0065 stays blank (same day)

# --- MEC-0066 new MARKET_INFO row
MI_NEW = [dict(
    mechanism_id='MEC-0066', market_structure='multilateral', min_trading_period_minutes='30', max_trading_period_minutes='1440',
    delivery_window_start='23:00', delivery_window_end='23:00', delivery_window_end_offset_days='1',
    notes="Continuous trading in half-hour, one-hour, two-hour and four-hour products and day products (base, peak, off-peak, "
          "extended peak, overnight). The longest product, day base, is 24 hours (1440 minutes; 23 or 25 hours on clock-change "
          "days). Trading opens at 00:00 on the day before the delivery day and ends 15 minutes before a half hour, 16 minutes "
          "before an hour, 17 before a two-hour block and 19 before a four-hour block or day product (rolling gate closure, "
          "no column yet: R-131). Order types: limit, immediate-or-cancel, fill-or-kill. Pricing rule left blank: the "
          "specification does not say how a trade is priced.",
    record_status='proposed', last_verified_date='', last_verified_by='')]
for f, loc, note, conf in (
        ('market_structure', 'PDF p.5 (2.1)', 'Orders from many participants are matched in one order book.', 'medium'),
        ('min_trading_period_minutes', 'PDF p.6-8 (2.2, 2.3)', 'The shortest product is the half hour.', 'high'),
        ('max_trading_period_minutes', 'PDF p.6-8 (2.2, 2.3)', 'The longest product is the day base (24 hours).', 'medium'),
        ('delivery_window_start', 'PDF p.6 (2.2)', 'Delivery periods start at 23:00 (EFA day).', 'high'),
        ('delivery_window_end', 'PDF p.6 (2.2)', 'The last delivery period ends at 23:00 the next day.', 'high'),
        ('delivery_window_end_offset_days', 'PDF p.6 (2.2)', 'End is on the next day.', 'high'),
        ('notes', 'PDF p.5-9 (2.1-2.4)', 'Products, order types, trading start and the minutes before delivery at which trading ends are from the specification.', 'high')):
    cs('market_info', 'MEC-0066', f, 'SRC-0403', loc, conf, note)
TECH_MIN = {}

# ---------------------------------------------------------------- TECHNICAL edits (min capacity) and dispatch_method citations
TE = []
for k in ('MEC-0062', 'MEC-0063', 'MEC-0064', 'MEC-0065', 'MEC-0066'):
    TE.append((k, 'min_capacity_mw', TECH[k].get('min_capacity_mw', ''), '0.1'))
cs('technical', 'MEC-0066', 'min_capacity_mw', 'SRC-0403', 'PDF p.5 (2.1)', 'medium', 'Trade lot 0.1 MW.')
for k in IDS:
    cs('technical', k, 'dispatch_method', 'SRC-0059', 'Scheduling and dispatch assessment (self-dispatch in the wholesale market)', 'medium',
       'Same source as the dispatcher citation: wholesale market participants self-dispatch to their traded position.')

# ---------------------------------------------------------------- DESCRIPTION edits (own-words rewrites)
DE = []
new0062 = ("The N2EX Day Ahead Auction is Nord Pool's daily hourly auction for Great Britain, called the GB Auction in its rulebook. "
           "Participants send hourly, block and exclusive-group orders in sterling until gate closure at 09:50 UK time on the day "
           "before delivery, and each delivery hour gets one price, set where the aggregated offer and bid curves cross. Delivery "
           "runs for 24 hours from 23:00, and results are published by 10:00 UK time. The auction also clears flows between GB and "
           "Norway's NO2 area over the North Sea Link.")
new0063 = ("The GB Half Hour Auction is Nord Pool's daily auction of half-hour contracts for Great Britain (the Half-hourly Auction "
           "in its rulebook). Participants send half-hourly and block orders in sterling until gate closure at 14:30 UK time "
           "(15:30 CET) on the day before delivery, and Nord Pool publishes results within about five minutes. Each of the 48 "
           "half-hours of the delivery day, which starts at 23:00, gets its own price, set where the aggregated offer and bid "
           "curves cross.")
DE.append(('MEC-0062', 'summary_paragraph', DESC['MEC-0062']['summary_paragraph'], new0062))
DE.append(('MEC-0063', 'summary_paragraph', DESC['MEC-0063']['summary_paragraph'], new0063))
for k, srcs in (('MEC-0062', (('SRC-0403', 'PDF p.10 (3.1)', 'Gate closure 09:50, hourly orders, block and exclusive-group orders, sterling.'),
                              ('SRC-0405', 'Introduction and NSL section', 'Gate closure 09:50 GMT, results by 10:00 GMT, North Sea Link added in 2021.'),
                              ('SRC-0220', 'Sections 1.2, 2.2.6, 4.1, 4.3', 'GB Auction; delivery from 23:00 UK time; price where curves cross; NO2-GB congestion rent.'))),
                ('MEC-0063', (('SRC-0404', 'Introduction', 'Gate closure 15:30 CET, results within 5 minutes.'),
                              ('SRC-0403', 'PDF p.15-16 (4.1, 4.2)', 'Gate closure 14:30, half-hourly and block orders, 48 delivery half-hours from 23:00.'),
                              ('SRC-0220', 'Sections 1.2, 3.2, 4.1', 'Half-hourly Auction; price where the aggregated curves intersect.')))):
    for sid, loc, note in srcs:
        cs('description', k, 'summary_paragraph', sid, loc, 'high', note)

# ---------------------------------------------------------------- ORDER_TYPES and PARAMETER_VALUES
ORDN = [18]
NEWORD = []


def neword(k, ot, supported, note):
    oid = 'ORD-%06d' % ORDN[0]
    ORDN[0] += 1
    NEWORD.append(dict(order_type_id=oid, mechanism_id=k, order_type=ot, supported=supported, notes=note,
                       record_status='proposed', last_verified_date='', last_verified_by=''))
    return oid


NPORD = {}
for k, loc, linked in (('MEC-0062', 'PDF p.10 (3.1)', True), ('MEC-0063', 'PDF p.15 (4.1)', False),
                       ('MEC-0064', 'PDF p.20 (5.1)', True), ('MEC-0065', 'PDF p.20 (5.1)', True)):
    NPORD[k] = neword(k, 'block', 'yes', 'Block orders; limit and number per portfolio are in PARAMETER_VALUES.')
    cs('order_types', NPORD[k], 'supported', 'SRC-0403', loc, 'high', 'Block Orders are a listed order type.')
    oid = neword(k, 'parent_child', 'yes' if linked else 'no',
                 'Linked Block Orders: seven priority levels, at most 6 blocks per level and 13 in all (specification).' if linked
                 else 'Not a listed order type (Half-hourly Orders and Block Orders only).')
    cs('order_types', oid, 'supported', 'SRC-0403', loc, 'high' if linked else 'medium',
       'Linked Block Orders are listed; a block that is not top priority is matched only if the higher-priority blocks are.' if linked
       else 'The Half-hourly Auction order types are half-hourly and block orders; linked blocks are not listed.')

PV = []
pn = [200]
LK_NEW = []


def par(k, parameter, value, unit, src_id, notes, ord_id='', qualifier='', conf_loc=''):
    pid = 'PAR-%06d' % pn[0]
    pn[0] += 1
    PV.append(dict(parameter_value_id=pid, mechanism_id=k, sub_market_id='', order_type_id=ord_id, parameter=parameter,
                   qualifier=qualifier, technology='', zone='', value=str(value), unit=unit, price_base_year='', valid_from='',
                   valid_to='', as_of_date=LOCAL if src_id == 'SRC-0400' else TODAY, value_status='final', source_id=src_id,
                   notes=notes, record_status='proposed', last_verified_date='', last_verified_by=''))
    cs('parameter_values', pid, 'value', src_id, conf_loc, 'high', notes)
    return pid


EPORD = {'MEC-0057': 'ORD-000011', 'MEC-0058': 'ORD-000013', 'MEC-0059': 'ORD-000015', 'MEC-0060': 'ORD-000017'}
EPPAGE = {'MEC-0057': 'p.6', 'MEC-0058': 'p.6', 'MEC-0059': 'p.2', 'MEC-0060': 'p.3'}
par('MEC-0059', 'max_block_size', 500, 'mw', 'SRC-0400',
    'Classic block order (C01) limit; big blocks have the larger limit in PAR-000012.', EPORD['MEC-0059'],
    'classic block (C01)', 'PDF p.2 (Classic Block Orders)')
for k in EPORD:
    pg = EPPAGE[k]
    par(k, 'max_blocks_per_portfolio', 80, 'count', 'SRC-0400',
        'Classic block orders per portfolio per delivery date' + (' (including big blocks)' if k == 'MEC-0059' else '') + '.',
        EPORD[k], 'per portfolio and delivery date', 'PDF %s (Classic Block Orders)' % pg)
    par(k, 'max_exclusive_groups_per_portfolio', 10, 'count', 'SRC-0400', 'Exclusive Groups (C04) per portfolio and market area.',
        EPORD[k], 'per portfolio and market area', 'PDF %s (Exclusive Groups)' % pg)
    par(k, 'max_blocks_per_exclusive_group', 24, 'count', 'SRC-0400', 'Block orders within one Exclusive Group.',
        EPORD[k], '', 'PDF %s (Exclusive Groups)' % pg)
NPP = {  # mec: (spec page, block-limit, blocks, groups, per group, floor, cap)
    'MEC-0062': ('PDF p.10 (3.1)', True, 100, 5, 24, -500, 4000),
    'MEC-0063': ('PDF p.15 (4.1)', False, 100, None, None, -500, 4000),
    'MEC-0064': ('PDF p.20 (5.1)', True, 100, 5, 48, -500, 3000),
    'MEC-0065': ('PDF p.20 (5.1)', True, 100, 5, 24, -500, 3000)}
for k, (loc, _, nb, ng, pg_, fl, cp) in NPP.items():
    o = NPORD[k]
    par(k, 'max_block_size', 900, 'mw', 'SRC-0403', 'Block Order Volume Limit.', o, '', loc)
    par(k, 'max_blocks_per_portfolio', nb, 'count', 'SRC-0403', 'Maximum amount of block orders per trading portfolio.', o,
        'per trading portfolio', loc)
    if ng:
        par(k, 'max_exclusive_groups_per_portfolio', ng, 'count', 'SRC-0403', 'Maximum amount of exclusive groups per trading portfolio.',
            o, 'per trading portfolio', loc)
        par(k, 'max_blocks_per_exclusive_group', pg_, 'count', 'SRC-0403',
            'Maximum block orders within an exclusive group%s.' % (' (IDA1 48, IDA2 24)' if k in ('MEC-0064', 'MEC-0065') else ''),
            o, '', loc)
    pf = par(k, 'price_floor', fl, 'gbp_per_mwh', 'SRC-0403', 'Lower technical order price limit.', '', 'order price limit', loc)
    pc = par(k, 'price_cap', cp, 'gbp_per_mwh', 'SRC-0403', 'Upper technical order price limit.', '', 'order price limit', loc)
    if k == 'MEC-0062':
        c('parameter_values', pc, 'value', 'SRC-0220', 'Section 4.4', 'contradicts', 'medium',
          'The rulebook effective 13 May 2024 says curtailment of purchase bids happens at the upper limit "currently" GBP 3000, '
          'against 4000 in the April 2023 specification. The specification is the document that sets price ranges (rulebook 2.3.1), so 4000 is kept (question 5).')
        PV[-1]['notes'] += ' The 2024 rulebook text says 3000 (see the contradicts citation).'
    if k == 'MEC-0063':
        c('parameter_values', pc, 'value', 'SRC-0220', 'Section 4.4', 'context', 'low',
          'Section 4.4 gives limits for the GB Auction only; none stated for the half-hourly auction in the rulebook.')

# edits to the 16 original order-limit values
PV_E = []
orig_ids = sorted(k for k, r in PAR.items() if r['source_id'] == 'SRC-0061' and r['mechanism_id'] in EPORD)
orig_old = 'From the original dataset. The EPEX block-parameter document is to be added as a source (R-040).'
for pid in orig_ids:
    r = PAR[pid]
    k = r['mechanism_id']
    p = r['parameter']
    PV_E.append((pid, 'source_id', 'SRC-0061', 'SRC-0400'))
    PV_E.append((pid, 'as_of_date', r['as_of_date'], LOCAL))
    assert r['notes'] == orig_old, pid
    exp = {'max_block_size': (1500 if k == 'MEC-0059' else 500), 'max_parent_child_generations': 7,
           'max_children_per_parent': 6, 'max_parents_per_child': 1}[p]
    assert float(r['value']) == exp, (pid, r['value'], exp)
    note = ('Matches the EPEX block-parameter sheet (last update 13/12/2023).' if not (k == 'MEC-0059' and p == 'max_block_size')
            else 'Big block limit (the 60 min auction also allows classic blocks up to 500 MW, PAR-000200). Matches the EPEX sheet.')
    PV_E.append((pid, 'notes', orig_old, note))
    if k == 'MEC-0059' and p == 'max_block_size':
        PV_E.append((pid, 'qualifier', r['qualifier'], 'big block'))
    pg = EPPAGE[k]
    lbl = {'max_block_size': 'Maximum big block size' if k == 'MEC-0059' else 'Maximum block size',
           'max_parent_child_generations': 'Maximum number of generations',
           'max_children_per_parent': 'Maximum number of children per parent',
           'max_parents_per_child': 'Maximum number of parents per child'}[p]
    cs('parameter_values', pid, 'value', 'SRC-0400', 'PDF %s (%s)' % (pg, lbl), 'high',
       'Sheet gives %s for %s; matches the stored value.' % (r['value'], {'MEC-0057': 'GB intraday auctions', 'MEC-0058': 'GB intraday auctions',
                                                                          'MEC-0059': 'GB 60 min day-ahead', 'MEC-0060': 'GB 30 min day-ahead'}[k]))

# new lookup codes
LKP = [
    dict(code='max_blocks_per_portfolio', label='Maximum blocks per portfolio',
         definition='The most block orders one trading portfolio may hold in an auction for one delivery date. Qualify by what is counted.',
         source_id='SRC-0400'),
    dict(code='max_exclusive_groups_per_portfolio', label='Maximum exclusive groups per portfolio',
         definition='The most exclusive groups (sets of block orders of which at most one is accepted) one trading portfolio may hold.',
         source_id='SRC-0400'),
    dict(code='max_blocks_per_exclusive_group', label='Maximum blocks per exclusive group',
         definition='The most block orders one exclusive group may contain.', source_id='SRC-0400'),
    dict(code='price_floor', label='Price floor',
         definition='The lowest price an order may carry or an auction may clear at. Qualify by whether it is an order limit or a clearing limit.',
         source_id='SRC-0403'),
]
for lk in LKP:
    cs('lk_parameter', lk['code'], 'definition', lk['source_id'],
       'Block parameters sheet' if lk['source_id'] == 'SRC-0400' else 'PDF p.10, 15, 20 (Lower Technical Order Price Limit)', 'high',
       'Defined from the limit the source lists.')

# ---------------------------------------------------------------- MECHANISM_ORG_ROLE
MOR = []
for i, k in enumerate(('MEC-0064', 'MEC-0065')):
    MOR.append(dict(role_id='MOR-%06d' % (400 + i), mechanism_id=k, sub_market_id='', org_id='ORG-0045', role='operator',
                    platform_code='', valid_from='', valid_to='', source_id='SRC-0402',
                    notes='SEMOpx runs the SEM side of the coupled SEM-GB intraday auction (Operating Procedures, Chapter C); Nord Pool '
                          'runs the GB side (existing operator row).', record_status='proposed', last_verified_date='', last_verified_by=''))
    cs('mechanism_org_role', MOR[-1]['role_id'], 'org_id', 'SRC-0402', 'Para A.2.4.4 and Chapter C', 'high',
       'SEMOpx conducts IDA-1 and IDA-2 as auctions coupled with the GB region.')
cs('organisations', 'ORG-0045', 'org_type', 'SRC-0402', 'Introduction and Chapter A', 'medium', 'SEMOpx operates exchange markets (day-ahead, intraday auctions, intraday continuous) under its own rules.')
cs('organisations', 'ORG-0045', 'name', 'SRC-0223', 'Local copy footer', 'high', 'Footer reads "SEMOpx Power Exchange"; addresses in Dublin and Belfast.')
# existing role rows: cite the operator rows of the Nord Pool and EPEX mechanisms
for r in read('MECHANISM_ORG_ROLE'):
    k = r['mechanism_id']
    if k in ('MEC-0062', 'MEC-0063', 'MEC-0064', 'MEC-0065', 'MEC-0066') and r['role'] == 'operator':
        sid = {'MEC-0062': 'SRC-0405', 'MEC-0063': 'SRC-0404', 'MEC-0064': 'SRC-0060', 'MEC-0065': 'SRC-0060', 'MEC-0066': 'SRC-0403'}[k]
        cs('mechanism_org_role', r['role_id'], 'org_id', sid, 'Introduction' if sid != 'SRC-0403' else 'PDF p.1',
           'high' if sid != 'SRC-0403' else 'medium', 'Nord Pool runs the auction (article) or issues the specification for the market.')
    if k in EPORD and r['role'] == 'operator':
        cs('mechanism_org_role', r['role_id'], 'org_id', 'SRC-0400', 'PDF cover', 'medium', 'EPEX SPOT publishes the block parameters of its own GB auctions.')

# ---------------------------------------------------------------- SOURCES edit
SRC_E = [('SRC-0223', 'publisher', '', 'ORG-0045')]


# ---------------------------------------------------------------- write
def write_edits(name, key, rows, folder=HERE):
    write(os.path.join(folder, name), [key, 'field', 'old_value', 'new_value'], rows)


write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), S)
write(os.path.join(HERE, 'ORGANISATIONS.csv'), header('ORGANISATIONS'), ORGS)
write(os.path.join(HERE, 'LK_PARAMETER.csv'), header('LK_PARAMETER'), LKP)
write(os.path.join(HERE, 'MARKET_INFO.csv'), header('MARKET_INFO'), MI_NEW)
write(os.path.join(HERE, 'ORDER_TYPES.csv'), header('ORDER_TYPES'), NEWORD)
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), header('PARAMETER_VALUES'), PV)
write(os.path.join(HERE, 'MECHANISM_ORG_ROLE.csv'), header('MECHANISM_ORG_ROLE'), MOR)
write_edits('MECHANISM_edits.csv', 'mechanism_id', MEC_E)
write_edits('MARKET_INFO_edits.csv', 'mechanism_id', MI_E)
write_edits('TECHNICAL_edits.csv', 'mechanism_id', TE)
write_edits('DESCRIPTION_edits.csv', 'mechanism_id', DE)
write_edits('PARAMETER_VALUES_edits.csv', 'parameter_value_id', PV_E)
write_edits('SOURCES_edits.csv', 'source_id', SRC_E)
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), CIT)

# ---------------------------------------------------------------- optional
# Q4: blank pre_fault and post_fault on the ten exchange rows (no source; the fields do not fit energy trading)
opt = []
for k in IDS:
    for f in ('pre_fault', 'post_fault'):
        opt.append((k, f, TECH[k][f], ''))
write_edits('TECHNICAL_edits.csv', 'mechanism_id', opt, OPT)
print('citations', len(CIT), 'last', CIT[-1]['citation_id'], 'PAR', len(PV), 'last', PV[-1]['parameter_value_id'])
