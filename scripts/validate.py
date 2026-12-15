#!/usr/bin/env python3
"""Validate the CSV files in CSV/ against CSV/datapackage.json (backlog item R-010).

Python standard library only (no frictionless-py, no pandas). Python 3.8 or later.

Usage
  python scripts/validate.py                 check the working tree
  python scripts/validate.py --staged        check the copies staged in git (used by the pre-commit hook)
  python scripts/validate.py --package PATH  check another datapackage.json
  python scripts/validate.py --max-shown N   list at most N problems per check (default 20; 0 = all)

Exit status: 0 = no errors (warnings are allowed), 1 = errors found, 2 = the validator could not run.

What is checked
  Files (per resource)
    F1  the file exists, starts with a UTF-8 byte order mark, is valid UTF-8, uses one line-ending
        style throughout (CRLF as written by our scripts, or LF as stored by git: human decision D3),
        and every row has as many cells as the header
    F2  the header matches the declared fields (schema fieldsMatch; default exact = same names, same order)
  Table Schema (Frictionless Data Package v2, https://datapackage.org/standard/table-schema/)
    F3  types and formats: string (default, uri, email, uuid), integer, number, boolean, date, time,
        datetime, year, duration, list, any
    F4  constraints: required, unique, pattern, enum, minimum, maximum, exclusiveMinimum,
        exclusiveMaximum, minLength, maxLength. Patterns are XML Schema style, so implicitly anchored:
        they are tested with re.fullmatch.
    F5  primary key: present and unique in every row
    F6  foreign keys resolve. A null (missing) value is not checked, as in Frictionless. For a
        list-typed field, every item must resolve (a project extension).
  Package
    P1  the descriptor is well formed: unique resource and field names; keys name declared fields;
        each foreign key points at a declared resource and at that resource's primary key or a unique
        field (SQLite needs this for the R-018 build); types are supported
    P2  every *.csv file in the package folder is declared as a resource
  Cross-table rules that a Table Schema cannot express (project rules; see the R-010 proposal)
    X1  a row of a 1:1 subtype table (market_info, technical, instrument_info, scheme_info,
        charge_info) belongs to a mechanism whose class allows that table (error: LK_MECHANISM_CLASS
        has_<table> = yes; the has_* columns are required since Phase 4, R-058); a subtype or
        description row of a deprecated mechanism should itself be deprecated (warning)
    X2  (retired in R-057: child tables no longer copy the mechanism name)
    X3  mechanism.standard_variant is filled only when mechanism_class is dso_flexibility (error);
        a live dso_flexibility row without one is a warning (deprecated rows are skipped)
    X4  lk_dso_product_variant: a standard variant has product_code and no nearest_product_code;
        a legacy or non-standard product has nearest_product_code and no product_code
    X5  lk_contract_length_band: min_duration_exclusive < max_duration_inclusive (error); the bands
        should join up without gaps or overlaps (warning)
    X6  organisations: valid_from <= valid_to; no row is its own parent or predecessor, and the
        chains have no loops; a predecessor's valid_to is before its successor's valid_from
    X7  sources: url is an absolute http(s) URL unless source_type is internal; the publisher is an
        ORG- ID that exists in organisations (error; a plain name is no longer accepted, R-032).
        A blank publisher is a warning unless source_type is internal (not yet confirmed; human
        decision 2026-11-24 for SRC-0117)
    X8  sources: reuse_terms is blank for a non-internal source (warning)
    X9  every source is referenced by at least one foreign key, including citations.source_id
        (error since R-055; a source nothing points at has no purpose in the package)
    X10 every MEC-/ORG-/SRC-/REL- (4 digits) and MOR-/CIT-/CHG-/SUB-/PAR-/ORD-/ELG-/MIL- (6 digits) ID
        mentioned in a text cell
        (not a key column) exists (warning). Skipped: the free-text columns old_value, new_value and
        reason of change_log (they keep historical text verbatim), and the record_key columns of
        citations and change_log (checked by X14 and X18)
    X11 a live mechanism has a current role (no valid_to) held by a former name, i.e. an
        organisation with valid_to set (warning; deprecated role rows are skipped)
    X12 mechanism_org_role: only platform roles name a platform; a platform row's org_id is that
        platform's operator_org_id (R-020 D4); valid_from <= valid_to
    X13 every live (not deprecated) mechanism except otc_bilateral has an operator or delivery_body
        row that is not deprecated (warning)
    X14 citations: table_name is a table of the package, record_key is a primary-key value of that
        table, and field_name is one of its columns or * for the whole record (error). A polymorphic
        reference cannot be a foreign key, so this rule stands in for one (R-023 D1)
    X15 citations: no two rows with the same table, record, field, source and locator (warning)
    X16 record columns: last_verified_date and last_verified_by are both filled exactly when
        record_status is verified (error)
    X17 a verified record has a supports citation (field-level, or * for the whole record) for every
        non-blank value, unless the row has a source_id (error). For other records the coverage is
        reported as a count under the table list (information; R-042 will extend it)
    X18 change_log: an applied row has applied_date; record_key is blank only for add_table,
        add_column, rename_column, drop_column, schema_change, annotation, rename_table, drop_table
        and move_value rows; record_key of a set_value or add_record row is a primary-key value of
        its table (error if the table exists). The table name is followed through rename_table rows.
        Rows about a dropped table, or about a record that a later drop_record row removed, are
        counted as information; rows about a table that is gone with no rename or drop row are warned
    X19 merge pointer: mechanism.merged_into_mechanism_id is set only on a deprecated row and points
        at a different, non-deprecated mechanism (error)
    X20 sub_market: belongs to a non-deprecated mechanism; legacy_mechanism_id is that mechanism or
        was merged into it; min_contract_length <= max_contract_length and delivery_start_date <=
        delivery_end_date (error); lengths inside the contract_length_band (warning)
    X21 parameter_values: sub_market_id and order_type_id belong to the row's mechanism; valid_from
        <= valid_to (error)
    X22 mechanism_relationship (required since Phase 4, R-058): no self-link; a symmetric type is stored once with from <
        to; no duplicate (error); a link to a deprecated mechanism (warning)
    X23 mechanism_org_role.sub_market_id belongs to the row's mechanism (error)
    X24 eligibility is unique on (mechanism, participant_type, participation_role) and order_types on
        (mechanism, order_type) (error)
    X25 milestone (R-089 D1): the mechanism is not deprecated and sub_market_id belongs to it; a month or
        year precision date is the first day of its month or year (error); an actual date in the future,
        or a planned or proposed date in the past, is a warning (check the source again)
    X26 sub_market.direction (R-089 D4): equals the family's direction unless that is both or blank (error)
    X27 market_info payment units (R-089 D5): availability_payment_unit only when availability_payment is
        yes, utilisation_payment_unit only when utilisation_payment is yes (warning)
    X28 market_info delivery window (R-110): delivery_window_end_offset_days is 0 or 1 and needs both window
        times; with 0 or blank the end is after the start, with 1 the end is not after the start (error)
  The report ends with the next free ID for each prefixed table.

Import use (for example by the R-018 SQLite build):
  from validate import WorkingTree, load_package, read_table
  pkg = load_package(WorkingTree(), 'CSV/datapackage.json')   # dict; pkg['_dir'] is the folder
  table = read_table(WorkingTree(), pkg, resource)           # Table: header, rows, records, typed
    X29 market_info rolling gate closure (R-131): gate_closure_lead_minutes is a whole number >= 1 and is not
        combined with gate_closure_time or gate_closure_offset_days.
    X30 delivery_window (R-140): mechanism not deprecated; sub_market_id belongs to it; end after start
        unless end_offset_days is 1 (then not over 24 hours); valid_to not before valid_from (error)
"""
import argparse
import csv
import datetime
import io
import json
import os
import re
import subprocess
import sys
import uuid
from collections import Counter, OrderedDict, defaultdict
from urllib.parse import urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repository root
DEFAULT_PACKAGE = 'CSV/datapackage.json'                              # relative to ROOT
BOM = b'\xef\xbb\xbf'
REQUIRE_BOM = True            # project convention (R-001 Question 6): every CSV starts with a BOM
SUPPORTED_TYPES = {'string', 'integer', 'number', 'boolean', 'date', 'time', 'datetime', 'year',
                   'duration', 'list', 'any'}
