"""R-019 builder: SOURCES reuse_terms edits, new terms-page sources, citations, reword edits.
Run: python -X utf8 research/drafts/R-019/build_r019.py   (reads CSV/, writes research/drafts/R-019/approved/)"""
import csv, os, re, io
ROOT = 'C:/Users/richn/code/GBPowerMarkets'
OUT = ROOT + '/research/drafts/R-019/approved/'
rd = lambda n: list(csv.DictReader(open(f'{ROOT}/CSV/{n}.csv', encoding='utf-8-sig', newline='')))
src = {s['source_id']: s for s in rd('SOURCES')}
D = '2026-12-16'

# ---- new terms-page sources: key -> (id, title, publisher, url, doc_type, version/date, notes)
NEW = [
 ('CH',   'SRC-1200', 'Our public task, copyright and Crown copyright (Companies House)', 'ORG-0041',
  'https://www.gov.uk/government/publications/companies-house-accreditation-to-information-fair-traders-scheme/public-task-copyright-and-crown-copyright', 'webpage',
  'Companies House statement on copyright: Crown copyright material it produces is under the Open Government Licence v3.0; information on the public register is supplied by companies. Read for R-019.'),
 ('EEX',  'SRC-1201', 'Disclaimer (EEX website)', 'ORG-0012', 'https://www.eex.com/en/disclaimer', 'webpage',
  'EEX AG website disclaimer; the "Website and content copyright" section was read for R-019.'),
 ('ICE',  'SRC-1202', 'ICE website terms of use', 'ORG-0013', 'https://www.ice.com/terms-of-use', 'webpage',
  'Intercontinental Exchange website terms; the intellectual property, copyright licence and prohibited-use sections were read for R-019.'),
 ('NG',   'SRC-1203', 'Terms and conditions (National Grid website)', 'ORG-0014', 'https://www.nationalgrid.co.uk/terms-and-conditions', 'webpage',
  'National Grid group website terms (clause 4, intellectual property). The NGED DSO site (dso.nationalgrid.co.uk) links to this page from its footer. Read for R-019.'),
 ('ENA',  'SRC-1204', 'Terms and conditions (Energy Networks Association website)', 'ORG-0009', 'https://www.energynetworks.org/terms-and-conditions', 'webpage',
  'ENA website terms: intellectual property, copyright statement and linking sections. Read for R-019.'),
 ('ELX',  'SRC-1205', 'Copyright, Disclaimer and Reservation of Rights (Elexon BSC website)', 'ORG-0003', 'https://www.elexon.co.uk/disclaimer-and-reservation-of-rights/', 'webpage',
  'Elexon site notice: copyright ownership, and the Use clause limiting browsing and downloading to operation of, or participation in, the GB electricity trading arrangements. Read for R-019.'),
 ('BMRS', 'SRC-1206', 'Copyright: Licence to use BMRS open data (Elexon)', 'ORG-0003',
  'https://www.elexon.co.uk/bsc/operations-settlement/bsc-central-services/balancing-mechanism-reporting-agent/copyright-licence-bmrs-data/', 'webpage',
  'Open licence for BMRS data for users who are not BSC Parties; commercial reuse allowed with an attribution statement. No BMRS data series is stored in the database. Read for R-019.'),
 ('NP',   'SRC-1207', 'Terms and conditions for use of website (Nord Pool)', 'ORG-0011',
  'https://www.nordpoolgroup.com/en/About-us/terms-and-conditions-for-useofwebsite/', 'webpage',
  'Nord Pool website terms: ownership of website content and the narrow permitted uses. Read for R-019.'),
 ('NOL',  'SRC-1208', 'NESO Open Licence (National Energy SO Open Data Licence v1.0)', 'ORG-0001', 'https://www.neso.energy/data-portal/neso-open-licence', 'webpage',
  'Licence text for NESO data portal datasets that name it; based on the Open Government Licence v3.0. Read for R-019.'),
 ('NT',   'SRC-1209', 'Terms and conditions (NESO website)', 'ORG-0001', 'https://www.neso.energy/terms-and-conditions', 'webpage',
  'NESO website terms: ownership, use and intellectual property rights section. Read for R-019.'),
 ('OFG',  'SRC-1210', 'Copyright (Ofgem website)', 'ORG-0008', 'https://www.ofgem.gov.uk/copyright', 'webpage',
  'Ofgem copyright and disclaimer page: Crown copyright material reusable under the Open Government Licence, excluding logos and third-party material; linking is free. Read for R-019.'),
 ('EMRS', 'SRC-1211', 'Terms of use (EMR Settlement website)', 'ORG-0004', 'https://www.emrsettlement.co.uk/terms-conditions/', 'webpage',
  'EMR Settlement site terms: intellectual property rights and linking sections. Read for R-019.'),
 ('NPG',  'SRC-1212', 'Terms and conditions (Northern Powergrid website)', 'ORG-0016', 'https://www.northernpowergrid.com/terms-and-conditions', 'webpage',
  'Northern Powergrid website terms: intellectual property, permitted use and links sections. Read for R-019.'),
 ('ENWL', 'SRC-1213', 'Terms and conditions (Electricity North West website)', 'ORG-0018', 'https://www.enwl.co.uk/about-us/terms-and-conditions/', 'webpage',
  'Electricity North West site terms: intellectual property and linking sections. Read for R-019.'),
 ('SEM',  'SRC-1214', 'Disclaimer (SEMOpx website)', 'ORG-0045', 'https://www.semopx.com/disclaimer/', 'webpage',
  'SEMOpx website disclaimer: general-information and no-warranty wording only; no copyright or reuse clause. Read for R-019.'),
 ('ECC',  'SRC-1215', 'Disclaimer (ECC website)', 'ORG-0080', 'https://www.ecc.de/en/disclaimer', 'webpage',
  'European Commodity Clearing website disclaimer: copying, linking and republication need written permission; a personal non-commercial copy is allowed. Read for R-019.'),
 ('OGL',  'SRC-1216', 'Open Government Licence v3.0 (The National Archives)', 'ORG-0042',
  'https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/', 'statute',
  'Licence text; states the default attribution statement and that the licence is compatible with CC BY 4.0. Read for R-019.'),
]
KEY = {k: sid for k, sid, *_ in NEW}
def U(k): return src_new[KEY[k]]['url'] if KEY[k] in src_new else src[KEY[k]]['url']
src_new = {}
hdr = list(next(iter(src.values())).keys())
new_rows = []
for k, sid, title, pub, url, dt, notes in NEW:
    # reuse_terms of the terms page itself: filled below
    r = {h: '' for h in hdr}
    r.update(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=dt,
             version_or_date=D + ' (page read)', accessed_date=D, notes=notes)
    src_new[sid] = r; new_rows.append(r)

