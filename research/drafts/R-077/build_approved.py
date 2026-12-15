"""Build research/drafts/R-077/approved/: main drafts plus optional/TECHNICAL_edits.csv
(Q4: blank pre_fault/post_fault on the ten exchange rows). All other questions follow the
agent's recommendations (autonomous build mode, 2026-12-15; see research/review_queue.md).
"""
import csv
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "approved"


def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(p, fields, rows):
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader()
        w.writerows(rows)


if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for p in sorted(HERE.glob("*.csv")):
    fields, rows = read(p)
    if p.name == "TECHNICAL_edits.csv":
        rows += read(HERE / "optional" / "TECHNICAL_edits.csv")[1]
    write(OUT / p.name, fields, rows)
print("approved/ built")
