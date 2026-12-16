"""Build the static website from the SQLite database.

One page per market (mechanism), in the style of an encyclopedia article:
an infobox, the summary, sections per subject, numbered citations to the
sources, and a "Points of uncertainty" box listing what the sources do not
settle. Also an index, a sources list, an organisations list, an overview of
all points of uncertainty, and an About page.

Standard library only. Reads build/gb_power_markets.sqlite (run
scripts/build_sqlite.py first), CSV/datapackage.json for field descriptions,
and research/review_queue.md for decisions awaiting human review.

Run:  python scripts/build_site.py [--db PATH] [--out DIR]
Out:  build/site/ (open build/site/index.html)
"""
import argparse
import datetime as dt
import html
import json
import re
import shutil
import sqlite3
from collections import OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TODAY = dt.date.today().isoformat()

# Fields never shown as data.
HIDDEN = {"record_status", "last_verified_date", "last_verified_by", "mechanism_id",
          "notes", "legacy_log_row"}

LABELS = {
    "mechanism_class": "Class", "status_as_of": "Status checked",
    "closed_to_new_entrants_from": "Closed to new entrants from",
    "standard_variant": "DSO standard variant",
    "merged_into_mechanism_id": "Merged into",
    "max_initiation_time_s": "Max initiation time (s)",
    "max_time_to_full_delivery_s": "Max time to full delivery (s)",
    "lag_upper_bound_tolerance_s": "Lag tolerance, upper bound (s)",
    "ramp_time_upper_bound_s": "Ramp time, upper bound (s)",
    "ramp_rate_lower_bound_pu_per_s": "Ramp rate, lower bound (p.u./s)",
    "delivery_duration_minutes": "Delivery duration (minutes)",
    "min_capacity_mw": "Minimum capacity (MW)", "max_capacity_mw": "Maximum capacity (MW)",
    "pre_fault": "Pre-fault service", "post_fault": "Post-fault service",
    "min_trading_period_minutes": "Minimum trading period (minutes)",
    "max_trading_period_minutes": "Maximum trading period (minutes)",
    "min_settlement_period_minutes": "Minimum settlement period (minutes)",
    "max_settlement_period_minutes": "Maximum settlement period (minutes)",
    "co_optimised": "Co-optimised", "sub_market_id": "Sub-market",
    "order_type_id": "Order type", "valid_from": "Valid from", "valid_to": "Valid to",
    "as_of_date": "As of", "value_status": "Status", "source_id": "Source",
}

CATEGORY_ORDER = None  # filled from lk_category order

# The database's own classification and bookkeeping: shown without demanding a citation.
EDITORIAL_FIELDS = {"mechanism_class", "category", "jurisdiction", "commodity", "status_as_of", "standard_variant"}


def esc(x):
    return html.escape("" if x is None else str(x))


def humanise(field):
    if field in LABELS:
        return LABELS[field]
    s = field.replace("_", " ")
    s = re.sub(r"\bmw\b", "MW", s)
    s = re.sub(r"\bgbp\b", "GBP", s)
    s = re.sub(r"\bdso\b", "DSO", s)
    return s[:1].upper() + s[1:]


def iso_duration(v):
    """P15Y -> 15 years, PT30M -> 30 minutes; anything else unchanged."""
    m = re.fullmatch(r"P(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)W)?(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?)?", v or "")
    if not m or not any(m.groups()):
        return v
    names = ["year", "month", "week", "day", "hour", "minute"]
    parts = [f"{int(n)} {u}{'s' if int(n) != 1 else ''}" for n, u in zip(m.groups(), names) if n]
    return " ".join(parts)


def natural_key(text):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", text or "")]


def slug(mid):
    return mid.lower()


# --------------------------------------------------------------------------
# Data loading
# --------------------------------------------------------------------------
class Data:
    def __init__(self, db_path):
        self.con = sqlite3.connect(db_path)
        self.con.row_factory = sqlite3.Row
        dp = json.loads((ROOT / "CSV" / "datapackage.json").read_text(encoding="utf-8"))
        self.field_desc = {}
        self.fk = {}
        for res in dp["resources"]:
            for f in res["schema"]["fields"]:
                self.field_desc[(res["name"], f["name"])] = f.get("description", "")
            for fk in res["schema"].get("foreignKeys", []):
                ref = fk["reference"].get("resource", "")
                if ref.startswith("lk_") and len(fk["fields"]) == 1:
                    self.fk[(res["name"], fk["fields"][0])] = ref
        self.lk = {}
        for (name,) in self.con.execute(
                "select name from sqlite_master where type='table' and name like 'lk_%'"):
            self.lk[name] = OrderedDict(
                (r["code"], (r["label"], r["definition"]))
                for r in self.con.execute(f'select code,label,definition from "{name}"'))
        self.sources = {r["source_id"]: dict(r) for r in self.q("select * from sources")}
        self.orgs = {r["org_id"]: dict(r) for r in self.q("select * from organisations")}
        self.mechs = OrderedDict((r["mechanism_id"], dict(r)) for r in
                                 self.q("select * from mechanism order by mechanism_id"))
        self.cites = defaultdict(list)
        for r in self.q("select * from vh_all_citation_rows"):
            self.cites[(r["table_name"], r["record_key"])].append(dict(r))
        self.missing = {(r["table_name"], r["record_key"], r["field_name"]): r["code"]
                        for r in self.q("select * from missing_value_codes")}
        self.build_info = {r["item"]: r["value"] for r in self.q("select * from build_info")}
        self.review = load_review_queue(ROOT / "research" / "review_queue.md")
        self.review_general = load_general_review(ROOT / "research" / "review_queue.md")

    def q(self, sql, args=()):
        return [dict(r) for r in self.con.execute(sql, args)]

    def label(self, table, field, value):
        """Return (label, definition) for a coded value, or (value, None)."""
        if value is None:
            return None, None
        ref = self.fk.get((table, field))
        if ref and ref in self.lk and value in self.lk[ref]:
            return self.lk[ref][value]
        if value in self.lk.get("lk_yesno", {}):
            return self.lk["lk_yesno"][value]
        return value, None

    def mech_name(self, mid):
        m = self.mechs.get(mid)
        if not m:
            return mid
        return m["name"] + (f" ({m['acronym']})" if m["acronym"] else "")


def load_review_queue(path):
    """Map mechanism id -> list of review-queue lines that mention it, by section."""
    out = defaultdict(list)
    if not path.exists():
        return out
    section_mecs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section_mecs = expand_mec_refs(line)
            continue
        if line.startswith("- **"):
            mecs = expand_mec_refs(line)
            text = re.sub(r"\*\*", "", line[2:])
            for m in mecs:
                out[m].append(text)
    return out


def load_general_review(path):
    """Review-queue bullets that name no mechanism: list of (section title, text)."""
    out = []
    if not path.exists():
        return out
    section = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif line.startswith("- **") and not expand_mec_refs(line):
            out.append((section, re.sub(r"\*\*", "", line[2:])))
    return out


def expand_mec_refs(text):
    mecs = set()
    for a, b in re.findall(r"MEC-(\d{4})(?:\.\.(\d{4}))?", text):
        if b:
            mecs.update(f"MEC-{i:04d}" for i in range(int(a), int(b) + 1))
        else:
            mecs.add(f"MEC-{a}")
    for grp in re.findall(r"MEC-\d{4}(?:/\d{4})+", text):
        for n in re.findall(r"\d{4}", grp):
            mecs.add(f"MEC-{n}")
    return sorted(mecs)


