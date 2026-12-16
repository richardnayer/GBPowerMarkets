"""Merge the optional rows into a copy of the main drafts, renumbering the placeholder PAR-009xxx ids.

Usage:  python renumber_optional.py <out_folder> <first_free_PAR_number>
Copies ../approved/*.csv to <out_folder>, then appends this folder's PARAMETER_VALUES (new PAR ids), MILESTONE,
LK_PARAMETER, SOURCES and CITATIONS (citation ids are already real, CIT-016200 and up; their record_key is remapped).
Run apply_research.py on <out_folder>. Use ids that are free at apply time (check the validator 'Next free IDs' line).
"""
import csv, os, shutil, sys
out, par0 = sys.argv[1], int(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__)); main = os.path.join(os.path.dirname(here), 'approved')
os.makedirs(out, exist_ok=True)
for f in os.listdir(main):
    if f.endswith('.csv'):
        shutil.copy(os.path.join(main, f), out)
rd = lambda p: list(csv.reader(open(p, encoding='utf-8-sig', newline='')))
def app(name, rows):
    p = os.path.join(out, name); cur = rd(p) + rows
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        csv.writer(f, lineterminator='\r\n').writerows(cur)
par = rd(os.path.join(here, 'PARAMETER_VALUES.csv'))[1:]
mp = {}
for i, r in enumerate(par):
    mp[r[0]] = 'PAR-%06d' % (par0 + i); r[0] = mp[r[0]]
app('PARAMETER_VALUES.csv', par)
cits = rd(os.path.join(here, 'CITATIONS.csv'))[1:]
for r in cits:
    if r[2] in mp: r[2] = mp[r[2]]
app('CITATIONS.csv', cits)
for n in ('MILESTONE', 'LK_PARAMETER', 'SOURCES'):
    app(n + '.csv', rd(os.path.join(here, n + '.csv'))[1:])
print('ok', len(par), 'PAR rows,', len(cits), 'citations')
