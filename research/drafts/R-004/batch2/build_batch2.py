#!/usr/bin/env python3
"""R-004 batch 2: draft CSVs (DESCRIPTION, SOURCES, CITATIONS, MILESTONE) and a scratch copy of CSV/.

  python research/drafts/R-004/batch2/build_batch2.py --scratch build/scratch_r004_b2
  python scripts/validate.py --package build/scratch_r004_b2/datapackage.json

Never writes into CSV/.
"""
import argparse
import csv
import io
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
TERMS = ("NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site "
         "content; copies for own use only. Facts and links only; definitions are paraphrased.")
BR, STOR, OFR, MWD = 'SRC-0147', 'SRC-0148', 'SRC-0149', 'SRC-0150'
B = 'https://www.neso.energy/industry-information/balancing-services/'


def src(i, t, u, n):
    return dict(source_id=i, title=t, publisher='ORG-0001', url=u, source_type='primary', doc_type='webpage',
                version_or_date='', accessed_date='2026-11-24', archive_url='', notes=n, reuse_terms=TERMS)


SOURCES = [
    src(BR, 'Balancing Reserve (NESO web page)', B + 'reserve-services/balancing-reserve',
        'NESO page for Positive and Negative Balancing Reserve: purpose (firm reserve at day ahead, before the day-ahead energy market), headroom and footroom, availability price submission and a single clearing price per service window in GBP/MW/hour, utilisation payment through Bid Offer Acceptances, BM Unit and 1 MW eligibility, Procurement Rules v3 effective 31 March 2026, Service Terms v2 published 14 October 2025. The page gives no start date, end date or contract length and shows no date of its own.'),
    src(STOR, 'Short term operating reserve (STOR) (NESO web page)', B + 'reserve-services/short-term-operating-reserve-stor',
        'NESO page for STOR: 3 MW minimum (aggregation allowed), 20 minute response, two hour delivery, 1,200 minute recovery, daily pay-as-clear auction for one-day contracts from 1 April 2021, committed windows, availability and utilisation payments. States that NESO has stopped buying STOR, the last auction was held on 30 March 2026 and Slow Reserve replaces it. The page shows no date of its own.'),
    src(OFR, 'Fast reserve (NESO web page)', B + 'reserve-services/fast-reserve',
        'NESO page for Optional Fast Reserve: 25 MW minimum, delivery start within 2 minutes, ramp above 25 MW per minute, 15 minute sustain, within-day procurement, availability fee (GBP/hour) and utilisation payment (GBP/MWh). States that OFR ceases operation at 23:00 on Friday 17 April 2026 (originally due December 2025) and is replaced by Quick Reserve. The page shows no date of its own.'),
    src(MWD, 'Megawatt Dispatch (NESO web page)', B + 'system-security-services/megawatt-dispatch',
        'NESO page for MW Dispatch: transmission constraint management service using distributed energy resources, developed through regional programmes with NGED (south west England) and UKPN (south-east coast), complements the Balancing Mechanism, registration through the Single Market Platform. The page does not state minimum size, payment mechanism or go-live date; it lists documents from 2021 to 2026 (latest 12 June 2026) and shows no date of its own.'),
]

DESC = {
    'MEC-0014': ("Positive Balancing Reserve is a NESO service that buys headroom, meaning spare capacity to increase output, "
                 "on a firm basis at day ahead. Procuring it before the day-ahead energy market keeps the capacity from being "
                 "sold to continental markets over the interconnectors. Providers submit availability prices for the service "
                 "windows they want, NESO sets one clearing price per window in GBP per MW per hour, and providers also receive "
                 "a utilisation payment when NESO instructs delivery through a Bid Offer Acceptance. Providers must be BM Units "
                 "able to deliver at least 1 MW."),
    'MEC-0015': ("Negative Balancing Reserve is a NESO service that buys footroom, meaning spare capacity to reduce output, "
                 "on a firm basis at day ahead, ahead of the day-ahead energy market. Providers submit availability prices for "
                 "the service windows they want, NESO sets one clearing price per window in GBP per MW per hour, and providers "
                 "receive a utilisation payment when instructed through a Bid Offer Acceptance. Providers must be BM Units able "
                 "to deliver at least 1 MW."),
    'MEC-0016': ("Short Term Operating Reserve was a NESO service that bought extra active power from generation or demand "
                 "reduction, with a minimum size of 3 MW (aggregation allowed), a 20 minute response time and at least two hours "
                 "of delivery. From 1 April 2021 it was bought in a daily pay-as-clear auction for one-day contracts, with an "
                 "availability payment for committed windows and a utilisation payment for energy delivered. NESO stopped buying "
                 "it after the auction of 30 March 2026, and Slow Reserve replaces it."),
    'MEC-0017': ("Optional Fast Reserve was a within-day NESO service that quickly raised generation or cut demand to control "
                 "frequency changes. Providers needed at least 25 MW, had to start delivering within 2 minutes of instruction, "
                 "ramp faster than 25 MW per minute and sustain output for at least 15 minutes. They received an availability "
                 "fee in GBP per hour plus a utilisation payment in GBP per MWh. NESO scheduled the service to cease at 23:00 "
                 "on 17 April 2026, and Quick Reserve replaces it."),
    'MEC-0018': ("Megawatt Dispatch is a NESO transmission constraint management service that uses distributed energy "
                 "resources to help manage power flows on the transmission network. It is being developed through regional "
                 "programmes with NGED in south west England and UKPN on the south-east coast, and is designed to sit "
                 "alongside the Balancing Mechanism rather than replace it. Providers register through NESO's Single Market "
                 "Platform."),
}

