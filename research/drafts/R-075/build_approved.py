"""Build research/drafts/R-075/approved/ from the agent drafts and the human decisions of 2026-12-14.

Decisions are added here one by one as the human answers the proposal's questions.

  Q1  QR max_initiation_time_s 300 -> 0 (MEC-0010/0011): approved, AFTER recording the Minimum Activation
      Period and Recovery Period, which the 300 s value had been standing in for. New LK_PARAMETER codes
      min_activation_period and recovery_period, LK_UNIT minute, PARAMETER_VALUES for QR (MEC-0010/0011) and
      SR (MEC-0012/0013), new source SRC-0300 (QR Service Summary v5.0, July 2025, supplied by the human).
      The two contradicts citations (CIT-001971/72) are dropped as stale once the value is corrected.

  Q2  OFR closed 17 April 2026: MEC-0017 closed; MIL-000004 actual, source kept as SRC-0149 (gives the date),
      SRC-0287 cited for date_status; REL-0046/47 (QR replaces OFR). Approved with that change.
  Q3  LK_UNIT gbp_per_h for the OFR availability fee: approved as drafted (in LK_UNIT.csv and MARKET_INFO.csv).
  Q4a Linking Notice minimum utilisation (human query): LK_PARAMETER min_continuous_delivery (named from the market
      side, human decision), 120 minutes for MEC-0012, SRC-0301 (Linking Notice 24 February 2026).
  Q4  Positive SR (MEC-0012) trading period 30 to 360 while the Linking Notice is in force; Negative SR stays 30.
      2-hour Flexible Group minimum (Procurement Rules 9.5.3) to R-113 as an order-type lead.
  Q5  Ramp rate lower bounds (optional/TECHNICAL_edits.csv): QR 0.0166667 (medium, derived), SR 0.00111111 (high).
  Q6  SR pre_fault no -> unknown (optional/TECHNICAL_pre_fault_edits.csv); citations become context; R-108.
  Q7  38 co_optimised_with links (REL-0048..0085): approved as drafted; with the 28 existing, all 12 EAC products pair.
  Q8  MW Dispatch (MEC-0018) gate closure -1 / 16:00 (daily price-revision deadline) kept with its note, as drafted.
  Q9  Balancing Reserve non_bmu no (ELG-000073/075) kept as drafted (BR guidance p.8, Service Terms).

Run:  python research/drafts/R-075/build_approved.py
"""
import csv
import io
import os
import shutil

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'approved')
TODAY = '2026-12-14'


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

# Start from the main drafts (optional/ edits are added only by later decisions)
tables = {}
for f in sorted(os.listdir(D)):
    if f.endswith('.csv'):
        tables[f] = read(os.path.join(D, f))

# ---- Q1 ------------------------------------------------------------------------------------------------
ch, crows = tables['CITATIONS.csv']
crows = [r for r in crows if r[0] not in ('CIT-001971', 'CIT-001972')]

sh, srows = tables['SOURCES.csv']
SRC = 'SRC-0300'
srows.append([SRC, 'Quick Reserve Service Summary, version 5.0 (July 2025)', 'ORG-0001',
              'https://www.neso.energy/document/364336/download', 'primary', 'other', '2025-07 (v5.0)', TODAY, '',
              'Supports the QR Service Terms and Procurement Rules (Phase 2, non-BM participation, Ofgem approval '
              '4 July 2025). PDF p.5 (technical parameters): Minimum Activation Period not greater than 5 minutes, '
              'Maximum Recovery Period not greater than 3 minutes. PDF p.11-12: providers declare a Minimum '
              'Activation Period of 1 to 5 minutes inclusive (including ramping); recovery period up to 3 minutes.',
              'NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property '
              'in site content; copies for own use only. Facts and links only; definitions are paraphrased.'])
assert len(srows[-1]) == len(sh)

uh, urows = tables['LK_UNIT.csv']
urows.append(['minute', 'minutes', 'A duration in minutes.', 'SRC-0042'])

lk_h = ['code', 'label', 'definition', 'source_id']
write('LK_PARAMETER.csv', lk_h, [
    ['min_activation_period', 'Minimum activation period',
     'The shortest time a unit must deliver once instructed, including ramping, declared by the provider (for a BM '
     'unit, its minimum non-zero time). The value stored is the longest declaration the service allows.', SRC],
    ['recovery_period', 'Recovery period',
     'The time after one instruction ends before the unit can be instructed again, declared by the provider (for a '
     'BM unit, its minimum zero time). The value stored is the longest declaration the service allows.', SRC],
])
# SR definitions cite the SR Service Terms, but one source_id per code: the QR summary defines both terms
# plainly; SR's p.29-30 definitions are cited on the SR values below.

