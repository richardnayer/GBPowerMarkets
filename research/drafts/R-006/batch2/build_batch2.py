import csv
D = 'c:/Users/richn/code/GBPowerMarkets/research/drafts/R-006/batch2/'


def w(name, hdr, rows):
    with open(D + name, 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f, lineterminator='\r\n')
        c.writerow(hdr)
        c.writerows(rows)


T = ("NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site "
     "content; copies for own use only. Facts and links only; definitions are paraphrased.")
P = 'ORG-0001'
src = [
    ('SRC-0168', 'Static Firm Frequency Response (SFFR) (NESO web page)',
     'https://www.neso.energy/industry-information/balancing-services/frequency-response-services/static-firm-frequency-response-sffr',
     'webpage', '',
     'States that SFFR is procured through a daily tender process after prequalification on the Single Markets Platform; Static FFR Procurement Rules and Service Terms published 13 Jul 2026, effective 31 Jul 2026. No closure mentioned. Read 24 November 2026.'),
    ('SRC-0169', 'Slow Reserve (NESO web page)',
     'https://www.neso.energy/industry-information/balancing-services/reserve-services/slow-reserve',
     'webpage', '',
     'Ofgem approval of Slow Reserve service terms and procurement rules (9 Oct 2025), go-live notice and transition plan, March 2026 pre-go-live webinars, linked-window guidance for positive Slow Reserve. The page text does not state the go-live date. Read 24 November 2026.'),
    ('SRC-0170', 'Slow Reserve Go-Live Notice (NESO document, 16 March 2026)',
     'https://www.neso.energy/document/378736/download', 'decision', '2026-03-16',
     'Designation notice under the Slow Reserve Procurement Rules, listed on the NESO Slow Reserve page as the Go-Live Notice. The PDF text could not be extracted in this run (compressed fonts); the go-live date of 31 March 2026 and first auction opening of 17 March 2026 come from a search-engine summary of the notice and must be checked at review.'),
    ('SRC-0171', 'Distributed ReStart (NESO project page)',
     'https://www.neso.energy/future-energy/projects/distributed-restart', 'webpage', '',
     'Project ran January 2019 to October 2023 and met all agreed objectives and deliverables; closedown report published; a follow-on Redhouse trial report still to come. Read 24 November 2026.'),
    ('SRC-0172', 'Restoration Services (NESO web page)',
     'https://www.neso.energy/industry-information/balancing-services/system-security-services/restoration-services',
     'webpage', '',
     'Regional restoration tenders (Northern, South East, South West and Midlands, one-off nationwide wind) that use Distributed ReStart learnings; 2026 voluntary RFI on future market design; ESR Standard compliance deadline 31 December 2026. Gives no status for ESRE. Read 24 November 2026.'),
    ('SRC-0173', 'Trading (NESO web page)',
     'https://www.neso.energy/industry-information/balancing-services/trading', 'webpage', '',
     'NESO forward and interconnector trades before the Balancing Mechanism; trade data refreshed every ten minutes; notice of an interconnector trading restriction for NESO (market notice file dated 14 May 2026, scope not read). Read 24 November 2026.'),
]
w('SOURCES.csv', ['source_id', 'title', 'publisher', 'url', 'source_type', 'doc_type', 'version_or_date',
                  'accessed_date', 'archive_url', 'notes', 'reuse_terms'],
  [[s, t, P, u, 'primary', d, v, '2026-11-24', '', n, T] for s, t, u, d, v, n in src])

AS = '2026-11-24'
dcs = ("SRC-0120", "Whole page", "supports", "medium",
       "Page describes DC, DM and DR as services whose auctions run daily on the EAC platform; Response Services Procurement Rules v6 and Service Terms effective 31 July 2026 are listed; no closure or suspension mentioned. The page does not use the word live, so medium.")
mfr = ("SRC-0121", "Whole page", "supports", "medium",
       "Page describes MFR as an ongoing obligation (providers submit capabilities at prequalification; 2026-27 frequency response volumes listed). It does not name LFSM or FSM and does not use the word live, so medium.")
