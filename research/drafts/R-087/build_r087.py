"""Build the R-087 drafts (run from the repo root: python research/drafts/R-087/build_r087.py)."""
import csv
import os

OUT = 'research/drafts/R-087'
os.makedirs(OUT + '/optional', exist_ok=True)


def rd(f):
    return list(csv.DictReader(open('CSV/' + f, encoding='utf-8-sig')))


def w(path, header, rows):
    with open(os.path.join(OUT, path), 'w', encoding='utf-8-sig', newline='') as fh:
        c = csv.writer(fh, lineterminator='\r\n')
        c.writerow(header)
        c.writerows(rows)


mi = {r['mechanism_id']: r for r in rd('MARKET_INFO.csv')}
ed = []


def e(mid, field, new):
    old = mi[mid][field]
    if old != new:
        ed.append([mid, field, old, new])


MFR_NOTE = ('Holding prices are submitted monthly by generators (Frequency Response Price Submission System); '
            'the service is an obligation set by the Grid Code and the connection agreement, not a daily auction.')
for m in ['MEC-000%d' % i for i in range(1, 7)] + ['MEC-0009']:
    e(m, 'min_trading_period_minutes', '240')
    e(m, 'max_trading_period_minutes', '240')
e('MEC-0009', 'gate_closure_time', '11:00')
e('MEC-0009', 'co_optimised', 'no')
e('MEC-0009', 'notes', '')
for f in ['market_structure', 'gate_closure_offset_days', 'gate_closure_time', 'min_trading_period_minutes',
          'max_trading_period_minutes', 'min_settlement_period_minutes', 'max_settlement_period_minutes',
          'auction_type', 'pricing_rule', 'market_objective']:
    e('MEC-0007', f, '')
e('MEC-0007', 'co_optimised', 'no')
e('MEC-0007', 'notes', MFR_NOTE)
w('MARKET_INFO_edits.csv', ['mechanism_id', 'field', 'old_value', 'new_value'], ed)

hdr = list(next(iter(mi.values())).keys())
new = {k: '' for k in hdr}
new.update(mechanism_id='MEC-0008', availability_payment='yes', availability_payment_unit='gbp_per_mw_h',
           notes=MFR_NOTE, record_status='proposed')
w('MARKET_INFO.csv', hdr, [[new[h] for h in hdr]])

S = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site '
     'content; copies for own use only. Facts and links only; definitions are paraphrased.')
src = [
    ['SRC-0255', 'Static Firm Frequency Response Guidance Document, version 1 (July 2026)', 'ORG-0001',
     'https://www.neso.energy/document/372476/download', 'primary', 'other', '2026-07 (v1; published 2026-07-16)',
     '2026-11-30', '',
     'PDF p.20 auction overview: standalone auction run independently of the Dynamic Response and Reserve auctions, '
     'closed double-sided, pay-as-clear, social welfare maximised, gate closure 11:00. PDF p.21 timing table: opens '
     '08:00 D-14, closes 11:00 D-1, results by 17:00 D-1, six auctions (one per EFA block). PDF p.23: bids sent as csv '
     'files to a dedicated mailbox. PDF p.45: six 4-hour service windows (EFA blocks), 23:00 to 23:00.', S],
    ['SRC-0256', 'Frequency Response Market Information Report, November 2023', 'ORG-0001',
     'https://neso.energy/document/321111/download', 'primary', 'other', '2023-11', '2026-11-30', '',
     'PDF p.9: SFFR is procured across the six EFA blocks, bids at least four hours and starting at 23:00, 03:00, '
     '07:00, 11:00, 15:00 or 19:00; gate closes at 11:00 on the EFA day before the Service Day; results by 17:00. '
     'Latest monthly report found on the NESO Static FFR page. Earlier reports (Jan to Mar 2023, e.g. '
     'https://neso.energy/document/321086/download) state the Auction Closing Time as 11:00 on the preceding EFA Day.',
     S],
    ['SRC-0257', 'Mandatory Frequency Response Prices (current, spreadsheet)', 'ORG-0001',
     'https://neso.energy/document/276961/download', 'primary', 'dataset', '', '2026-11-30', '',
     'Spreadsheet linked as current Mandatory Frequency Response Prices on the NESO MFR page (SRC-0121). Column '
     'headings per genset: Primary Price GBP/MW/h, Secondary GBP/MW/h, High Frequency GBP/MW/h. File carries no date '
     'of its own; prices not recorded here.', S],
]
w('SOURCES.csv', ['source_id', 'title', 'publisher', 'url', 'source_type', 'doc_type', 'version_or_date',
                  'accessed_date', 'archive_url', 'notes', 'reuse_terms'], src)