# --------------------------------------------------------------------------
# Page builder: references and uncertainties
# --------------------------------------------------------------------------
class Page:
    def __init__(self, data, mid):
        self.d = data
        self.mid = mid
        self.refs = OrderedDict()      # (source_id, locator) -> number
        self.ref_notes = defaultdict(list)
        self.uncertain = []            # (section, html message)
        self.uncited = OrderedDict()   # section -> field labels with no citation

    def finish(self):
        for sec, labs in self.uncited.items():
            self.flag(sec, "No source cited yet for: " + ", ".join(f"<b>{esc(x)}</b>" for x in labs) + ".")
        self.uncited = OrderedDict()

    def ref_number(self, sid, locator):
        key = (sid, locator or "")
        if key not in self.refs:
            self.refs[key] = len(self.refs) + 1
        return self.refs[key]

    def flag(self, section, msg_html):
        self.uncertain.append((section, msg_html))

    def cite(self, table, key, field, section, label=None, value=None, need=True):
        """Superscript citation markers for one field (plus row-level sources)."""
        rows = [c for c in self.d.cites.get((table, key), [])
                if c["field_name"] == field or (field is None and c["origin"] == "record source")]
        out = []
        seen = set()
        for c in rows:
            n = self.ref_number(c["source_id"], c["locator"])
            if (n, c["support"]) in seen:
                continue
            seen.add((n, c["support"]))
            sup = c["support"] or "supports"
            conf = c["confidence"] or ""
            title = "; ".join(x for x in [
                f"{sup}" + (f", {conf} confidence" if conf else ""),
                c["locator"], c["note"]] if x)
            cls = "ref"
            mark = str(n)
            if sup == "contradicts":
                cls += " ref-contra"
                mark = f"{n}&#x2009;&#x26A0;"
                self.flag(section, f"<b>{esc(label or humanise(field or ''))}</b>: a source "
                          f"contradicts the stored value [{n}]"
                          + (f": {esc(c['note'])}" if c["note"] else "."))
            elif sup == "context":
                cls += " ref-context"
            if conf == "low" and sup != "contradicts":
                cls += " ref-low"
                self.flag(section, f"<b>{esc(label or humanise(field or ''))}</b>: supported only "
                          f"at low confidence [{n}]" + (f": {esc(c['note'])}" if c["note"] else "."))
            elif conf == "medium":
                cls += " ref-medium"
            out.append(f'<sup class="{cls}"><a href="#ref-{n}" title="{esc(title)}">[{mark}]</a></sup>')
        if not out and need and value not in (None, ""):
            out.append('<sup class="cn" title="No source is cited for this value.">[citation needed]</sup>')
            self.uncited.setdefault(section, [])
            lab = label or humanise(field or "")
            if lab not in self.uncited[section]:
                self.uncited[section].append(lab)
        return "".join(out)

    def row_cite(self, table, key, section, label):
        """Citations attached to the whole row (record source and '*' citations)."""
        rows = [c for c in self.d.cites.get((table, key), [])
                if c["origin"] == "record source" or c["field_name"] in ("*", "source_id")]
        out, seen = [], set()
        for c in rows:
            n = self.ref_number(c["source_id"], c["locator"])
            if n in seen:
                continue
            seen.add(n)
            cls = "ref"
            if c["support"] == "contradicts":
                cls += " ref-contra"
                self.flag(section, f"<b>{esc(label)}</b>: a source contradicts this row [{n}].")
            elif c["confidence"] == "low":
                cls += " ref-low"
            elif c["confidence"] == "medium":
                cls += " ref-medium"
            title = "; ".join(x for x in [c["support"], c["locator"], c["note"]] if x)
            out.append(f'<sup class="{cls}"><a href="#ref-{n}" title="{esc(title)}">[{n}]</a></sup>')
        return "".join(out)


# --------------------------------------------------------------------------
# Value rendering
# --------------------------------------------------------------------------
def fmt_num(v):
    """Plain decimal with thousands separators; never scientific notation."""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    if isinstance(v, int):
        return f"{v:,}"
    txt = f"{v:,.6f}".rstrip("0").rstrip(".")
    return txt if txt not in ("0", "-0") else f"{v:.3g}"


def render_value(d, page, table, key, field, value, section):
    if value in (None, ""):
        code = d.missing.get((table, key, field))
        if code:
            lab, defn = d.label(table, field, code) if code in d.lk.get("lk_yesno", {}) else (code, None)
            lab, defn = d.lk["lk_yesno"].get(code, (code, None))
            if code == "unknown":
                page.flag(section, f"<b>{esc(humanise(field))}</b>: not stated in the sources read.")
            return f'<span class="na" title="{esc(defn)}">{esc(lab)}</span>'
        return None
    if isinstance(value, float):
        value = fmt_num(value)
    lab, defn = d.label(table, field, value)
    if field.endswith("_mechanism_id") and value in d.mechs:
        return f'<a href="{slug(value)}.html">{esc(d.mech_name(value))}</a>'
    if value == "unknown":
        page.flag(section, f"<b>{esc(humanise(field))}</b>: researched, but no source states it.")
        return f'<span class="unknown" title="{esc(defn)}">Unknown</span>'
    if defn:
        return f'<span class="coded" title="{esc(defn)}">{esc(lab)}</span>'
    if isinstance(value, str) and re.fullmatch(r"P[0-9YMWDTHS]+", value):
        return f'<span title="{esc(value)}">{esc(iso_duration(value))}</span>'
    if isinstance(value, float):
        value = fmt_num(value)
    return esc(lab)


def field_table(d, page, table, row, key, section, skip=(), combine=None):
    """A two-column table of non-empty fields with citations."""
    lines = []
    fields = [f for f in row if f not in HIDDEN and f not in skip]
    done = set()
    for f in fields:
        if f in done:
            continue
        if combine and f in combine:
            label, html_val, members = combine[f](d, page, row)
            done.update(members)
            if html_val is None:
                continue
            parts = []
            for m in members:
                if row.get(m) not in (None, ""):
                    for sup in re.findall(r'<sup.*?</sup>', page.cite(table, key, m, section, label, row.get(m), need=False)):
                        if sup not in parts:
                            parts.append(sup)
            cites = "".join(parts)
            if not cites:
                cites = page.cite(table, key, members[0], section, label, "x")
            lines.append((label, html_val + cites, d.field_desc.get((table, members[0]), "")))
            continue
        v = render_value(d, page, table, key, f, row[f], section)
        if v is None:
            continue
        label = humanise(f)
        c = page.cite(table, key, f, section, label, row[f])
        lines.append((label, v + c, d.field_desc.get((table, f), "")))
    if not lines:
        return ""
    body = "".join(f'<tr><th title="{esc(desc)}">{esc(lab)}</th><td>{val}</td></tr>'
                   for lab, val, desc in lines)
    return f'<table class="facts">{body}</table>'


def combine_gate(d, page, row):
    members = ["gate_closure_offset_days", "gate_closure_time", "gate_closure_time_zone",
               "gate_closure_lead_minutes"]
    t = row.get("gate_closure_time")
    lead = row.get("gate_closure_lead_minutes")
    if lead and not t:
        return ("Gate closure", esc(f"{lead} minutes before the start of each delivery period (rolling)"),
                ["gate_closure_lead_minutes"] + members[:3])
    if not t:
        return "Gate closure", None, members
    off = row.get("gate_closure_offset_days")
    # gate_closure_offset_days is relative to the delivery day D: -1 = the day before (D-1), 0 = the day itself.
    day = "" if off in (None, "") else f"D{int(off):+d} " if int(off) else "D "
    tz = row.get("gate_closure_time_zone") or ""
    return "Gate closure", esc(f"{day}{t} {tz}".strip()), members


