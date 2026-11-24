#!/usr/bin/env python3
"""R-089: draft the changes to scripts/validate.py and scripts/build_sqlite.py without touching them.

  python research/drafts/R-089/make_patches.py

Writes, into research/drafts/R-089/:
  validate_r089.patch, build_sqlite_r089.patch   unified diffs against the current scripts (apply with
                                                 `git apply` after the human approves; R-089 apply item)
  validate_r089.py, build_sqlite_r089.py         runnable patched copies (only their repository-root lines
                                                 differ from the patch, so they run from this folder)
Each replacement must match exactly once, so a script that changed since this draft makes it stop.
"""
import difflib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))

VALIDATE = [
    # docstring: the ID prefixes and the three new rules
    ("""    X10 every MEC-/ORG-/SRC-/REL- (4 digits) and MOR-/CIT-/CHG-/SUB-/PAR-/ORD-/ELG- (6 digits) ID""",
     """    X10 every MEC-/ORG-/SRC-/REL- (4 digits) and MOR-/CIT-/CHG-/SUB-/PAR-/ORD-/ELG-/MIL- (6 digits) ID"""),
    ("""    X24 eligibility is unique on (mechanism, participant_type, participation_role) and order_types on
        (mechanism, order_type) (error)
""",
     """    X24 eligibility is unique on (mechanism, participant_type, participation_role) and order_types on
        (mechanism, order_type) (error)
    X25 milestone (R-089 D1): the mechanism is not deprecated and sub_market_id belongs to it; a month or
        year precision date is the first day of its month or year (error); an actual date in the future,
        or a planned or proposed date in the past, is a warning (check the source again)
    X26 sub_market.direction (R-089 D4): equals the family's direction unless that is both or blank (error)
    X27 market_info payment units (R-089 D5): availability_payment_unit only when availability_payment is
        yes, utilisation_payment_unit only when utilisation_payment is yes (warning)
"""),
    ("""ID_TOKEN = re.compile(r'\\b(?:(?:MEC|ORG|SRC|REL)-[0-9]{4}|(?:MOR|CIT|CHG|SUB|PAR|ORD|ELG)-[0-9]{6})\\b')""",
     """ID_TOKEN = re.compile(r'\\b(?:(?:MEC|ORG|SRC|REL)-[0-9]{4}|(?:MOR|CIT|CHG|SUB|PAR|ORD|ELG|MIL)-[0-9]{6})\\b')"""),
    ("""# Cross-table rules (X1-X24)""", """# Cross-table rules (X1-X27)"""),
    ("""    report.notes['cross-table rules'] = 'X1-X24'""", """    report.notes['cross-table rules'] = 'X1-X27'"""),
    # the rules themselves, after X24 and inside the `if ok('mechanism')` block
    ("""                    if n > 1:
                        report.error(scope, 'X24 unique', f'{name}: {k} appears {n} times')
    else:""",
     """                    if n > 1:
                        report.error(scope, 'X24 unique', f'{name}: {k} appears {n} times')

        # X25 milestones (R-089 D1)
        if ok('milestone'):
            subm = ({s['sub_market_id']: s['mechanism_id'] for s in tables['sub_market'].records}
                    if ok('sub_market') else {})
            today = datetime.date.today().isoformat()
            for r in tables['milestone'].records:
                mid, m, d = r['milestone_id'], r['mechanism_id'], r.get('milestone_date', '')
                if m in dep and r.get('record_status') != 'deprecated':
                    report.error(scope, 'X25 milestone', f'{mid}: belongs to deprecated mechanism {m}')
                if r.get('sub_market_id') and subm.get(r['sub_market_id']) != m:
                    report.error(scope, 'X25 milestone', f'{mid}: {r["sub_market_id"]} is not a sub-market of {m}')
                prec = r.get('date_precision')
                if d and ((prec == 'month' and not d.endswith('-01')) or (prec == 'year' and not d.endswith('-01-01'))):
                    report.error(scope, 'X25 milestone', f'{mid}: a {prec} precision date must be the first day '
                                 f'of its {prec} (is {d})')
                st = r.get('date_status')
                if d and st == 'actual' and d > today:
                    report.warn(scope, 'X25 milestone', f'{mid}: actual date {d} is in the future')
                if d and st in ('planned', 'proposed') and d < today:
                    report.warn(scope, 'X25 milestone', f'{mid}: {st} date {d} has passed; check whether it happened')

        # X26 sub-market direction (R-089 D4)
        if ok('sub_market'):
            for s in tables['sub_market'].records:
                fam = mech.get(s['mechanism_id'], {}).get('direction', '')
                sd = s.get('direction', '')
                if sd and fam and fam != 'both' and sd != fam:
                    report.error(scope, 'X26 sub-market direction', f'{s["sub_market_id"]}: direction {sd} '
                                 f'differs from its family {s["mechanism_id"]} ({fam})')

        # X27 payment units follow the payment flags (R-089 D5)
        if ok('market_info'):
            for r in tables['market_info'].records:
                for kind in ('availability', 'utilisation'):
                    if r.get(f'{kind}_payment_unit') and r.get(f'{kind}_payment') != 'yes':
                        report.warn(scope, 'X27 payment unit', f'market_info {r["mechanism_id"]}: '
                                    f'{kind}_payment_unit is set but {kind}_payment is '
                                    f'{r.get(f"{kind}_payment") or "blank"}')
    else:"""),
]