ID_TOKEN = re.compile(r'\b(?:(?:MEC|ORG|SRC|REL)-[0-9]{4}|(?:MOR|CIT|CHG|SUB|PAR|ORD|ELG|MIL|DWN)-[0-9]{6})\b')
# X10: free-text columns that keep historical text verbatim, and polymorphic key columns checked by X14/X18
X10_SKIP = {'change_log': {'old_value', 'new_value', 'reason', 'record_key'}, 'citations': {'record_key'}}
RECORD_COLUMNS = ('record_status', 'last_verified_date', 'last_verified_by')
NO_RECORD_KEY_OK = {'add_table', 'add_column', 'rename_column', 'drop_column', 'schema_change', 'annotation',
                    'rename_table', 'drop_table', 'move_value'}
# X1: the 1:1 subtype tables; LK_MECHANISM_CLASS has_<table> says which classes use each (Phase 4, R-058)
SUBTYPES = ['market_info', 'technical', 'instrument_info', 'scheme_info', 'charge_info']


# --------------------------------------------------------------------------------------------
# Where files come from: the working tree, or the git index (staged copies)
# --------------------------------------------------------------------------------------------
class WorkingTree:
    label = 'working tree'

    def read(self, relpath):
        path = os.path.join(ROOT, relpath)
        if not os.path.isfile(path):
            return None
        with open(path, 'rb') as fh:
            return fh.read()

    def list_dir(self, reldir):
        path = os.path.join(ROOT, reldir)
        return sorted(os.listdir(path)) if os.path.isdir(path) else []


class GitIndex:
    """Staged copies, with the working-tree filters (such as end-of-line conversion) applied, so the
    result is what a checkout of the commit would give on this machine."""
    label = 'git index (staged files)'

    def __init__(self):
        out = self._git('rev-parse', '--show-toplevel')
        if out is None:
            raise RuntimeError('not inside a git repository, or git is not installed')
        self.top = out.decode('utf-8').strip()

    @staticmethod
    def _git(*args, cwd=ROOT):
        try:
            res = subprocess.run(('git',) + args, cwd=cwd, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE)
        except OSError:
            return None
        return res.stdout if res.returncode == 0 else None

    def _rel(self, relpath):
        return os.path.relpath(os.path.join(ROOT, relpath), self.top).replace(os.sep, '/')

    def read(self, relpath):
        return self._git('cat-file', '--filters', ':' + self._rel(relpath), cwd=self.top)

    def list_dir(self, reldir):
        prefix = self._rel(reldir).rstrip('/') + '/'
        out = self._git('ls-files', '-z', '--', prefix, cwd=self.top) or b''
        names = []
        for p in out.decode('utf-8').split('\0'):
            if p.startswith(prefix) and '/' not in p[len(prefix):]:
                names.append(p[len(prefix):])
        return sorted(names)


# --------------------------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------------------------
class Report:
    def __init__(self, max_shown=20):
        self.max_shown = max_shown
        self.items = []          # (level, scope, check, message)
        self.notes = OrderedDict()   # scope -> summary text, e.g. "112 rows"
        self.infos = []

    def error(self, scope, check, msg):
        self.items.append(('ERROR', scope, check, msg))

    def warn(self, scope, check, msg):
        self.items.append(('WARN', scope, check, msg))

    def count(self, level):
        return sum(1 for i in self.items if i[0] == level)

    def render(self, header_lines):
        out = list(header_lines) + ['']
        scopes = [s for s in OrderedDict.fromkeys(i[1] for i in self.items) if s not in self.notes]
        scopes += list(self.notes)
        w_scope = max([len(s) for s in scopes] + [10]) + 2
        w_note = max([len(n) for n in self.notes.values()] + [10]) + 2
        for scope in scopes:
            mine = [i for i in self.items if i[1] == scope]
            ne = sum(1 for i in mine if i[0] == 'ERROR')
            nw = len(mine) - ne
            status = 'OK' if not mine else ', '.join(
                x for x in (f'{ne} error(s)' if ne else '', f'{nw} warning(s)' if nw else '') if x)
            note = self.notes.get(scope, '')
            out.append(f'{scope:<{w_scope}}{note:<{w_note}}{status}')
            groups = OrderedDict()
            for level, _, check, msg in mine:
                groups.setdefault((level, check), []).append(msg)
            for (level, check), msgs in groups.items():
                shown = msgs if not self.max_shown else msgs[:self.max_shown]
                for m in shown:
                    out.append(f'    {level:<5} [{check}] {m}')
                if len(msgs) > len(shown):
                    out.append(f'    {level:<5} [{check}] ... and {len(msgs) - len(shown)} more')
        if self.infos:
            out.append('')
            out.extend(self.infos)
        ne, nw = self.count('ERROR'), self.count('WARN')
        out.append('')
        out.append(f'Summary: {ne} error(s), {nw} warning(s).')
        out.append('RESULT: ' + ('FAIL' if ne else 'PASS'))
        return '\n'.join(out)


# --------------------------------------------------------------------------------------------
# Type casting (Frictionless Table Schema v2 lexical forms)
# --------------------------------------------------------------------------------------------
RE_INT = re.compile(r'[+-]?[0-9]+')
RE_NUM = re.compile(r'[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)([eE][+-]?[0-9]+)?|NaN|INF|-INF')
RE_DATE = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')
RE_TIME = re.compile(r'[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?(Z|[+-][0-9]{2}:[0-9]{2})?')
RE_DATETIME = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?'
                         r'(Z|[+-][0-9]{2}:[0-9]{2})?')
# XML Schema duration (PnYnMnDTnHnMnS); at least one component; T must be followed by a component
RE_DURATION = re.compile(r'-?P(?=[0-9]|T[0-9])([0-9]+Y)?([0-9]+M)?([0-9]+D)?'
                         r'(T(?=[0-9])([0-9]+H)?([0-9]+M)?([0-9]+(\.[0-9]+)?S)?)?')
RE_EMAIL = re.compile(r'[^@\s]+@[^@\s]+\.[^@\s]+')
RE_URI_SCHEME = re.compile(r'[A-Za-z][A-Za-z0-9+.\-]*:')


class CastError(ValueError):
    pass


def duration_seconds(text):
    """Approximate length of an ISO 8601 / XML Schema duration in seconds, for ordering only
    (a year is 365.2425 days and a month is a twelfth of that)."""
    m = RE_DURATION.fullmatch(text)
    if not m:
        raise CastError(f'{text!r} is not an ISO 8601 duration')
    y, mo, d, _, h, mi, s, _ = m.groups()
    day = 86400.0
    sign = -1 if text.startswith('-') else 1
    total = (int(y[:-1]) * 365.2425 * day if y else 0) + (int(mo[:-1]) * 30.436875 * day if mo else 0)
    total += (int(d[:-1]) * day if d else 0) + (int(h[:-1]) * 3600 if h else 0)
    total += (int(mi[:-1]) * 60 if mi else 0) + (float(s[:-1]) if s else 0)
    return sign * total


