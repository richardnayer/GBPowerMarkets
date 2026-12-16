"""Builds the R-085 / R-145 drafts in research/drafts/R-085/ (main) and optional/<option>/.
Run: python research/drafts/R-085/build_r085.py ; then python scripts/merge_options.py research/drafts/R-085
"""
import csv, os

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
TODAY = "2026-12-16"


def rd(t):
    return list(csv.DictReader(open(f"{ROOT}/CSV/{t}.csv", encoding="utf-8-sig")))


def hdr(t):
    return next(csv.reader(open(f"{ROOT}/CSV/{t}.csv", encoding="utf-8-sig")))


def write(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, header, lineterminator="\r\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in header})


cits = {"main": [], "ar1": [], "ar3_6": []}
cn = [10500]


def cit(table, key, field, src, loc, sup, conf, note, bucket="main"):
    cits[bucket].append(dict(citation_id=f"CIT-{cn[0]:06d}", table_name=table, record_key=key, field_name=field,
                             source_id=src, locator=loc, support=sup, confidence=conf, quote_or_note=note))
    cn[0] += 1


OGL = "GOV.UK footer says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown copyright)."
OGL_LEG = "legislation.gov.uk says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown and database right); https://www.legislation.gov.uk/help"
OGL_OFG = "Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright)."

# ---------------------------------------------------------------- sources
src = [
    ("SRC-1150", "Department of Energy & Climate Change (GOV.UK organisation page)", "ORG-0105",
     "https://www.gov.uk/government/organisations/department-of-energy-climate-change", "webpage", "",
     "GOV.UK organisation page for DECC: says it became part of BEIS in July 2016. The page's status is merged; no formation date given.", OGL),
    ("SRC-1151", "Department for Business, Energy & Industrial Strategy (GOV.UK organisation page)", "ORG-0106",
     "https://www.gov.uk/government/organisations/department-for-business-energy-and-industrial-strategy", "webpage", "",
     "GOV.UK organisation page for BEIS: says it existed until 2023, when it was split into DBT, DESNZ and DSIT (national security and investment went to the Cabinet Office).", OGL),
    ("SRC-1152", "Consumer-Funded Policies Report: actual and projected expenditure of BEIS' consumer funded energy policies (November 2016)", "ORG-0106",
     "https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/572509/Consumer_Funded_Policies_Report_-_Version_2_24-11-16.pdf",
     "webpage", "2016-11-24", "Footnote 1 states that DECC's responsibilities were transferred to the new BEIS on 14 July 2016. Used only for that date.", OGL),
    ("SRC-1153", "BEIS Annual Report and Accounts 2022-23", "ORG-0106",
     "https://assets.publishing.service.gov.uk/media/6532741b26b9b1000faf1ca7/CCS0123681176-001_PN6763756_BEIS_2022-23_Annual_Report_Web_Accessible.pdf",
     "webpage", "2023-10", "Section 'Closure of BEIS and the new departments': on 7 February 2023 the Prime Minister announced the creation of new departments, BEIS' policy responsibilities went to DESNZ, DSIT and DBT, and BEIS was placed in abeyance.", OGL),
    ("SRC-1154", "Companies House: National Grid Electricity Transmission plc (02366977) company overview", "ORG-0041",
     "https://find-and-update.company-information.service.gov.uk/company/02366977", "dataset", "", "Company status active, public limited company, incorporated 1 April 1989 (page read 2026-12-16).",
     "terms not checked in this run (R-019)."),
    ("SRC-1155", "Hinkley Point C: Contract for Difference (updated November 2022, redacted copy)", "ORG-0106",
     "https://assets.publishing.service.gov.uk/media/6385d8d6e90e07789ae12720/hinkley-point-c-contract-for-difference-november-2022.pdf", "webpage", "2022-11-29",
     "Parties: NNB Generation Company (HPC) Limited as Generator and LCCC as CfD Counterparty (cover). Part 1 definitions: 'CfD Settlement Activities' (calculation, invoicing and settlement of payments and collateral) are done by the CfD Counterparty or a CfD Settlement Services Provider it appoints. Page: https://www.gov.uk/government/publications/hinkley-point-c-documents", OGL),
    ("SRC-1156", "Sizewell C: Regulated Asset Base (RAB) (GOV.UK)", "ORG-0007",
     "https://www.gov.uk/government/publications/sizewell-c-regulated-asset-base-rab", "webpage", "2025-11-07",
     "Says the RAB structure is regulated by Ofgem and that revenues will be collected from electricity suppliers by LCCC, previously designated as the counterparty for revenue collection contracts under the nuclear RAB model. First published 22 July 2025, updated 7 November 2025.", OGL),
    ("SRC-1157", "CCUS Dispatchable Power Agreement (DPA) standard terms and conditions (November 2022)", "ORG-0106",
     "https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1119816/ccus-dpa-standard-terms-and-conditions-november-2022.pdf", "webpage", "2022-11",
     "Standard terms published by BEIS. Definitions: 'DPA Settlement Activities' (calculation, invoicing, recalculation and settlement of DPA payments) are done by the DPA Counterparty or a DPA Settlement Services Provider it appoints. The executed DPA is on the LCCC website (403 to automated fetch).", OGL),
    ("SRC-1158", "Guidance for managing the effects of surplus residual charges: Distribution Use of System Charges (Ofgem OFG1164, 14 November 2024)", "ORG-0008",
     "https://www.ofgem.gov.uk/sites/default/files/2024-11/Guidance_for_managing_the_effects_of_surplus_residual_charges_Distribution_Use_of_System_Charges.pdf", "decision", "2024-11-14",
     "Para 1.2: DUoS charges are levied by DNOs to recover their revenues and are calculated under the CDCM and EDCM set out in the DCUSA; para 1.3: DNOs publish annual charging statements under DCUSA clause 19.1A.", OGL_OFG),
    ("SRC-1159", "The Electricity Capacity (Supplier Payment etc.) Regulations 2014 (SI 2014/3354), regulation 6", "ORG-0042",
     "https://www.legislation.gov.uk/uksi/2014/3354/regulation/6", "statute", "",
     "Reg 6(1): an electricity supplier must pay a capacity market supplier charge to the Settlement Body for a delivery year; reg 6(3): monthly payments to the Settlement Body on account.", OGL_LEG),
]
S_HDR = hdr("SOURCES")
srows = []
for sid, title, pub, url, dt, ver, notes, terms in src:
    srows.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type="primary", doc_type=dt,
                      version_or_date=ver, accessed_date=TODAY, archive_url="", notes=notes, reuse_terms=terms))
    cit("sources", sid, "reuse_terms", sid, "site/footer terms", "context", "medium",
        "Reuse statement as shown on the publisher's site or document; facts and links only.")
