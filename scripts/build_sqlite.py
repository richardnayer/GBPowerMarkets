#!/usr/bin/env python3
"""Build a SQLite database, readable views and Excel-friendly view exports from CSV/ (backlog item R-018).

CSV/ stays the master copy. The SQLite file is generated output (git-ignored) and is rebuilt from
scratch on every run. Python standard library only; Python 3.8 or later (SQLite 3.37+ gives STRICT
tables, which the script uses when available).

Usage
  python scripts/build_sqlite.py                      build build/gb_power_markets.sqlite and build/views/*.csv
  python scripts/build_sqlite.py --csv-dir PATH       read another folder holding datapackage.json
  python scripts/build_sqlite.py --out PATH           write the database somewhere else
  python scripts/build_sqlite.py --no-export          skip the build/views/*.csv exports

Exit status: 0 = built, 1 = the data failed validation or loading (nothing is left half-built),
2 = the script could not run (missing folder, locked output file, ...).

What it does
  1. Runs the validator (scripts/validate.py, imported) on the CSV folder. Any error stops the build,
     with the validator's report. Warnings are shown as a count only.
  2. Creates one table per datapackage resource, named after the resource (key_data, market_info, ...),
     with the CSV header names as column names (double-quoted), and
        string, date, time, datetime, duration, any -> TEXT   integer, year, boolean -> INTEGER
        number -> REAL   required -> NOT NULL   unique -> UNIQUE   primaryKey -> PRIMARY KEY
        each foreignKey -> FOREIGN KEY ... REFERENCES (self-references included)
     STRICT tables are used, so SQLite itself rejects a value of the wrong type.
  3. Loads the rows inside one transaction with PRAGMA foreign_keys=ON and defer_foreign_keys=ON,
     in dependency order. A blank cell becomes NULL. Then runs PRAGMA foreign_key_check and fails on
     any violation, naming the table, the row and the missing parent. CITATIONS rows name their
     target by table_name + record_key + field_name, which is not a foreign key, so the build checks
     it itself (the same rule as validator X14): the table exists, the record is in its primary key,
     and the field is a column of it or *. A failure stops the build.
  4. Creates the views described in VIEWS below (names start with v_; helper views start with vh_).
  5. Writes every v_* view to build/views/<view>.csv (UTF-8 with BOM, CRLF), for Excel users.

Views (see the R-018 proposal for column lists and sample output)
  v_mechanism       one row per mechanism: codes replaced by lookup labels, plus the operator or delivery
                    body, market platform and dispatch platform names taken from MECHANISM_ORG_ROLE
  v_mechanism_full  one row per mechanism: all columns of the six mechanism files side by side
                    (codes shown as labels)
  v_mechanism_role  one row per MECHANISM_ORG_ROLE row, with names, labels and the source title
  v_dso_variant     one row per DSO flexibility mechanism that has a standard variant, with product labels
  v_organisation    one row per organisation, with type label, parent and predecessor names
  v_platform        one row per platform in LK_PLATFORM, with operator name and use counts
  v_citation        one row per CITATIONS row, with the source title, URL and reuse terms and, when the
                    cited record belongs to a mechanism, the mechanism ID and name (R-055)

v_citation reaches the mechanism through the cited table: the six mechanism files on ID,
mechanism_org_role on mechanism_id. Citations of other tables (organisations, lookups) show the
mechanism blank. The wider view v_all_citations (which would also union the record-level source_id
columns, R-023 proposal) is not built yet.

Several organisations in one role: v_mechanism joins their names with '; ', each name once, in
alphabetical order. Only current roles are shown there (valid_to blank or not yet reached);
v_mechanism_role shows every role, current or not.

Import use: build(csv_dir, out_path, export_dir) returns the path, or raises BuildError.

Besides one table per resource, the database has a build_info table: build time, git commit, whether
CSV/ had uncommitted changes, and row counts (R-018 D5, human decision 2026-11-23).
"""

import argparse
import csv
import datetime
import os
import sqlite3
import subprocess
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.dont_write_bytecode = True   # do not leave scripts/__pycache__ behind
sys.path.insert(0, HERE)
import validate as V  # noqa: E402  (the R-010 validator; its reader is reused)