def _cast_scalar(ftype, fmt, raw, field):
    if ftype in ('string', 'any'):
        if ftype == 'string' and fmt == 'uri':
            if not RE_URI_SCHEME.match(raw) or any(c.isspace() for c in raw):
                raise CastError(f'{raw!r} is not a URI')
            parts = urlsplit(raw)
            if parts.scheme in ('http', 'https') and not parts.netloc:
                raise CastError(f'{raw!r} is not a URI (no host)')
        elif ftype == 'string' and fmt == 'email':
            if not RE_EMAIL.fullmatch(raw):
                raise CastError(f'{raw!r} is not an email address')
        elif ftype == 'string' and fmt == 'uuid':
            try:
                uuid.UUID(raw)
            except ValueError:
                raise CastError(f'{raw!r} is not a UUID')
        return raw
    if ftype == 'integer':
        txt = raw.replace(field['groupChar'], '') if field.get('groupChar') else raw
        if not RE_INT.fullmatch(txt):
            raise CastError(f'{raw!r} is not an integer')
        return int(txt)
    if ftype == 'number':
        txt = raw.replace(field['groupChar'], '') if field.get('groupChar') else raw
        if field.get('decimalChar', '.') != '.':
            txt = txt.replace(field['decimalChar'], '.')
        if not RE_NUM.fullmatch(txt):
            raise CastError(f'{raw!r} is not a number')
        return float(txt)
    if ftype == 'boolean':
        trues = field.get('trueValues', ['true', 'True', 'TRUE', '1'])
        falses = field.get('falseValues', ['false', 'False', 'FALSE', '0'])
        if raw in trues:
            return True
        if raw in falses:
            return False
        raise CastError(f'{raw!r} is not a boolean')
    if ftype == 'date':
        try:
            if fmt in ('default', None):
                if not RE_DATE.fullmatch(raw):
                    raise ValueError
                return datetime.date.fromisoformat(raw)
            if fmt == 'any':
                return datetime.date.fromisoformat(raw)
            return datetime.datetime.strptime(raw, fmt).date()
        except ValueError:
            raise CastError(f'{raw!r} is not a date (YYYY-MM-DD)')
    if ftype == 'time':
        if not RE_TIME.fullmatch(raw):
            raise CastError(f'{raw!r} is not a time (HH:MM:SS)')
        try:
            return datetime.time.fromisoformat(raw.replace('Z', '+00:00'))
        except ValueError:
            raise CastError(f'{raw!r} is not a valid time')
    if ftype == 'datetime':
        if not RE_DATETIME.fullmatch(raw):
            raise CastError(f'{raw!r} is not a datetime (YYYY-MM-DDTHH:MM:SS)')
        try:
            return datetime.datetime.fromisoformat(raw.replace('Z', '+00:00'))
        except ValueError:
            raise CastError(f'{raw!r} is not a valid datetime')
    if ftype == 'year':
        if not re.fullmatch(r'[0-9]{4}', raw):
            raise CastError(f'{raw!r} is not a year')
        return int(raw)
    if ftype == 'duration':
        duration_seconds(raw)
        return raw
    raise CastError(f'unsupported type {ftype!r}')


def cast_value(field, raw):
    """Cast one non-missing cell to its logical value. Raises CastError."""
    ftype = field.get('type', 'any')
    fmt = field.get('format', 'default')
    if ftype == 'list':
        items = raw.split(field.get('delimiter', ','))
        itype = field.get('itemType', 'string')
        return [_cast_scalar(itype, 'default', it, field) for it in items]
    return _cast_scalar(ftype, fmt, raw, field)


def missing_values(schema, field):
    mv = field.get('missingValues', schema.get('missingValues', ['']))
    return {m['value'] if isinstance(m, dict) else m for m in mv}


# --------------------------------------------------------------------------------------------
# Package and table loading
# --------------------------------------------------------------------------------------------
def load_package(source, relpath):
    raw = source.read(relpath)
    if raw is None:
        raise FileNotFoundError(f'{relpath} not found in the {source.label}')
    pkg = json.loads(raw.decode('utf-8-sig'))
    pkg['_dir'] = os.path.dirname(relpath)
    return pkg


class Table:
    def __init__(self, resource):
        self.resource = resource
        self.name = resource.get('name', '?')
        self.header = []
        self.rows = []         # list of (line_number, [raw cells])
        self.records = []      # list of dict: field name -> raw string
        self.typed = []        # list of dict: field name -> logical value (None when missing)
        self.ok = False        # file was found and parsed

    def key_of(self, i):
        pk = pk_fields(self.resource)
        rec = self.records[i]
        return '/'.join(rec.get(f, '') for f in pk) if pk else f'row {i + 1}'


def pk_fields(resource):
    pk = resource.get('schema', {}).get('primaryKey', [])
    return [pk] if isinstance(pk, str) else list(pk)


def read_table(source, pkg, resource, report=None):
    """Read one resource. Problems go to `report` (if given) under checks F1-F4."""
    t = Table(resource)
    scope = t.name
    schema = resource.get('schema', {})
    fields = schema.get('fields', [])
    dialect = resource.get('dialect', {})

    def err(check, msg):
        if report:
            report.error(scope, check, msg)

    relpath = os.path.join(pkg['_dir'], resource.get('path', '')).replace(os.sep, '/')
    data = source.read(relpath)
    if data is None:
        err('F1 file', f'{relpath} not found in the {source.label}')
        return t
    if REQUIRE_BOM and not data.startswith(BOM):
        err('F1 BOM', 'file does not start with a UTF-8 byte order mark')
    # Human decision D3 (2026-11-23): the dialect's CRLF is the form our scripts write, but LF is
    # also accepted, because git stores LF and Linux/macOS checkouts and release downloads get LF.
    # A file must use one style throughout; a mix, or a bare CR, is an error.
    term = dialect.get('lineTerminator', '\r\n').encode('ascii')
    if term in (b'\r\n', b'\n'):
        crlf = data.count(b'\r\n')
        bare_lf = data.count(b'\n') - crlf
        bare_cr = data.count(b'\r') - crlf
        if bare_cr:
            err('F1 line endings', f'{bare_cr} bare CR line ending(s); use CRLF or LF')
        if crlf and bare_lf:
            err('F1 line endings', f'mixed line endings ({crlf} CRLF and {bare_lf} LF); use one '
                f'style throughout the file')
        ending = b'\r\n' if crlf and not bare_lf else b'\n'
        if data and not data.endswith(ending):
            err('F1 line endings', 'last line does not end with a line ending')
    try:
        text = data.decode('utf-8-sig')
    except UnicodeDecodeError as e:
        err('F1 encoding', f'not valid UTF-8 ({e})')
        return t

    reader = csv.reader(io.StringIO(text, newline=''), delimiter=dialect.get('delimiter', ','),
                        quotechar=dialect.get('quoteChar', '"'),
                        doublequote=dialect.get('doubleQuote', True), strict=True)
    try:
        all_rows = []
        for row in reader:
            all_rows.append((reader.line_num, row))
    except csv.Error as e:
        err('F1 csv', f'line {reader.line_num}: {e}')
        return t
    if not all_rows:
        err('F1 file', 'file is empty (no header)')
        return t
    t.header = all_rows[0][1]
    t.rows = all_rows[1:]

    # F2 header
    names = [f.get('name') for f in fields]
    match = schema.get('fieldsMatch', 'exact')
    if match == 'exact':
        if t.header != names:
            missing = [n for n in names if n not in t.header]
            extra = [h for h in t.header if h not in names]
            detail = []
            if missing:
                detail.append(f'declared but not in file: {missing}')
            if extra:
                detail.append(f'in file but not declared: {extra}')
            if not missing and not extra:
                detail.append('same names in a different order')
            err('F2 header', 'header does not match the declared fields (' + '; '.join(detail) + ')')
            return t
    elif match == 'equal':
        if sorted(t.header) != sorted(names) or len(set(t.header)) != len(t.header):
            err('F2 header', f'header fields {t.header} are not the declared fields {names}')
            return t
    else:
        err('F2 header', f'fieldsMatch {match!r} is not supported by this validator')
        return t

    width = len(t.header)
    for line, row in t.rows:
        if row == []:
            err('F1 csv', f'line {line}: blank line')
            continue
        if len(row) != width:
            err('F1 csv', f'line {line}: {len(row)} cells, header has {width}')
            continue
        t.records.append(dict(zip(t.header, row)))
    t.ok = True

    # F3 types, F4 constraints (per cell)
    byname = {f['name']: f for f in fields}
    lines = [ln for ln, row in t.rows if row != [] and len(row) == width]
    for i, rec in enumerate(t.records):
        typed = {}
        for name in t.header:
            field = byname[name]
            raw = rec[name]
            where = f'line {lines[i]} ({t.key_of(i)}), {name!r}'
            cons = field.get('constraints', {})
            if raw in missing_values(schema, field):
                typed[name] = None
                if cons.get('required'):
                    err('F4 required', f'{where}: value is required')
                continue
            try:
                val = cast_value(field, raw)
            except CastError as e:
                err('F3 type', f'{where}: {e} (type {field.get("type", "any")})')
                typed[name] = None
                continue
            typed[name] = val
            for problem in check_constraints(field, raw, val):
                err('F4 ' + problem[0], f'{where}: {problem[1]}')
        t.typed.append(typed)

    # F4 unique (per field)
    for field in fields:
        if field.get('constraints', {}).get('unique'):
            seen = Counter(rec[field['name']] for rec, ty in zip(t.records, t.typed)
                           if ty.get(field['name']) is not None)
            for val, n in seen.items():
                if n > 1:
                    err('F4 unique', f'{field["name"]!r}: {val!r} appears {n} times')
    return t