c = []


def cit(t, k, f, s, loc, sup, conf, note):
    c.append([t, k, f, s, loc, sup, conf, note])


for m in ['MEC-000%d' % i for i in range(1, 7)]:
    for f in ['min_trading_period_minutes', 'max_trading_period_minutes']:
        cit('market_info', m, f, 'SRC-0047', 'PDF p.27 (defined terms: Response Window)', 'supports', 'high',
            'A Response Window is each consecutive four-hour period starting at 23:00, so the traded block is 240 '
            'minutes. The earlier value of 30 matches the settlement period, not the traded block (R-088).')
    cit('market_info', m, 'gate_closure_time', 'SRC-0047', 'PDF p.18 (defined terms: Auction Closing Time)',
        'supports', 'high', 'Auction Closing Time is 14:00 on the EFA day before the Service Day; value confirmed '
        'unchanged.')
for f in ['min_trading_period_minutes', 'max_trading_period_minutes']:
    cit('market_info', 'MEC-0009', f, 'SRC-0255', 'PDF p.45 (service windows)', 'supports', 'high',
        'Static FFR is traded in six four-hour EFA-block windows a day, so 240 minutes.')
    cit('market_info', 'MEC-0009', f, 'SRC-0256', 'PDF p.9 (Submissions and Results)', 'supports', 'high',
        'Bids must span at least four hours in line with EFA blocks.')
    cit('market_info', 'MEC-0009', f, 'SRC-0050', 'PDF p.17 (defined terms: Auction)', 'supports', 'medium',
        'Six separate auctions a day, one for each EFA block (the rules do not state the block length; see SRC-0255).')
cit('market_info', 'MEC-0009', 'gate_closure_time', 'SRC-0255', 'PDF p.21 (auction timing table); PDF p.20',
    'supports', 'high', 'Gate closure 11:00 on D-1 (the rules defer the time to NESO publication). Contradicts the '
    'earlier 14:00.')
cit('market_info', 'MEC-0009', 'gate_closure_time', 'SRC-0256', 'PDF p.9', 'supports', 'medium',
    'Gate closes at 11:00 on the EFA day before the Service Day (2023 report, the latest found).')
cit('market_info', 'MEC-0009', 'gate_closure_time', 'SRC-0050', 'PDF p.17-19 (defined terms: Auction Closing Time)',
    'context', 'medium', 'Closing time is whatever NESO publishes in the Frequency Response Market Information '
    'Report, so the rules give no figure of their own.')
cit('market_info', 'MEC-0009', 'co_optimised', 'SRC-0255', 'PDF p.20 (auction overview)', 'supports', 'high',
    'Static FFR is a standalone auction run independently of the dynamic response and reserve auctions, so not '
    'co-optimised. Contradicts the earlier yes.')
cit('market_info', 'MEC-0009', 'co_optimised', 'SRC-0050', 'paras 7.2, 9.1-9.2', 'supports', 'medium',
    'A Buy Order and the clearing are for Static FFR in a single EFA block only.')
cit('market_info', 'MEC-0009', 'auction_type', 'SRC-0255', 'PDF p.20', 'supports', 'high',
    'Closed double-sided auction.')