def combine_window(d, page, row):
    members = ["delivery_window_start", "delivery_window_end", "delivery_window_end_offset_days"]
    s, e = row.get("delivery_window_start"), row.get("delivery_window_end")
    if not s and not e:
        return "Delivery window", None, members
    off = row.get("delivery_window_end_offset_days")
    nxt = " next day" if off in (1, "1") else ""
    return "Delivery window", esc(f"{s or '?'} to {e or '?'}{nxt}"), members


# --------------------------------------------------------------------------
# Market page
# --------------------------------------------------------------------------
def market_page(d, mid):
    m = d.mechs[mid]
    page = Page(d, mid)
    sections = []

    # Infobox
    info = []
    roles = d.q("select * from v_mechanism_role where ID=? order by Role, Organisation", (mid,))
    for f in ["acronym", "mechanism_class", "category", "jurisdiction", "status", "status_as_of",
              "closed_to_new_entrants_from", "commodity", "direction", "standard_variant"]:
        v = render_value(d, page, "mechanism", mid, f, m[f], "Overview")
        if v is None:
            if f == "status_as_of" and m["status"]:
                page.flag("Overview", "<b>Status</b>: the date it was last checked is not recorded.")
            continue
        need = f not in EDITORIAL_FIELDS
        info.append((humanise(f), v + page.cite("mechanism", mid, f, "Overview", humanise(f), m[f], need=need)))
    by_role = OrderedDict()
    for r in roles:
        if r["Valid To"] and r["Valid To"] < TODAY:
            continue
        cite = page.row_cite("mechanism_org_role", r["Role ID"], "Organisations",
                             f"{r['Organisation']} as {r['Role']}")
        sub = f" ({esc(r['Sub-Market'])})" if r["Sub-Market"] else ""
        plat = f" via {esc(r['Platform'])}" if r["Platform"] else ""
        by_role.setdefault(r["Role"], []).append(
            f'<a href="organisations.html#{esc(r["Organisation ID"])}">{esc(r["Organisation"])}</a>{plat}{sub}{cite}')
    for role, items in by_role.items():
        info.append((role[:1].upper() + role[1:], "<br>".join(items)))
    infobox = ('<table class="infobox"><caption>' + esc(m["name"]) + "</caption>"
               + "".join(f"<tr><th>{esc(k)}</th><td>{v}</td></tr>" for k, v in info) + "</table>")

    # Lead
    desc = d.q("select * from description where mechanism_id=?", (mid,))
    if desc and desc[0]["summary_paragraph"]:
        lead = (f'<p class="lead">{esc(desc[0]["summary_paragraph"])}'
                + page.cite("description", mid, "summary_paragraph", "Summary", "Summary", "x") + "</p>")
    else:
        lead = '<p class="lead missing">No summary has been written for this market yet.</p>'
        page.flag("Summary", "No summary paragraph yet.")
    if m["notes"]:
        lead += (f'<p class="note"><b>Note.</b> {esc(m["notes"])}'
                 + page.cite("mechanism", mid, "notes", "Overview", "Note", None, need=False) + "</p>")

    # One-to-one detail tables
    combos = {"gate_closure_offset_days": combine_gate, "gate_closure_time": combine_gate,
              "gate_closure_time_zone": combine_gate, "gate_closure_lead_minutes": combine_gate,
              "delivery_window_start": combine_window, "delivery_window_end": combine_window,
              "delivery_window_end_offset_days": combine_window}
    for table, title in [("market_info", "How it is traded and paid"), ("technical", "Technical requirements"),
                         ("scheme_info", "Scheme design"), ("charge_info", "How the charge works"),
                         ("instrument_info", "Contract specification")]:
        rows = d.q(f"select * from {table} where mechanism_id=?", (mid,))
        if not rows:
            continue
        row = rows[0]
        t = field_table(d, page, table, row, mid, title, combine=combos if table == "market_info" else None)
        note = ""
        if row.get("notes"):
            note = (f'<p class="note">{esc(row["notes"])}'
                    + page.cite(table, mid, "notes", title, "Notes", None, need=False) + "</p>")
        if t or note:
            sections.append((title, t + note))

    # Sub-markets
    subs = d.q("select * from sub_market where mechanism_id=? and coalesce(record_status,'')<>'deprecated' "
               "order by sub_market_id", (mid,))
    subs.sort(key=lambda s: natural_key(s["name"] or s["sub_market_id"]))
    sub_names = {s["sub_market_id"]: s["name"] or s["sub_market_id"] for s in subs}
    if subs:
        rows = []
        for s in subs:
            sec = "Products, rounds and sub-markets"
            name = esc(s["name"] or s["sub_market_id"]) + page.cite("sub_market", s["sub_market_id"], "name", sec, "Sub-market name", s["name"], need=False)
            typ = render_value(d, page, "sub_market", s["sub_market_id"], "sub_market_type", s["sub_market_type"], sec) or ""
            lens = [iso_duration(x) for x in [s["min_contract_length"], s["max_contract_length"]] if x]
            if len(lens) == 2 and lens[0] == lens[1]:
                lens = lens[:1]
            length = " to ".join(lens) or (
                render_value(d, page, "sub_market", s["sub_market_id"], "contract_length_band", s["contract_length_band"], sec) or "")
            dates = " to ".join(x for x in [s["delivery_start_date"], s["delivery_end_date"]] if x)
            st = render_value(d, page, "sub_market", s["sub_market_id"], "status", s["status"], sec) or ""
            st += page.cite("sub_market", s["sub_market_id"], "status", sec, "Sub-market status", s["status"], need=False)
            rows.append(f"<tr><td>{name}</td><td>{typ}</td><td>{length}</td><td>{esc(dates)}</td><td>{st}</td>"
                        f"<td class='small'>{esc(s['notes'] or '')}</td></tr>")
        sections.append(("Products, rounds and sub-markets", '<table class="data"><tr><th>Name</th><th>Type</th><th>Contract length</th>'
                         '<th>Delivery</th><th>Status</th><th>Notes</th></tr>' + "".join(rows) + "</table>"))

    # Delivery windows (R-140)
    try:
        wins = d.q("select * from delivery_window where mechanism_id=? and coalesce(record_status,'')<>'deprecated' "
                   "order by coalesce(valid_from,''), start_time", (mid,))
    except sqlite3.OperationalError:
        wins = []
    if wins:
        rows = []
        for w in wins:
            sec = "Delivery windows"
            end = w["end_time"] + (" next day" if str(w["end_offset_days"] or "") == "1" else "")
            cite = page.row_cite("delivery_window", w["window_id"], sec, w["window_name"])
            valid = " to ".join(x for x in [w["valid_from"] or "", w["valid_to"] or ""] if x)
            sub = sub_names.get(w["sub_market_id"], w["sub_market_id"] or "") if subs else (w["sub_market_id"] or "")
            rows.append(f"<tr><td>{esc(w['window_name'])}{cite}</td><td>{esc(w['start_time'])} to {esc(end)}</td>"
                        f"<td>{esc(w['days_applicable'] or 'every day')}</td><td>{esc(valid)}</td><td>{esc(sub)}</td>"
                        f"<td class='small'>{esc(w['notes'] or '')}</td></tr>")
        sections.append(("Delivery windows", '<table class="data"><tr><th>Window</th><th>Time (UK)</th><th>Days</th>'
                         '<th>Valid</th><th>Sub-market</th><th>Notes</th></tr>' + "".join(rows) + "</table>"))

    # Order types
    ots = d.q("select * from order_types where mechanism_id=? order by order_type_id", (mid,))
    if ots:
        rows = []
        for o in ots:
            sec = "Order types"
            lab = render_value(d, page, "order_types", o["order_type_id"], "order_type", o["order_type"], sec)
            sup = render_value(d, page, "order_types", o["order_type_id"], "supported", o["supported"], sec) or ""
            sup += page.cite("order_types", o["order_type_id"], "supported", sec, f"Order type {o['order_type']}", o["supported"])
            rows.append(f"<tr><td>{lab}</td><td>{sup}</td><td class='small'>{esc(o['notes'] or '')}</td></tr>")
        sections.append(("Order types", '<table class="data"><tr><th>Order type</th><th>Supported</th><th>Notes</th></tr>'
                         + "".join(rows) + "</table>"))

    # Eligibility
    elg = d.q("select * from eligibility where mechanism_id=? and coalesce(record_status,'')<>'deprecated' "
              "order by participation_role, participant_type", (mid,))
    if elg:
        rows = []
        for e in elg:
            sec = "Who can take part"
            pt = render_value(d, page, "eligibility", e["eligibility_id"], "participant_type", e["participant_type"], sec)
            pr = render_value(d, page, "eligibility", e["eligibility_id"], "participation_role", e["participation_role"], sec) or ""
            ap = render_value(d, page, "eligibility", e["eligibility_id"], "applies", e["applies"], sec) or ""
            ap += page.cite("eligibility", e["eligibility_id"], "applies", sec, f"Eligibility of {e['participant_type']}", e["applies"])
            extra = " ".join(x for x in [e["conditions"], e["notes"]] if x)
            rows.append(f"<tr><td>{pt}</td><td>{pr}</td><td>{ap}</td><td class='small'>{esc(extra)}</td></tr>")
        sections.append(("Who can take part", '<table class="data"><tr><th>Participant</th><th>Role</th><th>Eligible</th>'
                         '<th>Conditions and notes</th></tr>' + "".join(rows) + "</table>"))

    # Parameters, grouped by sub-market when there are many
    pars = d.q("select * from parameter_values where mechanism_id=? and coalesce(record_status,'')<>'deprecated' "
               "order by parameter, qualifier, valid_from", (mid,))
    if not subs:
        sub_names = {}
    if pars:
        sec = "Prices, rates and limits"
        groups = OrderedDict()
        grouped = len(pars) > 15 and any(p["sub_market_id"] for p in pars)
        order = sorted(pars, key=lambda p: (natural_key(sub_names.get(p["sub_market_id"], "~")) if grouped else 0,
                                            p["parameter"], p["technology"] or "", p["qualifier"] or "",
                                            p["valid_from"] or ""))
        for p in order:
            g = sub_names.get(p["sub_market_id"], "Whole market") if grouped else ""
            plab, pdef = d.lk["lk_parameter"].get(p["parameter"], (p["parameter"], ""))
            ulab = d.lk["lk_unit"].get(p["unit"], (p["unit"], ""))[0] if p["unit"] else ""
            val = p["value"]
            if isinstance(val, float):
                val = fmt_num(val)
            base = f" ({esc(p['price_base_year'])} prices)" if p.get("price_base_year") else ""
            vcell = f"{esc(val)} {esc(ulab)}{base}" + page.cite("parameter_values", p["parameter_value_id"], "value", sec, plab, "x", need=False)
            vcell += page.row_cite("parameter_values", p["parameter_value_id"], sec, plab)
            stat = p["value_status"] or ""
            badge = ""
            if stat and stat != "final":
                slab, sdef = d.lk["lk_value_status"].get(stat, (stat, ""))
                badge = f' <span class="badge badge-{esc(stat)}" title="{esc(sdef)}">{esc(slab)}</span>'
            period = " to ".join(f'<span class="nw">{esc(x)}</span>' for x in [p["valid_from"] or "", p["valid_to"] or ""] if x) \
                or esc(p["as_of_date"] or "")
            tech = d.lk.get("lk_technology", {}).get(p["technology"], (p["technology"], ""))[0] if p["technology"] else ""
            scope_bits = [tech, p["qualifier"], p["zone"]]
            if not grouped and p["sub_market_id"]:
                scope_bits.append(sub_names.get(p["sub_market_id"], p["sub_market_id"]))
            scope = ", ".join(x for x in scope_bits if x)
            groups.setdefault(g, []).append(
                f'<tr><td><span class="coded" title="{esc(pdef)}">{esc(plab)}</span></td><td>{esc(scope)}</td>'
                f"<td class='num'>{vcell}{badge}</td><td>{period}</td><td class='small'>{esc(p['notes'] or '')}</td></tr>")
        head = ('<table class="data"><tr><th>Parameter</th><th>Scope</th><th>Value</th>'
                '<th>Valid</th><th>Notes</th></tr>')
        html_out = ""
        fold = len(groups) > 2
        for g, rows in groups.items():
            if g and fold:
                html_out += (f'<details class="group"><summary>{esc(g)} <span class="small">({len(rows)} value'
                             f'{"s" if len(rows) != 1 else ""})</span></summary>' + head + "".join(rows) + "</table></details>")
                continue
            if g:
                html_out += f"<h3>{esc(g)}</h3>"
            html_out += head + "".join(rows) + "</table>"
        sections.append((sec, html_out))

    # Organisations (full list incl. past)
    if roles:
        rows = []
        for r in roles:
            cite = page.row_cite("mechanism_org_role", r["Role ID"], "Organisations", f"{r['Organisation']} as {r['Role']}")
            period = " to ".join(x for x in [r["Valid From"] or "", r["Valid To"] or ""] if x)
            rows.append(f'<tr><td><a href="organisations.html#{esc(r["Organisation ID"])}">{esc(r["Organisation"])}</a>{cite}</td>'
                        f"<td>{esc(r['Role'])}</td><td>{esc(r['Platform'] or '')}</td><td>{esc(r['Sub-Market'] or '')}</td>"
                        f"<td>{esc(period)}</td><td class='small'>{esc(r['Notes'] or '')}</td></tr>")
        sections.append(("Organisations", '<table class="data"><tr><th>Organisation</th><th>Role</th><th>Platform</th>'
                         '<th>Sub-market</th><th>Period</th><th>Notes</th></tr>' + "".join(rows) + "</table>"))

    # Related markets
    rels = d.q("select * from v_mechanism_relationship where \"Mechanism ID\"=? order by Relationship", (mid,))
    if rels:
        items = []
        for r in rels:
            cite = page.row_cite("mechanism_relationship", r["Relationship ID"], "Related markets",
                                 f"{r['Relationship']} {r['Related Mechanism']}")
            when = " to ".join(x for x in [r["Valid From"] or "", r["Valid To"] or ""] if x)
            when = f" ({esc(when)})" if when else ""
            note = f' <span class="small">{esc(r["Notes"])}</span>' if r["Notes"] else ""
            items.append(f'<li>{esc(r["Relationship"])} <a href="{slug(r["Related Mechanism ID"])}.html">'
                         f'{esc(r["Related Mechanism"])}</a>{when}{cite}{note}</li>')
        sections.append(("Related markets", "<ul>" + "".join(items) + "</ul>"))

    # Timeline
    mils = d.q("select * from milestone where mechanism_id=? and coalesce(record_status,'')<>'deprecated' "
               "order by milestone_date", (mid,))
    if mils:
        items = []
        for ms in mils:
            sec = "History"
            typ, tdef = d.lk["lk_milestone_type"].get(ms["milestone_type"], (ms["milestone_type"], ""))
            date = ms["milestone_date"] or ""
            if ms["date_precision"] == "month":
                date = date[:7]
            elif ms["date_precision"] == "year":
                date = date[:4]
            badge = ""
            if ms["date_status"] and ms["date_status"] != "actual":
                slab, sdef = d.lk["lk_date_status"].get(ms["date_status"], (ms["date_status"], ""))
                badge = f' <span class="badge badge-{esc(ms["date_status"])}" title="{esc(sdef)}">{esc(slab)}</span>'
                if ms["date_status"] == "planned" and (ms["milestone_date"] or "9999") < TODAY:
                    page.flag(sec, f"<b>{esc(typ)} ({esc(date)})</b>: the planned date has passed and no "
                                   "source yet confirms it happened.")
            cite = page.row_cite("milestone", ms["milestone_id"], sec, typ)
            cite += page.cite("milestone", ms["milestone_id"], "date_status", sec, typ, None, need=False)
            items.append(f'<li><span class="date">{esc(date)}</span> <span class="coded" title="{esc(tdef)}">{esc(typ)}</span>'
                         f"{badge}{cite} <span class='small'>{esc(ms['notes'] or '')}</span></li>")
        sections.append(("History", '<ul class="timeline">' + "".join(items) + "</ul>"))

    # Review queue
    for line in d.review.get(mid, []):
        page.flag("Pending review", re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(line)))

    if m["record_status"] == "draft":
        page.flag("Overview", "This market's main record is still a <b>draft</b>: core fields have not been checked against a primary source.")

    comp = compare_section(d, mid, prefix="")
    if comp:
        sections.append(("Compared with similar markets", comp))
    order = ["Technical requirements", "How it is traded and paid", "Delivery windows", "Order types", "Scheme design",
             "How the charge works", "Contract specification", "Who can take part",
             "Products, rounds and sub-markets", "Prices, rates and limits", "Compared with similar markets",
             "History", "Related markets", "Organisations"]
    sections.sort(key=lambda x: order.index(x[0]) if x[0] in order else 99)

    page.finish()
    # Points of uncertainty box; decisions awaiting review go in a collapsible list of their own
    real = [(sec, msg) for sec, msg in page.uncertain if sec != "Pending review"]
    review = []
    for sec, msg in page.uncertain:
        if sec == "Pending review" and msg not in review:
            review.append(msg)
    unc = ""
    if real or review:
        grouped = OrderedDict()
        for sec, msg in real:
            grouped.setdefault(sec, [])
            if msg not in grouped[sec]:
                grouped[sec].append(msg)
        unc = '<div class="uncertainty" id="uncertainty"><h2>Points of uncertainty</h2>'
        if grouped:
            unc += "<p>What the sources read so far do not settle.</p>"
            for sec in sorted(grouped):
                unc += f"<h3>{esc(sec)}</h3><ul>" + "".join(f"<li>{x}</li>" for x in grouped[sec]) + "</ul>"
        else:
            unc += "<p>No open questions from the sources read so far.</p>"
        if review:
            unc += (f'<details class="review"><summary>Decisions awaiting human review ({len(review)})</summary>'
                    "<p class='small'>Judgement calls made while building the database, applied but not yet "
                    "confirmed by a reviewer.</p><ul>" + "".join(f"<li>{x}</li>" for x in review) + "</ul></details>")
        unc += "</div>"

    # References
    refs = []
    for (sid, loc), n in page.refs.items():
        s = d.sources.get(sid, {})
        pub = d.orgs.get(s.get("publisher") or "", {}).get("name", s.get("publisher") or "")
        title = esc(s.get("title") or sid)
        if s.get("url"):
            title = f'<a href="{esc(s["url"])}" rel="nofollow noopener">{title}</a>'
        bits = [title, esc(pub), esc(s.get("version_or_date") or "")]
        bits = [b for b in bits if b]
        loc_html = f", {esc(loc)}" if loc else ""
        acc = f" Accessed {esc(s['accessed_date'])}." if s.get("accessed_date") else ""
        refs.append(f'<li id="ref-{n}">{". ".join(bits)}{loc_html}.{acc} '
                    f'<a class="small" href="sources.html#{esc(sid)}">{esc(sid)}</a></li>')
    refs_html = '<ol class="references">' + "".join(refs) + "</ol>" if refs else "<p>No sources cited.</p>"

    toc = "".join(f'<li><a href="#{anchor(t)}">{esc(t)}</a></li>' for t, _ in sections)
    if unc:
        toc = '<li><a href="#uncertainty">Points of uncertainty</a></li>' + toc
    toc += '<li><a href="#references">References</a></li>'

    n_unc = len({msg for _, msg in real})
    bits = []
    if n_unc:
        bits.append(f'<a href="#uncertainty">{n_unc} point{"s" if n_unc != 1 else ""} of uncertainty</a>')
    if review:
        bits.append(f'<a href="#uncertainty">{len(review)} decision{"s" if len(review) != 1 else ""} awaiting review</a>')
    banner = f'<div class="banner">This page has {" and ".join(bits)}.</div>' if bits else ""
    body = (f'<h1>{esc(m["name"])}{" (" + esc(m["acronym"]) + ")" if m["acronym"] else ""}</h1>'
            f'<div class="sub">{esc(mid)} · from the GB Power Markets database</div>{banner}'
            f"{infobox}{lead}"
            f'<div class="toc"><b>Contents</b><ol>{toc}</ol></div>{unc}'
            + "".join(f'<h2 id="{anchor(t)}">{esc(t)}</h2>{h}' for t, h in sections)
            + f'<h2 id="references">References</h2>{refs_html}')
    stats = {"refs": len(page.refs), "uncertain": n_unc, "review": len(review)}
    return body, stats, page.uncertain


