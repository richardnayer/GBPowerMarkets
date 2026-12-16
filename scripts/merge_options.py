"""Build <drafts>/approved/ from the main drafts plus chosen optional/<option>/ folders.

Usage: python scripts/merge_options.py research/drafts/R-XXX [option ...]
Rows of an option's CSV are appended to the same-named main file; for *_edits.csv an option row replaces a
main row on the same (key, field). Files only in the option are copied.
"""
import csv
import os
import shutil
import sys


def rd(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))


def wr(p, rows):
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        csv.writer(f, lineterminator='\r\n').writerows(rows)


base = sys.argv[1].rstrip('/\\')
out = os.path.join(base, 'approved')
if not any(f.endswith('.csv') for f in os.listdir(base)):
    sys.exit(f'{base} has no main-draft CSVs at its top level (are they only in approved/?); nothing changed.')
for opt in sys.argv[2:]:
    if not os.path.isdir(os.path.join(base, 'optional', opt)):
        sys.exit(f'optional/{opt} is not a folder; nothing changed.')
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
for f in os.listdir(base):
    if f.endswith('.csv'):
        shutil.copy(os.path.join(base, f), out)
for opt in sys.argv[2:]:
    od = os.path.join(base, 'optional', opt)
    for f in sorted(os.listdir(od)):
        if not f.endswith('.csv'):
            continue
        rows = rd(os.path.join(od, f))
        tgt = os.path.join(out, f)
        if os.path.exists(tgt):
            cur = rd(tgt)
            if cur[0] != rows[0]:
                sys.exit(f'{opt}/{f}: header differs from the main file')
            keys = {(r[0], r[1]) for r in rows[1:]} if f.endswith('_edits.csv') else set()
            ids = {r[0] for r in rows[1:]} if not f.endswith('_edits.csv') else set()
            kept = [r for r in cur[1:] if (r[0], r[1]) not in keys and r[0] not in ids]
            wr(tgt, [cur[0]] + kept + rows[1:])
        else:
            wr(tgt, rows)
    print('merged', opt)