DEFAULT_CSV_DIR = os.path.join(ROOT, 'CSV')
DEFAULT_OUT = os.path.join(ROOT, 'build', 'gb_power_markets.sqlite')
SEP = '; '

SQL_TYPES = {'string': 'TEXT', 'date': 'TEXT', 'time': 'TEXT', 'datetime': 'TEXT', 'duration': 'TEXT',
             'any': 'TEXT', 'integer': 'INTEGER', 'year': 'INTEGER', 'boolean': 'INTEGER',
             'number': 'REAL'}


class BuildError(Exception):
    pass


def q(name):
    """Quote an SQL identifier."""
    return '"' + name.replace('"', '""') + '"'


class DirTree(V.WorkingTree):
    """The validator's file source, rooted at an arbitrary folder (so a scratch copy can be checked)."""

    def __init__(self, root):
        self.root = root
        self.label = f'folder {root}'

    def read(self, relpath):
        path = os.path.join(self.root, relpath)
        if not os.path.isfile(path):
            return None
        with open(path, 'rb') as fh:
            return fh.read()

    def list_dir(self, reldir):
        path = os.path.join(self.root, reldir)
        return sorted(os.listdir(path)) if os.path.isdir(path) else []


# --------------------------------------------------------------------------------------------
# Tables
# --------------------------------------------------------------------------------------------
def fk_list(resource):
    """Foreign keys as (fields, parent table, parent fields); a missing resource means a self-reference."""
    out = []
    for fk in resource['schema'].get('foreignKeys', []):
        ref = fk['reference']
        fields = [fk['fields']] if isinstance(fk['fields'], str) else list(fk['fields'])
        rf = ref['fields']
        rf = [rf] if isinstance(rf, str) else list(rf)
        out.append((fields, ref.get('resource') or resource['name'], rf))
    return out


def load_order(resources):
    """Parents before children (self-references ignored). Stable for tables with no dependency."""
    deps = {r['name']: {p for _, p, _ in fk_list(r) if p != r['name']} for r in resources}
    order, done = [], set()
    pending = [r['name'] for r in resources]
    while pending:
        ready = [n for n in pending if deps[n] <= done]
        if not ready:
            raise BuildError('circular foreign keys between tables: ' + ', '.join(pending))
        for n in ready:
            order.append(n)
            done.add(n)
            pending.remove(n)
    return order


def create_table_sql(resource, strict):
    schema = resource['schema']
    pk = V.pk_fields(resource)
    cols, extra = [], []
    for f in schema['fields']:
        ftype = f.get('type', 'any')
        if ftype == 'list':
            raise BuildError(f"{resource['name']}.{f['name']}: list-valued fields are not supported "
                             f"(SQLite cannot enforce them); use a child table (R-010 section 5)")
        if ftype not in SQL_TYPES:
            raise BuildError(f"{resource['name']}.{f['name']}: no SQL type for {ftype!r}")
        cons = f.get('constraints', {})
        parts = [q(f['name']), SQL_TYPES[ftype]]
        if cons.get('required') or f['name'] in pk:
            parts.append('NOT NULL')
        if cons.get('unique') and pk != [f['name']]:
            parts.append('UNIQUE')
        cols.append(' '.join(parts))
    if pk:
        extra.append('PRIMARY KEY (' + ', '.join(q(c) for c in pk) + ')')
    for fields, parent, pfields in fk_list(resource):
        extra.append('FOREIGN KEY (' + ', '.join(q(c) for c in fields) + ') REFERENCES ' + q(parent)
                     + ' (' + ', '.join(q(c) for c in pfields) + ')')
    body = ',\n  '.join(cols + extra)
    return f'CREATE TABLE {q(resource["name"])} (\n  {body}\n){" STRICT" if strict else ""}'


def sql_value(field, raw, typed):
    """The value to store for one cell. A blank cell is NULL; a cell that did not cast is an error."""
    if raw in V.missing_values({}, field) or raw == '':
        return None
    if typed is None:
        raise ValueError(f'{raw!r} is not a valid {field.get("type", "any")}')
    ftype = field.get('type', 'any')
    if ftype in ('date', 'time', 'datetime'):
        return typed.isoformat() if hasattr(typed, 'isoformat') else raw
    if ftype == 'boolean':
        return 1 if typed else 0
    if ftype in ('integer', 'year'):
        return int(typed)
    if ftype == 'number':
        return float(typed)
    return raw