# ---- reuse_terms wording per group (own words; "Facts and links only" is the project rule)
T = {}
T['CH'] = ("Companies House says the material it produces is Crown copyright, available under the Open Government Licence v3.0 unless stated, "
           "and that it places no rules on use of the public register, although copyright in information a company filed stays with that company. "
           f"The service pages show a Crown copyright footer. Terms page: {{CH}} (read {D}, R-019). Facts and links only.")
T['EEX'] = ("EEX AG says it owns the copyright in its website content, databases included; copying, publishing or distributing it needs EEX's prior written approval, "
            "a single copy for personal non-commercial use is allowed, and commercial use needs express written approval. "
            f"No separate notice was read on this document. Terms page: {{EEX}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['ICE'] = ("ICE or its providers own the website content, including pricing and market data; the licence covers personal non-commercial download and print with notices kept, "
            "and bars copying, compiling into databases or systematic retrieval without written permission. "
            f"Terms page: {{ICE}} (read {D}, R-019). Facts and links only; product facts paraphrased; no ICE data series stored.")
T['NG'] = ("National Grid says the copyright in its website material belongs to it or its providers and that nothing may be reproduced or redistributed without written permission, "
           "other than a single copy for own non-commercial offline viewing. The NGED DSO site links to these terms from its footer; this document carries no separate notice that was read. "
           f"Terms page: {{NG}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['NGX'] = ("Site terms not read: the flexiblepower.co.uk terms page was not found in this run (R-019). Not established. Facts and links only.")
T['NPG'] = ("Northern Powergrid says it owns or licenses the material on its website; downloading or printing is allowed for own personal non-commercial use only, "
            "the content may not be stored in another website or publication, and links to its site need its consent. "
            f"Terms page: {{NPG}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['NPGP'] = ("Document is Northern Powergrid's but is hosted on Piclo's storage; Northern Powergrid's website terms (reserved copyright, own personal non-commercial use only, "
             f"{{NPG}}, read {D}, R-019) are applied as the nearest statement. Facts and links only; text paraphrased.")
T['SPEN'] = ("Not established: the SP Energy Networks terms page returned HTTP 403 to automated reads (R-019); to be read from a local copy (research/manual_sources/README.md). Facts and links only.")
T['ENWL'] = ("Electricity North West says it owns or licenses the intellectual property in its site and material; one copy and extracts may be printed or downloaded for personal reference, "
             "not modified, with authorship acknowledged, and commercial use needs a licence; links are allowed to the home page only. "
             f"Terms page: {{ENWL}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['SSEN'] = ("The SSEN site footer reads 'Copyright 2026 Scottish and Southern Electricity Networks, All rights reserved'; no terms page was found (HTTP 404 on the paths tried, R-019). "
             "Not established beyond that. Facts and links only; text paraphrased.")
T['UKPN'] = ("Not established: the UK Power Networks terms page returned HTTP 403 to automated reads (R-019); to be read from a local copy (research/manual_sources/README.md). Facts and links only.")
T['UKPNO'] = ("A DNO procurement statement hosted by Ofgem. Ofgem's Open Government Licence statement does not extend to material identified as third-party copyright "
              f"({{OFG}}, read {D}), and this is a UK Power Networks document, so the licence is not assumed. Not established. Facts and links only.")
T['ENA'] = ("ENA says it owns the intellectual property in its site; content may be downloaded and printed only for own internal business, personal or network-innovation or non-commercial purposes "
            "(it expects CC BY NC for extracts), authorship must be acknowledged, commercial use needs a licence, and deep links need attribution to ENA. "
            f"Terms page: {{ENA}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['ELX'] = ("Elexon owns the copyright in its websites; its notice says the materials may be browsed and downloaded only for operating or participating in the GB electricity trading arrangements under the BSC, "
            "and all commercial use is prohibited. BSC documents may carry their own IPR notice (see SRC-1062). BMRS data has a separate open licence (not used here). "
            f"Terms page: {{ELX}} (read {D}, R-019). Facts and links only; at most short phrases quoted; text paraphrased.")
T['EMRS'] = ("EMR Settlement says it owns or licenses the intellectual property in its site; one copy and extracts may be downloaded or printed for personal reference, unmodified, "
             "with authorship acknowledged; links are allowed to the home page only. "
             f"Terms page: {{EMRS}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['EPEX'] = ("EPEX SPOT's own legal notice could not be read (epexspot.com/en/legal-notice redirects to the home page; other terms pages reset the connection, R-019). "
             "The market-results page footer (SRC-0401) says site content is for internal use only and commercial use needs EPEX approval, so all rights are treated as reserved. "
             "Facts and links only; text paraphrased.")
T['NP'] = ("Nord Pool says it owns the website content; use is limited to trading on the Nord Pool market and analysis or research within the user's own firm, with notices kept, "
           "and republishing or making the content available to anyone else needs prior written consent. "
           f"Terms page: {{NP}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['SEM'] = ("The SEMOpx disclaimer page has no copyright or reuse clause; it gives general-information and no-warranty wording only "
            f"({{SEM}}, read {D}, R-019). No licence found. Facts and links only; text paraphrased.")
T['ECC'] = ("ECC's website disclaimer says the content may not be copied, linked, republished or distributed without ECC's written permission, other than one personal non-commercial copy with notices unaltered. "
            f"Terms page: {{ECC}} (read {D}, R-019). Facts and links only; text paraphrased.")
T['NESO'] = ("NESO's website terms say NESO owns the intellectual property in the site content, allow a print copy for own personal use with notices attached, "
             "and bar distribution or commercial exploitation beyond what law allows "
             f"({{NT}}, read {D}, R-019). Datasets on the NESO data portal that name the NESO Open Licence are covered by that licence instead ({{NOL}}). Facts and links only; definitions paraphrased.")
T['NESOD'] = ("The data portal page names the NESO Open Data Licence v1.0, which is based on the Open Government Licence v3.0: copy, adapt and exploit commercially, "
              "acknowledging 'Supported by National Energy SO Open Data'; it excludes third-party rights, and the prices are supplied by Nord Pool, whose own terms (SRC-1207) apply to Nord Pool rights. "
              f"Licence text: {{NOL}} (read {D}, R-019). Only the existence of the dataset is cited; no price series is stored.")
T['OFG'] = ("Ofgem says its material is Crown copyright and may be reused free of charge under the Open Government Licence, except logos and third-party material "
            f"({{OFG}}, read {D}, R-019).")
T['OFG3'] = ("A draft DCUSA agreement annex hosted by Ofgem. Ofgem's Open Government Licence statement excludes material identified as third-party copyright "
             f"({{OFG}}, read {D}); the annex is a DCUSA drafting document, so the licence is not assumed. Not established. Facts and links only.")
T['DCUSA'] = ("The DCUSA site footer reads 'Copyright DCUSA 2026'; no terms page was found (HTTP 404 on /terms-and-conditions, R-019). Not established beyond that. Facts and links only.")
T['ELEC'] = ("Not established: no terms page was found on electron.net (HTTP 404 on /terms-and-conditions, R-019). Facts and links only.")
T['PARL'] = ("Not established: parliament.uk copyright and Open Parliament Licence pages were unreachable in this run (R-019; see R-096). The local copy of the statement carries no licence text. Facts and links only.")
T['INT'] = ("Internal project document; the repository licences apply (R-019).")

PUB = {'ORG-0041':'CH','ORG-0012':'EEX','ORG-0013':'ICE','ORG-0014':'NG','ORG-0016':'NPG','ORG-0017':'SPEN','ORG-0018':'ENWL','ORG-0020':'SSEN',
       'ORG-0021':'UKPN','ORG-0075':'ICE','ORG-0009':'ENA','ORG-0003':'ELX','ORG-0004':'EMRS','ORG-0010':'EPEX','ORG-0011':'NP','ORG-0045':'SEM','ORG-0080':'ECC',
       'ORG-0001':'NESO','ORG-0044':'DCUSA','ORG-0037':'ELEC','ORG-0008':'OFG'}
SPECIAL = {'SRC-0057':'NGX','SRC-0045':'NPGP','SRC-0550':'NPGP','SRC-0016':'UKPNO','SRC-0143':'OFG3','SRC-0222':'NESOD','SRC-0117':'PARL',
           'SRC-0042':'INT','SRC-0061':'INT','SRC-0129':'INT'}
SKIP = {'SRC-0228','SRC-0400','SRC-0401','SRC-1062','SRC-0054','SRC-0055','SRC-0142','SRC-0851','SRC-0038','SRC-0031'}
def pending(rt):
    r = rt.lower()
    return (not rt) or any(x in r for x in ('not checked', 'did not load', 'no statement found', 'terms not', 'no reuse statement', 'expected; not'))
FORCE = {'SRC-0900':'ECC','SRC-0901':'EEX','SRC-0402':'SEM','SRC-0194':'EPEX','SRC-0195':'NP','SRC-0403':'NP','SRC-0404':'NP','SRC-0405':'NP','SRC-0222':'NESOD'}
def fmt(g):
    t = T[g]
    for k, sid in KEY.items(): t = t.replace('{' + k + '}', sid)
    return t.replace('{NT}', KEY['NT']).replace('{NOL}', KEY['NOL'])
TERMSRC = {'CH':'CH','EEX':'EEX','ICE':'ICE','NG':'NG','NPG':'NPG','NPGP':'NPG','ENWL':'ENWL','ENA':'ENA','ELX':'ELX','EMRS':'EMRS','EPEX':None,'NP':'NP',
           'SEM':'SEM','ECC':'ECC','NESO':'NT','NESOD':'NOL','OFG':'OFG','OFG3':'OFG','UKPNO':'OFG'}
edits, cits, seen = [], [], []
unmapped = []
n = 11000
for sid, s in sorted(src.items()):
    if sid in SKIP: continue
    rt = s['reuse_terms']
    if not (pending(rt) or sid in FORCE or sid in SPECIAL and pending(rt)): continue
    g = FORCE.get(sid) or SPECIAL.get(sid) or PUB.get(s['publisher'])
    if g is None or g not in T: unmapped.append(sid); continue
    new = fmt(g)
    if new == rt: continue
    edits.append((sid, 'reuse_terms', rt, new))
    ts = TERMSRC.get(g)
    if ts:
        tsid = KEY[ts]
        cits.append((f'CIT-{n:06d}', 'sources', sid, 'reuse_terms', tsid, 'Terms page read in full for the relevant clause', 'supports', 'high',
                     'Statement of the publisher site terms behind this summary.' if g not in ('UKPNO','OFG3') else 'Ofgem statement that its licence excludes third-party material; the document itself is third-party, so the licence is not assumed.'))
        n += 1
    elif g == 'EPEX':
        cits.append((f'CIT-{n:06d}', 'sources', sid, 'reuse_terms', 'SRC-0401', 'Page footer', 'supports', 'medium',
                     'EPEX site footer limits use to internal purposes and requires approval for commercial use; the legal notice itself could not be read.'))
        n += 1
print('unmapped', unmapped)
# new source reuse_terms (each terms page: same group text) + citations
NG = {'CH':'CH','EEX':'EEX','ICE':'ICE','NG':'NG','ENA':'ENA','ELX':'ELX','NP':'NP','NT':'NESO','NOL':'NESOD','OFG':'OFG','EMRS':'EMRS','NPG':'NPG','ENWL':'ENWL','SEM':'SEM','ECC':'ECC'}
for k, sid, *_ in NEW:
    if k == 'OGL':
        rt = ("The licence page; the licence is the terms. Default attribution when the provider names none: 'Contains public sector information licensed under the Open Government Licence v3.0'. "
              "It excludes personal data, logos, third-party rights and similar; compatible with CC BY 4.0. Read " + D + " (R-019).")
    elif k == 'BMRS':
        rt = ("Licence for people who are not BSC Parties: copy, adapt and exploit BMRS data, including commercially, with the attribution statement 'Contains BMRS data (c) Elexon Limited copyright and database right [year]' and a link where possible; "
              "no suggestion of Elexon endorsement. Read " + D + " (R-019). No BMRS data is stored in the database.")
    else:
        rt = fmt(NG[k])
    src_new[sid]['reuse_terms'] = rt
    cits.append((f'CIT-{n:06d}', 'sources', sid, 'reuse_terms', sid, 'Whole page', 'supports', 'high', 'Page read directly; the summary restates its own terms.')); n += 1
assert n < 11500
def w(path, header, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        cw = csv.writer(f, lineterminator='\r\n'); cw.writerow(header); cw.writerows(rows)
w(OUT + 'SOURCES.csv', hdr, [[r[h] for h in hdr] for r in new_rows])
w(OUT + 'SOURCES_edits.csv', ['source_id', 'field', 'old_value', 'new_value'], edits)
w(OUT + 'CITATIONS.csv', ['citation_id','table_name','record_key','field_name','source_id','locator','support','confidence','quote_or_note'], cits)

# ---- reword edits (near-verbatim runs of 12 or more words from non-OGL publishers)
cit = {c['citation_id']: c for c in rd('CITATIONS')}
desc = {d['mechanism_id']: d for d in rd('DESCRIPTION')}
mil = {m['milestone_id']: m for m in rd('MILESTONE')}
org = {o['org_id']: o for o in rd('ORGANISATIONS')}
CE = []
def ce(cid, new): CE.append((cid, 'quote_or_note', cit[cid]['quote_or_note'], new))
ce('CIT-002500', "Charges fund the build and upkeep of the transmission network, onshore and offshore; transmission-connected generators and suppliers pay them.")
ce('CIT-002508', "CMP408 cuts the notice period from 9 months to 3, and the 2026/27 tariffs (Fixed Tariffs 7 and 8) are the first to use the revised methodology.")
ce('CIT-002511', "Fixed charges are those in BSC Annex D-3.3 and D-3.4, which the BSC Panel decides before each BSC Year begins.")
ce('CIT-002512', "BSCCo bills its charges monthly, issuing the invoice 10 business days before the payment date.")
for c in ('CIT-007057', 'CIT-007064'):
    ce(c, "The portfolio's contracted maximum run time has a 30-minute floor; it is a minimum, not a fixed delivery duration.")
for c in ('CIT-007073', 'CIT-007082'):
    ce(c, "A DER can be generation, storage, demand or a mix of these at one site (SRC-0800 PDF p.6); the day-ahead auctions also cover generation turn-down (SRC-0016 PDF p.3).")
for c in ('CIT-008508', 'CIT-008512'):
    ce(c, "DC, DM, DR, BR, QR and SR are all bought together in one day-ahead auction each day at 14:00, with one uniform clearing price per product and service window.")
for c in ('CIT-008517', 'CIT-008522'):
    ce(c, "BR clears alongside DC, DM, DR and QR in the same daily 14:00 day-ahead auction, at one uniform pay-as-clear price per product and service window (p.46).")
for c in ('CIT-001632', 'CIT-001637'):
    ce(c, "Frequency Response: active power output changes automatically when system frequency moves.")
ce('CIT-001350', "ENA's definition of Dynamic: the DNO buys in advance a provider's ability to deliver an agreed output change after a network abnormality.")
ce('CIT-001360', "ENA's definition of Secure: the DNO buys in advance the option to call a pre-agreed change in a provider's input or output, depending on network conditions close to real time.")
NGN = ('The report says NGED still dispatches some non-standard, long-term legacy products and that they "will cease in 2029" (year stored as 1 January). '
       'It does not name them; the legacy ENA products (Sustain, Secure, Dynamic, Restore) are the non-standard ones.')
for c in ('CIT-003590', 'CIT-003591', 'CIT-003592'): ce(c, NGN)
w(OUT + 'CITATIONS_edits.csv', ['citation_id', 'field', 'old_value', 'new_value'], CE)
ME = [(m, 'notes', mil[m]['notes'], NGN) for m in ('MIL-000123', 'MIL-000124', 'MIL-000125')]
w(OUT + 'MILESTONE_edits.csv', ['milestone_id', 'field', 'old_value', 'new_value'], ME)
d1 = desc['MEC-0123']['summary_paragraph']
o1 = "Transmission Network Use of System (TNUoS) charges recover the cost of installing and maintaining the transmission system in England, Wales, Scotland and offshore, and apply to transmission-connected generators and to suppliers."
n1 = "Transmission Network Use of System (TNUoS) charges pay for the construction and upkeep of the transmission network, onshore and offshore, and fall on transmission-connected generators and on suppliers."
assert o1 in d1
d2 = desc['MEC-0035']['summary_paragraph']
o2 = "Trading stops when the underlying future's intraday settlement price is set, five calendar days before the start of the contract month,"
n2 = "Trading ends when ICE fixes the underlying future's intraday settlement price, five calendar days ahead of the first day of the contract month,"
assert o2 in d2
w(OUT + 'DESCRIPTION_edits.csv', ['mechanism_id', 'field', 'old_value', 'new_value'],
  [('MEC-0123', 'summary_paragraph', d1, d1.replace(o1, n1)), ('MEC-0035', 'summary_paragraph', d2, d2.replace(o2, n2))])
on = org['ORG-0043']['notes']
w(OUT + 'ORGANISATIONS_edits.csv', ['org_id', 'field', 'old_value', 'new_value'],
  [('ORG-0043', 'notes', on, "A contractual body with no separate legal personality, made up of the representatives each nominated electricity market operator (NEMO) appoints; it coordinates the shared tasks of single day-ahead and intraday coupling (SRC-0142).")])
print('edits', len(edits), 'cits', len(cits), 'new src', len(new_rows), 'rewords', len(CE) + 3 + 2 + 1)
from collections import Counter
print(Counter(PUB.get(src[e[0]]['publisher'], '?') for e in edits))