def check_constraints(field, raw, val):
    cons = field.get('constraints', {})
    out = []
    pat = cons.get('pattern')
    if pat is not None:
        try:
            if not re.fullmatch(pat, raw):
                out.append(('pattern', f'{raw!r} does not match the pattern {pat}'))
        except re.error as e:
            out.append(('pattern', f'bad pattern {pat!r}: {e}'))
    if 'enum' in cons:
        allowed = []
        for e in cons['enum']:
            try:
                allowed.append(cast_value(field, e) if isinstance(e, str) else e)
            except CastError:
                allowed.append(e)
        if val not in allowed:
            out.append(('enum', f'{raw!r} is not one of {cons["enum"]}'))
    for key in ('minLength', 'maxLength'):
        if key in cons:
            n = len(val) if isinstance(val, (str, list)) else len(raw)
            if (key == 'minLength' and n < cons[key]) or (key == 'maxLength' and n > cons[key]):
                out.append((key, f'length {n} breaks {key} {cons[key]}'))
    for key, test in (('minimum', lambda v, b: v >= b), ('maximum', lambda v, b: v <= b),
                      ('exclusiveMinimum', lambda v, b: v > b),
                      ('exclusiveMaximum', lambda v, b: v < b)):
        if key in cons:
            bound = cons[key]
            try:
                if field.get('type') == 'duration':
                    ok = test(duration_seconds(raw), duration_seconds(bound))
                else:
                    b = cast_value(field, bound) if isinstance(bound, str) else bound
                    ok = test(val, b)
            except (CastError, TypeError):
                out.append((key, f'cannot compare {raw!r} with {key} {bound!r}'))
                continue
            if not ok:
                out.append((key, f'{raw!r} breaks {key} {bound}'))
    return out


# --------------------------------------------------------------------------------------------
# Package-level checks
# --------------------------------------------------------------------------------------------
def check_descriptor(pkg, report):
    scope = 'package'
    resources = pkg.get('resources')
    if not isinstance(resources, list) or not resources:
        report.error(scope, 'P1 descriptor', 'resources must be a non-empty list')
        return False
    names = [r.get('name') for r in resources]
    for n, c in Counter(names).items():
        if c > 1:
            report.error(scope, 'P1 descriptor', f'resource name {n!r} is used {c} times')
    byname = {r.get('name'): r for r in resources}
    for r in resources:
        rn = r.get('name')
        if not isinstance(rn, str) or not re.fullmatch(r'[a-z0-9._\-]+', rn):
            report.error(scope, 'P1 descriptor', f'resource name {rn!r} must be lower-case letters, '
                         'digits, ".", "-" or "_"')
        path = r.get('path')
        if not isinstance(path, str) or os.path.isabs(path) or '\\' in path or \
                '..' in path.split('/'):
            report.error(scope, 'P1 descriptor', f'{rn}: path {path!r} must be a relative POSIX path '
                         'inside the package folder')
        schema = r.get('schema')
        if not isinstance(schema, dict):
            report.error(scope, 'P1 descriptor', f'{rn}: schema must be an inline object')
            continue
        fields = schema.get('fields', [])
        fnames = [f.get('name') for f in fields]
        for n, c in Counter(fnames).items():
            if c > 1:
                report.error(scope, 'P1 descriptor', f'{rn}: field {n!r} is declared {c} times')
        for f in fields:
            ftype = f.get('type', 'any')
            if ftype not in SUPPORTED_TYPES:
                report.error(scope, 'P1 descriptor', f'{rn}.{f.get("name")}: type {ftype!r} is not '
                             'supported by this validator')
            if ftype == 'list' and f.get('itemType', 'string') not in SUPPORTED_TYPES - {'list', 'any'}:
                report.error(scope, 'P1 descriptor', f'{rn}.{f.get("name")}: bad itemType')
            if 'description' not in f:
                report.warn(scope, 'P1 descriptor', f'{rn}.{f.get("name")}: no description '
                            '(the data dictionary needs one)')
        for k in pk_fields(r):
            if k not in fnames:
                report.error(scope, 'P1 descriptor', f'{rn}: primary key field {k!r} is not declared')
        for fk in schema.get('foreignKeys', []):
            local = fk.get('fields', [])
            local = [local] if isinstance(local, str) else local
            ref = fk.get('reference', {})
            target_name = ref.get('resource') or rn          # omitted or "" = self-reference
            target_fields = ref.get('fields', [])
            target_fields = [target_fields] if isinstance(target_fields, str) else target_fields
            for k in local:
                if k not in fnames:
                    report.error(scope, 'P1 descriptor', f'{rn}: foreign key field {k!r} is not declared')
            target = byname.get(target_name)
            if target is None:
                report.error(scope, 'P1 descriptor', f'{rn}: foreign key {local} points at unknown '
                             f'resource {target_name!r}')
                continue
            if len(local) != len(target_fields):
                report.error(scope, 'P1 descriptor', f'{rn}: foreign key {local} -> {target_fields}: '
                             'field counts differ')
            tfields = {f.get('name'): f for f in target.get('schema', {}).get('fields', [])}
            for k in target_fields:
                if k not in tfields:
                    report.error(scope, 'P1 descriptor', f'{rn}: foreign key target {target_name}.{k} '
                                 'is not declared')
            uniques = [pk_fields(target)] + [[n] for n, f in tfields.items()
                                             if f.get('constraints', {}).get('unique')]
            uniques += [list(u) for u in target.get('schema', {}).get('uniqueKeys', [])]
            if sorted(target_fields) not in [sorted(u) for u in uniques]:
                report.error(scope, 'P1 descriptor', f'{rn}: foreign key target {target_name}.'
                             f'{target_fields} is not a primary key or unique field')
    return True


def check_undeclared_files(source, pkg, report):
    declared = {os.path.normpath(os.path.join(pkg['_dir'], r.get('path', '')))
                for r in pkg.get('resources', [])}
    for name in source.list_dir(pkg['_dir']):
        if name.lower().endswith('.csv'):
            if os.path.normpath(os.path.join(pkg['_dir'], name)) not in declared:
                report.error('package', 'P2 undeclared file', f'{name} is in the package folder but '
                             'is not declared in datapackage.json')


