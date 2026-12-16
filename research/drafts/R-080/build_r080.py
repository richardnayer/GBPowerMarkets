"""Builds the R-080 drafts in research/drafts/R-080/approved/."""
import csv, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "approved")
ROOT = os.path.abspath(os.path.join(OUT, "..", "..", "..", ".."))
def hdr(t):
    return next(csv.reader(open(f"{ROOT}/CSV/{t}.csv", encoding="utf-8-sig")))
def write(t, rows):
    h = hdr(t)
    with open(f"{OUT}/{t}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, h, lineterminator="\r\n"); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, "") for k in h})
TODAY = "2026-12-16"
cits = []; cn = [10000]
def cit(table, key, field, src, loc, sup, conf, note):
    cits.append(dict(citation_id=f"CIT-{cn[0]:06d}", table_name=table, record_key=key, field_name=field,
                     source_id=src, locator=loc, support=sup, confidence=conf, quote_or_note=note)); cn[0] += 1

# ---- sources
SRC_TERMS = "NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site content; copies for own use only. Facts and links only; definitions are paraphrased."
sources = [
 dict(source_id="SRC-1100", title="August 2026 Monthly Balancing Cost Report (NESO)", publisher="ORG-0001",
      url="https://www.neso.energy/august-2026-monthly-balancing-cost-report", source_type="primary", doc_type="other",
      version_or_date="2026-08 (PDF created 2 October 2026)", accessed_date=TODAY,
      notes="Response Costs/Volumes section: average clearing prices for DM, DC and DR in August 2026. The report prints the unit as GBP/MWh although response is priced in GBP/MW/h (see proposal question 2).", reuse_terms=SRC_TERMS),
 dict(source_id="SRC-1101", title="September 2026 Monthly Balancing Cost Report (NESO)", publisher="ORG-0001",
      url="https://www.neso.energy/september-2026-monthly-balancing-cost-report", source_type="primary", doc_type="other",
      version_or_date="2026-09 (September 2026 report)", accessed_date=TODAY,
      notes="Response Costs/Volumes section: average clearing prices for DM, DC and DR in September 2026, same unit wording as the August report.", reuse_terms=SRC_TERMS),
]
for s in sources:
    cit("sources", s["source_id"], "reuse_terms", s["source_id"], "NESO website terms", "context", "medium", "Site terms reserve the rights; facts and links only.")

# ---- sub-markets
EFA_BASIS = "Daily EAC auction: orders open 08:00 on D-15 and close 14:00 the day before the service day; results 16:00 (Response Procurement Rules, definitions). "
subs = []; sn = [800]
def sub(mec, name, length, src, rloc, notes, status="live", freq="daily", extra=None):
    sid = f"SUB-{sn[0]:06d}"; sn[0] += 1
    subs.append(dict(sub_market_id=sid, mechanism_id=mec, sub_market_type="auction_window", name=name,
        min_contract_length=length, max_contract_length=length, procurement_frequency=freq, status=status,
        status_as_of=TODAY, notes=notes, record_status="proposed"))
    for fld in ("min_contract_length", "max_contract_length"):
        cit("sub_market", sid, fld, src, rloc, "supports", "high", f"Contract length is the window length, one contract per window; see locator.")
    cit("sub_market", sid, "procurement_frequency", src, extra or rloc, "supports", "high", "Auction held for each service day, so daily.")
    return sid
dyn = {"MEC-0001":"Dynamic Containment High","MEC-0002":"Dynamic Containment Low","MEC-0003":"Dynamic Moderation High","MEC-0004":"Dynamic Moderation Low","MEC-0005":"Dynamic Regulation High","MEC-0006":"Dynamic Regulation Low"}
dyn_sub = {}
for m, n in dyn.items():
    dyn_sub[m] = sub(m, "Daily EAC auction, 4-hour EFA blocks", "PT4H", "SRC-0047",
        "Definitions (Response Window: each consecutive four-hour period from 23:00; Service Day) and para 12.4 (one contract per auction unit, Response Window and product)",
        EFA_BASIS + "Six contracts a day per product (one per EFA block). Procurement lead time not stored: it differs by block.",
        extra="Definitions (Auction Opening Time 08:00 D-15, Auction Closing Time 14:00 the day before the Service Day)")
sffr = sub("MEC-0009", "Daily Static FFR auction, 4-hour EFA blocks", "PT4H", "SRC-0050",
    "Para 12.3 (a separate Static FFR Contract for each EFA Block); definitions of Auction Opening Time (08:00 on the fourteenth EFA Day before)",
    "Standalone daily auction (not co-optimised with response or reserve): opens 08:00 on D-14, gate closure 11:00 on D-1, results by 17:00 on D-1 (Static FFR Guidance, auction overview, PDF p.20).",
    extra="Definitions (Auction Opening Time) and Guidance auction overview (daily auction, gate closure 11:00)")
res = {"MEC-0010":("Daily EAC auction, 30-minute QR windows","SRC-0048","Para 13.4 (a separate QR Contract for each Auction Unit, QR Window and product); definition of QR Window (each 30-minute period from 23:00)", ""),
       "MEC-0011":("Daily EAC auction, 30-minute QR windows","SRC-0048","Para 13.4 (a separate QR Contract for each Auction Unit, QR Window and product); definition of QR Window (each 30-minute period from 23:00)", ""),
       "MEC-0012":("Daily EAC auction, 30-minute SR windows","SRC-0291","Para 13.4 (a separate SR Contract for each Auction Unit and SR Window); definition of SR Window (each 30-minute period from 23:00)", " Under the Linking Notice of 24 February 2026 Positive SR bids can be tied across linked windows (06:00-10:30, 10:30-15:00, 15:00-21:00); each window is still contracted separately."),
       "MEC-0013":("Daily EAC auction, 30-minute SR windows","SRC-0291","Para 13.4 (a separate SR Contract for each Auction Unit and SR Window); definition of SR Window (each 30-minute period from 23:00)", ""),
       "MEC-0014":("Daily EAC auction, 30-minute BR service windows","SRC-0294","Para 12.4 (a separate BR Contract for each BR Unit and BR Service Window); BR Guidance v7 (SRC-0295): forty-eight 30-minute service windows", ""),
       "MEC-0015":("Daily EAC auction, 30-minute BR service windows","SRC-0294","Para 12.4 (a separate BR Contract for each BR Unit and BR Service Window); BR Guidance v7 (SRC-0295): forty-eight 30-minute service windows", "")}
res_sub = {}
for m,(n,s,loc,extra) in res.items():
    res_sub[m] = sub(m, n, "PT30M", s, loc,
        "Daily EAC auction: orders open 08:00 on D-15 and close 14:00 on the day before the service day; 48 contracts a day per product." + extra)
# BR: record the 48-window statement from the guidance as a second citation
for m in ("MEC-0014","MEC-0015"):
    sid = res_sub[m]
    cit("sub_market", sid, "min_contract_length", "SRC-0295", "Auction overview slide (PDF p.17): forty-eight 30-minute service windows for Positive and Negative BR", "supports", "high", "Confirms the 30-minute window length.")
stor = sub("MEC-0016", "Daily STOR day-ahead auction (one-day contracts)", "P1D", "SRC-0148",
    "STOR page: procured daily in a pay-as-clear auction for contracts lasting one day; auction closes 05:00 for delivery 05:00 to 05:00 the next day; last auction 30 March 2026",
    "Last auction 30 March 2026; replaced by Slow Reserve (NESO STOR page). Delivery day 05:00 to 05:00 is already in MARKET_INFO.", status="closed")

# ---- delivery windows (EFA blocks)
EFA = [("EFA 1","23:00","03:00",1),("EFA 2","03:00","07:00",0),("EFA 3","07:00","11:00",0),
       ("EFA 4","11:00","15:00",0),("EFA 5","15:00","19:00",0),("EFA 6","19:00","23:00",0)]
dws = []; dn = [400]
def dw(mec, sid, src, loc):
    for name, s, e, off in EFA:
        did = f"DWN-{dn[0]:06d}"; dn[0] += 1
        dws.append(dict(window_id=did, mechanism_id=mec, sub_market_id=sid, window_name=name, start_time=s, end_time=e,
            end_offset_days="1" if off else "0", source_id=src,
            notes="Each block is a four-hour period; blocks run consecutively from 23:00 (the Service Day is 23:00 to 23:00).", record_status="proposed"))
        conf = "high" if name == "EFA 1" else "medium"
        note = ("Guidance example gives EFA 1 as delivery start 23:00, end 03:00." if name=="EFA 1" else
                "Derived: consecutive four-hour blocks from 23:00; block numbering follows the guidance's EFA 1 example and its EFA 2, 4 and 5 references.")
        for fld in ("start_time","end_time"):
            cit("delivery_window", did, fld, src, loc, "supports", conf, note)
        if name == "EFA 1":
            cit("delivery_window", did, "start_time", "SRC-0281", "Provider Guidance v14, data-file example (EFA 1: 23:00 to 03:00)", "supports", "high", "Example row shows EFA 1 starting 23:00 and ending 03:00.")
for m in dyn: dw(m, dyn_sub[m], "SRC-0047", "Definitions: Response Window (each consecutive four-hour period commencing 23:00) and Service Day (24 hours from 23:00)")
dw("MEC-0009", sffr, "SRC-0255", "Auction overview : six four-hour service windows (EFA blocks), running 23:00 to 23:00")

# ---- parameter values
pars = []; pn = [1150]
SRC_RULE_LOC = "Response Costs/Volumes section, paragraph on average clearing prices"
data = [("2026-08-01","2026-08-31","SRC-1100", {"DM":"4.22","DC":"2.85","DR":"1.73"}, "August 2026"),
        ("2026-09-01","2026-09-30","SRC-1101", {"DM":"6.29","DC":"4.27","DR":"5.67"}, "September 2026")]
fam = {"DC":["MEC-0001","MEC-0002"],"DM":["MEC-0003","MEC-0004"],"DR":["MEC-0005","MEC-0006"]}
for vf, vt, src, vals, label in data:
    for k, v in vals.items():
        for m in fam[k]:
            pid = f"PAR-{pn[0]:06d}"; pn[0] += 1
            pars.append(dict(parameter_value_id=pid, mechanism_id=m, parameter="clearing_price",
                qualifier=f"monthly average of the dynamic service {k} (High and Low not split in the report), {label}",
                value=v, unit="gbp_per_mw_h", valid_from=vf, valid_to=vt, as_of_date=TODAY, value_status="final", source_id=src,
                notes="NESO prints the unit as GBP/MWh; stored as GBP/MW/h, the unit response is priced in (Response Procurement Rules para 7.2.5). Same figure appears on the High and Low rows because the report does not split them.",
                record_status="proposed"))
            cit("parameter_values", pid, "value", src, f"{SRC_RULE_LOC} ({label})", "supports", "medium", f"Report gives the {k} average clearing price for {label} as {v}; High/Low not separated and unit printed as GBP/MWh.")
            cit("parameter_values", pid, "unit", "SRC-0047", "Para 7.2.5: Bid Price in GBP/MW/h", "context", "medium", "Response products are priced per MW per hour.")

for t, rows in [("SOURCES", sources), ("SUB_MARKET", subs), ("DELIVERY_WINDOW", dws), ("PARAMETER_VALUES", pars), ("CITATIONS", cits)]:
    write(t, rows)
print(len(sources), len(subs), len(dws), len(pars), len(cits))