write(f"{BASE}/SOURCES.csv", S_HDR, srows)

# ---------------------------------------------------------------- lookup
write(f"{BASE}/LK_ORG_TYPE.csv", hdr("LK_ORG_TYPE"), [dict(
    code="transmission_licensee", label="Transmission licensee",
    definition="A company that holds an Ofgem electricity transmission licence (owns or operates part of the GB transmission network).",
    source_id="SRC-0003")])
cit("lk_org_type", "transmission_licensee", "definition", "SRC-0003", "Licence type ELECTRICITY TRANSMISSION", "supports", "medium",
    "Ofgem list of electricity licensees has the licence type 'electricity transmission'; label and wording are this project's.")

# ---------------------------------------------------------------- organisations
O_HDR = hdr("ORGANISATIONS")
orgs = [
    dict(org_id="ORG-0105", name="Department of Energy and Climate Change", short_name="DECC", org_type="government_department",
         url="https://www.gov.uk/government/organisations/department-of-energy-climate-change",
         valid_to="2016-07-13", source_id="SRC-1150",
         notes="Former UK ministerial department. Its responsibilities were transferred to BEIS (ORG-0106) on 14 July 2016 (SRC-1152), so valid_to is the day before. Formation date not found in a primary source, so valid_from is blank. Kept so that sources published by DECC (CfD allocation round 1, early Capacity Market auction monitor reports) resolve.",
         record_status="proposed"),
    dict(org_id="ORG-0106", name="Department for Business, Energy and Industrial Strategy", short_name="BEIS", org_type="government_department",
         url="https://www.gov.uk/government/organisations/department-for-business-energy-and-industrial-strategy",
         valid_from="2016-07-14", valid_to="2023-02-06", predecessor_org_id="ORG-0105", source_id="SRC-1151",
         notes="Former UK ministerial department, formed on 14 July 2016 when DECC's responsibilities transferred to it (SRC-1152; it also took over the Department for Business, Innovation and Skills, which is not in this database). On 7 February 2023 its policy responsibilities were split between DESNZ (ORG-0007), DSIT and DBT and it was placed in abeyance (SRC-1153), so valid_to is the day before. The predecessor link follows the energy functions only: the successor DESNZ (ORG-0007) names this row as its predecessor.",
         record_status="proposed"),
    dict(org_id="ORG-0107", name="National Grid Electricity Transmission plc", short_name="NGET", org_type="transmission_licensee",
         valid_from="", registry_id="GB-COH-02366977", source_id="SRC-1154",
         notes="Holder of the electricity transmission licence for England and Wales (Ofgem list of licensees, SRC-0003; Companies House 02366977, SRC-1154). The AR2 allocation round notice of 13 March 2017 was given to this company and LCCC (SRC-0508). Not the same company as NESO / National Grid ESO (11014226, ORG-0001/ORG-0002). Current company: no valid_to.",
         record_status="proposed"),
]
write(f"{BASE}/ORGANISATIONS.csv", O_HDR, orgs)
for o in orgs:
    k = o["org_id"]
    cit("organisations", k, "name", o["source_id"], "page title / company name", "supports", "high", "Organisation named as in the source.")
    cit("organisations", k, "org_type", o["source_id"] if k != "ORG-0107" else "SRC-0003", "licence type" if k == "ORG-0107" else "organisation page",
        "supports", "high" if k == "ORG-0107" else "high",
        "Ofgem lists it under licence type ELECTRICITY TRANSMISSION." if k == "ORG-0107" else "UK ministerial department listed on GOV.UK.")