ph = ['parameter_value_id', 'mechanism_id', 'sub_market_id', 'order_type_id', 'parameter', 'qualifier', 'technology',
      'zone', 'value', 'unit', 'price_base_year', 'valid_from', 'valid_to', 'as_of_date', 'value_status', 'source_id',
      'notes', 'record_status', 'last_verified_date', 'last_verified_by']
prows, n = [], 91
spec = [  # mechanism, parameter, value, source, valid_from, note, citation locator
    ('MEC-0010', 'min_activation_period', '5', SRC, '', 'Not greater than 5 minutes; the provider declares 1 to 5 minutes.', 'PDF p.5 (technical parameters) and p.11 (Minimum Activation Period)'),
    ('MEC-0011', 'min_activation_period', '5', SRC, '', 'Not greater than 5 minutes; the provider declares 1 to 5 minutes.', 'PDF p.5 (technical parameters) and p.11 (Minimum Activation Period)'),
    ('MEC-0010', 'recovery_period', '3', SRC, '', 'Not greater than 3 minutes (maximum recovery period).', 'PDF p.5 (technical parameters) and p.12 (Recovery Period)'),
    ('MEC-0011', 'recovery_period', '3', SRC, '', 'Not greater than 3 minutes (maximum recovery period).', 'PDF p.5 (technical parameters) and p.12 (Recovery Period)'),
    ('MEC-0012', 'min_activation_period', '30', 'SRC-0290', '2026-03-31', 'Declared MNZT for a BM unit, or the declared minimum instruction length for a non-BM unit; not greater than 30 minutes.', 'PDF p.29 (definition: Minimum Activation Period) and p.32 (Schedule 2: MNZT)'),
    ('MEC-0013', 'min_activation_period', '30', 'SRC-0290', '2026-03-31', 'Declared MNZT for a BM unit, or the declared minimum instruction length for a non-BM unit; not greater than 30 minutes.', 'PDF p.29 (definition: Minimum Activation Period) and p.32 (Schedule 2: MNZT)'),
    ('MEC-0012', 'recovery_period', '60', 'SRC-0290', '2026-03-31', 'Declared MZT for a BM unit, or the declared recovery time for a non-BM unit; not greater than 60 minutes.', 'PDF p.30 (definition: Recovery Period) and p.32 (Schedule 2: MZT)'),
    ('MEC-0013', 'recovery_period', '60', 'SRC-0290', '2026-03-31', 'Declared MZT for a BM unit, or the declared recovery time for a non-BM unit; not greater than 60 minutes.', 'PDF p.30 (definition: Recovery Period) and p.32 (Schedule 2: MZT)'),
]
# Main-session citations start after the CSV/ maximum (R-004 batch 8 holds CIT-002000..002034)
import re as _re
with open(os.path.join(D, '..', '..', '..', 'CSV', 'CITATIONS.csv'), encoding='utf-8-sig') as _fh:
    cn = max(int(_re.match(r'CIT-(\d+)', l).group(1)) for l in _fh if l.startswith('CIT-')) + 1
assert cn > max(int(r[0].split('-')[1]) for r in crows)
for mec, par, val, src, vf, note, loc in spec:
    pid = f'PAR-{n:06d}'
    prows.append([pid, mec, '', '', par, 'upper limit on the provider declaration', '', '', val, 'minute', '', vf, '', '',
                  'final', src, note, 'proposed', '', ''])
    crows.append([f'CIT-{cn:06d}', 'parameter_values', pid, 'value', src, loc, 'supports', 'high', note])
    n += 1
    cn += 1
write('PARAMETER_VALUES.csv', ph, prows)