cit('market_info', 'MEC-0009', 'pricing_rule', 'SRC-0255', 'PDF p.20', 'supports', 'high',
    'Pay-as-clear, one uniform price per service window.')
cit('market_info', 'MEC-0009', 'market_objective', 'SRC-0255', 'PDF p.20', 'supports', 'high',
    'Objective: maximise social welfare.')
cit('market_info', 'MEC-0009', 'notes', 'SRC-0255', 'PDF p.20', 'contradicts', 'medium',
    'The old note said co-optimised with Response and Reserve; the guidance says standalone. Note cleared.')
for m in ['MEC-0010', 'MEC-0011']:
    for f in ['min_trading_period_minutes', 'max_trading_period_minutes']:
        cit('market_info', m, f, 'SRC-0048', 'PDF p.24 (defined terms: QR Window)', 'supports', 'high',
            'A QR Window is each consecutive 30-minute period; value of 30 confirmed, no change.')
for f in ['market_structure', 'gate_closure_offset_days', 'gate_closure_time', 'min_trading_period_minutes',
          'max_trading_period_minutes', 'min_settlement_period_minutes', 'max_settlement_period_minutes',
          'auction_type', 'pricing_rule', 'market_objective']:
    cit('market_info', 'MEC-0007', f, 'SRC-0121', 'Provision and Submitted Data sections', 'contradicts', 'medium',
        'MFR is an obligation set by the Grid Code and connection agreement; generators submit holding prices monthly '
        '(5th to 15th working day). No daily auction, gate closure, traded block or clearing rule is described, so '
        'the value copied from the EAC rows is blanked. No source gives a settlement period for MFR.')
cit('market_info', 'MEC-0007', 'co_optimised', 'SRC-0039', 'Services procured', 'supports', 'medium',
    'The EAC page lists five co-optimised services (DC, DM, DR, BR, QR); MFR is not among them.')
cit('market_info', 'MEC-0007', 'co_optimised', 'SRC-0121', 'whole page', 'supports', 'medium',
    'No auction or EAC is mentioned for MFR.')
cit('market_info', 'MEC-0007', 'notes', 'SRC-0121', 'Submitted Data section', 'supports', 'high',
    'Generators submit holding-payment prices monthly through FRPS; the obligation is in the Grid Code (CC 8.1 / '
    'ECC 8.1) and the connection agreement.')
cit('market_info', 'MEC-0008', 'availability_payment', 'SRC-0121', 'Submitted Data section', 'supports', 'medium',
    'Providers receive holding payments at monthly submitted prices. Mapped to the availability payment flag (a '
    'holding payment pays for holding the capability); the page does not say FSM specifically, see question in '
    'proposal.')
cit('market_info', 'MEC-0008', 'availability_payment_unit', 'SRC-0257', 'Column headings', 'supports', 'medium',
    'Prices are in GBP per MW per hour (primary, secondary and high-frequency).')
cit('market_info', 'MEC-0008', 'notes', 'SRC-0121', 'Submitted Data section', 'supports', 'high',
    'Monthly holding prices through FRPS; obligation under the Grid Code and connection agreement.')
cit('market_info', 'MEC-0008', '*', 'SRC-0121', 'whole page', 'context', 'medium',
    'New MARKET_INFO row holds only the payment fields the source supports; all auction fields stay blank.')
rows = [['CIT-%06d' % (1300 + i)] + r for i, r in enumerate(c)]
assert len(rows) <= 100
w('CITATIONS.csv', ['citation_id', 'table_name', 'record_key', 'field_name', 'source_id', 'locator', 'support',
                    'confidence', 'quote_or_note'], rows)

# optional: deprecate the platform roles the sources contradict or do not support
w('optional/MECHANISM_ORG_ROLE_edits.csv', ['role_id', 'field', 'old_value', 'new_value'],
  [[r, 'record_status', 'proposed', 'deprecated'] for r in ['MOR-000020', 'MOR-000021', 'MOR-000024']])
print(len(ed), 'edits', len(rows), 'citations')