def anchor(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


COMPARE_FIELDS = [
    ("technical", "max_time_to_full_delivery_s", "Time to full delivery (s)"),
    ("technical", "delivery_duration_minutes", "Delivery duration (min)"),
    ("technical", "min_capacity_mw", "Minimum size (MW)"),
    ("technical", "aggregation_level", "Aggregation"),
    ("technical", "dispatch_method", "Dispatch"),
    ("market_info", "market_structure", "Market structure"),
    ("market_info", "auction_type", "Auction"),
    ("market_info", "pricing_rule", "Pricing"),
    ("market_info", "@gate", "Gate closure"),
    ("market_info", "availability_payment", "Paid for availability"),
    ("market_info", "utilisation_payment", "Paid for utilisation"),
    ("scheme_info", "allocation_method", "Allocation"),
    ("scheme_info", "max_agreement_length", "Longest agreement"),
    ("charge_info", "charging_basis", "Charging basis"),
    ("charge_info", "locational", "Locational"),
    ("instrument_info", "settlement_type", "Settlement"),
]


def compare_cell(d, table, mid, field):
    """(text, cited) for one comparison cell, or None when empty."""
    rows = d.q(f"select * from {table} where mechanism_id=?", (mid,))
    if not rows:
        return None
    r = rows[0]
    cites = {c["field_name"] for c in d.cites.get((table, mid), [])}
    if field == "@gate":
        if r.get("gate_closure_lead_minutes"):
            return f"{r['gate_closure_lead_minutes']} min before delivery", "gate_closure_lead_minutes" in cites
        if r.get("gate_closure_time"):
            off = r.get("gate_closure_offset_days")
            day = f"D{int(off):+d} " if off not in (None, "", 0) else ("D " if off == 0 else "")
            return f"{day}{r['gate_closure_time']}", "gate_closure_time" in cites
        return None
    v = r.get(field)
    if v in (None, ""):
        return None
    lab, _ = d.label(table, field, v)
    if isinstance(lab, float):
        lab = fmt_num(lab)
    if isinstance(lab, str) and re.fullmatch(r"P[0-9YMWDTHS]+", lab):
        lab = iso_duration(lab)
    return str(lab), field in cites


def compare_table(d, mids, highlight=None, prefix=""):
    data = {m: {f: compare_cell(d, t, m, f) for t, f, _ in COMPARE_FIELDS} for m in mids}
    cols = [(t, f, lab) for t, f, lab in COMPARE_FIELDS if sum(1 for m in mids if data[m][f]) >= 2]
    if not cols:
        return ""
    def cell(m, f):
        c = data[m][f]
        if not c:
            return "<td></td>"
        if c[1]:
            return f"<td>{esc(c[0])}</td>"
        return f'<td class="unsourced" title="No source cited yet">{esc(c[0])}&#x2020;</td>'

    def name_link(m):
        mm = d.mechs[m]
        acr = f' <span class="small">({esc(mm["acronym"])})</span>' if mm["acronym"] else ""
        return f'<a href="{prefix}{slug(m)}.html">{esc(mm["name"])}</a>{acr}'

    note = ('<p class="small">&#x2020; No source cited yet for this value. Sourced values are cited on each '
            "market's page.</p>")
    if len(mids) <= 6:   # transposed: features down the side, markets across
        head = "<tr><th></th>" + "".join(
            f'<th{" class=hl" if m == highlight else ""}>{name_link(m)}</th>' for m in mids) + "</tr>"
        body = "".join(f"<tr><th>{esc(lab)}</th>" + "".join(cell(m, f) for m in mids) + "</tr>"
                       for _, f, lab in cols)
        return '<div class="scroll"><table class="data compare tr">' + head + body + "</table></div>" + note
    head = "<tr><th>Market</th>" + "".join(f"<th>{esc(lab)}</th>" for _, _, lab in cols) + "</tr>"
    rows = []
    for m in mids:
        cls = ' class="hl"' if m == highlight else ""
        rows.append(f'<tr{cls}><td class="mname">{name_link(m)}</td>' + "".join(cell(m, f) for _, f, _ in cols) + "</tr>")
    return '<div class="scroll"><table class="data compare">' + head + "".join(rows) + "</table></div>" + note


def category_members(d, cat):
    return [m for m, r in d.mechs.items() if r["record_status"] != "deprecated" and r["category"] == cat]


def compare_section(d, mid, prefix=""):
    m = d.mechs[mid]
    peers = category_members(d, m["category"])
    intro = "others in the same category"
    if m.get("standard_variant"):
        same = [p for p in peers if d.mechs[p].get("standard_variant") == m["standard_variant"]]
        if len(same) >= 2:
            peers = same
            intro = "the same standard product from other network operators"
    if len(peers) > 14:
        peers = [p for p in peers if d.mechs[p]["mechanism_class"] == m["mechanism_class"]]
    if len(peers) > 14:
        peers = sorted(peers, key=lambda p: abs(int(p[4:]) - int(mid[4:])))[:14]
        peers.sort()
    if len(peers) < 2:
        return ""
    t = compare_table(d, peers, highlight=mid, prefix=prefix)
    if not t:
        return ""
    cat = d.lk["lk_category"].get(m["category"], (m["category"], ""))[0]
    return (f'<p>Key features of this market beside {intro} ({esc(cat)}). '
            f'<a href="../compare-{esc(m["category"])}.html">All {esc(cat).lower()} markets compared</a>.</p>' + t)


def compare_page(d, cat):
    lab, defn = d.lk["lk_category"].get(cat, (cat, ""))
    mids = sorted(category_members(d, cat), key=lambda m: natural_key(d.mechs[m]["name"]))
    t = compare_table(d, mids, prefix="markets/")
    return (f"<h1>{esc(lab)}: markets compared</h1><p class='lead'>{esc(defn)}</p>"
            + (t or "<p>Not enough recorded detail to compare these markets yet.</p>"))


def stub_page(d, mid):
    m = d.mechs[mid]
    target = m["merged_into_mechanism_id"]
    tgt = (f'It was merged into <a href="{slug(target)}.html">{esc(d.mech_name(target))}</a>.'
           if target else "It is no longer kept as a separate market.")
    return (f"<h1>{esc(m['name'])}</h1><div class='sub'>{esc(mid)} · retired entry</div>"
            f"<p>This entry was retired from the database. {tgt}</p>"
            + (f"<p class='note'>{esc(m['notes'])}</p>" if m["notes"] else ""))


# --------------------------------------------------------------------------
# Other pages
# --------------------------------------------------------------------------
def index_page(d, stats):
    cats = d.lk["lk_category"]
    groups = OrderedDict((c, []) for c in cats)
    groups[None] = []
    for mid, m in d.mechs.items():
        if m["record_status"] == "deprecated":
            continue
        groups.setdefault(m["category"], []).append(m)
    total = sum(len(v) for v in groups.values())
    out = [f"<h1>GB Power Markets</h1><p class='lead'>An open, sourced reference to the {total} markets, "
           "mechanisms, charges and schemes through which electricity is bought, sold, balanced and paid for "
           "in Great Britain. Every value links to the source it came from; what the sources do not settle "
           "is marked on each page.</p>",
           '<input id="filter" type="search" placeholder="Filter markets…" oninput="filterRows(this.value)">']
    for cat, ms in groups.items():
        if not ms:
            continue
        lab, defn = cats.get(cat, ("Uncategorised", "")) if cat else ("Uncategorised", "")
        rows = []
        for m in sorted(ms, key=lambda x: x["name"]):
            st = stats.get(m["mechanism_id"], {})
            slab = d.lk["lk_status"].get(m["status"], (m["status"] or "", ""))[0]
            clab = d.lk["lk_mechanism_class"].get(m["mechanism_class"], (m["mechanism_class"], ""))[0]
            u = st.get("uncertain", 0)
            rows.append(f'<tr class="mrow"><td><a href="markets/{slug(m["mechanism_id"])}.html">{esc(m["name"])}</a></td>'
                        f"<td>{esc(m['acronym'] or '')}</td><td>{esc(clab)}</td>"
                        f'<td><span class="status status-{esc(m["status"])}">{esc(slab)}</span></td>'
                        f"<td class='num'>{st.get('refs', 0)}</td>"
                        f"<td class='num'>{'<span class=warn>' + str(u) + '</span>' if u else '0'}</td></tr>")
        cmp_link = (f' <a class="small" href="compare-{esc(cat)}.html">compare</a>' if cat and len(ms) > 1 else "")
        out.append(f'<h2 title="{esc(defn)}">{esc(lab)}{cmp_link}</h2><table class="data index"><tr><th>Market</th><th>Acronym</th>'
                   "<th>Class</th><th>Status</th><th>Sources</th><th>Uncertain</th></tr>" + "".join(rows) + "</table>")
    out.append("""<script>
function filterRows(q){q=q.toLowerCase();document.querySelectorAll('tr.mrow').forEach(function(r){
r.style.display=r.textContent.toLowerCase().indexOf(q)>=0?'':'none';});}
</script>""")
    return "".join(out)


def sources_page(d):
    used = defaultdict(set)
    rec_mech = {(r["table_name"], r["record_key"]): r["mechanism_id"] for r in d.q("select * from vh_record_mechanism")}
    for (table, key), cs in d.cites.items():
        mid = key if key in d.mechs else rec_mech.get((table, key))
        for c in cs:
            if mid:
                used[c["source_id"]].add(mid)
    items = []
    for sid, s in sorted(d.sources.items()):
        pub = d.orgs.get(s.get("publisher") or "", {}).get("name", s.get("publisher") or "")
        title = esc(s["title"])
        if s.get("url"):
            title = f'<a href="{esc(s["url"])}" rel="nofollow noopener">{title}</a>'
        ms = ", ".join(f'<a href="markets/{slug(m)}.html">{esc(d.mechs[m]["acronym"] or d.mechs[m]["name"])}</a>'
                       for m in sorted(used.get(sid, [])) if m in d.mechs)
        typ = d.lk["lk_source_type"].get(s["source_type"], (s["source_type"] or "", ""))[0]
        items.append(f'<tr id="{esc(sid)}"><td>{esc(sid)}</td><td>{title}<div class="small">{esc(pub)} '
                     f'{esc(s.get("version_or_date") or "")}</div></td><td>{esc(typ)}</td>'
                     f"<td>{esc(s.get('accessed_date') or '')}</td><td class='small'>{ms}</td></tr>")
    return ("<h1>Sources</h1><p>Every document or page the database cites. "
            "Primary sources are published by the market operator, regulator, government or code body.</p>"
            '<table class="data"><tr><th>ID</th><th>Source</th><th>Type</th><th>Accessed</th><th>Cited for</th></tr>'
            + "".join(items) + "</table>")


def orgs_page(d):
    roles = defaultdict(list)
    for r in d.q("select * from v_mechanism_role"):
        roles[r["Organisation ID"]].append(r)
    items = []
    for oid, o in sorted(d.orgs.items(), key=lambda x: x[1]["name"]):
        typ = d.lk["lk_org_type"].get(o["org_type"], (o["org_type"] or "", ""))[0]
        url = f' · <a href="{esc(o["url"])}" rel="nofollow noopener">website</a>' if o.get("url") else ""
        rs = "".join(f'<li>{esc(r["Role"])}: <a href="markets/{slug(r["ID"])}.html">{esc(r["Market Name"])}</a></li>'
                     for r in sorted(roles.get(oid, []), key=lambda r: (r["Role"], r["Market Name"])))
        items.append(f'<div class="org" id="{esc(oid)}"><h3>{esc(o["name"])}'
                     f'{" (" + esc(o["short_name"]) + ")" if o.get("short_name") else ""}</h3>'
                     f'<div class="small">{esc(typ)}{url}</div>'
                     + (f"<p>{esc(o['notes'])}</p>" if o.get("notes") else "")
                     + (f"<ul>{rs}</ul>" if rs else "") + "</div>")
    return "<h1>Organisations</h1>" + "".join(items)


def uncertainty_page(d, all_unc):
    out = ["<h1>Points of uncertainty</h1><p>Everything the database does not yet settle, by market. "
           "Each item links to the market page, where the citation explains the issue.</p>"]
    counts = defaultdict(int)
    all_unc = OrderedDict((m, [(s_, x) for s_, x in v if s_ != "Pending review"]) for m, v in all_unc.items())
    out.append('<p>Decisions taken while building the database that await human review are listed on the '
               '<a href="review.html">review page</a>.</p>')
    for mid, items in all_unc.items():
        for sec, msg in items:
            counts[sec] += 1
    out.append("<p>" + " · ".join(f"{esc(k)}: {v}" for k, v in sorted(counts.items())) + "</p>")
    for mid, items in all_unc.items():
        if not items:
            continue
        seen = []
        for sec, msg in items:
            if (sec, msg) not in seen:
                seen.append((sec, msg))
        out.append(f'<h2><a href="markets/{slug(mid)}.html#uncertainty">{esc(d.mech_name(mid))}</a></h2><ul>'
                   + "".join(f"<li><i>{esc(s)}</i>: {m}</li>" for s, m in seen) + "</ul>")
    return "".join(out).replace('href="#ref-', 'href="#ref-')


def review_page(d, all_unc):
    out = ["<h1>Decisions awaiting review</h1><p>Judgement calls made while building the database without a "
           "human reviewer: values chosen between readings of a source, structure added, gaps left open. Each is "
           "applied and can be reversed. The full list with backups is in <code>research/review_queue.md</code>.</p>"]
    n = 0
    for mid, items in all_unc.items():
        rev = []
        for sec, msg in items:
            if sec == "Pending review" and msg not in rev:
                rev.append(msg)
        if rev:
            n += len(rev)
            out.append(f'<h2><a href="markets/{slug(mid)}.html#uncertainty">{esc(d.mech_name(mid))}</a></h2><ul>'
                       + "".join(f"<li>{m}</li>" for m in rev) + "</ul>")
    out.insert(1, f"<p>{n} decision entries across markets (one decision can affect several markets).</p>")
    if d.review_general:
        gen = ['<h2 id="general">Decisions not tied to one market</h2><p>Licensing, publication and '
               'structure decisions that apply to the whole database.</p>']
        last = None
        for sec, msg in d.review_general:
            if sec != last:
                gen.append(("</ul>" if last is not None else "") + f"<h3>{esc(sec)}</h3><ul>")
                last = sec
            gen.append("<li>" + re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(msg)) + "</li>")
        gen.append("</ul>")
        out[2:2] = gen
    return "".join(out)