def check_primary_and_foreign_keys(tables, report):
    for name, t in tables.items():
        if not t.ok:
            continue
        pk = pk_fields(t.resource)
        if pk:
            seen = defaultdict(list)
            for i, rec in enumerate(t.records):
                key = tuple(rec[k] for k in pk)
                if any(t.typed[i].get(k) is None for k in pk):
                    report.error(name, 'F5 primary key', f'row {i + 1}: primary key {pk} is blank')
                    continue
                seen[key].append(i + 1)
            for key, rows in seen.items():
                if len(rows) > 1:
                    report.error(name, 'F5 primary key', f'{"/".join(pk)} {"/".join(key)!r} appears in '
                                 f'data rows {rows}')
        schema = t.resource.get('schema', {})
        fdefs = {f['name']: f for f in schema.get('fields', [])}
        for fk in schema.get('foreignKeys', []):
            local = fk.get('fields', [])
            local = [local] if isinstance(local, str) else local
            ref = fk.get('reference', {})
            target_name = ref.get('resource') or name
            tf = ref.get('fields', [])
            tf = [tf] if isinstance(tf, str) else tf
            target = tables.get(target_name)
            if target is None or not target.ok:
                continue
            valid = {tuple(rec[k] for k in tf) for rec in target.records}
            label = f'{",".join(local)} -> {target_name}.{",".join(tf)}'
            for i, rec in enumerate(t.records):
                if any(t.typed[i].get(k) is None for k in local):
                    continue
                if len(local) == 1 and fdefs[local[0]].get('type') == 'list':
                    items = rec[local[0]].split(fdefs[local[0]].get('delimiter', ','))
                    bad = [it for it in items if (it,) not in valid]
                else:
                    key = tuple(rec[k] for k in local)
                    bad = [] if key in valid else ['/'.join(key)]
                for b in bad:
                    report.error(name, 'F6 foreign key', f'{t.key_of(i)}: {b!r} not found ({label})')