BUILD = [
    ("""  v_citation        one row per CITATIONS row""",
     """  v_milestone       one row per MILESTONE row, with the mechanism and sub-market names and labels (R-089)
  v_citation        one row per CITATIONS row"""),
    ("""charge_info and mechanism_relationship (cited through its from-mechanism)""",
     """charge_info, milestone and mechanism_relationship (cited through its from-mechanism)"""),
    ("""  group_concat(CASE WHEN role = 'dispatch_platform' THEN shown END, '{SEP}') AS dispatch_platforms
FROM vh_current_role_names""",
     """  group_concat(CASE WHEN role = 'dispatch_platform' THEN shown END, '{SEP}') AS dispatch_platforms,
  group_concat(CASE WHEN role = 'clearing_house' THEN shown END, '{SEP}') AS clearing_houses
FROM vh_current_role_names"""),
    ("""                  'a.market_platforms AS "Market Platforms"', 'a.dispatch_platforms AS "Dispatch Platforms"',""",
     """                  'a.market_platforms AS "Market Platforms"', 'a.dispatch_platforms AS "Dispatch Platforms"',
                  'a.clearing_houses AS "Clearing Houses"',"""),
    ("""                                                              ('charge_info', 'mechanism_id'),
                                                              ('mechanism_org_role', 'role_id'))))""",
     """                                                              ('charge_info', 'mechanism_id'),
                                                              ('milestone', 'milestone_id'),
                                                              ('mechanism_org_role', 'role_id'))))"""),
    ("""    views['v_citation'] = \"\"\"""",
     """    # v_milestone (R-089 D1): dated events with names and labels, oldest first per mechanism
    items, joins = lab.columns('milestone', 'ms', skip=('mechanism_id', 'sub_market_id', 'source_id'))
    views['v_milestone'] = ('SELECT ms.mechanism_id AS "Mechanism ID", k.name AS "Market Name",\\n  '
                            'ms.sub_market_id AS "Sub-Market ID", sm.name AS "Sub-Market",\\n  '
                            + ',\\n  '.join(items) + ',\\n  ms.source_id AS "Source ID", s.title AS "Source Title"'
                            + '\\nFROM milestone ms\\nJOIN mechanism k ON k.mechanism_id = ms.mechanism_id\\n'
                            + 'LEFT JOIN sub_market sm ON sm.sub_market_id = ms.sub_market_id\\n'
                            + 'JOIN sources s ON s.source_id = ms.source_id\\n'
                            + '\\n'.join(joins) + '\\nORDER BY ms.mechanism_id, ms.milestone_date, ms.milestone_id')
    views['v_citation'] = \"\"\""""),
    ("""                            ('v_instrument_info', len(tables['instrument_info'].records))):""",
     """                            ('v_instrument_info', len(tables['instrument_info'].records)),
                            ('v_milestone', len(tables['milestone'].records))):"""),
]

# lines that differ only in the runnable copies (they live in research/drafts/R-089, not scripts/)
RUN_VALIDATE = [("""ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repository root""",
                 """ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # repository root (draft copy in research/drafts/R-089)""")]
RUN_BUILD = [("""ROOT = os.path.dirname(HERE)""",
              """ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))  # draft copy in research/drafts/R-089"""),
             ("""import validate as V  # noqa: E402""", """import validate_r089 as V  # noqa: E402  (draft copy)""")]


def patch(text, pairs, label):
    nl = '\r\n' if '\r\n' in text else '\n'          # the scripts may be checked out with CRLF
    for old, new in pairs:
        old, new = old.replace('\n', nl), new.replace('\n', nl)
        n = text.count(old)
        if n != 1:
            sys.exit(f'{label}: expected one match, found {n}:\n{old[:200]}')
        text = text.replace(old, new)
    return text


def main():
    for script, pairs, run, out in (('validate.py', VALIDATE, RUN_VALIDATE, 'validate_r089'),
                                    ('build_sqlite.py', BUILD, RUN_BUILD, 'build_sqlite_r089')):
        with open(os.path.join(ROOT, 'scripts', script), encoding='utf-8', newline='') as fh:
            orig = fh.read()
        new = patch(orig, pairs, script)
        diff = difflib.unified_diff(orig.splitlines(True), new.splitlines(True),
                                    f'a/scripts/{script}', f'b/scripts/{script}')
        with open(os.path.join(HERE, out + '.patch'), 'w', encoding='utf-8', newline='') as fh:
            fh.writelines(diff)
        with open(os.path.join(HERE, out + '.py'), 'w', encoding='utf-8', newline='') as fh:
            fh.write(patch(new, run, script + ' (runnable copy)'))
        print(f'{out}.patch and {out}.py written')


if __name__ == '__main__':
    main()
