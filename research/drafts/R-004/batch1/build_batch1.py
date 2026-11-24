#!/usr/bin/env python3
"""R-004 batch 1: write the draft CSVs (DESCRIPTION, SOURCES, CITATIONS) and apply them to a scratch copy of CSV/.

  python research/drafts/R-004/batch1/build_batch1.py --scratch build/scratch_r004_b1
  python scripts/validate.py --package build/scratch_r004_b1/datapackage.json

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
TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site '
         'content; copies for own use only. Facts and links only; definitions are paraphrased.')
DYN, MFR = 'SRC-0120', 'SRC-0121'
RULES, SFFR, GC = 'SRC-0047', 'SRC-0050', 'SRC-0038'

SOURCES = [
    dict(source_id=DYN, title='Dynamic Services (DC/DM/DR)', publisher='ORG-0001',
         url='https://neso.energy/industry-information/balancing-services/Frequency-Response-Services/Dynamic-Regulation',
         source_type='primary', doc_type='webpage', version_or_date='', accessed_date='2026-11-24', archive_url='',
         notes='NESO page for Dynamic Containment, Moderation and Regulation: pre-fault versus post-fault roles, maximum initiation time, time to full delivery and delivery duration for each service, daily EAC auctions, registration through the Single Markets Platform. The page shows no date of its own; it lists Response Services Procurement Rules v6 and Service Terms dated 23 July 2026 as current.',
         reuse_terms=TERMS),
    dict(source_id=MFR, title='Mandatory and Commercial Frequency Response (MFR/CFR)', publisher='ORG-0001',
         url='https://neso.energy/industry-information/balancing-services/Frequency-Response-Services/Mandatory-Frequency-Response',
         source_type='primary', doc_type='webpage', version_or_date='', accessed_date='2026-11-24', archive_url='',
         notes='NESO page on Mandatory Frequency Response: who must provide it (power stations above network-specific size thresholds, set in the connection agreement), 3-5% governor droop, Mandatory Services Agreement, Commercial Services Agreement for response beyond the obligation, monthly holding-price submission through the Frequency Response Price Submission System, Grid Code CC 8.1/ECC 8.1 and CUSC section 4.1.3. The page shows no date of its own.',
         reuse_terms=TERMS),
]

DC = ('{n} is the {half}-frequency half of NESO\'s post-fault Dynamic Containment service, which limits the movement of '
      'system frequency after a sudden loss of generation or demand. A provider must start changing its output or demand '
      'within 0.5 seconds of the frequency change, reach full delivery within 1 second and be able to sustain it for 15 '
      'minutes. NESO buys the service in daily auctions on its EAC platform, with one clearing price for each four-hour '
      'EFA window.')
DM = ('{n} is the {half}-frequency half of NESO\'s Dynamic Moderation service, a fast-acting pre-fault service aimed at '
      'particularly volatile periods. It has the same speed requirements as Dynamic Containment (start within 0.5 seconds, '
      'full delivery within 1 second) but providers must be able to sustain delivery for 30 minutes. NESO buys it in daily '
      'auctions on its EAC platform, with one clearing price for each four-hour EFA window.')
DR = ('{n} is the {half}-frequency half of NESO\'s Dynamic Regulation service, the slower, standard pre-fault frequency '
      'response product that keeps frequency close to 50 Hz in normal operation. A provider must start responding within '
      '2 seconds, reach full delivery within 10 seconds and be able to sustain delivery for 60 minutes. NESO buys it in '
      'daily auctions on its EAC platform, with one clearing price for each four-hour EFA window.')
DESC = {
    'MEC-0001': DC.format(n='Dynamic Containment (High)', half='high'),
    'MEC-0002': DC.format(n='Dynamic Containment (Low)', half='low'),
    'MEC-0003': DM.format(n='Dynamic Moderation (High)', half='high'),
    'MEC-0004': DM.format(n='Dynamic Moderation (Low)', half='low'),
    'MEC-0005': DR.format(n='Dynamic Regulation (High)', half='high'),
    'MEC-0006': DR.format(n='Dynamic Regulation (Low)', half='low'),
    'MEC-0007': ('Mandatory Frequency Response in Limited Frequency Sensitive Mode. Mandatory Frequency Response is an '
                 'obligation on larger power stations, set out in their connection agreement and the Grid Code, rather '
                 'than a service bought in an auction. The Grid Code defines Limited Frequency Sensitive Mode as an '
                 'operating mode in which output does not react to frequency until it rises above 50.4 Hz, after which the '
                 'unit must provide limited high-frequency response by cutting output. Generators set their own holding '
                 'prices for commercial response each month through NESO\'s Frequency Response Price Submission System.'),
    'MEC-0008': ('Mandatory Frequency Response in Frequency Sensitive Mode. Mandatory Frequency Response is an obligation '
                 'on larger power stations, set out in their connection agreement and the Grid Code, rather than a service '
                 'bought in an auction; providers need a 3-5% governor droop and continuous modulation through their '
                 'automatic governing systems. The Grid Code defines Frequency Sensitive Mode as an operating mode in which '
                 'output moves automatically with system frequency, in the direction that helps return frequency to '
                 'target, by providing primary, secondary and/or high-frequency response. Generators set their own holding '
                 'prices for commercial response each month through NESO\'s Frequency Response Price Submission System.'),
    'MEC-0009': ('Static Firm Frequency Response is a non-dynamic frequency response service: when system frequency falls '
                 'to a trigger level, a relay automatically cuts the provider\'s demand or raises its generation by a fixed '
                 'amount. NESO buys it in daily auctions run separately for each of the six four-hour EFA blocks of a '
                 'service day, and providers receive an availability payment at the market clearing price for each block '
                 'they win. Pre-qualification requires a constant level of demand or generation, relay-based automatic '
                 'operation and acceptable metering.'),
}
DYN_NOTE = {
    'MEC-0001': 'Post-fault service; 0.5 s initiation, 1 s to full delivery, 15 min duration.',
    'MEC-0002': 'Post-fault service; 0.5 s initiation, 1 s to full delivery, 15 min duration.',
    'MEC-0003': 'Pre-fault, fast-acting service for volatile periods; 0.5 s, 1 s, 30 min.',
    'MEC-0004': 'Pre-fault, fast-acting service for volatile periods; 0.5 s, 1 s, 30 min.',
    'MEC-0005': 'Slower standard pre-fault service; 2 s initiation, 10 s to full delivery, 60 min.',
    'MEC-0006': 'Slower standard pre-fault service; 2 s initiation, 10 s to full delivery, 60 min.',
}
C = []   # (mechanism, source, locator, confidence, note)
for m, n in DYN_NOTE.items():
    C.append((m, DYN, 'Technical requirements and procurement sections of the page', 'high',
              n + ' Procured in daily auctions on the EAC platform.'))
    C.append((m, RULES, 'Schedule 1 defined terms: Response Products, Response Window, Auction Opening/Closing Time, Product Direction',
              'medium',
              'Six Response Products named; a Response Window is a four-hour block from 23:00; auctions close 14:00 on the EFA day before the service day; one market clearing price per product and window. The High/Low reading (High = response to a rise in frequency) is inferred from the Product Direction definition, which pairs upward frequency deviations with output curtailment or demand turn-up.'))
C += [
    ('MEC-0007', MFR, 'Who must provide MFR, Contracting, Payment and Grid Code link sections', 'high',
     'Obligation set in the connection agreement and Grid Code CC 8.1/ECC 8.1 (CUSC 4.1.3); monthly holding prices via the FRPS; no daily auction.'),
    ('MEC-0007', GC, 'Glossary entries: Limited Frequency Sensitive Mode, LFSM-O, LFSM-U', 'medium',
     'LFSM is frequency-insensitive until system frequency exceeds 50.4 Hz, then limited high-frequency response is required. The MFR page does not itself mention LFSM; the pairing follows the mechanism name.'),
    ('MEC-0008', MFR, 'Who must provide MFR, Contracting, Payment and Grid Code link sections', 'high',
     'Obligation set in the connection agreement and Grid Code CC 8.1/ECC 8.1 (CUSC 4.1.3); 3-5% droop and continuous modulation; monthly holding prices via the FRPS; no daily auction.'),
    ('MEC-0008', GC, 'Glossary entry: Frequency Sensitive Mode', 'medium',
     'Output changes with frequency in the direction that helps recovery, providing primary, secondary and/or high-frequency response. The MFR page does not itself mention FSM; the pairing follows the mechanism name.'),
    ('MEC-0009', SFFR, 'Schedule 1 defined terms (Static FFR, Auction, Auction Opening Time, Availability Payment); para 5.2; paras 7-9', 'high',
     'Non-dynamic response by demand reduction or generation increase triggered at a frequency level via a relay; six auctions a day, one per EFA block; availability payment; pre-qualification needs constant demand or generation, relay operation and metering.'),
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
    cit_h, cit_rows = rd(os.path.join(ROOT, 'CSV', 'CITATIONS.csv'))
    n = max(int(r[0].split('-')[1]) for r in cit_rows)
    desc_h = ['mechanism_id', 'summary_paragraph', 'useful_references', 'record_status', 'last_verified_date', 'last_verified_by']
    desc = [[m, t, '', 'proposed', '', ''] for m, t in DESC.items()]
    cits = []
    for m in DESC:
        for (mm, s, loc, conf, note) in C:
            if mm == m:
                n += 1
                cits.append([f'CIT-{n:06d}', 'description', m, 'summary_paragraph', s, loc, 'supports', conf, note])
    src_h = list(SOURCES[0].keys())
    src = [[s[k] for k in src_h] for s in SOURCES]
    wr(os.path.join(HERE, 'DESCRIPTION.csv'), desc_h, desc)
    wr(os.path.join(HERE, 'SOURCES.csv'), src_h, src)
    wr(os.path.join(HERE, 'CITATIONS.csv'), cit_h, cits)
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    shutil.copytree(os.path.join(ROOT, 'CSV'), scratch)
    for name, h, rows in [('DESCRIPTION', desc_h, desc), ('SOURCES', src_h, src), ('CITATIONS', cit_h, cits)]:
        p = os.path.join(scratch, name + '.csv')
        hh, ex = rd(p)
        assert hh == h, name
        wr(p, hh, ex + rows)
    print(len(desc), 'DESCRIPTION,', len(src), 'SOURCES,', len(cits), 'CITATIONS; scratch', scratch)


main()