def about_page(d):
    bi = d.build_info
    return f"""<h1>About</h1>
<p>This site is generated from the GB Power Markets database, an open dataset of the markets, mechanisms,
charges and schemes of the Great Britain power system. The database is the source; these pages are a
readable view of it.</p>
<h2>How to read a page</h2>
<ul>
<li><sup class="ref"><a>[1]</a></sup> A citation: the numbered source in the References list states this value.
Hover for the page or section and a note.</li>
<li><sup class="ref ref-medium"><a>[1]</a></sup> Supported at medium confidence (the source implies it, or is secondary).</li>
<li><sup class="ref ref-low"><a>[1]</a></sup> Supported at low confidence; listed under Points of uncertainty.</li>
<li><sup class="ref ref-context"><a>[1]</a></sup> Context: the source is relevant but does not state the value itself.</li>
<li><sup class="ref ref-contra"><a>[1&#x2009;&#x26A0;]</a></sup> A source contradicts the stored value; listed under Points of uncertainty.</li>
<li><sup class="cn">[citation needed]</sup> No source is cited yet.</li>
<li><span class="unknown">Unknown</span> Researched, but no source states it. Values are never guessed.</li>
<li><span class="badge badge-draft">Draft</span> <span class="badge badge-forecast">Forecast</span>
<span class="badge badge-planned">Planned</span> The value or date is not yet final.</li>
</ul>
<p>Class, category, jurisdiction, commodity and the DSO standard variant are the database's own classification,
so they are shown without a citation unless one exists. "Status checked" is the date the status was last read
from the source cited for the status.</p>
<p>"Pending review" items are decisions the research process took that a human reviewer has not yet confirmed.</p>
<h2>Build</h2>
<table class="facts"><tr><th>Built</th><td>{esc(bi.get('built_at_utc'))}</td></tr>
<tr><th>Database commit</th><td>{esc((bi.get('git_commit') or '')[:10])}</td></tr>
<tr><th>Markets</th><td>{esc(bi.get('rows.mechanism'))}</td></tr>
<tr><th>Sources</th><td>{esc(bi.get('rows.sources'))}</td></tr>
<tr><th>Citations</th><td>{esc(bi.get('rows.citations'))}</td></tr></table>
"""


