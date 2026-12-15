"""Renumber the placeholder PAR-009xxx ids in this folder to real ids and append the rows to a copy of the main drafts.

Usage:  python renumber_optional.py <out_folder> <first_free_PAR_number> <first_free_CIT_number>
Copies ../*.csv to <out_folder>, appends PARAMETER_VALUES_AR1_AR2_and_asp.csv (new PAR ids), the citations that cite
them (new CIT ids; the mechanism_org_role citations are left out), LK_PARAMETER.csv and SCHEME_INFO_edits.csv, then
run apply_research.py on <out_folder>. Use only the ids free at apply time (check the validator 'Next free IDs' line).
"""
import csv, os, shutil, sys
out, par0, cit0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
here = os.path.dirname(os.path.abspath(__file__)); main = os.path.dirname(here)
os.makedirs(out, exist_ok=True)
for f in os.listdir(main):
    if f.endswith('.csv'):
        shutil.copy(os.path.join(main, f), out)
rd = lambda p: list(csv.reader(open(p, encoding='utf-8-sig', newline='')))
def app(name, rows):
    p = os.path.join(out, name); cur = rd(p) + rows
    with open(p, 'w', encoding='utf-8-sig', newline='') as f:
        csv.writer(f, lineterminator='\r\n').writerows(cur)
par = rd(os.path.join(here, 'PARAMETER_VALUES_AR1_AR2_and_asp.csv'))[1:]
mp = {}
for i, r in enumerate(par):
    mp[r[0]] = 'PAR-%06d' % (par0 + i); r[0] = mp[r[0]]
app('PARAMETER_VALUES.csv', par)
cits = [r for r in rd(os.path.join(here, 'CITATIONS_for_optional_rows.csv'))[1:] if r[1] == 'parameter_values']
for i, r in enumerate(cits):
    r[0] = 'CIT-%06d' % (cit0 + i); r[2] = mp[r[2]]
app('CITATIONS.csv', cits)
app('CITATIONS.csv', [['CIT-%06d' % (cit0 + len(cits))] + r[1:] for r in rd(os.path.join(here, 'CITATIONS_scheme_info_indexation.csv'))[1:]])
shutil.copy(os.path.join(here, 'LK_PARAMETER.csv'), out); shutil.copy(os.path.join(here, 'SCHEME_INFO_edits.csv'), out)
print('ok', len(par), 'PAR rows,', len(cits) + 1, 'citations')
