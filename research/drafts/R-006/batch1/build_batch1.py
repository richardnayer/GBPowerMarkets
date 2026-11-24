#!/usr/bin/env python3
"""R-006 batch 1: statuses of MEC-0018..0023. Writes the draft CSVs next to this script and applies them to a scratch copy of CSV/.

  python research/drafts/R-006/batch1/build_batch1.py --scratch build/scratch_r006_b1
  python scripts/validate.py --package build/scratch_r006_b1/datapackage.json

Never writes into CSV/.
"""
import argparse, csv, io, os, shutil, sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
TODAY = '2026-11-24'
TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site '
         'content; copies for own use only. Facts and links only; definitions are paraphrased.')
B = 'https://www.neso.energy/'
LCM, STAB, REACT = 'SRC-0036', 'SRC-0033', 'SRC-0035'          # existing, same URLs read again on 2026-11-24
DFS, RPM, STD1, MID, LT29, NEWS, CCP, MWD = [f'SRC-{n:04d}' for n in range(160, 168)]


def src(i, title, path, notes):
    return dict(source_id=i, title=title, publisher='ORG-0001', url=B + path, source_type='primary', doc_type='webpage',
                version_or_date='', accessed_date=TODAY, archive_url='', notes=notes, reuse_terms=TERMS)


SOURCES = [
    src(DFS, 'Demand Flexibility Service (NESO web page)', 'industry-information/balancing-services/demand-flexibility-service',
        'Says DFS will add constraint management actions from 7 October 2026 and that NESO will no longer procure constraint actions through the Local Constraint Market. Also dates DFS changes of 27 November 2024 (year-round) and 9 April 2026. Read 24 November 2026.'),
    src(RPM, 'Reactive Power Market (NESO web page)', 'industry-information/balancing-services/reactive-power-services/reactive-power-market',
        'Overview of the long-term (Y-4), mid-term (Y-1) and short-term day-ahead (D-1) reactive power markets; latest item an open letter of 6 July 2026. Read 24 November 2026.'),
    src(STD1, 'Short-term day ahead (D-1) reactive power market (NESO web page)', 'industry-information/balancing-services/reactive-power-services/reactive-power-market/short-term-day-ahead-d-1',
        'States that NESO found no consumer benefit from a short-term reactive power market under current conditions, will not implement it now and will revisit the decision in 2027 at the earliest; lists a 10 March 2026 webinar. Read 24 November 2026.'),
    src(MID, 'Mid-term (Y-1) Stability Market (NESO web page)', 'industry-information/balancing-services/stability-market/mid-term-y-1-stability-market',
        'Tender rounds for the Y-1 inertia market: round 1 ITT 3 October 2023 and awards 22 November 2024; round 2 awards 24 February 2026 (7.3 GVA.s); round 3 invitation to tender open. Read 24 November 2026.'),
    src(LT29, 'Long-term 2029 Tender (NESO web page)', 'industry-information/balancing-services/stability-market/long-term-2029-tender',
        'First long-term (Y-4) stability tender, for services from 2029: invitation to tender launch notice 18 July 2025; tender assessments ongoing and contract award still planned when read on 24 November 2026.'),
    src(NEWS, 'NESO awards first contracts under the Mid-Term (Y-1) Stability Market (NESO news)', 'news/neso-awards-first-contracts-under-mid-term-y-1-stability-market',
        'News item dated 22 November 2024: five contracts for 5 GVA.s of inertia, delivery October 2025 to September 2026. Read 24 November 2026.'),
    src(CCP, 'Constraints Collaboration Project (NESO web page)', 'industry-information/balancing-services/constraints-collaboration-project',
        'Lists Demand for Constraints webinars (31 March 2025, 23 June 2026, 20 October 2026 progress to implementation on service design and next steps) and constraint management market webinars; does not say any of these services is live. Read 24 November 2026.'),
    src(MWD, 'Megawatt Dispatch (NESO web page)', 'industry-information/balancing-services/system-security-services/megawatt-dispatch',
        'Service pages for the NGED and UK Power Networks MW Dispatch services (participation guidance, service terms, business logic; latest item 12 June 2026). The page text does not state whether the service is live, and gives no start or closure date. Read 24 November 2026.'),
]
LK = [dict(code='shelved', label='Shelved',
           definition='Designed or assessed but not implemented: the operator has decided not to proceed for now, and may revisit the decision. Differs from planned (going ahead) and suspended (running before, expected to resume).',
           source_id=STD1)]