def load_tables(con, pkg, tables, order):
    by_name = {r['name']: r for r in pkg['resources']}
    for name in order:
        res, tab = by_name[name], tables[name]
        fields = res['schema']['fields']
        sql = (f'INSERT INTO {q(name)} (' + ', '.join(q(f['name']) for f in fields) + ') VALUES ('
               + ', '.join('?' * len(fields)) + ')')
        for i, (rec, typed) in enumerate(zip(tab.records, tab.typed)):
            try:
                vals = [sql_value(f, rec[f['name']], typed.get(f['name'])) for f in fields]
            except ValueError as e:
                raise BuildError(f'type problem in {name} ({tab.key_of(i)}): {e}')
            try:
                con.execute(sql, vals)
            except sqlite3.IntegrityError as e:
                raise BuildError(f'{name} ({tab.key_of(i)}): SQLite rejected the row: {e}')
            except sqlite3.Error as e:
                raise BuildError(f'{name} ({tab.key_of(i)}): {e}')


def check_foreign_keys(con, pkg, tables):
    bad = con.execute('PRAGMA foreign_key_check').fetchall()
    if not bad:
        return
    by_name = {r['name']: r for r in pkg['resources']}
    lines = []
    for table, rowid, parent, fkid in bad[:20]:
        res = by_name[table]
        fields, _, _ = _nth_fk(con, table, fkid)
        cols = ', '.join(q(c) for c in fields)
        key = con.execute(f'SELECT {", ".join(q(c) for c in V.pk_fields(res))}, {cols} FROM {q(table)} '
                          f'WHERE rowid = ?', (rowid,)).fetchone()
        npk = len(V.pk_fields(res))
        lines.append(f'{table} ({"/".join(map(str, key[:npk]))}): {", ".join(fields)} = '
                     f'{", ".join(repr(v) for v in key[npk:])} does not exist in {parent}')
    more = f'\n  ... and {len(bad) - 20} more' if len(bad) > 20 else ''
    raise BuildError('broken reference(s):\n  ' + '\n  '.join(lines) + more)


def check_citation_targets(con, pkg):
    """CITATIONS names its target by table_name + record_key + field_name (no foreign key is possible).
    Same rule as validator X14: the table exists and has a single-column key, the record is in it, and
    the field is one of its columns or '*'."""
    by_name = {r['name']: r for r in pkg['resources']}
    if 'citations' not in by_name:
        return
    bad = []
    for cid, tn, rk, fn in con.execute('SELECT citation_id, table_name, record_key, field_name '
                                       'FROM citations ORDER BY citation_id').fetchall():
        res = by_name.get(tn)
        pk = V.pk_fields(res) if res else []
        if not res:
            bad.append(f'{cid}: table {tn!r} does not exist')
        elif len(pk) != 1:
            bad.append(f'{cid}: table {tn} has no single-column primary key')
        else:
            if con.execute(f'SELECT 1 FROM {q(tn)} WHERE {q(pk[0])} = ?', (rk,)).fetchone() is None:
                bad.append(f'{cid}: record {rk!r} is not in {tn}')
            if fn != '*' and fn not in [f['name'] for f in res['schema']['fields']]:
                bad.append(f'{cid}: {fn!r} is not a column of {tn}')
    if bad:
        more = f'\n  ... and {len(bad) - 20} more' if len(bad) > 20 else ''
        raise BuildError('citation(s) with a missing target:\n  ' + '\n  '.join(bad[:20]) + more)


def _nth_fk(con, table, fkid):
    rows = con.execute(f'PRAGMA foreign_key_list({q(table)})').fetchall()
    group = [r for r in rows if r[0] == fkid]
    group.sort(key=lambda r: r[1])
    return [r[3] for r in group], group[0][2], [r[4] for r in group]