cit("organisations", "ORG-0105", "valid_to", "SRC-1152", "footnote 1", "supports", "medium",
    "Responsibilities of DECC transferred to BEIS on 14 July 2016; valid_to set to the day before, as for ORG-0002.")
cit("organisations", "ORG-0105", "valid_to", "SRC-1150", "page text", "context", "medium", "GOV.UK says DECC became part of BEIS in July 2016.")
cit("organisations", "ORG-0105", "url", "SRC-1150", "page", "supports", "high", "Organisation page URL.")
cit("organisations", "ORG-0106", "valid_from", "SRC-1152", "footnote 1", "supports", "medium",
    "BEIS formed on 14 July 2016 (date the DECC responsibilities transferred to it).")
cit("organisations", "ORG-0106", "valid_to", "SRC-1153", "Closure of BEIS and the new departments", "supports", "medium",
    "On 7 February 2023 BEIS' policy responsibilities were split and BEIS was placed in abeyance; valid_to set to the day before.")
cit("organisations", "ORG-0106", "valid_to", "SRC-1151", "page text", "context", "medium", "GOV.UK says BEIS existed until 2023 when it was split into DBT, DESNZ and DSIT.")
cit("organisations", "ORG-0106", "predecessor_org_id", "SRC-1152", "footnote 1", "supports", "medium", "DECC's responsibilities were transferred to BEIS.")
cit("organisations", "ORG-0106", "url", "SRC-1151", "page", "supports", "high", "Organisation page URL.")
cit("organisations", "ORG-0107", "registry_id", "SRC-1154", "company number", "supports", "high", "Company number 02366977; the same number appears in the Ofgem licensee list (SRC-0003).")
cit("organisations", "ORG-0107", "notes", "SRC-0508", "notice addressees", "supports", "high", "The AR2 notice was given to National Grid Electricity Transmission plc and LCCC.")

