"""Extract sections (B) to (D) of the CfD results documents into tables.json (read by ../build_r144.py).
AR4 to AR6: parsed from the GOV.UK accessible webpages (HTML saved locally as ar4.html .. ar6.html in a scratch folder given as argv[1]).
AR1 to AR3, AR7 and AR7a: values transcribed from the PDF text layer / rendered pages (checked against the totals noted below).
Run: python -X utf8 make_tables.py <folder with ar4.html ar5.html ar6.html>
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse_ar
folder = sys.argv[1]
R = {}
def sec(price_base, letters, sections, tables, note_extra=''):
    return {'price_base': price_base, 'letters': letters, 'sections': sections, 'tables': tables, 'note_extra': note_extra}
for n in (4, 5, 6):
    d = parse_ar.parse(os.path.join(folder, f'ar{n}.html'))
    R[str(n)] = sec('2012', {'notional': 'B', 'actual': 'C', 'apps': 'D'},
                    {'notional': 'B', 'actual': 'C', 'apps': 'D'},
                    {k: [[p, y, v] for p, y, v, _ in d[k]] for k in 'BCD'})
def tab(pot, years, vals):
    return [[pot, y, v] for y, v in zip(years, vals)]
# AR1: B is one estimate ("Estimated Budget spend"); checked: pot rows sum to the printed Total Spend row
y1 = ['2015/16', '2016/17', '2017/18', '2018/19', '2019/20', '2020/21']
R['1'] = sec('2012', {'actual': 'B'}, {'actual': 'B'},
             {'B': tab('Pot 1', y1, [-12737.08, 509402.54, 5987131.84, 34121360.42, 64907098.50, 56402177.53]) +
                   tab('Pot 2', y1, [0.00, 0.00, 1639720.91, 53114615.97, 218397439.00, 258851107.50])},
             'Round 1 publishes a single estimated spend (negative values possible), not separate notional and actual figures; the pot rows add to the printed total row')
y2 = ['2021/22', '2022/23', '2023/24', '2024/25']
R['2'] = sec('2012', {'actual': 'B', 'apps': 'C'}, {'actual': 'B', 'apps': 'C'},
             {'B': tab('Pot 2', y2, [21724242.99, 170471434.83, 176180301.61, 148538708.02]),
              'C': tab('Pot 2', y2, [1144766272.11, 1567676545.34, 1469162505.10, 1369463845.48])},
             'Round 2 publishes a single estimated budget impact')
y3 = ['2023/24', '2024/25', '2025/26', '2026/27']
R['3'] = sec('2012', {'notional': 'B', 'actual': 'C', 'apps': 'D'}, {'notional': 'B', 'actual': 'C', 'apps': 'D'},
             {'B': tab('Pot 2', y3, [-17349380.97, -113935430.01, -220191023.00, -307049253.88]),
              'C': tab('Pot 2', y3, [0.0, 0.0, 0.0, 0.0]),
              'D': tab('Pot 2', y3, [136484865.91, 402261879.40, 372480819.60, 413994655.05])})
y7 = ['2028/29', '2029/30', '2030/31', '2031/32', '2032/33']
R['7'] = sec('2024', {'actual': 'B', 'apps': 'C', 'apps2012': 'C'}, {'actual': 'B', 'apps': 'C24', 'apps2012': 'C12'},
             {'B': tab('Pot 3', y7, [118741970.78, 500051058.40, 713482432.47, 1386258846.29, 1783922266.72]) +
                   tab('Pot 4', y7[:4], [None, 245484.55, 112894888.85, 133055961.51]),
              'C24': tab('Pot 3', y7, [460123146.14, 1202552407.35, 2702610798.60, 6117419610.13, 7397166575.76]) +
                     tab('Pot 4', y7[:4], [None, 1019211.74, 350003212.24, 406286051.66]),
              'C12': tab('Pot 3', y7, [330230381.98, 863071862.75, 1939663770.15, 4390472054.19, 5308946451.42]) +
                     tab('Pot 4', y7[:4], [None, 731488.27, 251197305.42, 291591499.27])},
             'Pot 4 shows a dash (nil) for 2028/29, not stored')
ya = ['2027/28', '2028/29', '2029/30', '2030/31']
yb = ['2028/29', '2029/30', '2030/31', '2031/32']
R['7a'] = sec('2024', {'notional': 'B', 'actual': 'C', 'apps': 'D', 'apps2012': 'D'},
              {'notional': 'B', 'actual': 'C', 'apps': 'D24', 'apps2012': 'D12'},
              {'B': tab('Pot 1', ya, [-11628646.71, 51079417.11, 220771692.81, 288354215.71]) +
                    tab('Pot 2', yb, [2749173.15, 12625833.47, 14873635.26, 14987758.66]),
               'C': tab('Pot 1', ya, [0.00, 51079417.11, 220771692.81, 288354215.71]) +
                    tab('Pot 2', yb, [2749173.15, 12625833.47, 14873635.26, 14987758.66]),
               'D24': tab('Pot 1', ya, [24804223.31, 209773114.55, 605354946.10, 723102257.64]) +
                      tab('Pot 2', yb, [5430170.32, 55420316.67, 119539263.18, 120284492.44]),
               'D12': tab('Pot 1', ya, [17801991.07, 150554164.31, 434463244.82, 518970490.31]) +
                      tab('Pot 2', yb, [3897233.24, 39775161.27, 85793329.18, 86328180.22])})
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__))), exist_ok=True)
json.dump({'results': R}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tables.json'), 'w', encoding='utf-8'), indent=1)
print('ok', {k: {t: len(v) for t, v in x['tables'].items()} for k, x in R.items()})
