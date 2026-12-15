"""Build research/drafts/R-076/approved/ from the R-076 drafts plus the human's
decisions (2026-12-14).

Q1: MEC-0019 (LCM) stays live; MIL-000007 stays planned; both status citations
    kept (CIT-002057 supports, CIT-002058 contradicts). The optional
    MECHANISM_lcm_closed_edits.csv is not used. Re-check under R-132.

From Q2 on, decided by the main session without the human (autonomous build
mode, 2026-12-15); each is listed in research/review_queue.md:
Q2: apply the five direction cells (MEC-0019/0020 down; 0026/0027/0028 both).
Q3: renames: MEC-0020 Demand for Constraints (DfC); MEC-0024 Restoration
    Services (acronym blank); MEC-0026 Balancing Mechanism (BM).
Q4: LCM utilisation unit gbp_per_mwh.
Q5: apply optional/DESCRIPTION_edits.csv (MEC-0022 refresh) and CIT-002215.
Q6: MEC-0025 keeps so_ancillary_service / closed.
Q7: apply optional/MILESTONE_edits.csv (deprecate duplicate MIL-000026).
Q8: DFS category stays energy.
Q9: (a) apply the new lookup codes; (b) relative gate closure stays in the BM
    note until structure item R-131.
Q10: DFS bmu no with the Supplier Base BM Unit condition; supplier yes.
"""
import csv
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "approved"
OPT = HERE / "optional"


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
    tables = {}
    for p in sorted(HERE.glob("*.csv")):
        tables[p.name] = read(p)

    # Q5 and Q7: merge optional files
    for name in ("DESCRIPTION_edits.csv", "MILESTONE_edits.csv"):
        tables[name] = read(OPT / name)
    f, extra = read(OPT / "CITATIONS.csv")
    tables["CITATIONS.csv"][1].extend(extra)

    for name, (fields, rows) in tables.items():
        write(OUT / name, fields, rows)
    print("approved/ built:", ", ".join(sorted(tables)))


if __name__ == "__main__":
    main()