# --------------------------------------------------------------------------------------------
# Cross-table rules (X1-X27)
# --------------------------------------------------------------------------------------------
def cross_table_rules(tables, report):
    def ok(n):
        return n in tables and tables[n].ok
    scope = 'cross-table rules'

    if ok('mechanism'):
        mech = {r['mechanism_id']: r for r in tables['mechanism'].records}
        dep = {k for k, r in mech.items() if r.get('record_status') == 'deprecated'}

        # X1 a subtype row exists only for a class that uses that subtype (R-001 Change 13). X2 is retired:
        # child tables no longer copy the mechanism name.
        allowed = {}
        if ok('lk_mechanism_class') and all('has_' + st in tables['lk_mechanism_class'].header for st in SUBTYPES):
            for st in SUBTYPES:
                allowed[st] = {r['code'] for r in tables['lk_mechanism_class'].records
                               if r.get('has_' + st) == 'yes'}
        else:
            report.error(scope, 'X1 subtype', 'lk_mechanism_class must have the has_<subtype table> columns (Phase 4)')
        for st in SUBTYPES + ['description']:
            if not ok(st):
                continue
            for r in tables[st].records:
                m = r['mechanism_id']
                cls = mech.get(m, {}).get('mechanism_class')
                if st in allowed and m in mech and cls not in allowed[st]:
                    report.error(scope, 'X1 subtype', f'{st} {m}: mechanism class {cls!r} does not use {st}')
                if m in dep and r.get('record_status') != 'deprecated':
                    report.warn(scope, 'X1 subtype', f'{st} {m}: the mechanism is deprecated but this row is not')

        # X3 standard_variant only on dso_flexibility rows
        for k, r in mech.items():
            cls, var = r.get('mechanism_class', ''), r.get('standard_variant', '')
            if var and cls != 'dso_flexibility':
                report.error(scope, 'X3 standard variant', f'mechanism {k}: standard_variant '
                             f'{var!r} is set but mechanism_class is {cls!r} (only dso_flexibility '
                             'rows may have one)')
            elif cls == 'dso_flexibility' and not var and k not in dep:
                report.warn(scope, 'X3 standard variant', f'mechanism {k}: dso_flexibility row '
                            'has no standard_variant (on hold, or not yet researched?)')

        # X11 live mechanism with a current role held by a former name; X13 every live mechanism except
        # OTC trading has an operator or delivery body (deprecated role rows and mechanisms are skipped)
        if ok('mechanism_org_role'):
            roles = [m for m in tables['mechanism_org_role'].records if m.get('record_status') != 'deprecated']
            if ok('organisations'):
                ended = {o['org_id']: o['valid_to'] for o in tables['organisations'].records
                         if o.get('valid_to')}
                live = {k for k, r in mech.items() if r.get('status') == 'live'}
                for m in roles:
                    if m['mechanism_id'] in live and not m.get('valid_to') and m['org_id'] in ended:
                        report.warn(scope, 'X11 former name', f'mechanism_org_role {m["role_id"]}: live '
                                    f'mechanism {m["mechanism_id"]} has a current {m["role"]} role held by '
                                    f'{m["org_id"]}, a former name (valid_to {ended[m["org_id"]]})')
            runs = {m['mechanism_id'] for m in roles if m['role'] in ('operator', 'delivery_body')}
            for k, r in mech.items():
                if k not in dep and k not in runs and r.get('mechanism_class') != 'otc_bilateral':
                    report.warn(scope, 'X13 no operator', f'mechanism {k}: no operator or '
                                'delivery_body row in mechanism_org_role')
            # X23 a role scoped to a sub-market names a sub-market of the same mechanism
            if ok('sub_market'):
                subm = {s['sub_market_id']: s['mechanism_id'] for s in tables['sub_market'].records}
                for m in tables['mechanism_org_role'].records:
                    if m.get('sub_market_id') and subm.get(m['sub_market_id']) != m['mechanism_id']:
                        report.error(scope, 'X23 role sub-market', f'{m["role_id"]}: {m["sub_market_id"]} is '
                                     f'not a sub-market of {m["mechanism_id"]}')

        # X19 merge pointer
        nopointer = 0
        for k, r in mech.items():
            t = r.get('merged_into_mechanism_id', '')
            if t:
                if k not in dep:
                    report.error(scope, 'X19 merge', f'{k}: merged_into_mechanism_id is set but record_status '
                                 f'is {r.get("record_status")!r}')
                if t == k or t in dep or t not in mech:
                    report.error(scope, 'X19 merge', f'{k}: merged_into_mechanism_id {t} is itself, '
                                 'deprecated or missing')
            elif k in dep:
                nopointer += 1
        report.infos.append(f'X19: {len(dep)} deprecated mechanisms, {nopointer} without a merge pointer')

        # X20 sub_market
        if ok('sub_market'):
            bands = {}
            if ok('lk_contract_length_band'):
                for b in tables['lk_contract_length_band'].records:
                    bands[b['code']] = (b['min_duration_exclusive'], b['max_duration_inclusive'])
            for s in tables['sub_market'].records:
                sid, m, lg = s['sub_market_id'], s['mechanism_id'], s.get('legacy_mechanism_id', '')
                if m in dep and s.get('record_status') != 'deprecated':
                    report.error(scope, 'X20 sub-market', f'{sid}: belongs to deprecated mechanism {m}')
                if lg and lg != m and mech.get(lg, {}).get('merged_into_mechanism_id') != m:
                    report.error(scope, 'X20 sub-market', f'{sid}: legacy_mechanism_id {lg} was not merged into {m}')
                lo, hi = s.get('min_contract_length', ''), s.get('max_contract_length', '')
                if lo and hi and duration_seconds(lo) > duration_seconds(hi):
                    report.error(scope, 'X20 sub-market', f'{sid}: min_contract_length {lo} is after max {hi}')
                if (s.get('delivery_start_date') and s.get('delivery_end_date')
                        and s['delivery_start_date'] > s['delivery_end_date']):
                    report.error(scope, 'X20 sub-market', f'{sid}: delivery dates out of order')
                b = bands.get(s.get('contract_length_band', ''))
                if b and lo and hi:
                    bmin = duration_seconds(b[0])
                    bmax = duration_seconds(b[1]) if b[1] else float('inf')
                    if not (duration_seconds(lo) > bmin and duration_seconds(hi) <= bmax):
                        report.warn(scope, 'X20 sub-market', f'{sid}: {lo}..{hi} is outside band '
                                    f'{s["contract_length_band"]}')

        # X21 parameter_values
        if ok('parameter_values'):
            subm = ({s['sub_market_id']: s['mechanism_id'] for s in tables['sub_market'].records}
                    if ok('sub_market') else {})
            ordm = ({o['order_type_id']: o['mechanism_id'] for o in tables['order_types'].records}
                    if ok('order_types') else {})
            for p in tables['parameter_values'].records:
                pid, m = p['parameter_value_id'], p['mechanism_id']
                if p['sub_market_id'] and subm.get(p['sub_market_id']) != m:
                    report.error(scope, 'X21 parameter', f'{pid}: {p["sub_market_id"]} is not a sub-market of {m}')
                if p['order_type_id'] and ordm.get(p['order_type_id']) != m:
                    report.error(scope, 'X21 parameter', f'{pid}: {p["order_type_id"]} is not an order type of {m}')
                if p['valid_from'] and p['valid_to'] and p['valid_from'] > p['valid_to']:
                    report.error(scope, 'X21 parameter', f'{pid}: valid_from is after valid_to')

        # X22 relationships (the Phase 4 table is required)
        if 'mechanism_relationship' not in tables:
            report.error(scope, 'X22 relationship', 'the mechanism_relationship table is missing (Phase 4)')
        if ok('mechanism_relationship'):
            sym = ({r['code'] for r in tables['lk_relationship_type'].records if r.get('symmetric') == 'yes'}
                   if ok('lk_relationship_type') else set())
            seen = set()
            for r in tables['mechanism_relationship'].records:
                rid, a, b, t = r['relationship_id'], r['from_mechanism_id'], r['to_mechanism_id'], r['relationship_type']
                if a == b:
                    report.error(scope, 'X22 relationship', f'{rid}: links {a} to itself')
                if t in sym and not a < b:
                    report.error(scope, 'X22 relationship', f'{rid}: symmetric {t} must be stored with from < to')
                k = (a, b, t) if t not in sym else (min(a, b), max(a, b), t)
                if k in seen:
                    report.error(scope, 'X22 relationship', f'{rid}: duplicate {k}')
                seen.add(k)
                if (a in dep or b in dep) and r.get('record_status') != 'deprecated':
                    report.warn(scope, 'X22 relationship', f'{rid}: links a deprecated mechanism')
                if r.get('valid_from') and r.get('valid_to') and r['valid_from'] > r['valid_to']:
                    report.error(scope, 'X22 relationship', f'{rid}: valid_from is after valid_to')

        # X24 uniqueness of the long tables
        for name, cols in (('eligibility', ('mechanism_id', 'participant_type', 'participation_role')),
                           ('order_types', ('mechanism_id', 'order_type'))):
            if ok(name):
                c = Counter(tuple(r[x] for x in cols) for r in tables[name].records)
                for k, n in c.items():
                    if n > 1:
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

        # X28 delivery window crossing midnight (R-110)
        if ok('market_info'):
            def _mins(t):
                return int(t[:2]) * 60 + int(t[3:5])
            for r in tables['market_info'].records:
                st, en = r.get('delivery_window_start', ''), r.get('delivery_window_end', '')
                off = r.get('delivery_window_end_offset_days', '')
                where = f'market_info {r["mechanism_id"]}'
                if off not in ('', '0', '1'):
                    report.error(scope, 'X28 delivery window', f'{where}: offset {off!r} must be 0 or 1')
                    continue
                if off and not (st and en):
                    report.error(scope, 'X28 delivery window', f'{where}: offset {off} set without both window times')
                    continue
                if not (st and en) or len(st) != 5 or len(en) != 5:
                    continue
                if off == '1' and _mins(en) > _mins(st):
                    report.error(scope, 'X28 delivery window', f'{where}: {st} to {en} next day is over 24 hours')
                elif off != '1' and _mins(en) <= _mins(st):
                    report.error(scope, 'X28 delivery window', f'{where}: end {en} is not after start {st}; '
                                 'a window that crosses midnight needs delivery_window_end_offset_days 1')

        # X30 delivery windows (R-140)
        if ok('delivery_window'):
            def _m(t):
                return int(t[:2]) * 60 + int(t[3:5])
            subs = {r['sub_market_id']: r['mechanism_id'] for r in tables['sub_market'].records} if ok('sub_market') else {}
            deprecated = {r['mechanism_id'] for r in tables['mechanism'].records if r.get('record_status') == 'deprecated'}
            for r in tables['delivery_window'].records:
                wid, m = r['window_id'], r['mechanism_id']
                if m in deprecated:
                    report.error(scope, 'X30 delivery window', f'{wid}: belongs to deprecated mechanism {m}')
                if r.get('sub_market_id') and subs.get(r['sub_market_id']) not in (None, m):
                    report.error(scope, 'X30 delivery window', f'{wid}: {r["sub_market_id"]} is not a sub-market of {m}')
                st, en, off = r.get('start_time', ''), r.get('end_time', ''), r.get('end_offset_days', '')
                if off not in ('', '0', '1'):
                    report.error(scope, 'X30 delivery window', f'{wid}: offset {off!r} must be 0 or 1')
                elif len(st) == 5 and len(en) == 5:
                    if off == '1' and _m(en) > _m(st):
                        report.error(scope, 'X30 delivery window', f'{wid}: {st} to {en} next day is over 24 hours')
                    elif off != '1' and _m(en) <= _m(st):
                        report.error(scope, 'X30 delivery window', f'{wid}: end {en} is not after start {st}; a window '
                                     'that crosses midnight needs end_offset_days 1')
                vf, vt = r.get('valid_from', ''), r.get('valid_to', '')
                if vf and vt and vt < vf:
                    report.error(scope, 'X30 delivery window', f'{wid}: valid_to {vt} is before valid_from {vf}')

        # X29 rolling gate closure (R-131)
        if ok('market_info'):
            for r in tables['market_info'].records:
                lead = r.get('gate_closure_lead_minutes', '')
                if not lead:
                    continue
                where = f'market_info {r["mechanism_id"]}'
                if not lead.isdigit() or int(lead) < 1:
                    report.error(scope, 'X29 gate closure lead', f'{where}: lead {lead!r} must be a whole number of minutes, 1 or more')
                if r.get('gate_closure_time') or r.get('gate_closure_offset_days'):
                    report.error(scope, 'X29 gate closure lead', f'{where}: a rolling lead cannot be combined '
                                 'with gate_closure_time or gate_closure_offset_days')
    else:
        report.error(scope, 'X1 mechanism', 'the package has no readable mechanism table')

    # X12 mechanism_org_role: platform rows and dates
    if ok('mechanism_org_role'):
        plat_op = ({p['code']: p['operator_org_id'] for p in tables['lk_platform'].records}
                   if ok('lk_platform') else {})
        for m in tables['mechanism_org_role'].records:
            pc, rid = m.get('platform_code', ''), m['role_id']
            if pc and m['role'] not in ('market_platform', 'dispatch_platform'):
                report.error(scope, 'X12 roles', f'{rid}: platform_code {pc!r} on a {m["role"]!r} row '
                             '(only platform roles name a platform)')
            if pc and pc in plat_op and m['org_id'] != plat_op[pc]:
                report.error(scope, 'X12 roles', f'{rid}: org_id {m["org_id"]} is not the operator of '
                             f'platform {pc} ({plat_op[pc]})')
            vf, vt = m.get('valid_from'), m.get('valid_to')
            if vf and vt and vf > vt:
                report.error(scope, 'X12 roles', f'{rid}: valid_from {vf} is after valid_to {vt}')

    # X4 DSO variant: product_code vs nearest_product_code
    if ok('lk_dso_product_variant'):
        for r in tables['lk_dso_product_variant'].records:
            fit, prod, near = r.get('product_fit'), r.get('product_code'), r.get('nearest_product_code')
            if fit == 'standard' and (not prod or near):
                report.error(scope, 'X4 dso variant', f'lk_dso_product_variant {r["code"]}: a standard '
                             'variant needs product_code and no nearest_product_code')
            if fit != 'standard' and (prod or not near):
                report.error(scope, 'X4 dso variant', f'lk_dso_product_variant {r["code"]}: a '
                             f'{fit} product needs nearest_product_code and no product_code')

    # X5 contract length bands
    if ok('lk_contract_length_band'):
        bands = []
        for r in tables['lk_contract_length_band'].records:
            try:
                lo = duration_seconds(r['min_duration_exclusive'])
                hi = duration_seconds(r['max_duration_inclusive'])
            except (CastError, KeyError):
                continue     # already reported as F3
            if lo >= hi:
                report.error(scope, 'X5 contract band', f'lk_contract_length_band {r["code"]}: '
                             f'min {r["min_duration_exclusive"]} is not below max '
                             f'{r["max_duration_inclusive"]}')
            bands.append((lo, r))
        bands.sort(key=lambda b: b[0])
        for (_, a), (_, b) in zip(bands, bands[1:]):
            if a['max_duration_inclusive'] != b['min_duration_exclusive']:
                report.warn(scope, 'X5 contract band', f'lk_contract_length_band: {a["code"]} ends at '
                            f'{a["max_duration_inclusive"]} but {b["code"]} starts at '
                            f'{b["min_duration_exclusive"]} (gap or overlap)')

    # X6 organisations
    if ok('organisations'):
        orgs = {o['org_id']: o for o in tables['organisations'].records}
        for o in orgs.values():
            oid, vf, vt = o['org_id'], o.get('valid_from'), o.get('valid_to')
            if vf and vt and vf > vt:
                report.error(scope, 'X6 organisations', f'{oid}: valid_from {vf} is after valid_to {vt}')
            for col in ('parent_org_id', 'predecessor_org_id'):
                if o.get(col) == oid:
                    report.error(scope, 'X6 organisations', f'{oid}: {col} points at itself')
            pred = orgs.get(o.get('predecessor_org_id', ''))
            if pred and pred.get('valid_to') and vf and not pred['valid_to'] < vf:
                report.error(scope, 'X6 organisations', f'{oid}: starts {vf}, but its predecessor '
                             f'{pred["org_id"]} runs to {pred["valid_to"]}')
        for col in ('parent_org_id', 'predecessor_org_id'):
            loops = set()
            for start in orgs:
                seen, cur = [], start
                while cur in orgs and orgs[cur].get(col):
                    if cur in seen:
                        cycle = seen[seen.index(cur):]
                        if frozenset(cycle) not in loops:
                            loops.add(frozenset(cycle))
                            report.error(scope, 'X6 organisations', f'{col} chain loops: '
                                         + ' -> '.join(cycle + [cur]))
                        break
                    seen.append(cur)
                    cur = orgs[cur][col]

    # X7, X8 sources
    if ok('sources'):
        org_ids = {o['org_id'] for o in tables['organisations'].records} if ok('organisations') else None
        for s in tables['sources'].records:
            sid, internal = s['source_id'], s.get('source_type') == 'internal'
            url = s.get('url', '')
            parts = urlsplit(url)
            if not internal and not (parts.scheme in ('http', 'https') and parts.netloc):
                report.error(scope, 'X7 sources', f'{sid}: url {url!r} is not an absolute http(s) URL '
                             '(only internal sources may use a repository path)')
            pub = s.get('publisher', '')
            if re.fullmatch(r'ORG-[0-9]{4}', pub):
                if org_ids is not None and pub not in org_ids:
                    report.error(scope, 'X7 sources', f'{sid}: publisher {pub} is not in organisations')
            elif pub:
                report.error(scope, 'X7 sources', f'{sid}: publisher {pub!r} is a name, not an ORG- ID '
                             '(R-032: publisher is a foreign key to organisations)')
            elif not internal:
                report.warn(scope, 'X7 sources', f'{sid}: publisher is blank (not yet confirmed); only an '
                            'internal source has no publisher by design')
            if not internal and not s.get('reuse_terms'):
                report.warn(scope, 'X8 reuse terms', f'{sid}: reuse_terms is blank (R-019)')

        # X9 every source is referenced by a foreign key (error since R-055)
        used = set()
        for name, t in tables.items():
            if not t.ok:
                continue
            for fk in t.resource.get('schema', {}).get('foreignKeys', []):
                if (fk.get('reference', {}).get('resource') or name) != 'sources':
                    continue
                local = fk.get('fields', [])
                local = [local] if isinstance(local, str) else local
                for rec in t.records:
                    for k in local:
                        used.update(x for x in rec.get(k, '').split(';') if x)
        for s in tables['sources'].records:
            if s['source_id'] not in used:
                report.error(scope, 'X9 unused source', f'{s["source_id"]}: no foreign key refers to it '
                             '(cite it in citations, or point a source_id column at it)')

    # X10 ID tokens in text cells resolve
    known = set()
    for t in tables.values():
        if t.ok:
            for rec in t.records:
                for k in pk_fields(t.resource):
                    known.add(rec.get(k, ''))
    for name, t in tables.items():
        if not t.ok:
            continue
        skip = set(pk_fields(t.resource)) | X10_SKIP.get(name, set())  # keys; foreign keys (F6) below
        for fk in t.resource.get('schema', {}).get('foreignKeys', []):
            f = fk.get('fields', [])
            skip.update([f] if isinstance(f, str) else f)
        for i, rec in enumerate(t.records):
            for col, val in rec.items():
                if col in skip:
                    continue
                for m in ID_TOKEN.finditer(val):
                    if m.group(0) not in known:
                        report.warn(scope, 'X10 dangling ID', f'{name} {t.key_of(i)}, {col!r}: '
                                    f'mentions {m.group(0)}, which does not exist')

    rules_x14_x18(tables, report, scope)