sffr = ("SRC-0168", "Whole page", "supports", "high",
        "SFFR is procured through a daily tender process; procurement rules and service terms effective 31 July 2026; no closure mentioned.")
qr = ("SRC-0128", "Phase 1 section", "supports", "high",
      "Phase one of Quick Reserve went live on the EAC platform on 19 November 2024; Procurement Rules v4 effective 31 March 2026 listed. Phase 2 go-live date not stated on the page.")
sr = ("SRC-0169", "Whole page", "supports", "medium",
      "Ofgem approved the service terms and procurement rules on 9 October 2025; go-live notice and transition plan published; March 2026 pre-go-live webinars; linked-window guidance issued. The page text does not state the go-live date.")
sr2 = ("SRC-0148", "Replacement notice", "supports", "high",
       "The STOR page says STOR has been replaced by Slow Reserve, so Slow Reserve is running.")
br = ("SRC-0147", "Whole page", "supports", "medium",
      "Page describes Balancing Reserve in the present tense (day-ahead procurement of regulating reserve, existing providers section, procurement rules v3 effective 31 March 2026). No go-live or last-auction date given.")
cl = []


def add(m, field, s, loc, sup, conf, note):
    cl.append((m, field, s, loc, sup, conf, note))


for m in ['MEC-0001', 'MEC-0002', 'MEC-0003', 'MEC-0004', 'MEC-0005', 'MEC-0006']:
    add(m, 'status', *dcs)
for m in ['MEC-0007', 'MEC-0008']:
    add(m, 'status', *mfr)
add('MEC-0009', 'status', *sffr)
for m in ['MEC-0010', 'MEC-0011']:
    add(m, 'status', *qr)
for m in ['MEC-0012', 'MEC-0013']:
    add(m, 'status', *sr)
    add(m, 'status', *sr2)
for m in ['MEC-0014', 'MEC-0015']:
    add(m, 'status', *br)
add('MEC-0016', 'status', 'SRC-0148', 'Notice at top of page', 'supports', 'high',
    'NESO has now ceased all procurement of STOR; last auction 30 March 2026 for the operational day 31 March 05:00 to 1 April 05:00; the service has been replaced by Slow Reserve. Contradicts the old value live.')
add('MEC-0017', 'status', 'SRC-0149', 'Closure notice', 'context', 'high',
    'Page still gives the closure in the future tense (will cease at 23:00 on Friday 17 April 2026) although the date has passed, and says OFR has been replaced by Quick Reserve. No source confirms the closure happened, so live is kept and status_as_of left blank.')
add('MEC-0025', 'status', 'SRC-0171', 'Project summary', 'supports', 'medium',
    'Project ran January 2019 to October 2023 and met all agreed objectives; a closedown report is published. This is a completed innovation project, not an operating market, so live contradicts the source. Learnings feed the restoration tenders (SRC-0172).')
add('MEC-0025', 'status', 'SRC-0172', 'Distributed ReStart section', 'context', 'medium',
    'Restoration tenders incorporate Distributed ReStart learnings; the restoration tenders themselves are a separate service.')
add('MEC-0026', 'status', 'SRC-0037', 'Whole page', 'supports', 'medium',
    'Page describes the Balancing Mechanism as a continuously open market with bids, offers and instructions issued 24/7, in the present tense. The page is undated.')
add('MEC-0027', 'status', 'SRC-0173', 'Whole page', 'supports', 'medium',
    'Page lists upcoming and historic trades and says new trade data is pulled every ten minutes. A notice of an interconnector trading restriction for NESO (14 May 2026; scope not read) is shown, so activity may be limited.')
add('MEC-0028', 'status', 'SRC-0160', 'Whole page', 'supports', 'high',
    'DFS became year-round on 27 Nov 2024 and was expanded on 9 April 2026; DFS Market Information Report of August 2026 and Participation Guidance v18 (10 Aug 2026) are listed. From 7 Oct 2026 it also procures constraint management actions.')
asof = {'MEC-%04d' % i for i in range(1, 17)} | {'MEC-0025', 'MEC-0026', 'MEC-0027', 'MEC-0028'}
rows = []
n = 866
for m, f, s, loc, sup, conf, note in cl:
    rows.append(['CIT-%06d' % n, 'mechanism', m, f, s, loc, sup, conf, note])
    n += 1