# --------------------------------------------------------------------------------------------
# Views
# --------------------------------------------------------------------------------------------
class Labelled:
    """Builds a SELECT list for one table in which every column that is a foreign key to an LK_ table
    shows the lookup's label (under the original column name) instead of the code."""

    def __init__(self, pkg):
        self.by_name = {r['name']: r for r in pkg['resources']}
        self.n = 0

    def columns(self, table, alias, skip=(), rename=None):
        res = self.by_name[table]
        rename = rename or {}
        lk = {}
        for fields, parent, _ in fk_list(res):
            if parent.startswith('lk_') and len(fields) == 1:
                lk[fields[0]] = parent
        items, joins = [], []
        for f in res['schema']['fields']:
            name = f['name']
            if name in skip:
                continue
            out = q(rename.get(name, name))
            if name in lk:
                self.n += 1
                a = f'lk{self.n}'
                joins.append(f'LEFT JOIN {q(lk[name])} {a} ON {a}.code = {alias}.{q(name)}')
                items.append(f'{a}.label AS {out}')
            else:
                items.append(f'{alias}.{q(name)} AS {out}')
        return items, joins


CURRENT = ("(r.valid_from IS NULL OR r.valid_from <= date('now')) "
           "AND (r.valid_to IS NULL OR r.valid_to >= date('now'))")