# ---- Q2 ------------------------------------------------------------------------------------------------
# OFR closed 17 April 2026: MEC-0017 status closed (status_as_of = the date the status was checked), the two
# Quick Reserve replaces-OFR links, MIL-000004 actual. The milestone keeps SRC-0149 as its source (it gives the
# date and time); SRC-0287 confirms the closure happened but gives no date, so it is cited for date_status only.
mh, mrows = tables['MILESTONE_edits.csv']
assert any(r[0] == 'MIL-000004' and r[1] == 'source_id' for r in mrows)
mrows = [r for r in mrows if not (r[0] == 'MIL-000004' and r[1] == 'source_id')]
tables['MILESTONE_edits.csv'] = (mh, mrows)
crows.append([f'CIT-{cn:06d}', 'milestone', 'MIL-000004', 'date_status', 'SRC-0287',
              'Page text (Fast reserve: has now ceased)', 'supports', 'high',
              'NESO states in the past tense that the Fast reserve service has now ceased, so the scheduled closure '
              'of 17 April 2026 (SRC-0149) happened: date_status actual. The page gives no date.'])
cn += 1

# ---- Q4a -----------------------------------------------------------------------------------------------
# Human query 2026-12-14: the Linking Notice requires each Positive SR unit to register a maximum utilisation
# period of not less than two hours. Recorded from the market side as a minimum (human decision on the name):
# LK_PARAMETER min_continuous_delivery, PARAMETER_VALUES 120 minutes for MEC-0012, new source SRC-0301.
LINK = 'SRC-0301'
srows.append([LINK, 'Slow Reserve Linking Notice (24 February 2026)', 'ORG-0001',
              'https://www.neso.energy/document/377621/download', 'primary', 'other', '2026-02-24', TODAY, '',
              'Issued under paragraph 7 of the SR Procurement Rules v1.0, with immediate effect for a transitional '
              'period ending when NESO notifies. PDF p.1: Positive SR windows linked into three blocks (06:00-10:30, '
              '10:30-15:00, 15:00-21:00 local time); NESO will not require delivery beyond a unit\'s registered '
              'maximum utilisation period, which must be not less than two hours including ramping (para 3(a)); the '
              'provider calls the control room 30 minutes before it expires (para 3(b)). PDF p.2 (para 4): does not '
              'affect 21:00-06:00 windows, Negative SR or Optional Availability.',
              'NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property '
              'in site content; copies for own use only. Facts and links only; definitions are paraphrased.'])
lh, lrows = read(os.path.join(OUT, 'LK_PARAMETER.csv'))
lrows.append(['min_continuous_delivery', 'Minimum continuous delivery duration',
              'The shortest continuous delivery, including ramping, that a unit must be able to sustain when '
              'instructed: the shortest maximum utilisation period the service accepts at registration.', LINK])
write('LK_PARAMETER.csv', lh, lrows)
pid = f'PAR-{n:06d}'
note = ('NESO term: registered maximum utilisation period of not less than two hours, including ramping. Applies to '
        'Positive SR in the linked windows 06:00-21:00 only, while the Linking Notice is in force (transitional; '
        'end date to be notified by NESO).')
prows.append([pid, 'MEC-0012', '', '', 'min_continuous_delivery', 'lower limit on the provider registration; '
              'linked windows 06:00-21:00 only', '', '', '120', 'minute', '', '2026-02-24', '', '2026-02-24', 'final',
              LINK, note, 'proposed', '', ''])
n += 1
write('PARAMETER_VALUES.csv', ph, prows)
crows.append([f'CIT-{cn:06d}', 'parameter_values', pid, 'value', LINK, 'PDF p.1 (paragraphs 2 and 3(a)); PDF p.2 '
              '(paragraph 4)', 'supports', 'high', note])
cn += 1

# ---- Q4 ------------------------------------------------------------------------------------------------
# Positive SR trading period 30 to 360 while the Linking Notice is in force (human decision); Negative SR 30.
# The 2-hour Flexible Group minimum is a bid format, not a trading period: lead added to R-113 at apply time.
mih, mirows = tables['MARKET_INFO.csv']
psr = [r for r in mirows if r[0] == 'MEC-0012']
assert len(psr) == 1
psr = psr[0]
assert psr[mih.index('max_trading_period_minutes')] == '30'
psr[mih.index('max_trading_period_minutes')] = '360'
psr[mih.index('notes')] = ('The base product is the 30-minute SR Window, each its own contract. While the Linking Notice '
                           'of 24 February 2026 is in force (transitional; end to be notified by NESO), Positive SR '
                           'windows 06:00-10:30, 10:30-15:00 and 15:00-21:00 are linked and must be offered as one '
                           'Flexible Group per block (270, 270 and 360 minutes), so the longest traded block is 360 '
                           'minutes. Revert to 30 when the notice ends (R-113).')
