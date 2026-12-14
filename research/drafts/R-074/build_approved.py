"""Build research/drafts/R-074/approved/ from the agent drafts and the human decisions of 2026-12-14.

Decisions (proposal questions 1-7, answered one by one):
  3  LFSM (MEC-0007) availability_payment and utilisation_payment = no (unpaid Grid Code default mode).
  4  MEC-0007 class stays so_ancillary_service; the description's last sentence is replaced so the definition is
     clear. The MARKET_INFO note about monthly holding prices (an FSM matter) is reworded to match.
  5  Supplier eligibility for MEC-0001..0006 from no to unknown (optional/ELIGIBILITY_edits.csv).
  6  FSM (MEC-0008) technical: dispatcher self, dispatch_method automatic_frequency, note that NESO instructs the
     unit into FSM.
  7  MEC-0008 availability_payment_unit gbp_per_mw_h (as drafted).
  8  Delivery window for DC/DM/DR: 23:00 to 23:00 next day (R-110 column), cited to the Procurement Rules p.27.
  9  DC/DM/DR direction cited to the Provider Guidance (SRC-0281) and the Procurement Rules; other unsupported
     values stay as they are and go to R-108.

Run:  python research/drafts/R-074/build_approved.py
"""
import csv
import io
import os
import shutil

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..', '..'))
OUT = os.path.join(D, 'approved')
OFF = 'delivery_window_end_offset_days'