def view_sql(pkg):
    lab = Labelled(pkg)
    views = OrderedDict()

    # helper: one row per mechanism, role and distinct name, for current roles only. Platform roles show
    # the platform's label when the row names one, otherwise the organisation name.
    views['vh_current_role_names'] = f"""
SELECT DISTINCT r.mechanism_id, r.role, COALESCE(p.label, o.name) AS shown
FROM mechanism_org_role r
JOIN organisations o ON o.org_id = r.org_id
LEFT JOIN lk_platform p ON p.code = r.platform_code
WHERE {CURRENT}
ORDER BY r.mechanism_id, r.role, shown"""
    views['vh_mechanism_roles'] = f"""
SELECT mechanism_id,
  group_concat(CASE WHEN role = 'operator' THEN shown END, '{SEP}') AS operators,
  group_concat(CASE WHEN role = 'delivery_body' THEN shown END, '{SEP}') AS delivery_bodies,
  group_concat(CASE WHEN role IN ('operator', 'delivery_body') THEN shown END, '{SEP}') AS operator_or_delivery_body,
  group_concat(CASE WHEN role = 'policy_owner' THEN shown END, '{SEP}') AS policy_owners,
  group_concat(CASE WHEN role = 'counterparty' THEN shown END, '{SEP}') AS counterparties,
  group_concat(CASE WHEN role = 'settlement_agent' THEN shown END, '{SEP}') AS settlement_agents,
  group_concat(CASE WHEN role = 'regulator' THEN shown END, '{SEP}') AS regulators,
  group_concat(CASE WHEN role = 'market_platform' THEN shown END, '{SEP}') AS market_platforms,
  group_concat(CASE WHEN role = 'dispatch_platform' THEN shown END, '{SEP}') AS dispatch_platforms
FROM vh_current_role_names
GROUP BY mechanism_id"""

    # v_mechanism
    items, joins = lab.columns('key_data', 'k', skip=('Notes',))
    items += ['a.operator_or_delivery_body AS "Operator or Delivery Body"',
              'a.operators AS "Operators"', 'a.delivery_bodies AS "Delivery Bodies"',
              'a.policy_owners AS "Policy Owners"',
              'a.market_platforms AS "Market Platforms"', 'a.dispatch_platforms AS "Dispatch Platforms"',
              'k."Notes" AS "Notes"']
    views['v_mechanism'] = ('SELECT ' + ',\n  '.join(items) + '\nFROM key_data k\n' + '\n'.join(joins)
                            + '\nLEFT JOIN vh_mechanism_roles a ON a.mechanism_id = k."ID"\nORDER BY k."ID"')

    # v_mechanism_full
    items, joins = lab.columns('key_data', 'k', rename={'Notes': 'Notes'})
    for table, alias, label in (('market_info', 'm', 'Market Info'), ('technical', 't', 'Technical'),
                                ('dispatch', 'd', 'Dispatch'), ('participants', 'p', 'Participants'),
                                ('description', 's', 'Description')):
        i, j = lab.columns(table, alias, skip=('ID', 'Market Name'),
                           rename={'Notes': f'{label} Notes'})
        items += i
        joins += j
    from_ = ('FROM key_data k\n'
             + ''.join(f'JOIN {t} {a} ON {a}."ID" = k."ID"\n'
                       for t, a in (('market_info', 'm'), ('technical', 't'), ('dispatch', 'd'),
                                    ('participants', 'p'), ('description', 's'))))
    views['v_mechanism_full'] = ('SELECT ' + ',\n  '.join(items) + '\n' + from_ + '\n'.join(joins)
                                 + '\nORDER BY k."ID"')

    # v_mechanism_role
    views['v_mechanism_role'] = """
SELECT r.role_id AS "Role ID", r.mechanism_id AS "ID", k."Market Name" AS "Market Name",
  r.org_id AS "Organisation ID", o.name AS "Organisation", lr.label AS "Role",
  p.label AS "Platform", r.valid_from AS "Valid From", r.valid_to AS "Valid To",
  r.source_id AS "Source ID", s.title AS "Source Title", s.url AS "Source URL", r.notes AS "Notes"
FROM mechanism_org_role r
JOIN key_data k ON k."ID" = r.mechanism_id
JOIN organisations o ON o.org_id = r.org_id
JOIN lk_org_role lr ON lr.code = r.role
LEFT JOIN lk_platform p ON p.code = r.platform_code
JOIN sources s ON s.source_id = r.source_id
ORDER BY r.role_id"""

    # v_dso_variant
    views['v_dso_variant'] = """
SELECT k."ID" AS "ID", k."Market Name" AS "Market Name", a.operators AS "Operators",
  v.label AS "Standard Variant", v.external_code AS "Variant Code",
  COALESCE(sp.label, np.label) AS "Product",
  CASE WHEN v.product_code IS NOT NULL THEN 'standard' ELSE 'nearest product only' END AS "Product Basis",
  v.product_fit AS "Product Fit", v.payment_structure AS "Payment Structure",
  v.availability_refinement AS "Availability Refinement",
  v.max_response_time_min AS "Max Response Time [min]",
  v.utilisation_instruction_timing AS "Utilisation Instruction Timing",
  v.definition AS "Variant Definition", v.source_id AS "Variant Source ID"
FROM key_data k
JOIN lk_dso_product_variant v ON v.code = k."Standard Variant"
LEFT JOIN lk_dso_standard_product sp ON sp.code = v.product_code
LEFT JOIN lk_dso_standard_product np ON np.code = v.nearest_product_code
LEFT JOIN vh_mechanism_roles a ON a.mechanism_id = k."ID"
ORDER BY k."ID" """

    # v_organisation
    views['v_organisation'] = """
SELECT o.org_id AS "Organisation ID", o.name AS "Name", o.short_name AS "Short Name",
  t.label AS "Organisation Type", par.name AS "Parent", pre.name AS "Predecessor",
  o.valid_from AS "Valid From", o.valid_to AS "Valid To", o.registry_id AS "Registry ID",
  o.url AS "URL", (SELECT COUNT(DISTINCT r.mechanism_id) FROM mechanism_org_role r
                   WHERE r.org_id = o.org_id) AS "Mechanisms With a Role",
  s.title AS "Source Title", o.notes AS "Notes"
FROM organisations o
JOIN lk_org_type t ON t.code = o.org_type
LEFT JOIN organisations par ON par.org_id = o.parent_org_id
LEFT JOIN organisations pre ON pre.org_id = o.predecessor_org_id
JOIN sources s ON s.source_id = o.source_id
ORDER BY o.org_id"""

    # v_platform
    views['v_platform'] = """
SELECT p.code AS "Platform Code", p.label AS "Platform", o.name AS "Operator", p.url AS "URL",
  (SELECT COUNT(*) FROM mechanism_org_role r WHERE r.platform_code = p.code
     AND r.role = 'market_platform') AS "Mechanisms (Market Platform)",
  (SELECT COUNT(*) FROM mechanism_org_role r WHERE r.platform_code = p.code
     AND r.role = 'dispatch_platform') AS "Mechanisms (Dispatch Platform)",
  p.definition AS "Definition", p.notes AS "Notes"
FROM lk_platform p
JOIN organisations o ON o.org_id = p.operator_org_id
ORDER BY p.code"""

    # helper: which mechanism a cited record belongs to (the six mechanism files and the role rows)
    views['vh_record_mechanism'] = '\nUNION ALL\n'.join(
        f"SELECT '{t}' AS table_name, \"ID\" AS record_key, \"ID\" AS mechanism_id FROM {t}"
        for t in ('key_data', 'market_info', 'technical', 'dispatch', 'participants', 'description')
    ) + "\nUNION ALL\nSELECT 'mechanism_org_role', role_id, mechanism_id FROM mechanism_org_role"
    views['v_citation'] = """
SELECT c.citation_id AS "Citation ID", c.table_name AS "Table", c.record_key AS "Record",
  m.mechanism_id AS "Mechanism ID", k."Market Name" AS "Market Name", c.field_name AS "Field",
  cs.label AS "Support", cf.label AS "Confidence", c.source_id AS "Source ID", s.title AS "Source Title",
  s.url AS "Source URL", c.locator AS "Locator", c.quote_or_note AS "Note",
  s.reuse_terms AS "Source Reuse Terms"
FROM citations c
JOIN sources s ON s.source_id = c.source_id
JOIN lk_citation_support cs ON cs.code = c.support
JOIN lk_confidence cf ON cf.code = c.confidence
LEFT JOIN vh_record_mechanism m ON m.table_name = c.table_name AND m.record_key = c.record_key
LEFT JOIN key_data k ON k."ID" = m.mechanism_id
ORDER BY c.citation_id"""
    return views