CSS = """
body{font-family:Georgia,'Times New Roman',serif;color:#202122;margin:0;background:#f6f6f6}
header{background:#fff;border-bottom:1px solid #a2a9b1;padding:.6em 1.5em;font-family:system-ui,sans-serif}
header a{margin-right:1.2em;color:#0645ad;text-decoration:none}
header .brand{font-weight:bold;color:#202122}
main{background:#fff;max-width:1100px;margin:1em auto;padding:1em 2em 3em;border:1px solid #a2a9b1}
h1{font-weight:normal;border-bottom:1px solid #a2a9b1;margin-bottom:.1em}
h2{font-weight:normal;border-bottom:1px solid #c8ccd1;margin-top:1.6em}
h3{font-family:system-ui,sans-serif;font-size:1em}
a{color:#0645ad}
.sub{color:#54595d;font-size:.9em;margin-bottom:1em}
.lead{font-size:1.05em;line-height:1.6}
.missing{color:#72777d;font-style:italic}
.note{background:#f8f9fa;border-left:3px solid #c8ccd1;padding:.4em .8em;font-size:.95em}
.infobox{float:right;clear:right;width:300px;margin:0 0 1em 1.5em;border:1px solid #a2a9b1;background:#f8f9fa;
 font-family:system-ui,sans-serif;font-size:.85em;border-collapse:collapse}
.infobox caption{font-weight:bold;font-size:1.15em;padding:.4em}
.infobox th{text-align:left;vertical-align:top;padding:.3em .5em;width:40%}
.infobox td{padding:.3em .5em;vertical-align:top}
.toc{display:inline-block;border:1px solid #a2a9b1;background:#f8f9fa;padding:.5em 1.2em;font-family:system-ui,sans-serif;font-size:.9em}
.toc ol{margin:.3em 0;padding-left:1.4em}
table.facts{border-collapse:collapse;font-family:system-ui,sans-serif;font-size:.9em;margin:.5em 0}
table.facts th{text-align:left;font-weight:600;padding:.25em 1em .25em 0;vertical-align:top;color:#333;cursor:help}
table.facts td{padding:.25em 0}
table.data{border-collapse:collapse;font-family:system-ui,sans-serif;font-size:.85em;width:100%;margin:.5em 0}
table.data th{background:#eaecf0;text-align:left;padding:.35em .5em;border:1px solid #a2a9b1}
table.data td{padding:.35em .5em;border:1px solid #c8ccd1;vertical-align:top}
td.num{white-space:nowrap}
.small{font-size:.85em;color:#54595d}
sup.ref a{text-decoration:none;font-size:.8em}
sup.ref-medium a{color:#3366cc;opacity:.85}
sup.ref-low a{color:#ac6600}
sup.ref-context a{color:#72777d}
sup.ref-contra a{color:#d33;font-weight:bold}
sup.cn{color:#d33;font-style:italic;font-size:.75em}
.coded{border-bottom:1px dotted #a2a9b1;cursor:help}
.unknown{color:#ac6600;font-style:italic}
.na{color:#72777d;font-style:italic}
.badge{font-family:system-ui,sans-serif;font-size:.72em;padding:.05em .45em;border-radius:3px;background:#eaecf0;color:#333;white-space:nowrap}
.badge-draft,.badge-proposed{background:#fef6e7;color:#ac6600;border:1px solid #fc3}
.badge-forecast,.badge-planned{background:#eaf3ff;color:#36c;border:1px solid #a6c8ff}
.uncertainty{border:1px solid #fc3;background:#fef6e7;padding:.2em 1.2em .8em;margin:1em 0;clear:none}
.uncertainty h2{border:none;margin-top:.4em;font-size:1.2em}
.uncertainty h3{margin-bottom:.2em}
.uncertainty li{font-size:.92em;margin:.2em 0}
details.review{margin-top:.8em;font-family:system-ui,sans-serif;font-size:.9em}
details.review summary{cursor:pointer;font-weight:600}
.banner{font-family:system-ui,sans-serif;font-size:.9em;background:#fef6e7;border:1px solid #fc3;padding:.3em .8em;margin-bottom:1em;display:inline-block}
.references{font-size:.88em;line-height:1.5}
.references li:target{background:#eaf3ff}
ul.timeline{list-style:none;padding-left:0}
ul.timeline li{margin:.35em 0}
.date{font-family:system-ui,sans-serif;font-weight:600;display:inline-block;min-width:6.5em}
.status{font-family:system-ui,sans-serif;font-size:.85em}
.status-live{color:#14866d}.status-closed,.status-shelved{color:#72777d}.status-planned{color:#36c}
.warn{color:#ac6600;font-weight:bold}
#filter{font-size:1em;padding:.4em .6em;width:100%;max-width:400px;margin:1em 0}
.org{border-bottom:1px solid #eaecf0;padding-bottom:.5em}
code{font-size:.9em;background:#f0f0f0;padding:0 .2em}
.scroll{overflow-x:auto}
table.compare td,table.compare th{white-space:nowrap}
table.compare tr.hl td,table.compare th.hl{background:#dbe9ff}
table.compare td.mname,table.compare.tr th{white-space:normal;min-width:11em}
table.compare.tr th:first-child{background:#eaecf0}
td.unsourced{color:#72777d;font-style:italic}
.nw{white-space:nowrap}
details.group{margin:.4em 0;border:1px solid #c8ccd1;background:#f8f9fa}
details.group>summary{cursor:pointer;padding:.35em .6em;font-weight:bold;font-family:system-ui,sans-serif}
details.group[open]>summary{border-bottom:1px solid #c8ccd1}
details.group table.data{margin:0;width:100%}
footer{text-align:center;font-family:system-ui,sans-serif;font-size:.8em;color:#72777d;margin:1em}
@media (max-width:800px){.infobox{float:none;width:100%;margin:0 0 1em}main{padding:1em}}
"""