tables['MARKET_INFO.csv'] = (mih, mirows)
byid = {r[0]: r for r in crows}
c94 = byid['CIT-001794']
c94[ch.index('source_id')] = LINK
c94[ch.index('locator')] = 'PDF p.1 (paragraph 1: linked blocks 06:00-10:30, 10:30-15:00, 15:00-21:00)'
c94[ch.index('quote_or_note')] = ('Positive SR windows are linked into blocks of 270, 270 and 360 minutes for a '
                                  'transitional period; the longest is 360 minutes.')
crows.append([f'CIT-{cn:06d}', 'market_info', 'MEC-0012', 'max_trading_period_minutes', 'SRC-0291',
              'PDF p.8 (paragraph 9.7: Linked SR Windows offered in one Flexible Group)', 'supports', 'high',
              'A sell order for a Linked SR Window is valid only within a Flexible Group covering every window it is '
              'linked with, so each linked block trades as one product.'])
cn += 1
crows.append([f'CIT-{cn:06d}', 'market_info', 'MEC-0012', 'notes', LINK, 'PDF p.1 (opening paragraph and paragraph 1)',
              'supports', 'high', 'Immediate effect for a transitional period ending when NESO notifies; three linked '
              'blocks for Positive SR only.'])
cn += 1

# ---- Q5 ------------------------------------------------------------------------------------------------
# Ramp rate lower bounds from optional/TECHNICAL_edits.csv (human decision): SR stated rule (high), QR derived
# from "in line with Time to Full Delivery" of 1 minute (medium).
teh, terows = tables['TECHNICAL_edits.csv']
oh, orows = read(os.path.join(D, 'optional', 'TECHNICAL_edits.csv'))
assert oh == teh and not {(r[0], r[1]) for r in orows} & {(r[0], r[1]) for r in terows}
terows += orows
tables['TECHNICAL_edits.csv'] = (teh, terows)
for m in ('MEC-0010', 'MEC-0011'):
    crows.append([f'CIT-{cn:06d}', 'technical', m, 'ramp_rate_lower_bound_pu_per_s', 'SRC-0289',
                  'PDF p.6 (time to full delivery up to 1 minute) and p.7 (minimum ramp rate in line with Time to '
                  'Full Delivery)', 'supports', 'medium',
                  'Derived: the minimum ramp-up and ramp-down rate is "in line with Time to Full Delivery", which is '
                  '1 minute, so full contracted output in 60 s = 1/60 = 0.0166667 pu per second.'])
    cn += 1
for m in ('MEC-0012', 'MEC-0013'):
    crows.append([f'CIT-{cn:06d}', 'technical', m, 'ramp_rate_lower_bound_pu_per_s', 'SRC-0290',
                  'PDF p.32 (Schedule 2: minimum ramp rate)', 'supports', 'high',
                  'A unit may not deliver at a rate of less than 100% per 15 minutes (ramp-up and ramp-down): '
                  '1/900 = 0.00111111 pu per second.'])
    cn += 1

# ---- Q6 ------------------------------------------------------------------------------------------------
# SR pre_fault no -> unknown (human decision): "typically post-fault" does not exclude pre-fault dispatch.
ph2, prow2 = read(os.path.join(D, 'optional', 'TECHNICAL_pre_fault_edits.csv'))
assert ph2 == teh and not {(r[0], r[1]) for r in prow2} & {(r[0], r[1]) for r in terows}
terows += prow2
tables['TECHNICAL_edits.csv'] = (teh, terows)
byid = {r[0]: r for r in crows}
for cid in ('CIT-001815', 'CIT-001849'):
    r = byid[cid]
    assert r[ch.index('field_name')] == 'pre_fault'
    r[ch.index('support')] = 'context'
    r[ch.index('quote_or_note')] = ('The guidance says SR will typically be dispatched in post-fault scenarios; it '
                                    'neither states nor excludes pre-fault dispatch, and the Service Terms and '
                                    'Procurement Rules are silent. Stored as unknown (human decision 2026-12-14); '
                                    'R-108.')
# --------------------------------------------------------------------------------------------------------

tables['CITATIONS.csv'] = (ch, crows)
tables['SOURCES.csv'] = (sh, srows)
tables['LK_UNIT.csv'] = (uh, urows)
for f, (h, rows) in tables.items():
    write(f, h, rows)
print(f'approved/ built; last citation CIT-{cn - 1:06d}, last parameter PAR-{n - 1:06d}')