# --------------------------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------------------------
def export_views(con, export_dir):
    os.makedirs(export_dir, exist_ok=True)
    for f in os.listdir(export_dir):
        if f.startswith('v_') and f.endswith('.csv'):  # only our own view exports (human review)
            os.remove(os.path.join(export_dir, f))
    names = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type = 'view' "
                                       "AND name LIKE 'v\\_%' ESCAPE '\\' ORDER BY name")]
    for name in names:
        cur = con.execute(f'SELECT * FROM {q(name)}')
        with open(os.path.join(export_dir, name + '.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
            w = csv.writer(fh, lineterminator='\r\n')
            w.writerow([d[0] for d in cur.description])
            w.writerows(cur)
    return names


def git_info(path):
    """(commit, uncommitted) for the git checkout holding path, or ('unknown', 'unknown')."""
    try:
        head = subprocess.run(['git', '-C', path, 'rev-parse', 'HEAD'], capture_output=True, text=True,
                              timeout=20)
        dirty = subprocess.run(['git', '-C', path, 'status', '--porcelain', '--', '.'],
                               capture_output=True, text=True, timeout=20)
        if head.returncode or dirty.returncode:
            return 'unknown', 'unknown'
        return head.stdout.strip(), 'yes' if dirty.stdout.strip() else 'no'
    except (OSError, subprocess.SubprocessError):
        return 'unknown', 'unknown'


def write_build_info(con, pkg, csv_dir, strict):
    """build_info: when and from which commit this database was built (R-018 D5, human decision)."""
    commit, dirty = git_info(csv_dir)
    rows = [('built_at_utc', datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')),
            ('git_commit', commit),
            ('csv_has_uncommitted_changes', dirty),
            ('package_name', pkg.get('name', '')),
            ('sqlite_version', sqlite3.sqlite_version)]
    rows += [(f'rows.{r["name"]}', str(con.execute(f'SELECT COUNT(*) FROM {q(r["name"])}').fetchone()[0]))
             for r in pkg['resources']]
    con.execute('CREATE TABLE build_info (item TEXT PRIMARY KEY, value TEXT NOT NULL)'
                + (' STRICT' if strict else ''))
    con.executemany('INSERT INTO build_info VALUES (?, ?)', rows)


def build(csv_dir, out_path, export_dir=None, log=print):
    csv_dir = os.path.abspath(csv_dir)
    if not os.path.isfile(os.path.join(csv_dir, 'datapackage.json')):
        raise FileNotFoundError(f'no datapackage.json in {csv_dir}')
    # 1. validate
    log(f'Validating {csv_dir} ...')
    report, pkg, tables = V.validate(DirTree(csv_dir), 'datapackage.json', max_shown=20)
    if report.count('ERROR'):
        log(report.render(['Validation failed, so no database was built.']))
        raise BuildError(f'{report.count("ERROR")} validation error(s); fix the CSV files first '
                         f'(python scripts/validate.py shows the same report)')
    log(f'  passed with {report.count("WARN")} warning(s) '
        f'(run python scripts/validate.py to see them)')

    # 2. create and load (into a temporary file, renamed on success)
    out_path = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    tmp = out_path + '.tmp'
    for p in (out_path, tmp, out_path + '-journal', tmp + '-journal'):
        if os.path.exists(p):
            os.remove(p)
    strict = sqlite3.sqlite_version_info >= (3, 37, 0)
    if not strict:
        log(f'  note: SQLite {sqlite3.sqlite_version} has no STRICT tables; column types are advisory')
    con = sqlite3.connect(tmp, isolation_level=None)
    try:
        con.execute('PRAGMA foreign_keys = ON')
        order = load_order(pkg['resources'])
        by_name = {r['name']: r for r in pkg['resources']}
        con.execute('BEGIN')
        con.execute('PRAGMA defer_foreign_keys = ON')
        for name in order:
            con.execute(create_table_sql(by_name[name], strict))
        load_tables(con, pkg, tables, order)
        check_foreign_keys(con, pkg, tables)
        check_citation_targets(con, pkg)
        con.execute('COMMIT')
        for res in pkg['resources']:
            for fields, _, _ in fk_list(res):
                con.execute(f'CREATE INDEX {q("idx_" + res["name"] + "_" + "_".join(fields))} '
                            f'ON {q(res["name"])} (' + ', '.join(q(c) for c in fields) + ')')
        # 3. views
        for name, sql in view_sql(pkg).items():
            try:
                con.execute(f'CREATE VIEW {name} AS {sql}')
                con.execute(f'SELECT * FROM {name} LIMIT 1').fetchall()
            except sqlite3.Error as e:
                raise BuildError(f'view {name}: {e}')
        # 4. counts must match the CSV files
        for res in pkg['resources']:
            n = con.execute(f'SELECT COUNT(*) FROM {q(res["name"])}').fetchone()[0]
            if n != len(tables[res['name']].records):
                raise BuildError(f'{res["name"]}: {n} rows loaded but the CSV has '
                                 f'{len(tables[res["name"]].records)}')
        nv = con.execute("SELECT COUNT(*) FROM v_mechanism").fetchone()[0]
        if nv != len(tables['key_data'].records):
            raise BuildError(f'v_mechanism has {nv} rows but key_data has {len(tables["key_data"].records)}: '
                             f'a join is dropping or repeating mechanisms')
        write_build_info(con, pkg, csv_dir, strict)
        con.execute('PRAGMA user_version = 1')
        names = None
        if export_dir:
            names = export_views(con, export_dir)
    except BaseException:
        con.close()
        for p in (tmp, tmp + '-journal'):
            if os.path.exists(p):
                os.remove(p)
        raise
    con.close()
    os.replace(tmp, out_path)
    log(f'Built {out_path}: {len(pkg["resources"])} tables, {len(view_sql(pkg))} views (incl. vh_ helpers) '
        f'(SQLite {sqlite3.sqlite_version}{", STRICT" if strict else ""}).')
    if names:
        log(f'Exported {len(names)} views to {os.path.abspath(export_dir)} (UTF-8 with BOM).')
    return out_path


def main(argv=None):
    ap = argparse.ArgumentParser(description='Build the SQLite database and views from CSV/ (R-018).')
    ap.add_argument('--csv-dir', default=DEFAULT_CSV_DIR,
                    help='folder with the CSV files and datapackage.json (default CSV/)')
    ap.add_argument('--out', default=DEFAULT_OUT, help='database file to write')
    ap.add_argument('--no-export', action='store_true', help='do not write the view CSV files')
    args = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(errors='replace')
    except AttributeError:
        pass
    export_dir = None if args.no_export else os.path.join(os.path.dirname(os.path.abspath(args.out)),
                                                          'views')
    try:
        build(args.csv_dir, args.out, export_dir)
    except BuildError as e:
        print(f'build_sqlite.py: BUILD FAILED: {e}', file=sys.stderr)
        return 1
    except (OSError, ValueError, RuntimeError) as e:
        print(f'build_sqlite.py: cannot run: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
