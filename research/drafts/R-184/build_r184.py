"""Build R-184 drafts (EPEX GB rows MEC-0057..0061 refresh; Nord Pool GB continuous MEC-0066).
Run: python -I research/drafts/R-184/build_r184.py   (reads CSV/, never writes it)"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
TODAY = '2026-12-16'

def read(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))
def write(path, hdr, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n'); w.writerow(hdr)
        for r in rows: w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(hdr)])
    print('wrote', os.path.relpath(path, ROOT), len(rows))

DESC = {r['mechanism_id']: r['summary_paragraph'] for r in read('DESCRIPTION')}
MI = {r['mechanism_id']: r for r in read('MARKET_INFO')}

BR = 'SRC-1250'; GT = 'SRC-1251'
SRC = [
 dict(source_id=BR, title='Trading at EPEX SPOT, February 2026 (trading brochure)', publisher='ORG-0010',
  url='https://www.epexspot.com/sites/default/files/download_center_files/21-03-09_Trading%20Brochure.pdf', source_type='primary', doc_type='other',
  version_or_date='2026-02 (cover: February 2026; PDF created 12 February 2026)', accessed_date=TODAY, archive_url='',
  notes=('EPEX SPOT 11-page brochure, the current edition at this URL on 16 Dec 2026 (the file name is an old 2021 name). PDF p.5: GB 60 min day-ahead auction 9:20 GMT '
   '(moved from 11:00), GB 30 min day-ahead auction 15:30 GMT, one auction a day, 365 days a year, results from 9:30 and 15:45 GMT, price limits -9000 to 9000 GBP/MWh '
   '(15:30 auction -500 to 6000), tick 0.01 GBP/MWh and 0.1 MW. p.6: GB continuous trading 24/7 on M7, 30 minute contracts in GB, 60 minute contracts in all countries, '
   'GB lead time 15 minutes for 30 minute contracts, GB price limits -500 to 6000 GBP/MWh, ECC nominates to the TSO. p.7: GB 30 min intraday auctions coupled with Ireland, '
   'order book closes GB IDA 1 17:30 D-1 and GB IDA 2 08:00, results 18:00 D-1 and 08:30, order book opens 14 days ahead, limits -450 to 4500 GBP/MWh, GMT/BST. '
   'p.10: timeline graphic repeats 9:20 GMT, 15:30 GMT, GB IDA 1 17:30 and GB IDA 2 08:00. Replaces the 2024 edition (SRC-0194) as the source for these values; no GB value differs. '
   'Read from the PDF fetched directly (sha256 9db199d1282eedd4).'),
  reuse_terms='No reuse statement in the document; carries EPEX SPOT branding. Facts and links only; text paraphrased.'),
 dict(source_id=GT, title='Nord Pool General Terms, effective 17 February 2025', publisher='ORG-0011',
  url='https://www.nordpoolgroup.com/49184b/globalassets/download-center/rules-and-regulations/nord-pool-general-terms-17.02.2025.pdf', source_type='primary', doc_type='rulebook',
  version_or_date='2025-02-17 (effective date on the cover)', accessed_date=TODAY, archive_url='',
  notes=('Section 7-8 area (Day-ahead and Intraday Market definition): "With respect to the GB Market only" the Intraday Market offers trading through (a) the GB Continuous Intraday Market, '
   '(b) the SEM-GB IDA1 and/or SEM-GB IDA2 auctions and (c) any other intraday auction Nord Pool introduces; the Day-ahead Market offers the GB Auction (24 hourly periods) and the '
   'Half-hourly Auction (48 half-hourly periods). Shows the GB continuous market is part of Nord Pool\'s rulebook; it does not say whether anyone trades on it.'),
  reuse_terms='Document carries Nord Pool copyright; no reuse statement found. Facts and links only.'),
]

CIT = []
def cit(t, k, f, s, loc, sup, conf, note):
    CIT.append(['CIT-%06d' % (11500 + len(CIT)), t, k, f, s, loc, sup, conf, note])

IDA = {'MEC-0057': ('GB IDA 1', '17:30 on D-1 (results 18:00 D-1)'), 'MEC-0058': ('GB IDA 2', '08:00 on the delivery day (results 08:30)')}
for m, (nm, txt) in IDA.items():
    for f in ('gate_closure_offset_days', 'gate_closure_time', 'gate_closure_time_zone'):
        cit('market_info', m, f, BR, 'PDF p.7 (GB 30 min intraday coupled auctions) and p.10 timeline', 'supports', 'high',
            'February 2026 brochure: %s order book closes %s; timings are GMT/BST. Same as the 2024 edition.' % (nm, txt))
    cit('market_info', m, 'notes', BR, 'PDF p.7 and p.10', 'supports', 'high', 'Gate closure refreshed against the February 2026 EPEX brochure.')
    cit('description', m, 'summary_paragraph', BR, 'PDF p.7', 'supports', 'high',
        '%s: order book closes %s, 30 minute contracts, coupled with Ireland, order book opens 14 days ahead, limits -450 to 4500 GBP/MWh, ticks 0.01 and 0.1, ECC clearing.' % (nm, txt))
    cit('mechanism', m, 'status', BR, 'PDF p.7 (GB 30 min intraday coupled auctions: "takes place twice a day, every single day of the year in GB")', 'supports', 'medium',
        'EPEX February 2026 brochure presents the GB intraday auctions as running; evidence dated February 2026.')
for m, t, h in (('MEC-0059', '09:20 GMT on D-1', '9:30'), ('MEC-0060', '15:30 GMT on D-1', '15:45')):
    for f in ('gate_closure_offset_days', 'gate_closure_time', 'gate_closure_time_zone'):
        cit('market_info', m, f, BR, 'PDF p.5 (Local GB 60 min Day-Ahead Auction at 9:20 and 30 min at 15:30) and p.10 timeline', 'supports', 'high',
            'February 2026 brochure: the auction runs at %s, results from %s GMT; the time is labelled GMT. Same as the 2024 edition.' % (t, h))
    cit('market_info', m, 'notes', BR, 'PDF p.5', 'supports', 'high', 'Gate closure refreshed against the February 2026 EPEX brochure.')
    cit('description', m, 'summary_paragraph', BR, 'PDF p.5', 'supports', 'high',
        'Auction at %s, results from %s GMT, once a day 365 days a year; price limits and ticks as in the description.' % (t, h))
    cit('mechanism', m, 'status', BR, 'PDF p.5 ("An auction takes place once a day, 365 days a year")', 'supports', 'medium',
        'EPEX February 2026 brochure presents the GB day-ahead auctions as running; evidence dated February 2026.')
cit('market_info', 'MEC-0061', 'gate_closure_lead_minutes', BR, 'PDF p.6 (Lead time, GB)', 'supports', 'high',
    'February 2026 brochure: GB lead time is 15 minutes for 30 minute contracts (time between end of trading and delivery start). Same as the 2024 edition.')
cit('description', 'MEC-0061', 'summary_paragraph', BR, 'PDF p.6', 'supports', 'high',
    'Continuous trading 24/7 on M7; 30 minute contracts in GB and 60 minute contracts in all countries; GB lead time 15 minutes; GB limits -500 to 6000 GBP/MWh; ECC nominates to the TSO.')
cit('mechanism', 'MEC-0061', 'status', BR, 'PDF p.6 (Continuous Markets; 30 minute contracts: BE, CH, DE, GB, NL, FR)', 'supports', 'medium',
    'EPEX February 2026 brochure lists GB among the continuous markets; evidence dated February 2026.')
for m in ('MEC-0059',):
    cit('mechanism', m, 'status', 'SRC-0401', 'Page header (last update 14 December 2026)', 'supports', 'high',
        'Re-confirmed: the saved results page shows GB DAA 1 (60\') results published on 14 December 2026 for delivery 15 December 2026 (already cited as CIT-003024; no change).')
CIT.pop()  # drop duplicate-ish MEC-0059 re-citation: already cited
for f in ('status',):
    cit('mechanism', 'MEC-0066', f, GT, 'Section on the Day-ahead and Intraday Markets, "With respect to the GB Market only"', 'supports', 'low',
        'The General Terms in force from 17 Feb 2025 list the GB Continuous Intraday Market as one of the Nord Pool intraday markets. This shows the market is in the rulebook, not that anyone trades on it today.')
cit('mechanism', 'MEC-0066', 'status', 'SRC-0195', 'Section 1 (the Intraday Market and its GB auctions)', 'context', 'low',
    'The September 2025 Intraday Market Regulations cover continuous trading and name the SEM-GB IDA1/IDA2 auctions for GB; they do not mention GB continuous volumes.')
cit('mechanism', 'MEC-0066', 'status', 'SRC-0008', 'Page text ("Nord Pool also offers intraday trading in the UK")', 'supports', 'low',
    'Nord Pool\'s intraday trading page (undated) says it also offers intraday trading in the UK; read again on 2026-12-16, no closure notice found.')

# ---- DESCRIPTION edits
DE = []
def de(m, new):
    DE.append([m, 'summary_paragraph', DESC[m], new])
for m in ('MEC-0057', 'MEC-0058', 'MEC-0059', 'MEC-0060'):
    t = DESC[m]; assert "EPEX's 2024 trading brochure" in t
    de(m, t.replace("EPEX's 2024 trading brochure", "EPEX's February 2026 trading brochure"))
t = DESC['MEC-0061']
new = t.replace("In GB it trades 30-minute contracts, with a lead time of 15 minutes between the end of trading and the start of delivery, and prices are limited to between -500 and 6000 GBP/MWh (EPEX's 2024 trading brochure).",
  "In GB it trades 30-minute contracts (the 15-minute lead time between the end of trading and the start of delivery applies to these) and, as in every EPEX country, 60-minute contracts; prices are limited to between -500 and 6000 GBP/MWh (EPEX's February 2026 trading brochure).")
assert new != t; de('MEC-0061', new)

# ---- MARKET_INFO notes edits
ME = []
for m in ('MEC-0057', 'MEC-0058', 'MEC-0059', 'MEC-0060'):
    t = MI[m]['notes']; assert "July 2024 brochure" in t
    ME.append([m, 'notes', t, t.replace("Gate closure is from EPEX's July 2024 brochure", "Gate closure is from EPEX's February 2026 brochure (the July 2024 edition gave the same time)")])
    assert ME[-1][3] != t

# ---- main outputs
h = lambda n: header(n)
write(os.path.join(HERE, 'SOURCES.csv'), h('SOURCES'), SRC)
write(os.path.join(HERE, 'CITATIONS.csv'), h('CITATIONS'), CIT)
write(os.path.join(HERE, 'DESCRIPTION_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], DE)
write(os.path.join(HERE, 'MARKET_INFO_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], ME)

# ---- optional: bump status_as_of for the four EPEX rows not yet re-dated
O = os.path.join(HERE, 'optional')
MECH = {r['mechanism_id']: r for r in read('MECHANISM')}
rows = [[m, 'status_as_of', MECH[m]['status_as_of'], TODAY] for m in ('MEC-0057', 'MEC-0058', 'MEC-0060', 'MEC-0061')]
write(os.path.join(O, 'bump_status_as_of', 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], rows)
c2 = [['CIT-%06d' % (11800 + i), 'mechanism', m, 'status_as_of', BR, 'PDF p.5-7', 'supports', 'medium',
       'Date the current EPEX brochure (February 2026 edition) was read on EPEX\'s site; no later EPEX publication was readable.'] for i, m in enumerate(('MEC-0057', 'MEC-0058', 'MEC-0060', 'MEC-0061'))]
write(os.path.join(O, 'bump_status_as_of', 'CITATIONS.csv'), h('CITATIONS'), c2)
# optional: continuous trading period 30..60 for MEC-0061
rows = [['MEC-0061', 'min_trading_period_minutes', '', '30'], ['MEC-0061', 'max_trading_period_minutes', '', '60']]
write(os.path.join(O, 'continuous_trading_period', 'MARKET_INFO_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], rows)
c3 = [['CIT-%06d' % (11810 + i), 'market_info', 'MEC-0061', f, BR, 'PDF p.6 (Tradable Contracts)', 'supports', 'medium',
       'Brochure lists 30 minute contracts for GB and 60 minute contracts for all countries (15 minute not in GB). It also mentions block contracts on M7 without saying whether GB has them, so the maximum is the longest named contract.'] for i, f in enumerate(('min_trading_period_minutes', 'max_trading_period_minutes'))]
write(os.path.join(O, 'continuous_trading_period', 'CITATIONS.csv'), h('CITATIONS'), c3)
# optional: MEC-0066 status_as_of
write(os.path.join(O, 'mec0066_status_as_of', 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], [['MEC-0066', 'status_as_of', '', TODAY]])
write(os.path.join(O, 'mec0066_status_as_of', 'CITATIONS.csv'), h('CITATIONS'), [['CIT-011820', 'mechanism', 'MEC-0066', 'status_as_of', GT, 'Cover and GB Market provisions', 'supports', 'low',
  'Date the rulebook (General Terms effective 17 Feb 2025, still the current version found) was re-read; the market is in the rulebook but no volume or notice shows it trading.']])