# edits to DESNZ
cur = {r["org_id"]: r for r in rd("ORGANISATIONS")}["ORG-0007"]
oed = [
    ("ORG-0007", "valid_from", "", "2023-02-07"),
    ("ORG-0007", "predecessor_org_id", "", "ORG-0106"),
    ("ORG-0007", "notes", cur["notes"],
     cur["notes"].replace("Creation date not recorded: not checked in this run.",
                          "Created when the Prime Minister announced the new departments on 7 February 2023 (SRC-1153); the GOV.UK page for DESNZ was first published that day. Took over the energy portfolio of BEIS (ORG-0106), whose other functions went to DSIT and DBT.")),
]
assert oed[2][2] != oed[2][3]
with open(f"{BASE}/ORGANISATIONS_edits.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, lineterminator="\r\n"); w.writerow(["org_id", "field", "old_value", "new_value"]); w.writerows(oed)
cit("organisations", "ORG-0007", "valid_from", "SRC-1153", "Closure of BEIS and the new departments", "supports", "medium",
    "Announced 7 February 2023; GOV.UK page for DESNZ first published 2023-02-07.")
cit("organisations", "ORG-0007", "predecessor_org_id", "SRC-1153", "Closure of BEIS and the new departments", "supports", "medium",
    "DESNZ took the energy portfolio of BEIS; BEIS was split three ways, so the link covers energy functions only.")
cit("organisations", "ORG-0007", "notes", "SRC-1153", "Closure of BEIS and the new departments", "supports", "medium", "Creation date and predecessor wording.")

# ---------------------------------------------------------------- source publisher repoints
DECC = ["SRC-0500", "SRC-0506", "SRC-0507", "SRC-0513", "SRC-0519", "SRC-0650", "SRC-0651", "SRC-0668"]
BEIS = ["SRC-0501", "SRC-0502", "SRC-0503", "SRC-0508", "SRC-0509", "SRC-0510", "SRC-0514", "SRC-0515", "SRC-0516",
        "SRC-0087", "SRC-0652", "SRC-0653", "SRC-0654", "SRC-0655", "SRC-0656", "SRC-0657", "SRC-0658", "SRC-0659",
        "SRC-0660", "SRC-0667", "SRC-0669"]
cur_s = {r["source_id"]: r for r in rd("SOURCES")}
GOVUK_PAGES = {  # publication page, and how the department is evidenced
    "SRC-0500": ("page not tagged DECC on GOV.UK (re-tagged DESNZ and BEIS); the PDF itself says DECC published the outcome on 26 February 2015", "medium"),
    "SRC-0506": ("GOV.UK publication tagged Department of Energy & Climate Change, 2 October 2014; the framework text refers to DECC", "high"),
    "SRC-0507": ("GOV.UK publication tagged Department of Energy & Climate Change, 2 October 2014", "high"),
    "SRC-0513": ("GOV.UK publication tagged Department of Energy & Climate Change, 29 August 2014", "high"),
    "SRC-0519": ("GOV.UK publication tagged Department of Energy & Climate Change, 4 December 2013", "high"),
    "SRC-0650": ("GOV.UK publication tagged Department of Energy & Climate Change, 2 January 2015", "high"),
    "SRC-0651": ("GOV.UK publication tagged Department of Energy & Climate Change, 7 January 2016", "high"),
    "SRC-0668": ("GOV.UK publication tagged Department of Energy & Climate Change, 8 February 2016", "high"),
    "SRC-0652": ("GOV.UK publication tagged Department for Business, Energy & Industrial Strategy, 16 December 2016", "high"),
    "SRC-0667": ("GOV.UK publication tagged Department for Business, Energy & Industrial Strategy, 24 February 2017", "high"),
    "SRC-0669": ("GOV.UK publication tagged Department for Business, Energy & Industrial Strategy, 12 April 2017", "high"),
    "SRC-0087": ("source notes say it was published by the former BEIS; November 2022 is before the 7 February 2023 split", "medium"),
}
sed = []
for ids, org, name in ((DECC, "ORG-0105", "DECC"), (BEIS, "ORG-0106", "BEIS")):
    for sid in ids:
        assert cur_s[sid]["publisher"] == "ORG-0007", sid
        sed.append((sid, "publisher", "ORG-0007", org))
        ev, conf = GOVUK_PAGES.get(sid, (f"GOV.UK publication lists BEIS among its organisations and dates from {cur_s[sid]['version_or_date']}, before the 7 February 2023 split (now also tagged DESNZ)", "medium"))
        if sid in ("SRC-0501", "SRC-0502", "SRC-0503", "SRC-0508", "SRC-0509", "SRC-0510", "SRC-0514", "SRC-0515", "SRC-0516",
                   "SRC-0653", "SRC-0654", "SRC-0655", "SRC-0656", "SRC-0657", "SRC-0658", "SRC-0659", "SRC-0660"):
            ev = f"GOV.UK publication page lists Department for Business, Energy & Industrial Strategy among its organisations; document dated {cur_s[sid]['version_or_date']}, within 14 July 2016 to 6 February 2023 (page now also tagged DESNZ, which took over the host)"
            conf = "high" if sid in ("SRC-0501", "SRC-0502", "SRC-0503", "SRC-0508", "SRC-0509", "SRC-0510", "SRC-0514") else "medium"
        cit("sources", sid, "publisher", sid, "GOV.UK publication page (content API organisations list)", "supports", conf,
            f"Originating department is {name}: {ev}.")
with open(f"{BASE}/SOURCES_edits.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, lineterminator="\r\n"); w.writerow(["source_id", "field", "old_value", "new_value"]); w.writerows(sed)

# ---------------------------------------------------------------- roles
R_HDR = hdr("MECHANISM_ORG_ROLE")
roles = []
rn = [1150]


def role(mec, org, rl, src_id, notes, sub="", bucket="main", locs=None):
    rid = f"MOR-{rn[0]:06d}"; rn[0] += 1
    roles.append((bucket, dict(role_id=rid, mechanism_id=mec, sub_market_id=sub, org_id=org, role=rl, source_id=src_id,
                               notes=notes, record_status="proposed")))
    return rid


r = role("MEC-0113", "ORG-0005", "operator", "SRC-1155",
         "LCCC is the CfD Counterparty named in the contract; settlement (calculation, invoicing and payment) is the Counterparty's or its appointed Settlement Services Provider's activity. Recorded as operator because it runs the contract; the settlement provider is not named in the contract text read.")
cit("mechanism_org_role", r, "*", "SRC-1155", "Cover page; Part 1 definitions of CfD Counterparty and CfD Settlement Activities", "supports", "medium",
    "LCCC is the CfD Counterparty and carries out, or appoints a provider for, CfD settlement activities for the Hinkley Point C CfD. Whether to call that role operator is this project's judgement.")
r = role("MEC-0114", "ORG-0005", "operator", "SRC-1156",
         "LCCC collects the revenue from suppliers for the nuclear RAB model as the designated revenue collection counterparty (existing counterparty role MOR-000250); Ofgem regulates the RAB (existing regulator role). Same operator treatment as MEC-0133.")
cit("mechanism_org_role", r, "*", "SRC-1156", "Page text", "supports", "high",
    "Revenues will be collected from electricity suppliers by LCCC, designated as the counterparty for revenue collection contracts.")
r = role("MEC-0115", "ORG-0005", "operator", "SRC-1157",
         "LCCC is the DPA Counterparty (existing counterparty role MOR-000254). The standard terms give DPA settlement activities (calculation, invoicing, settlement) to the DPA Counterparty or a settlement provider it appoints; the provider is not named in the text read, and the executed DPA on the LCCC site could not be fetched.")
cit("mechanism_org_role", r, "*", "SRC-1157", "Part 1 definitions: DPA Counterparty, DPA Settlement Activities, DPA Settlement Services Provider", "supports", "medium",
    "Standard terms place DPA settlement activities with the DPA Counterparty (LCCC per SRC-0087) or its appointed provider; operator label is this project's judgement.")
cit("mechanism_org_role", r, "org_id", "SRC-0087", "Parties section", "supports", "high", "The DPA Counterparty will be the Low Carbon Contracts Company Ltd.")
for org in ("ORG-0014", "ORG-0016", "ORG-0017", "ORG-0018", "ORG-0020", "ORG-0021"):
    r = role("MEC-0124", org, "operator", "SRC-1158",
             "DUoS charges are levied by each DNO under the DCUSA charging methodologies; this group holds the licences for its distribution areas (SRC-0003). Role recorded at group level, as for the DSO products; the licence-level alternative is in the proposal.")
    cit("mechanism_org_role", r, "*", "SRC-1158", "Paras 1.2 and 1.3", "supports", "high",
        "DUoS charges are levied by DNOs to recover their revenues; DNOs publish annual charging statements.")
    cit("mechanism_org_role", r, "org_id", "SRC-0003", "Electricity distribution licensee list", "context", "medium",
        "Ofgem's list of licensees confirms the DNO licensees that make up this group (see ORGANISATIONS).")
r = role("MEC-0129", "ORG-0006", "operator", "SRC-1159",
         "Regulation 6 makes suppliers pay the capacity market supplier charge to the Settlement Body; ESC is the Capacity Market Settlement Body (SRC-0020). EMRS (existing role MOR-000286) issues the monthly charges as settlement services provider.")
cit("mechanism_org_role", r, "*", "SRC-1159", "Regulation 6(1) and (3)", "supports", "high",
    "The supplier charge, and the monthly payments on account, are payable to the Settlement Body.")
cit("mechanism_org_role", r, "org_id", "SRC-0020", "Who we are", "supports", "high",
    "EMR Settlement is the services provider for ESC, the Capacity Market Settlement Body.")
r = role("MEC-0031", "ORG-0107", "delivery_body", "SRC-0508",
         "The second allocation round notice (13 March 2017) is given to NGET and LCCC under regulation 4 of the Allocation Regulations; the delivery body is the national system operator (reg 2), and the notice does not use the title. NGET held the role for this round; the family-level delivery body is now NESO (MOR-000059).",
         sub="SUB-000201")
cit("mechanism_org_role", r, "*", "SRC-0508", "Notice addressees", "supports", "medium",
    "Notice given to National Grid Electricity Transmission plc and LCCC; the title delivery body is not used in the notice.")
cit("mechanism_org_role", r, "*", "SRC-0053", "Regulation 2, delivery body", "context", "medium",
    "In the allocation regulations the delivery body is the national system operator.")
# optional roles
r = role("MEC-0031", "ORG-0107", "delivery_body", "SRC-0507",
         "The 2 October 2014 budget notice is addressed to 'National Grid, EMR Delivery Body' and the round outcome says National Grid notified applicants; neither names the company, so NGET is an inference from AR2.",
         sub="SUB-000200", bucket="ar1")
cit("mechanism_org_role", r, "*", "SRC-0507", "Addressee line", "supports", "low", "Names 'National Grid, EMR Delivery Body' without the company.", bucket="ar1")
cit("mechanism_org_role", r, "*", "SRC-0500", "First paragraph", "context", "low", "National Grid notified applicants of the AR1 outcome.", bucket="ar1")
for sub, srcid in (("SUB-000202", "SRC-0509"), ("SUB-000203", "SRC-0510"), ("SUB-000204", "SRC-0511"), ("SUB-000205", "SRC-0512")):
    r = role("MEC-0031", "ORG-0002", "delivery_body", srcid,
             "Round notice given to National Grid ESO (ORG-0002, now NESO ORG-0001, same company renamed). Redundant with the family row MOR-000059; valid_to is the end of the National Grid ESO name (ORG-0002).",
             sub=sub, bucket="ar3_6")
    cit("mechanism_org_role", r, "*", srcid, "Notice addressees", "supports", "high", "Notice given to National Grid ESO and LCCC.", bucket="ar3_6")

main_roles = [x for b, x in roles if b == "main"]
write(f"{BASE}/MECHANISM_ORG_ROLE.csv", R_HDR, main_roles)
write(f"{BASE}/optional/ar1_nget_role/MECHANISM_ORG_ROLE.csv", R_HDR, [x for b, x in roles if b == "ar1"])
ar36 = [x for b, x in roles if b == "ar3_6"]
for x in ar36:
    x["valid_to"] = "2024-09-30"
write(f"{BASE}/optional/ar3_ar6_eso_roles/MECHANISM_ORG_ROLE.csv", R_HDR, ar36)

C_HDR = hdr("CITATIONS")
write(f"{BASE}/CITATIONS.csv", C_HDR, cits["main"])
write(f"{BASE}/optional/ar1_nget_role/CITATIONS.csv", C_HDR, cits["ar1"])
write(f"{BASE}/optional/ar3_ar6_eso_roles/CITATIONS.csv", C_HDR, cits["ar3_6"])
print("citations", cn[0] - 10500, "roles", len(roles), "source edits", len(sed))