def read(p):
    with open(p, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    return rows[0], rows[1:]


def write(name, header, rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\r\n').writerows([header] + rows)
    with open(os.path.join(OUT, name), 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

# Unchanged drafts
for f in ('ELIGIBILITY.csv', 'SOURCES.csv', 'TECHNICAL_edits.csv'):
    shutil.copy2(os.path.join(D, f), os.path.join(OUT, f))
shutil.copy2(os.path.join(D, 'optional', 'ELIGIBILITY_edits.csv'), os.path.join(OUT, 'ELIGIBILITY_edits.csv'))

# MARKET_INFO: the MEC-0008 row gets the R-110 column (blank)
mh_csv, _ = read(os.path.join(ROOT, 'CSV', 'MARKET_INFO.csv'))
dh, drows = read(os.path.join(D, 'MARKET_INFO.csv'))
i = dh.index('delivery_window_end') + 1
dh, drows = dh[:i] + [OFF] + dh[i:], [r[:i] + [''] + r[i:] for r in drows]
assert dh == mh_csv
write('MARKET_INFO.csv', dh, drows)

OLD_NOTE_7 = ('Holding prices are submitted monthly by generators (Frequency Response Price Submission System); the '
              'service is an obligation set by the Grid Code and the connection agreement, not a daily auction.')
NEW_NOTE_7 = ('LFSM is the default Grid Code mode and is not separately paid. Holding prices submitted monthly through '
              'the Frequency Response Price Submission System apply only when NESO instructs Frequency Sensitive Mode '
              '(MEC-0008). The obligation is set by the Grid Code and the connection agreement, not a daily auction.')
mi_edits = [['MEC-0007', 'availability_payment', '', 'no'],
            ['MEC-0007', 'utilisation_payment', '', 'no'],
            ['MEC-0007', 'notes', OLD_NOTE_7, NEW_NOTE_7]]
for n in range(1, 7):
    m = f'MEC-{n:04d}'
    mi_edits += [[m, 'delivery_window_start', '', '23:00'], [m, 'delivery_window_end', '', '23:00'], [m, OFF, '', '1']]
write('MARKET_INFO_edits.csv', ['mechanism_id', 'field', 'old_value', 'new_value'], mi_edits)

# TECHNICAL: MEC-0008 self / automatic_frequency with a note (decision 6)
th, trows = read(os.path.join(D, 'TECHNICAL.csv'))
assert len(trows) == 1 and trows[0][0] == 'MEC-0008'
r = trows[0]
r[th.index('dispatcher')] = 'self'
r[th.index('dispatch_method')] = 'automatic_frequency'
r[th.index('notes')] = ('NESO instructs the unit into Frequency Sensitive Mode (CUSC 4.1.3); in that mode the unit '
                        'responds automatically to frequency, so it is not dispatched instruction by instruction.')
write('TECHNICAL.csv', th, trows)

# DESCRIPTION: MEC-0007 last sentence (decision 4)
desc = {x[0]: x[1] for x in read(os.path.join(ROOT, 'CSV', 'DESCRIPTION.csv'))[1]}
old = desc['MEC-0007']
last = ("Generators set their own holding prices for commercial response each month through NESO's Frequency "
        "Response Price Submission System.")
assert old.endswith(last)
new = old[:-len(last)] + ('Unlike Frequency Sensitive Mode, LFSM is not instructed by NESO and is not separately paid: '
                          "NESO's MFR FAQ describes it as a Grid Code capability rather than an ancillary service. It "
                          'is grouped here with system operator ancillary services because NESO requires it of '
                          'connected generators.')
write('DESCRIPTION_edits.csv', ['mechanism_id', 'field', 'old_value', 'new_value'],
      [['MEC-0007', 'summary_paragraph', old, new]])

# CITATIONS
ch, crows = read(os.path.join(D, 'CITATIONS.csv'))
c = {x: ch.index(x) for x in ch}
byid = {x[0]: x for x in crows}
# CIT-001674 contradicted the old MEC-0009 max_capacity_mw; the edit to 100 makes it stale (CHANGE_LOG keeps the old value)
crows = [x for x in crows if x[0] != 'CIT-001674']
byid = {x[0]: x for x in crows}
# CIT-001639: class kept, question answered
byid['CIT-001639'][c['quote_or_note']] = ('The FAQ says LFSM is not an ancillary service in the Grid Code sense and is '
                                          'not instructed. Class kept as so_ancillary_service (decided 2026-12-14) '
                                          'because NESO requires it; the description says so.')
# CIT-001654: the instruction now backs the TECHNICAL note, not the dispatcher
x = byid['CIT-001654']
x[c['field_name']] = 'notes'
x[c['quote_or_note']] = ('NESO may instruct the BM Unit to provide Mode A Frequency Response (FSM) in a permitted '
                         'combination of primary, secondary and high frequency response.')
n = max(int(k.split('-')[1]) for k in byid) + 1
new_rows = []


def cite(table, key, field, src, loc, support, conf, note):
    global n
    new_rows.append([f'CIT-{n:06d}', table, key, field, src, loc, support, conf, note])
    n += 1


cite('technical', 'MEC-0008', 'dispatcher', 'SRC-0283', 'Section What is FSM', 'supports', 'medium',
     'Once in FSM the unit adjusts its own output automatically with frequency; NESO\'s instruction only switches '
     'the mode (recorded in the notes). Stored as self (decided 2026-12-14).')
cite('market_info', 'MEC-0007', 'availability_payment', 'SRC-0283', 'Sections What is LFSM and How is MFR paid',
     'supports', 'high', 'LFSM is the default mode, not instructed and not an ancillary service; payment (holding and '
     'response energy) applies to FSM, the instructed mode.')
cite('market_info', 'MEC-0007', 'availability_payment', 'SRC-0284', 'PDF p.7-8 (paras 4.1.3.4, 4.1.3.8)', 'context',
     'medium', 'CUSC payments for Frequency Response are for response NESO instructs (Mode A); LFSM is not instructed.')
cite('market_info', 'MEC-0007', 'utilisation_payment', 'SRC-0283', 'Sections What is LFSM and How is MFR paid',
     'supports', 'high', 'The response energy payment applies to FSM; LFSM is not separately paid.')
cite('market_info', 'MEC-0007', 'notes', 'SRC-0283', 'Sections What is LFSM, What is FSM, How is MFR paid',
     'supports', 'high', 'LFSM is the default, unpaid mode; holding prices submitted through FRPS are paid in FSM.')
cite('description', 'MEC-0007', 'summary_paragraph', 'SRC-0283', 'Section What is LFSM', 'supports', 'high',
     'LFSM is not instructed and is not an ancillary service in the Grid Code sense (supports the last sentence).')
for k in range(1, 7):
    m = f'MEC-{k:04d}'
    for f in ('delivery_window_start', 'delivery_window_end', OFF):
        cite('market_info', m, f, 'SRC-0047', 'PDF p.27 (defined terms: Service Day, Response Window)', 'supports',
             'high', '"Service Day": each twenty-four (24) hour period commencing at 23.00 hours; delivery runs in '
             'four-hour Response Windows from 23.00. So 23:00 to 23:00 the next day.')
    cite('mechanism', m, 'direction', 'SRC-0281', 'PDF p.6 (Overview of the services); PDF p.38 (reason codes)',
         'supports', 'medium', 'NESO procures low and high frequency services separately (DCL/DCH, DML/DMH, DRL/DRH). '
         'High = response to high frequency (reduce output or increase demand: down); Low = the reverse (up). The '
         'up/down reading is the frequency response convention; the guidance does not state it in words.')
    cite('mechanism', m, 'direction', 'SRC-0047', 'PDF p.27 (defined terms: Response Products)', 'context', 'medium',
         'Response Products are Dynamic Containment (Low) and (High), Dynamic Moderation (Low) and (High), Dynamic '
         'Regulation (Low) and (High).')
write('CITATIONS.csv', ch, crows + new_rows)
print(f'approved/ built: {len(new_rows)} citations added (to CIT-{n - 1:06d}), {len(mi_edits)} MARKET_INFO edits')
