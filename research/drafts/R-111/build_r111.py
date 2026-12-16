"""Build the R-111 drafts: DESCRIPTION rows for MEC-0010..0013 and MEC-0024, rewrite of MEC-0014/0015 summaries,
neso_eac and neso_smp platform roles for MEC-0012..0015. Writes research/drafts/R-111/ only; reads CSV/.
Run:  python research/drafts/R-111/build_r111.py
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
CSVD = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'CSV'))


def read(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def hdr(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, h, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(h)
        for r in rows:
            w.writerow([r.get(c, '') for c in h])
    print('wrote', os.path.relpath(path, HERE), len(rows))


QRS, QRG, SRG, SRL, BRG, BRP, BRW, RST = ('SRC-0300', 'SRC-0289', 'SRC-0292', 'SRC-0301', 'SRC-0295', 'SRC-0294',
                                          'SRC-0147', 'SRC-0172')
SRT = 'SRC-0290'
D = {}
D['MEC-0010'] = (
    "Positive Quick Reserve is a NESO reserve service that buys upward flexibility, meaning extra generation or less demand of at least 1 MW, "
    "to correct an energy imbalance after a pre-fault disturbance and keep frequency close to 50 Hz; it replaces the Optional Fast Reserve service. "
    "A unit must reach its full contracted volume within one minute of the start of the instruction, and both Balancing Mechanism and non-BM units can take part. "
    "NESO buys it in the daily co-optimised EAC auction, in 30-minute windows, paying availability at a pay-as-clear price and utilisation at the provider's own offer price, "
    "and non-BM units can also offer an optional utilisation-only service within the day. "
    "BM units are dispatched by Bid Offer Acceptance and non-BM units by an instruction through NESO's OBP system.")
D['MEC-0011'] = (
    "Negative Quick Reserve is a NESO reserve service that buys downward flexibility, meaning less generation or more demand of at least 1 MW, "
    "to correct an energy imbalance after a pre-fault disturbance and keep frequency close to 50 Hz; it replaces the Optional Fast Reserve service. "
    "A unit must reach its full contracted volume within one minute of the start of the instruction, and both Balancing Mechanism and non-BM units can take part. "
    "NESO buys it in the daily co-optimised EAC auction, in 30-minute windows, paying availability at a pay-as-clear price and utilisation at the provider's own offer price, "
    "and non-BM units can also offer an optional utilisation-only service within the day. "
    "BM units are dispatched by Bid Offer Acceptance and non-BM units by an instruction through NESO's OBP system.")
D['MEC-0012'] = (
    "Positive Slow Reserve is a NESO service that buys upward flexibility (headroom) of at least 1 MW for post-fault operation, which the control room dispatches manually "
    "to correct large energy imbalances such as an interconnector trip, helping to bring frequency back within 0.2 Hz within 15 minutes of a loss event. "
    "A unit has up to 15 minutes to reach full delivery, and both BM and non-BM units can take part. "
    "NESO buys it in the same daily pay-as-clear EAC auction at 14:00 on the day before delivery that clears response, Quick Reserve and Balancing Reserve together, in 30-minute windows; "
    "BM units are dispatched by Bid Offer Acceptance and non-BM units through NESO's OBP system. "
    "The service went live on 31 March 2026 and, for a transitional period, NESO links the positive windows into three blocks (06:00 to 10:30, 10:30 to 15:00 and 15:00 to 21:00) under a Linking Notice of 24 February 2026.")
D['MEC-0013'] = (
    "Negative Slow Reserve is a NESO service that buys downward flexibility (footroom) of at least 1 MW for post-fault operation, which the control room dispatches manually "
    "to correct large energy imbalances, helping to bring frequency back within 0.2 Hz within 15 minutes of a loss event. "
    "A unit has up to 15 minutes to reach full delivery, and both BM and non-BM units can take part. "
    "NESO buys it in the same daily pay-as-clear EAC auction at 14:00 on the day before delivery that clears response, Quick Reserve and Balancing Reserve together, in 30-minute windows; "
    "BM units are dispatched by Bid Offer Acceptance and non-BM units through NESO's OBP system. "
    "The service went live on 31 March 2026; the transitional window linking applies to Positive Slow Reserve only.")
D['MEC-0024'] = (
    "Restoration Services (formerly Black Start) are what NESO contracts so that electricity can be restored in an orderly way after a total or partial shutdown of the national transmission system. "
    "Providers are power generating modules or HVDC systems able to restart without external supplies; in a shutdown they restart, energise sections of the transmission and distribution networks "
    "and restore enough demand to create a stable power island, under the control room's instruction and a site-specific restoration plan. "
    "NESO buys the service by regional and one-off tenders (Northern, South East, South West and Midlands, and a nationwide wind tender with service starts in December 2026 or December 2028), "
    "pays providers an availability payment per settlement period, may add contribution sums towards capital works at new or refurbishing plant, and tests delivery at least every three years.")
OLD = {r['mechanism_id']: r for r in read('DESCRIPTION')}
D14 = {}
D14['MEC-0014'] = (
    "Positive Balancing Reserve is a NESO service that buys headroom, meaning spare capacity to increase output, on a firm basis at day ahead, so that the control room can dispatch it "
    "before and after a fault, for example when wind output differs persistently from forecast. "
    "NESO buys it in the daily pay-as-clear EAC auction at 14:00 on the day before delivery, cleared together with response, Quick Reserve and Slow Reserve, with one uniform price per service window in GBP per MW per hour; "
    "providers also receive a utilisation payment when NESO instructs delivery through a Bid Offer Acceptance. "
    "Providers must be BM Units able to deliver at least 1 MW.")
D14['MEC-0015'] = (
    "Negative Balancing Reserve is a NESO service that buys footroom, meaning spare capacity to reduce output, on a firm basis at day ahead, so that the control room can dispatch it "
    "before and after a fault, for example when wind output differs persistently from forecast. "
    "NESO buys it in the daily pay-as-clear EAC auction at 14:00 on the day before delivery, cleared together with response, Quick Reserve and Slow Reserve, with one uniform price per service window in GBP per MW per hour; "
    "providers also receive a utilisation payment when NESO instructs delivery through a Bid Offer Acceptance. "
    "Providers must be BM Units able to deliver at least 1 MW.")

C = []
n = [8500]


def cit(table, key, field, src, loc, sup, conf, note):
    C.append(dict(citation_id='CIT-%06d' % n[0], table_name=table, record_key=key, field_name=field, source_id=src,
                  locator=loc, support=sup, confidence=conf, quote_or_note=note))
    n[0] += 1


F = 'summary_paragraph'
for m, dirn in (('MEC-0010', 'upward (extra generation or less demand)'), ('MEC-0011', 'downward (less generation or more demand)')):
    cit('description', m, F, QRS, 'Quick Reserve Summary, section 1 (PDF p.5)', 'supports', 'high',
        'Aimed at pre-fault disturbances, keeping frequency near 50.0 Hz; open to any technology able to change net demand or generation by at least 1 MW; replaces the legacy Optional Fast Reserve; ' + dirn + '.')
    cit('description', m, F, QRS, 'Technical Design Summary (PDF p.5)', 'supports', 'high',
        'Time to full delivery 1 minute from instruction start; BM and non-BM units; dispatch by BOA (BM) or OBP dispatch instruction (non-BM).')
    cit('description', m, F, QRS, 'Procurement Design Summary (PDF p.6-7)', 'supports', 'high',
        'Daily firm procurement on the EAC platform with a 30-minute QR Window, optional within-day procurement for non-BM only, availability pay-as-clear and utilisation pay-as-bid.')
D_SRC = {'MEC-0012': 'up', 'MEC-0013': 'down'}
for m in ('MEC-0012', 'MEC-0013'):
    cit('description', m, F, SRG, 'Slow Reserve Summary (PDF p.4)', 'supports', 'high',
        'Procures post-fault upward (headroom) and downward (footroom) flexibility, manually dispatched by control room engineers to correct large imbalances such as interconnector trips; supports the SOGL standard of returning frequency to within 0.2 Hz in 15 minutes.')
    cit('description', m, F, SRG, 'Technical Parameters (PDF p.6)', 'supports', 'high',
        'Minimum contract size 1 MW, BM and non-BM units, time to full delivery up to 15 minutes, dispatch by BOA (BM) or OBP instruction (non-BM).')
    cit('description', m, F, SRG, 'Auction Overview (PDF p.17-18)', 'supports', 'high',
        'DC, DM, DR, BR, QR and SR procured in a single simultaneous day-ahead auction held daily at 14:00, uniform clearing price per product per service window.')
    cit('description', m, F, 'SRC-0288', 'Notice, p.1', 'supports', 'high',
        'SR Go-Live Date 31 March 2026 (also MIL-000046 and MIL-000047).')
cit('description', 'MEC-0012', F, SRL, 'Linking Notice, paras 1 and 4 (PDF p.1-2)', 'supports', 'high',
    'Positive SR windows linked into morning 06:00-10:30, midday 10:30-15:00 and evening 15:00-21:00 blocks from 24 February 2026 for a transitional period ending when NESO notifies in writing.')
cit('description', 'MEC-0013', F, SRL, 'Linking Notice, para 4(b) (PDF p.2)', 'supports', 'high',
    'The Linking Notice does not affect Negative Slow Reserve.')
for m, w, hs, ex in (('MEC-0014', 'headroom', 'increase output', 'below'), ('MEC-0015', 'footroom', 'reduce output', 'above')):
    cit('description', m, F, BRG, 'Balancing Reserve Summary (PDF p.6)', 'supports', 'high',
        'Procures upward (headroom) and downward (footroom) flexibility; dispatchable pre- and post-fault; used for persistent energy imbalances such as wind output consistently above or below forecasts.')
    cit('description', m, F, BRG, 'Auction Overview (PDF p.17)', 'supports', 'high',
        'BR is cleared in a single simultaneous day-ahead auction held daily at 14:00 with DC, DM, DR and QR; uniform price per product per service window; pay-as-clear (p.46).')
    cit('description', m, F, BRP, 'Procurement Rules v3, para on gate closure (read in R-075)', 'supports', 'high',
        'BR auction closes at 14:00 on D-1 (already cited in R-075 for MARKET_INFO); the summary no longer says BR is bought ahead of the day-ahead energy market.')
    cit('description', m, F, BRW, 'Overview and Technical requirements sections', 'supports', 'high',
        'Firm day-ahead procurement; single clearing price in GBP/MW/hour; utilisation payment through BOA; BM Units of at least 1 MW (retained from the existing summary, CIT-%s).' % ('000807' if m == 'MEC-0014' else '000808'))
    cit('description', m, F, BRW, 'Overview paragraph 3', 'context', 'medium',
        'The page says BR volume is locked in ahead of the day-ahead energy market, which sits awkwardly with a 14:00 D-1 auction; the claim was left out of the summary (follow-up R-180).')
cit('description', 'MEC-0024', F, RST, 'Page introduction', 'supports', 'high',
    'Restoration (formerly Black Start) restores power after a total or partial shutdown of the national transmission system.')
cit('description', 'MEC-0024', F, RST, 'Page text (providers and During a shutdown paragraphs)', 'supports', 'high',
    'Providers are power generating modules or HVDC systems able to restart without external supplies; they restart, energise sections of the transmission and distribution networks and restore demand to form a stable power island.')
cit('description', 'MEC-0024', F, RST, 'Service dispatch section', 'supports', 'high',
    'Providers are instructed by the control room under a site-specific restoration plan; delivery is tested at least every three years under the Grid Code.')
cit('description', 'MEC-0024', F, RST, 'Document library tabs (Wind, Northern, South east, South west and Midlands tenders)', 'supports', 'high',
    'Regional ESR tenders plus a one-off nationwide wind tender with service commencement dates of December 2026 or December 2028.')
cit('description', 'MEC-0024', F, RST, 'Getting paid section', 'supports', 'high',
    'Availability payment per settlement period; contribution sums for new or refurbishing plant.')

MOR_H = hdr('MECHANISM_ORG_ROLE')
R = []
k = 950
for m in ('MEC-0012', 'MEC-0013', 'MEC-0014', 'MEC-0015'):
    src_eac = SRG if m in ('MEC-0012', 'MEC-0013') else BRG
    pg_eac = 'PDF p.17 (auction) and p.15 (order submission)' if src_eac == SRG else 'PDF p.17 (auction) and p.18 (order submission)'
    pg_smp = 'PDF p.11' if src_eac == SRG else 'PDF p.18'
    for code, pg, note in (('neso_eac', pg_eac, 'Orders are submitted and cleared on EAC with response, QR and the other reserve products (%s).'),
                           ('neso_smp', pg_smp, 'Units are registered and pre-qualified on the Single Markets Platform before bidding on EAC (%s).')):
        rid = 'MOR-%06d' % k
        k += 1
        R.append(dict(role_id=rid, mechanism_id=m, sub_market_id='', org_id='ORG-0001', role='market_platform', platform_code=code,
                      valid_from='', valid_to='', source_id=src_eac, notes=note % pg, record_status='proposed'))
        cit('mechanism_org_role', rid, 'platform_code', src_eac, pg, 'supports', 'high', note % pg)

write(os.path.join(HERE, 'approved', 'DESCRIPTION.csv'), hdr('DESCRIPTION'),
      [dict(mechanism_id=m, summary_paragraph=t, record_status='proposed') for m, t in D.items()])
write(os.path.join(HERE, 'approved', 'DESCRIPTION_edits.csv'), ['mechanism_id', 'field', 'old_value', 'new_value'],
      [dict(mechanism_id=m, field=F, old_value=OLD[m]['summary_paragraph'], new_value=t) for m, t in D14.items()])
write(os.path.join(HERE, 'approved', 'MECHANISM_ORG_ROLE.csv'), MOR_H, R)
write(os.path.join(HERE, 'approved', 'CITATIONS.csv'), hdr('CITATIONS'), C)