# (mechanism, field, old, new)
EDITS = [
    ('MEC-0019', 'status', 'live', 'closed'), ('MEC-0019', 'status_as_of', '', TODAY),
    ('MEC-0020', 'status_as_of', '', TODAY),
    ('MEC-0021', 'status', 'planned', 'shelved'), ('MEC-0021', 'status_as_of', '', TODAY),
    ('MEC-0022', 'status', 'planned', 'live'), ('MEC-0022', 'status_as_of', '', TODAY),
    ('MEC-0023', 'status_as_of', '', TODAY),
]
CITS = [  # (mechanism, field, source, locator, support, confidence, note)
    ('MEC-0019', 'status', DFS, 'Constraint management section', 'supports', 'medium',
     'NESO says DFS adds constraint management from 7 October 2026 and NESO will no longer procure constraint actions through the Local Constraint Market. That date has passed (read 24 Nov 2026) but the page is still in the future tense, so closed rests on the stated end of procurement, not on a post-date confirmation.'),
    ('MEC-0019', 'status', LCM, 'Latest updates', 'supports', 'medium',
     'NESO LCM page: from 7 October 2026 the Demand Flexibility Service replaces the Local Constraint Market. A July 2025 update extended the Piclo partnership for LCM in Scotland to January 2027, which the page does not reconcile with the replacement.'),
    ('MEC-0019', 'status_as_of', DFS, 'Whole page', 'supports', 'high', 'Date the page was read.'),
    ('MEC-0020', 'status', CCP, 'Demand for Constraints entries', 'supports', 'medium',
     'The page lists design, commercial design (23 June 2026) and progress-to-implementation (20 October 2026) webinars and does not say the service is live, so planned stands. The 20 October slide deck could not be read (password-protected PDF).'),
    ('MEC-0020', 'status_as_of', CCP, 'Whole page', 'supports', 'high', 'Date the page was read.'),
    ('MEC-0021', 'status', STD1, 'Decision text', 'supports', 'high',
     'NESO found no consumer benefit from a short-term reactive power market under current conditions, will not implement it now and will revisit in 2027 at the earliest. The old value planned is contradicted.'),
    ('MEC-0021', 'status', RPM, 'Short-term day-ahead section', 'supports', 'medium', 'Overview page lists the short-term market with the same outcome; the Y-1 and Y-4 markets are the ones being taken forward.'),
    ('MEC-0021', 'status', REACT, 'Whole page', 'context', 'medium', 'The parent reactive power services page lists ORPS, ERPS and the Reactive Power Market and does not mention a day-ahead market.'),
    ('MEC-0021', 'status_as_of', STD1, 'Whole page', 'supports', 'high', 'Date the page was read.'),
    ('MEC-0022', 'status', MID, 'Round 1, 2 and 3 sections', 'supports', 'high',
     'Round 1 contracts awarded 22 November 2024 for delivery October 2025 to September 2026; round 2 awarded 24 February 2026 for 2026/27; round 3 invitation to tender open. Contracts are running, so live.'),
    ('MEC-0022', 'status', NEWS, 'News item, 22 November 2024', 'supports', 'high', 'First contracts under the Y-1 stability market awarded: five contracts, 5 GVA.s.'),
    ('MEC-0022', 'status_as_of', MID, 'Whole page', 'supports', 'high', 'Date the page was read. The latest dated item on the page is May 2026.'),
    ('MEC-0023', 'status', LT29, 'Tender step list', 'supports', 'medium',
     'First Y-4 tender: launch notice 18 July 2025, assessments ongoing and contract award planned; services needed from 2029. No contract yet and no open window, so planned stands (a human may prefer another code).'),
    ('MEC-0023', 'status', STAB, 'Long-term section', 'supports', 'medium', 'Stability market page: NESO launched its first long-term tender in 2025 as the second step of the enduring Stability Market.'),
    ('MEC-0023', 'status_as_of', LT29, 'Whole page', 'supports', 'high', 'Date the page was read.'),
    ('MEC-0018', 'status', MWD, 'Whole page', 'context', 'medium',
     'The Megawatt Dispatch page lists service terms, guidance and business logic (latest item 12 June 2026) but does not say whether the service is live, so status is left blank.'),
]
MILES = [  # (mechanism, type, date, precision, date_status, source, notes)
    ('MEC-0019', 'closed', '2026-10-07', 'day', 'planned', DFS,
     'NESO stops procuring constraint actions through the Local Constraint Market when DFS takes over (replacement from 7 October 2026). The source is in the future tense, so date_status is planned until a post-date source confirms it.'),
    ('MEC-0022', 'launched', '2023-10-03', 'day', 'actual', MID, 'Invitation to tender for round 1, the first tender of the Y-1 stability market.'),
    ('MEC-0022', 'results_published', '2024-11-22', 'day', 'actual', NEWS, 'Round 1 awards: five contracts, 5 GVA.s, delivery October 2025 to September 2026.'),
    ('MEC-0022', 'results_published', '2026-02-24', 'day', 'actual', MID, 'Round 2 awards: five contracts to four providers, 7.3 GVA.s, delivery October 2026 to September 2027.'),
    ('MEC-0023', 'launched', '2025-07-18', 'day', 'actual', LT29, 'Invitation to tender launch notice for the first long-term (Y-4) stability tender, for services from 2029.'),
]
RELS = [('MEC-0028', 'MEC-0019', 'replaces', '2026-10-07', DFS,
         'NESO page: from 7 October 2026 DFS replaces the Local Constraint Market for constraint management actions. Same date caveat as the MEC-0019 closed milestone.')]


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