def rules_x14_x18(tables, report, scope):
    """R-023 / R-043: citations, record columns and the change log."""
    def ok(n):
        return n in tables and tables[n].ok
    keys = {}                                   # table -> set of primary-key values (single-column keys)
    for name, t in tables.items():
        pk = pk_fields(t.resource)
        if t.ok and len(pk) == 1:
            keys[name] = {r.get(pk[0], '') for r in t.records}

    # X14, X15 citations
    if ok('citations'):
        seen = {}
        for r in tables['citations'].records:
            cid, tn, rk, fn = r['citation_id'], r['table_name'], r['record_key'], r['field_name']
            if tn not in tables or not tables[tn].ok:
                report.error(scope, 'X14 citation target', f'{cid}: table_name {tn!r} is not a table of the package')
            elif tn not in keys:
                report.error(scope, 'X14 citation target', f'{cid}: table {tn} has no single-column primary key')
            else:
                if rk not in keys[tn]:
                    report.error(scope, 'X14 citation target', f'{cid}: record_key {rk!r} is not a key of {tn}')
                if fn != '*' and fn not in tables[tn].header:
                    report.error(scope, 'X14 citation target', f'{cid}: field_name {fn!r} is not a column of {tn}')
            k = (tn, rk, fn, r['source_id'], r.get('locator', ''))
            if k in seen:
                report.warn(scope, 'X15 duplicate citation', f'{cid} repeats {seen[k]} (same table, record, '
                            'field, source and locator)')
            else:
                seen[k] = cid

    # X16, X17 record columns
    supports = defaultdict(set)                 # (table, record) -> fields with a supports citation
    if ok('citations'):
        for r in tables['citations'].records:
            if r.get('support') == 'supports':
                supports[(r['table_name'], r['record_key'])].add(r['field_name'])
    for name, t in tables.items():
        if not t.ok or 'record_status' not in t.header:
            continue
        pk = pk_fields(t.resource)
        has_src = 'source_id' in t.header
        skip = set(pk) | set(RECORD_COLUMNS) | {'source_id'}
        cells = cited = 0
        for i, r in enumerate(t.records):
            key = t.key_of(i)
            verified = r.get('record_status') == 'verified'
            d, b = r.get('last_verified_date', ''), r.get('last_verified_by', '')
            if verified and not (d and b):
                report.error(scope, 'X16 record status', f'{name} {key}: verified, but last_verified_date '
                             'and last_verified_by are not both filled')
            if not verified and (d or b):
                report.error(scope, 'X16 record status', f'{name} {key}: last_verified_date/last_verified_by '
                             f'are filled but record_status is {r.get("record_status")!r}, not verified')
            have = supports.get((name, key), set())
            for col in t.header:
                if col in skip or not r.get(col, ''):
                    continue
                covered = (has_src and bool(r.get('source_id'))) or '*' in have or col in have
                cells += 1
                cited += covered
                if verified and not covered:
                    report.error(scope, 'X17 verified without citation', f'{name} {key}: {col!r} has a value '
                                 'but no supports citation and the record has no source_id')
        if cells:
            report.infos.append(f'X17 citation coverage, {name}: {cited} of {cells} non-blank values '
                                f'({100 * cited // cells}%) have a supports citation or a record source_id')

    # X18 change_log. Historical rows keep the table names of their day (R-023), so the table name is
    # followed through rename_table rows; rows about a dropped table, or a record a later drop_record
    # row removed, are resolved by the log itself and only counted.
    if ok('change_log'):
        rows = tables['change_log'].records
        renamed = {r['old_value']: r['new_value'] for r in rows if r['change_type'] == 'rename_table'}
        dropped_tables = {r['old_value'] for r in rows if r['change_type'] == 'drop_table'}
        dropped_recs = {(r['table_name'], r['record_key']) for r in rows if r['change_type'] == 'drop_record'}
        resolved_by_log = Counter()
        for r in rows:
            cid, ct, rk, tn = r['change_id'], r['change_type'], r.get('record_key', ''), r['table_name']
            if r['status'] == 'applied' and not r.get('applied_date'):
                report.error(scope, 'X18 change log', f'{cid}: status applied but applied_date is blank')
            if not rk and ct not in NO_RECORD_KEY_OK:
                report.error(scope, 'X18 change log', f'{cid}: record_key is blank on a {ct} row (only '
                             + ', '.join(sorted(NO_RECORD_KEY_OK)) + ' rows may leave it blank)')
            if not (rk and ct in ('set_value', 'add_record')):
                continue
            cur, seen = tn, set()
            while cur in renamed and cur not in seen:
                seen.add(cur)
                cur = renamed[cur]
            if (tn, rk) in dropped_recs or (cur, rk) in dropped_recs:
                resolved_by_log['record dropped later (drop_record)'] += 1
            elif tn in dropped_tables:
                resolved_by_log[f'table {tn} dropped (drop_table)'] += 1
            elif cur in keys and rk in keys[cur]:
                if cur != tn:
                    resolved_by_log[f'table {tn} renamed to {cur}'] += 1
            elif cur in keys:
                report.error(scope, 'X18 change log', f'{cid}: record_key {rk!r} is not a key of {cur}')
            else:
                report.warn(scope, 'X18 change log', f'{cid}: table {tn!r} is not in the package and has no '
                            'rename_table or drop_table row')
        for k, n in sorted(resolved_by_log.items()):
            report.infos.append(f'X18 change log: {n} historical rows resolved via the log ({k})')