C = [
    ('MEC-0014', BR, 'Overview, procurement and eligibility sections', 'high',
     'Headroom service procured firm at day ahead before the day-ahead energy market; single clearing price per service window in GBP/MW/hour; utilisation payment via BOA; BM Unit and at least 1 MW.'),
    ('MEC-0015', BR, 'Overview, procurement and eligibility sections', 'high',
     'Footroom service procured firm at day ahead; single clearing price per window in GBP/MW/hour; utilisation payment via BOA; BM Unit and at least 1 MW.'),
    ('MEC-0016', STOR, 'Status, requirements, procurement and payments sections', 'high',
     '3 MW minimum, 20 minute response, two hour duration; daily pay-as-clear auction for one-day contracts from 1 April 2021; availability and utilisation payments; last auction 30 March 2026; replaced by Slow Reserve.'),
    ('MEC-0017', OFR, 'Service description, procurement and status sections', 'high',
     '25 MW minimum, 2 minute start, ramp above 25 MW/min, 15 minute sustain; availability fee GBP/hour and utilisation payment GBP/MWh; ceases 23:00 on 17 April 2026; replaced by Quick Reserve.'),
    ('MEC-0018', MWD, 'Introduction and regional programme sections', 'high',
     'Transmission constraint management service using DER; NGED south west and UKPN south-east coast programmes; complements the BM; registration via the Single Market Platform. Live status and payment terms are not stated on the page.'),
]

# (mechanism, type, date, date_status, source, note)
MIL = [
    ('MEC-0016', 'auction_held', '2026-03-30', 'actual', STOR,
     'Last STOR day-ahead auction, for the operational day 31 March 2026 05:00 to 1 April 2026 05:00. NESO has stopped buying STOR; Slow Reserve replaces it.'),
    ('MEC-0017', 'closed', '2026-04-17', 'actual', OFR,
     'OFR scheduled to cease at 23:00 (NESO page; originally due December 2025, extended to support the transition); replaced by Quick Reserve. The page states the scheduled time; the cessation itself was not independently confirmed.'),
]


def rd(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        r = list(csv.reader(f))
    return r[0], r[1:]


def wr(p, h, rows):
    b = io.StringIO()
    w = csv.writer(b, lineterminator='\r\n')
    w.writerow(h)
    w.writerows(rows)
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        f.write(b.getvalue())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scratch', required=True)
    a = ap.parse_args()
    scratch = os.path.abspath(os.path.join(ROOT, a.scratch))
    if scratch.rstrip('\\/') == os.path.abspath(os.path.join(ROOT, 'CSV')):
        sys.exit('refusing to write into CSV/')
    cit_h, _ = rd(os.path.join(ROOT, 'CSV', 'CITATIONS.csv'))
    desc_h, _ = rd(os.path.join(ROOT, 'CSV', 'DESCRIPTION.csv'))
    assert desc_h == ['mechanism_id', 'summary_paragraph', 'record_status', 'last_verified_date', 'last_verified_by']
    desc = [[m, t, 'proposed', '', ''] for m, t in DESC.items()]
    n = 806   # CIT-000807 is the first reserved ID
    cits = []
    for (m, s, loc, conf, note) in C:
        n += 1
        cits.append([f'CIT-{n:06d}', 'description', m, 'summary_paragraph', s, loc, 'supports', conf, note])
    mh, _ = rd(os.path.join(ROOT, 'CSV', 'MILESTONE.csv'))
    mil = []
    k = 2   # MIL-000003 is the first reserved ID
    for (m, t, d, st, s, note) in MIL:
        k += 1
        mil.append([f'MIL-{k:06d}', m, '', t, d, 'day', st, s, note, 'proposed', '', ''])
        n += 1
        cits.append([f'CIT-{n:06d}', 'milestone', f'MIL-{k:06d}', 'milestone_date', s, 'Status section', 'supports',
                     'high', note.split('.')[0] + '.'])
    sh = list(SOURCES[0].keys())
    srows = [[s[x] for x in sh] for s in SOURCES]
    wr(os.path.join(HERE, 'DESCRIPTION.csv'), desc_h, desc)
    wr(os.path.join(HERE, 'SOURCES.csv'), sh, srows)
    wr(os.path.join(HERE, 'CITATIONS.csv'), cit_h, cits)
    wr(os.path.join(HERE, 'MILESTONE.csv'), mh, mil)
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    shutil.copytree(os.path.join(ROOT, 'CSV'), scratch)
    for name, rows in [('DESCRIPTION', desc), ('SOURCES', srows), ('CITATIONS', cits), ('MILESTONE', mil)]:
        p = os.path.join(scratch, name + '.csv')
        hh, ex = rd(p)
        wr(p, hh, ex + rows)
    print(len(desc), 'DESCRIPTION', len(srows), 'SOURCES', len(cits), 'CITATIONS', len(mil), 'MILESTONE')


main()