def top(rows):
    return max(int(r[0].split('-')[1]) for r in rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scratch', required=True)
    a = ap.parse_args()
    scratch = os.path.abspath(os.path.join(ROOT, a.scratch))
    csvdir = os.path.join(ROOT, 'CSV')
    if scratch.rstrip('\\/') == os.path.abspath(csvdir):
        sys.exit('refusing to write into CSV/')
    ch, crow = rd(os.path.join(csvdir, 'CITATIONS.csv'))
    mh, mil = rd(os.path.join(csvdir, 'MILESTONE.csv'))
    rh, rel = rd(os.path.join(csvdir, 'MECHANISM_RELATIONSHIP.csv'))
    sh, srow = rd(os.path.join(csvdir, 'SOURCES.csv'))
    lh, lrow = rd(os.path.join(csvdir, 'LK_STATUS.csv'))
    cn = max(849, top(crow))        # reserved range CIT-000850..899
    mn = max(6, top(mil))           # reserved MIL-000007..15
    rn = max(42, top(rel))          # reserved REL-0043..46
    assert mn + len(MILES) <= 15 and rn + len(RELS) <= 46 and cn + len(CITS) <= 899
    assert top(srow) < 160, 'SRC-0160.. already used'
    out_src = [[s[k] for k in sh] for s in SOURCES]
    out_lk = [[l[k] for k in lh] for l in LK]
    out_cit = []
    for (m, f, s, loc, sup, conf, note) in CITS:
        cn += 1
        out_cit.append([f'CIT-{cn:06d}', 'mechanism', m, f, s, loc, sup, conf, note])
    out_mil = []
    for (m, t, d, p, ds, s, note) in MILES:
        mn += 1
        out_mil.append([f'MIL-{mn:06d}', m, '', t, d, p, ds, s, note, 'proposed', '', ''])
    out_rel = []
    for (f, t, ty, vf, s, note) in RELS:
        rn += 1
        out_rel.append([f'REL-{rn:04d}', f, t, ty, vf, '', s, note, 'proposed', '', ''])
    wr(os.path.join(HERE, 'MECHANISM_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'], [list(e) for e in EDITS])
    tabs = [('SOURCES', sh, out_src), ('CITATIONS', ch, out_cit), ('MILESTONE', mh, out_mil),
            ('MECHANISM_RELATIONSHIP', rh, out_rel), ('LK_STATUS', lh, out_lk)]
    for name, h, rows in tabs:
        wr(os.path.join(HERE, name + '.csv'), h, rows)
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    shutil.copytree(csvdir, scratch)
    for name, h, rows in tabs:
        p = os.path.join(scratch, name + '.csv')
        hh, ex = rd(p)
        assert hh == h, name
        wr(p, hh, ex + rows)
    p = os.path.join(scratch, 'MECHANISM.csv')
    hh, rows = rd(p)
    ix = {c: i for i, c in enumerate(hh)}
    for (m, f, old, new) in EDITS:
        row = [r for r in rows if r[0] == m][0]
        assert row[ix[f]] == old, (m, f, row[ix[f]])
        row[ix[f]] = new
        row[ix['record_status']] = 'proposed'
    wr(p, hh, rows)
    print(len(out_src), 'SOURCES', len(out_cit), 'CITATIONS', len(out_mil), 'MILESTONE', len(out_rel), 'REL',
          len(out_lk), 'LK_STATUS', len(EDITS), 'edits')


main()