first = {}
for m, f, s, loc, sup, conf, note in cl:
    first.setdefault(m, s)
for m in sorted(asof):
    rows.append(['CIT-%06d' % n, 'mechanism', m, 'status_as_of', first[m], 'Whole page', 'supports', 'high',
                 'Date the page was read.'])
    n += 1
print('last CIT', n - 1)
w('CITATIONS.csv', ['citation_id', 'table_name', 'record_key', 'field_name', 'source_id', 'locator', 'support',
                    'confidence', 'quote_or_note'], rows)

ed = []
for m in sorted(asof):
    if m in ('MEC-0016', 'MEC-0025'):
        ed.append([m, 'status', 'live', 'closed'])
    ed.append([m, 'status_as_of', '', AS])
w('MECHANISM_edits.csv', ['mechanism_id', 'field', 'old_value', 'new_value'], ed)

mh = ['milestone_id', 'mechanism_id', 'sub_market_id', 'milestone_type', 'milestone_date', 'date_precision',
      'date_status', 'source_id', 'notes', 'record_status', 'last_verified_date', 'last_verified_by']
ms = [
    ('MIL-000012', 'MEC-0010', 'launched', '2024-11-19', 'day', 'actual', 'SRC-0128', 'Phase one of Quick Reserve went live on the EAC platform (Phase 2, with more participants, followed later).'),
    ('MIL-000013', 'MEC-0011', 'launched', '2024-11-19', 'day', 'actual', 'SRC-0128', 'Phase one of Quick Reserve went live on the EAC platform.'),
    ('MIL-000014', 'MEC-0012', 'launched', '2026-03-31', 'day', 'actual', 'SRC-0170', 'Slow Reserve go-live date set by NESO notice of 16 March 2026 (first co-optimised auction 31 March 2026). Date taken from a summary of the notice; check at review.'),
    ('MIL-000015', 'MEC-0013', 'launched', '2026-03-31', 'day', 'actual', 'SRC-0170', 'Slow Reserve go-live date set by NESO notice of 16 March 2026. Date taken from a summary of the notice; check at review.'),
    ('MIL-000016', 'MEC-0016', 'closed', '2026-04-01', 'day', 'actual', 'SRC-0148', 'Last STOR auction held 30 March 2026 for the operational day ending 05:00 on 1 April 2026; NESO has ceased all STOR procurement.'),
    ('MIL-000017', 'MEC-0025', 'launched', '2019-01-01', 'month', 'actual', 'SRC-0171', 'Distributed ReStart project start (January 2019).'),
    ('MIL-000018', 'MEC-0025', 'closed', '2023-10-01', 'month', 'actual', 'SRC-0171', 'Distributed ReStart project ended (October 2023, closedown report published).'),
]
w('MILESTONE.csv', mh, [[a, b, '', c, d, e, f, g, h, 'proposed', '', ''] for a, b, c, d, e, f, g, h in ms])
rh = ['relationship_id', 'from_mechanism_id', 'to_mechanism_id', 'relationship_type', 'valid_from', 'valid_to',
      'source_id', 'notes', 'record_status', 'last_verified_date', 'last_verified_by']
rl = [
    ('REL-0044', 'MEC-0012', 'MEC-0016', 'SRC-0148', 'NESO STOR page: the service has been replaced by Slow Reserve. Valid_from left blank (no source date for the replacement).'),
    ('REL-0045', 'MEC-0013', 'MEC-0016', 'SRC-0148', 'As REL-0044 (Slow Reserve covers both directions).'),
    ('REL-0046', 'MEC-0010', 'MEC-0017', 'SRC-0149', 'NESO fast reserve page: OFR has now been replaced by Quick Reserve. Valid_from left blank.'),
    ('REL-0047', 'MEC-0011', 'MEC-0017', 'SRC-0149', 'As REL-0046.'),
]
w('MECHANISM_RELATIONSHIP.csv', rh, [[a, b, c, 'replaces', '', '', d, e, 'proposed', '', ''] for a, b, c, d, e in rl])
