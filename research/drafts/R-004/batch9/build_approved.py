"""Build research/drafts/R-004/batch9/approved/ from the batch 9 drafts plus the
human's decisions (2026-12-14).

Q1: accept the 15 summaries; PAR-000130/131 (TNUoS revenue 2026/27) value_status
    final -> forecast, because SRC-0098 calls them forecast revenue.
Q2: keep PAR-000132..137 (2027/28 and 2028/29 levy rates and budgets, SRC-0112
    government response) as draft.
Q3: new LK_PARAMETER code rate_discount (cited to SRC-0109); PAR-000145 (92% CCA
    discount on CCL for electricity) moves from rate to rate_discount, and its
    qualifier becomes "climate change agreement, electricity".
Q4: accept MIL-000060 (CPS closure, April 2028, planned); MEC-0136 stays live.
Q5: no milestone type for the UK-EU ETS link; the 1 January 2028 target stays
    as a note in the MEC-0137 summary (new announcement with little detail).
Q6: source fixes go to backlog R-130, with (c) reworded to citing the Finance
    Bill on MIL-000060 once enacted (no status change).
"""
import csv
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "approved"
FILES = ["CITATIONS.csv", "DESCRIPTION.csv", "MILESTONE.csv",
         "PARAMETER_VALUES.csv", "SOURCES.csv"]


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(path, fields, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader()
        w.writerows(rows)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for name in FILES:
        fields, rows = read(HERE / name)

        if name == "PARAMETER_VALUES.csv":
            # Q1
            for r in rows:
                if r["parameter_value_id"] in ("PAR-000130", "PAR-000131"):
                    assert r["value_status"] == "final"
                    r["value_status"] = "forecast"
            # Q3
            for r in rows:
                if r["parameter_value_id"] == "PAR-000145":
                    assert r["parameter"] == "rate"
                    r["parameter"] = "rate_discount"
                    r["qualifier"] = "climate change agreement, electricity"

        write(OUT / name, fields, rows)
    # Q3: new lookup code
    write(OUT / "LK_PARAMETER.csv", ["code", "label", "definition", "source_id"], [{
        "code": "rate_discount",
        "label": "Rate discount",
        "definition": "Percentage reduction to a published rate for qualifying "
                      "users. Qualify by scheme or customer group.",
        "source_id": "SRC-0109",
    }])
    print("approved/ built")


if __name__ == "__main__":
    main()