def next_free_ids(tables):
    """Next free number for each ID prefix, taken from the table that owns the IDs (the first table
    whose primary key uses the prefix and is not itself a foreign key)."""
    out, done = [], set()
    for name, t in tables.items():
        pk = pk_fields(t.resource)
        if not t.ok or len(pk) != 1:
            continue
        fk_fields = {f for fk in t.resource.get('schema', {}).get('foreignKeys', [])
                     for f in ([fk.get('fields')] if isinstance(fk.get('fields'), str)
                               else fk.get('fields', []))}
        if pk[0] in fk_fields:
            continue
        nums, prefix, width = [], None, None
        for rec in t.records:
            m = re.fullmatch(r'([A-Z]{3})-([0-9]+)', rec.get(pk[0], ''))
            if m:
                prefix, width = m.group(1), len(m.group(2))
                nums.append(int(m.group(2)))
        if nums and prefix not in done:
            done.add(prefix)
            out.append(f'{prefix}-{max(nums) + 1:0{width}d} ({name})')
    return out


# --------------------------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------------------------
def validate(source, package_relpath, max_shown=20):
    report = Report(max_shown)
    pkg = load_package(source, package_relpath)
    if not check_descriptor(pkg, report):
        return report, pkg, {}
    check_undeclared_files(source, pkg, report)
    tables = OrderedDict()
    for res in pkg['resources']:
        t = read_table(source, pkg, res, report)
        tables[t.name] = t
        report.notes[t.name] = f'{res.get("path", "")}: {len(t.records)} rows'
    check_primary_and_foreign_keys(tables, report)
    report.notes['cross-table rules'] = 'X1-X27'
    cross_table_rules(tables, report)
    ids = next_free_ids(tables)
    if ids:
        report.infos.append('Next free IDs: ' + ', '.join(ids))
    return report, pkg, tables


def main(argv=None):
    ap = argparse.ArgumentParser(description='Validate CSV/ against CSV/datapackage.json (R-010).')
    ap.add_argument('--package', default=DEFAULT_PACKAGE,
                    help='path to datapackage.json, relative to the repository root '
                         f'(default {DEFAULT_PACKAGE})')
    ap.add_argument('--staged', action='store_true',
                    help='check the copies staged in git instead of the working tree')
    ap.add_argument('--max-shown', type=int, default=20,
                    help='problems listed per check and table (0 = all; default 20)')
    args = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(errors='replace')
    except AttributeError:
        pass
    relpath = os.path.relpath(os.path.abspath(os.path.join(ROOT, args.package)), ROOT)
    relpath = relpath.replace(os.sep, '/')
    try:
        source = GitIndex() if args.staged else WorkingTree()
        report, pkg, tables = validate(source, relpath, args.max_shown)
    except (OSError, RuntimeError, ValueError) as e:     # JSON errors are ValueErrors
        print(f'validate.py: cannot run: {e}', file=sys.stderr)
        return 2
    header = ['GB Power Markets: data validation (scripts/validate.py, R-010)',
              f'Package: {relpath.replace(os.sep, "/")} ({len(pkg.get("resources", []))} resources), '
              f'read from the {source.label}']
    print(report.render(header))
    return 1 if report.count('ERROR') else 0


if __name__ == '__main__':
    sys.exit(main())