def wrap(title, body, depth=0):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · GB Power Markets</title>
<link rel="stylesheet" href="{up}style.css"></head><body>
<header><a class="brand" href="{up}index.html">GB Power Markets</a>
<a href="{up}index.html">Markets</a><a href="{up}uncertainty.html">Uncertainty</a><a href="{up}review.html">Review</a>
<a href="{up}sources.html">Sources</a><a href="{up}organisations.html">Organisations</a>
<a href="{up}about.html">About</a></header>
<main>{body}</main>
<footer>Generated from the GB Power Markets database on {TODAY}. Values are as stated by the cited sources, summarised in our own words; each cited document remains under its publisher's terms. A licence for this dataset has not yet been chosen.</footer>
</body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(ROOT / "build" / "gb_power_markets.sqlite"))
    ap.add_argument("--out", default=str(ROOT / "build" / "site"))
    a = ap.parse_args()
    d = Data(a.db)
    out = Path(a.out)
    if out.exists():
        shutil.rmtree(out)
    (out / "markets").mkdir(parents=True)
    (out / "style.css").write_text(CSS, encoding="utf-8")

    stats, all_unc = {}, OrderedDict()
    for mid, m in d.mechs.items():
        if m["record_status"] == "deprecated":
            body = stub_page(d, mid)
        else:
            body, stats[mid], unc = market_page(d, mid)
            all_unc[mid] = unc
        (out / "markets" / f"{slug(mid)}.html").write_text(wrap(m["name"], body, 1), encoding="utf-8")

    # Market pages link to sibling market pages and to ../ pages.
    for p in (out / "markets").glob("*.html"):
        t = p.read_text(encoding="utf-8")
        t = t.replace('href="organisations.html', 'href="../organisations.html').replace(
            'href="sources.html', 'href="../sources.html')
        p.write_text(t, encoding="utf-8")

    for cat in d.lk["lk_category"]:
        if len(category_members(d, cat)) > 1:
            (out / f"compare-{cat}.html").write_text(
                wrap(d.lk["lk_category"][cat][0] + " compared", compare_page(d, cat)), encoding="utf-8")
    (out / "index.html").write_text(wrap("Markets", index_page(d, stats)), encoding="utf-8")
    (out / "sources.html").write_text(wrap("Sources", sources_page(d)), encoding="utf-8")
    (out / "organisations.html").write_text(wrap("Organisations", orgs_page(d)), encoding="utf-8")
    (out / "uncertainty.html").write_text(wrap("Points of uncertainty", uncertainty_page(d, all_unc)), encoding="utf-8")
    (out / "review.html").write_text(wrap("Decisions awaiting review", review_page(d, all_unc)), encoding="utf-8")
    (out / "about.html").write_text(wrap("About", about_page(d)), encoding="utf-8")
    n_unc = sum(s["uncertain"] for s in stats.values())
    n_rev = sum(s["review"] for s in stats.values())
    print(f"Built {out}: {len(stats)} market pages, {len(d.mechs) - len(stats)} retired stubs, "
          f"{n_unc} points of uncertainty, {n_rev} decisions awaiting review.")


if __name__ == "__main__":
    main()
