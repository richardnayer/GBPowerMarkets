"""Builds the R-050 drafts in research/drafts/R-050/ (main) and optional/<option>/.
Run: python research/drafts/R-050/build_r050.py ; then python scripts/merge_options.py research/drafts/R-050
"""
import csv, os

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
TODAY = "2026-12-16"


def hdr(t):
    return next(csv.reader(open(f"{ROOT}/CSV/{t}.csv", encoding="utf-8-sig")))


def write(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, header, lineterminator="\r\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in header})


cits = []
cn = [12000]


def cit(table, key, field, src, loc, sup, conf, note):
    cits.append(dict(citation_id=f"CIT-{cn[0]:06d}", table_name=table, record_key=key, field_name=field,
                     source_id=src, locator=loc, support=sup, confidence=conf, quote_or_note=note))
    cn[0] += 1


OGL = "GOV.UK footer says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown copyright)."
OGL_LEG = "legislation.gov.uk says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown and database right); https://www.legislation.gov.uk/help"
ICE_T = "Not stated in the document; ICE website terms of use not checked (R-019)."

# ------------------------------------------------------------------ sources
S = dict(
    C26109="SRC-1300", C26173="SRC-1301", C25098="SRC-1302", SPEC_AUC="SRC-1303", SPEC_FUT="SRC-1304",
    SPEC_DUK="SRC-1305", SPEC_OPT="SRC-1306", PR2021="SRC-1307", ICEPAGE="SRC-1308", MKTS="SRC-1309",
    REGS="SRC-1310", SI2026="SRC-1311", ETB="SRC-1312", COMPLY="SRC-1313", FAQ="SRC-1314", SI2023="SRC-1315", PART="SRC-1316")
src = [
    (S["C26109"], "ICE Futures Europe Circular 26/109: Correction Circular, 2026 Revised Auction Calendar (UKA auctions), 2 July 2026", "ORG-0013",
     "https://www.ice.com/publicdocs/circulars/26109.pdf", "other", "2026-07-02",
     "Corrects circular 26/106 (1 July 2026) and restates its full text: the 2026 calendar of 25 fortnightly Wednesday auctions from 14 January to 16 December 2026 with the volume of each, bidding window 12:00 to 14:00 UK time; an extra 983,000 UKAs for domestic maritime are spread over the auctions from 12 August 2026 (Maritime Extension Order 2026, Schedule 2 paras 6 and 7).", ICE_T),
    (S["C26173"], "ICE Futures Europe Circular 26/173: 2027 Auction Calendar and Auction Reserve Price (UKA auctions), 21 October 2026", "ORG-0013",
     "https://www.ice.com/publicdocs/circulars/26173.pdf", "other", "2026-10-21",
     "2027 calendar of 25 fortnightly Wednesday auctions from 13 January to 15 December 2027 (1,820,500 or 1,820,000 UKAs each, 12:00 to 14:00 UK time) and the rise of the Auction Reserve Price from GBP 28 to GBP 29.01 from 1 January 2027 under the Auctioning (Amendment) Regulations 2026.", ICE_T),
    (S["C25098"], "ICE Futures Europe Circular 25/098: 2025 Revised Auction Calendar (UKA auctions), 3 September 2025", "ORG-0013",
     "https://www.ice.com/publicdocs/circulars/25098.pdf", "other", "2025-09-03",
     "Revised 2025 calendar of 26 fortnightly Wednesday auctions (8 January to 10 December 2025) with volumes; the year's auction volume was cut by 1,000 UKAs after aviation free allocation was updated. Says the 2026 calendar waits for the 2026-2030 hospital and small emitter list.", ICE_T),
    (S["SPEC_AUC"], "ICE Futures Europe contract specification: UKA UK Auction (series UK5)", "ORG-0013",
     "https://status.ice.com/api/productguide/spec/80216146/pdf", "contract_spec", "2026-12-16",
     "PDF generated 16 December 2026. Auction contract of 1 lot = 500 UKAs, GBP 0.01 tick, one contract listed at a time per the auction calendar, physical delivery from the ICE Clear Europe account at the UK Emissions Trading Registry the day after the last trading day; Auction Reserve Price GBP 28.00; clearing price rule follows regulations 6 and 7 of the Auctioning Regulations 2021.", ICE_T),
    (S["SPEC_FUT"], "ICE Futures Europe contract specification: UKA Futures", "ORG-0013",
     "https://status.ice.com/api/productguide/spec/80216150/pdf", "contract_spec", "2026-12-16",
     "PDF generated 16 December 2026. 1 lot = 1,000 UKAs, GBP 0.01 tick (GBP 10 per lot), up to 3 December, 3 March and 3 monthly contracts, none beyond 2030; trading ceases the last Monday of the contract month (rule for non-business days in the sheet); physical delivery 3 days after the last trading day via ICE Clear Europe's UK Emissions Trading Registry account; settlement price is the trade-weighted average 16:05 to 16:15 UK time.", ICE_T),
    (S["SPEC_DUK"], "ICE Futures Europe contract specification: UKA Daily Futures (symbol DUK)", "ORG-0013",
     "https://status.ice.com/api/productguide/spec/80216149/pdf", "contract_spec", "2026-12-16",
     "PDF generated 16 December 2026. 1 lot = 1,000 UKAs, GBP 0.01 tick, one daily contract listed at a time, trading ceases at close of business on the business day before the start of the delivery period, physical delivery 2 days after the last trading day.", ICE_T),
    (S["SPEC_OPT"], "ICE Futures Europe contract specification: UKA Options", "ORG-0013",
     "https://status.ice.com/api/productguide/spec/82612843/pdf", "contract_spec", "2026-12-16",
     "PDF generated 16 December 2026. European-style options on UKA Futures, 1 lot = 1,000 UKAs, exercising into one lot of UKA futures; up to 3 December and 2 March contracts, none beyond December 2030; automatic exercise of in-the-money options; trading ceases three exchange trading days before the corresponding futures expiry; underlying is the December future of the relevant year. The contract symbol is not legible in the extracted text.", ICE_T),
    (S["PR2021"], "ICE press release, 19 May 2021: ICE launches UK emissions futures and hosts the first UK emissions auction", "ORG-0013",
     "https://ir.theice.com/press/news-details/2021/ICE-Expands-its-Global-Environmental-Complex-With-the-Launch-of-UK-Emissions-Futures-And-Hosts-First-UK-Emissions-Auction/default.aspx", "webpage", "2021-05-19",
     "On 19 May 2021 ICE launched UKA futures (1,000 allowances per contract, cleared at ICE Clear Europe) and hosted the first UK ETS auction: 6,052,000 allowances offered and all sold, fortnightly Wednesdays 12:00 to 14:00 UK time, floor price GBP 22. The release gives no clearing price. UKA Daily Futures were scheduled to launch on 21 May 2021.", "Not stated in the release; ICE website terms of use not checked (R-019)."),
    (S["ICEPAGE"], "ICE: UK Emission Allowances auctions (page)", "ORG-0013",
     "https://ice.com/emissions/auctions/uk-emission-allowances", "webpage", "2026-12-16",
     "Says auctions are every other Wednesday 12:00 to 14:00 UK time, the first was on 19 May 2021, calendars are in ICE circulars (2021 to 2027), successful bidders pay ICE GBP 1.75 per contract (GBP 0.0035 per allowance), and results are published in the ICE Report Centre (UKA auction results, report 278). The page itself carries no results table.", "No reuse statement on the page; ICE website terms of use not checked (R-019)."),
    (S["MKTS"], "Taking part in the UK Emissions Trading Scheme markets (GOV.UK, DESNZ), updated 10 December 2026", "ORG-0007",
     "https://www.gov.uk/government/publications/taking-part-in-the-uk-emissions-trading-scheme-markets/taking-part-in-the-uk-emissions-trading-scheme-markets", "webpage", "2026-12-10",
     "Auction platform and secondary market (ICE Futures Europe), auctioneer (DESNZ, appointed by HM Treasury), FCA oversight, fortnightly auctions and 2026 and 2027 volumes, who may bid, clearing price rule, reserve price (GBP 28; GBP 29.01 from 1 January 2027), rollover of unsold allowances, the only partial clear (6 October 2021: 4,149,000 of 5,187,500 sold at GBP 60.00), cost containment mechanism (thresholds, triggers in December 2021 and January 2022 with no intervention, monthly update, December 2025 decision), phase caps and hospital and small emitter reduction factors, legislation list, UK-EU linking (May 2025 work towards; 20 November 2026 agreement concluded).", OGL),
    (S["REGS"], "The Greenhouse Gas Emissions Trading Scheme Auctioning Regulations 2021 (SI 2021/484), regulations 1 to 9, 12, 20 and 22 (text, as amended)", "ORG-0042",
     "https://www.legislation.gov.uk/uksi/2021/484", "statute", "2021",
     "Text read 16 December 2026. Reg 1: in force 22 April 2021. Reg 4: auctioned product is a standardised electronic contract (two-day spot or five-day futures); sealed bids in one window; all successful bidders pay the same clearing price. Reg 5: lots of 500 allowances, bids to two decimal places. Reg 6: sorting, reserve price (as made GBP 22; GBP 28 and annual uprating by GDP deflator from SI 2026/214), rollover of unsold allowances to the next four auctions up to 125% of volume then to the market stability mechanism account. Reg 7: clearing price rules. Reg 8: the auctioneer sets the calendar; the platform publishes it by 15 July of the preceding year. Reg 9: annual volumes. Reg 12: cost containment mechanism and trigger multiples. Reg 20: the Treasury appoints the auctioneer. Reg 22: the auctioneer appoints a recognised auction platform for up to 3 years, renewable for up to 2 more. Supplements SRC-0127 (contents only).", OGL_LEG),
    (S["SI2026"], "The Greenhouse Gas Emissions Trading Scheme Auctioning (Amendment) Regulations 2026 (SI 2026/214)", "ORG-0042",
     "https://www.legislation.gov.uk/uksi/2026/214/made", "statute", "2026-03-04",
     "Made by HM Treasury 4 March 2026, laid 5 March, in force 8 April 2026. Raises the auction reserve price from GBP 22 to GBP 28 and from 1 January 2027 uprates it each 1 January by the annual GDP deflator figure (ONS series IHYS as at the preceding 31 July), rounded up to the penny, unchanged if the deflator is zero or negative, with a Treasury power to set the price by direction.", OGL_LEG),
    (S["ETB"], "Environmental Taxes Bulletin: historical rates (HMRC, GOV.UK), updated 31 March 2026", "ORG-0038",
     "https://www.gov.uk/government/statistics/environmental-taxes-bulletin/environmental-taxes-bulletin-historical-rates", "dataset", "2026-03-31",
     "Table 3, Carbon Price Support rates (not in Northern Ireland): rate from 1 April 2013, 2014, 2015 and 2016 with the carbon price equivalent per tCO2 and the rates for natural gas (per kWh), LPG (per kg), coal and other solid fuels (per gross GJ), gas oil and rebated bio blend (per litre) and fuel oil, other heavy oil and rebated light oil (per litre). The page lists no rate after 1 April 2016.", OGL),
    (S["COMPLY"], "UK Emissions Trading Scheme for installations: how to comply (GOV.UK, Environment Agency and DESNZ), updated 9 February 2026", "ORG-0007",
     "https://www.gov.uk/government/publications/uk-emissions-trading-scheme-for-installations-how-to-comply/uk-emissions-trading-scheme-for-installations-how-to-comply", "webpage", "2026-02-09",
     "Registry administrator is the Environment Agency (day-to-day administration for the UK ETS authority); five installation regulators by location (EA England, NIEA Northern Ireland, SEPA Scotland, NRW Wales, OPRED UK continental shelf); allowances for the previous scheme year are surrendered by 30 April; a missed deadline triggers a mandatory penalty of GBP 100 per tonne of CO2 (inflation-adjusted). Published jointly by the Environment Agency and DESNZ (publisher given as DESNZ).", OGL),
    (S["FAQ"], "UK ETS free allocation: FAQs on baseline data collection (GOV.UK PDF, May 2025)", "ORG-0007",
     "https://assets.publishing.service.gov.uk/media/6819b496bbef62d1014467ad/FAQs_-_FA_applicants_.pdf", "webpage", "2025-05-01",
     "Q9: only operators that sell electricity for use outside the installation and have combustion as their only regulated activity can be classed as electricity generators under the Free Allocation Regulation; such generators may get free allocation only for measurable heat from high-efficiency cogeneration or district heating. Q10: natural gas used to make electricity (or heat that makes electricity) is not eligible. Document date from PDF metadata (1 May 2025).", OGL),
    (S["PART"], "Participating in the UK ETS (GOV.UK, DESNZ), page read 2026-12-16", "ORG-0007",
     "https://www.gov.uk/government/publications/participating-in-the-uk-ets/participating-in-the-uk-ets", "webpage", "2026",
     "Regulators by location (EA, SEPA, NRW, NIEA, OPRED); annual cycle: free allocation provided by 28 February, verified emissions report by 31 March, allowances surrendered by 30 April; installations that burn fuel in combustion units above 20 MW total rated thermal input are in scope; Northern Ireland electricity generators stay in the EU ETS under the Ireland/Northern Ireland Protocol; domestic maritime in scope from 1 July 2026; UK-EU linking agreement concluded at the 20 November 2026 summit. The page names no registry administrator and no date of last update was captured.", OGL),
    (S["SI2023"], "The Greenhouse Gas Emissions Trading Scheme (Amendment) (No. 2) Order 2023 (SI 2023/1387), explanatory note (draft-instrument copy)", "ORG-0042",
     "https://www.legislation.gov.uk/ukdsi/2023/9780348251876/note/data.pdf", "statute", "2023",
     "Policy note of the draft Order (the made instrument is SI 2023/1387; titles match, the made note was not compared): installations classed as electricity generators under the Free Allocation Regulation receive free allocation only for measurable heat from high-efficiency cogeneration or exported for district heating; electricity sold before 1 January 2019, up to 5% of total electricity, and certain CHP electricity are ignored for the classification from the 2026-2030 period.", OGL_LEG),
]
srows = []
for sid, title, pub, url, dt, ver, notes, terms in src:
    srows.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type="primary", doc_type=dt,
                      version_or_date=ver, accessed_date=TODAY, archive_url="", notes=notes, reuse_terms=terms))
    cit("sources", sid, "reuse_terms", sid, "document or site terms", "context", "medium",
        "Reuse statement as shown on the publisher's site or document; facts and links only.")
write(f"{BASE}/SOURCES.csv", hdr("SOURCES"), srows)

# ------------------------------------------------------------------ lookups
def lk(table, rows):
    write(f"{BASE}/{table}.csv", hdr(table), [dict(code=c, label=l, definition=d, source_id=s) for c, l, d, s in rows])
    for c, l, d, s in rows:
        cit(table.lower(), c, "definition", s, "see source row", "supports", "medium",
            "Definition written for this database from the cited source; the source uses the idea, not this wording.")


lk("LK_ORG_TYPE", [
    ("environmental_regulator", "Environmental regulator",
     "A public body that issues environmental permits and regulates the emissions of installations in one part of the UK, for example for the UK Emissions Trading Scheme.", S["COMPLY"]),
    ("financial_regulator", "Financial regulator",
     "A public body that supervises financial markets and trading venues, including their auction platforms.", S["MKTS"]),
])
lk("LK_ORG_ROLE", [
    ("registry_administrator", "Registry administrator",
     "The body that runs the registry in which allowances are issued, held, traded and surrendered, and opens accounts on the regulators' instructions.", S["COMPLY"]),
])
lk("LK_AUCTION_TYPE", [
    ("sealed_single_sided", "Sealed-bid, single-sided",
     "Only buyers submit priced bids, in one bidding window without seeing other bids, and all successful bidders pay the same clearing price, as in the sale of emissions allowances by an authority.", S["REGS"]),
])
lk("LK_MARKET_STRUCTURE", [
    ("single_seller", "Single seller",
     "One party sells to many competing buyers, as when an authority auctions emissions allowances through an appointed auctioneer.", S["REGS"]),
])
lk("LK_MILESTONE_TYPE", [
    ("announced", "Announced",
     "A government or regulator announces a decision, agreement or planned change; the date is the date of the announcement, not of the change.", S["MKTS"]),
    ("scope_extended", "Scope extended",
     "An existing scheme or market starts to cover a new activity, sector or product.", S["MKTS"]),
])
lk("LK_UNIT", [
    ("tco2e", "tonnes CO2e (allowances)",
     "Tonnes of carbon dioxide equivalent; one emissions allowance covers one tonne.", "SRC-0108"),
    ("gbp_per_litre", "GBP per litre", "Pounds sterling per litre of fuel.", S["ETB"]),
    ("month", "months", "A number of calendar months.", S["REGS"]),
])
lk("LK_PARAMETER", [
    ("auction_reserve_price", "Auction reserve price",
     "The lowest price at which bids are accepted in an allowance auction; bids below it are not accepted. Unit gbp_per_tco2e.", S["REGS"]),
    ("cost_containment_trigger_multiple", "Cost containment trigger multiple",
     "How many times the two-year average price the monthly average allowance price must exceed for the cost containment mechanism to apply. Unit multiplier.", S["REGS"]),
    ("cost_containment_consecutive_months", "Cost containment consecutive months",
     "How many consecutive months the monthly average price must stay above the trigger multiple for the cost containment mechanism to apply. Unit month.", S["REGS"]),
    ("cap_base", "Base cap",
     "The base cap on emissions allowances for an allocation period before the hospital and small emitter reduction factor. Unit tco2e.", S["MKTS"]),
    ("cap_final", "Final cap",
     "The cap on emissions allowances for an allocation period after the hospital and small emitter reduction factor; it sets auction volumes and the industry cap on free allocation. Unit tco2e.", S["MKTS"]),
    ("hospital_small_emitter_reduction_factor", "Hospital and small emitter reduction factor",
     "The factor that reduces the base cap for the hospital and small emitters that are not subject to a surrender obligation. Unit percent.", S["MKTS"]),
    ("annual_auction_volume", "Annual auction volume",
     "The total number of allowances offered in a calendar year's auctions, as the sum of the volumes in the auction calendar. Unit tco2e.", S["REGS"]),
    ("auction_volume_offered", "Auction volume offered",
     "The number of allowances offered in one auction. Unit tco2e.", S["REGS"]),
    ("auction_volume_sold", "Auction volume sold",
     "The number of allowances sold in one auction. Unit tco2e.", S["REGS"]),
    ("excess_emissions_penalty", "Excess emissions penalty",
     "The penalty per tonne of emissions for which allowances were not surrendered by the deadline, adjusted for inflation. Unit gbp_per_tco2e.", S["COMPLY"]),
])

# ------------------------------------------------------------------ organisations
O_HDR = hdr("ORGANISATIONS")
orgs = [
    dict(org_id="ORG-0115", name="Environment Agency", short_name="EA", org_type="environmental_regulator",
         url="https://www.gov.uk/government/organisations/environment-agency", source_id=S["COMPLY"],
         notes="UK ETS regulator for installations in England and registry administrator for the UK Emissions Trading Registry (SRC-1313). GOV.UK lists it as an executive non-departmental public body sponsored by Defra (organisation page read 2026-12-16)."),
    dict(org_id="ORG-0116", name="Scottish Environment Protection Agency", short_name="SEPA", org_type="environmental_regulator",
         source_id=S["COMPLY"], notes="UK ETS regulator for installations in Scotland (SRC-1313). Website not checked."),
    dict(org_id="ORG-0117", name="Natural Resources Wales", short_name="NRW", org_type="environmental_regulator",
         url="https://naturalresources.wales/", source_id=S["COMPLY"],
         notes="UK ETS regulator for installations in Wales (SRC-1313)."),
    dict(org_id="ORG-0118", name="Offshore Petroleum Regulator for Environment and Decommissioning", short_name="OPRED",
         org_type="environmental_regulator", parent_org_id="ORG-0007",
         url="https://www.gov.uk/government/organisations/offshore-petroleum-regulator-for-environment-and-decommissioning",
         source_id=S["COMPLY"],
         notes="UK ETS regulator for installations on the UK continental shelf (SRC-1313). Its GOV.UK page names DESNZ as parent department and describes it as regulating the environmental and decommissioning activities of offshore oil and gas operations (page read 2026-12-16)."),
    dict(org_id="ORG-0119", name="Financial Conduct Authority", short_name="FCA", org_type="financial_regulator",
         url="https://www.gov.uk/government/organisations/financial-conduct-authority", source_id=S["MKTS"],
         notes="Has a market and auction oversight role for the UK ETS auctions; UK allowances are financial instruments under the 2021 regulations (SRC-1309). ICE Futures Europe is supervised by the FCA (footer of ICE circulars, e.g. SRC-1300)."),
]
for o in orgs:
    o.update(record_status="proposed")
write(f"{BASE}/ORGANISATIONS.csv", O_HDR, orgs)
for o in orgs:
    cit("organisations", o["org_id"], "name", o["source_id"], "see notes", "supports", "high", "Body named in the source.")
    cit("organisations", o["org_id"], "org_type", o["source_id"], "see notes", "supports", "medium",
        "Type chosen for the role the source gives the body; the source does not use the type name.")
cit("organisations", "ORG-0115", "url", "SRC-1313", "GOV.UK organisation page", "context", "medium", "Organisation page confirms the body and its public-body status.")
cit("organisations", "ORG-0118", "parent_org_id", S["COMPLY"], "GOV.UK organisation page for OPRED", "context", "medium",
    "OPRED's GOV.UK page names DESNZ as its parent department.")

# ------------------------------------------------------------------ mechanisms
M_HDR = hdr("MECHANISM")
mech = [
    dict(mechanism_id="MEC-0190", name="UK ETS allowance auctions", mechanism_class="allowance_auction", category="decarbonisation",
         jurisdiction="gb", status="live", status_as_of=TODAY, commodity="emissions_allowance", direction="not_applicable",
         notes="Fortnightly Wednesday auctions of UK allowances on ICE Futures Europe for DESNZ as auctioneer. Part of the UK ETS (MEC-0137). Marked gb to match MEC-0137; the 2026 amending regulations extend to the whole UK."),
    dict(mechanism_id="MEC-0191", name="ICE UKA Futures", mechanism_class="exchange_derivative", category="decarbonisation",
         jurisdiction="gb", status="live", status_as_of=TODAY, commodity="emissions_allowance", direction="not_applicable",
         notes="Physically delivered futures on UK allowances on ICE Futures Europe; the secondary market for UKAs. Marked gb to match MEC-0137."),
    dict(mechanism_id="MEC-0192", name="ICE UKA Daily Futures", acronym="DUK", mechanism_class="exchange_derivative", category="decarbonisation",
         jurisdiction="gb", status="live", status_as_of=TODAY, commodity="emissions_allowance", direction="not_applicable",
         notes="Daily contract on UK allowances on ICE Futures Europe, with delivery 2 days after the last trading day."),
    dict(mechanism_id="MEC-0193", name="ICE UKA Options", mechanism_class="exchange_derivative", category="decarbonisation",
         jurisdiction="gb", status="live", status_as_of=TODAY, commodity="emissions_allowance", direction="not_applicable",
         notes="European-style options on UKA Futures on ICE Futures Europe."),
]
for m in mech:
    m.update(record_status="proposed")
write(f"{BASE}/MECHANISM.csv", M_HDR, mech)
SP = {"MEC-0190": (S["SPEC_AUC"], S["MKTS"]), "MEC-0191": (S["SPEC_FUT"], S["PR2021"]),
      "MEC-0192": (S["SPEC_DUK"], S["PR2021"]), "MEC-0193": (S["SPEC_OPT"], S["SPEC_OPT"])}
for m in mech:
    k = m["mechanism_id"]
    s1, s2 = SP[k]
    cit("mechanism", k, "name", s1, "contract or page title", "supports", "high", "The source uses this product name or describes this product.")
    cit("mechanism", k, "status", s1, "page generated or updated 2026-12-16 or 2026-12-10", "supports", "high",
        "Product listed with current contract specification (ICE pages generated 16 December 2026)." if k != "MEC-0190"
        else "Auction contract specification generated 16 December 2026; GOV.UK page updated 10 December 2026 gives the 2027 calendar.")
    cit("mechanism", k, "status_as_of", s1, "PDF generation date", "supports", "high", "Status read on the stated date.")
    cit("mechanism", k, "commodity", s1, "contract description", "supports", "high",
        "Contracts are for UK Allowances, each entitling the holder to emit one tonne of CO2e.")
    cit("mechanism", k, "mechanism_class", S["REGS"] if k == "MEC-0190" else s1, "see source", "supports", "medium",
        "Class chosen for the product type (lookup definition); the source does not use the class name.")
    cit("mechanism", k, "category", s2, "see source", "supports", "medium", "Category decarbonisation: the allowances are the carbon price instrument of the UK ETS.")
    cit("mechanism", k, "direction", "SRC-0042", "", "supports", "high", "not_applicable: allowances have no delivery direction (project convention).")
    cit("mechanism", k, "jurisdiction", S["MKTS"], "legislation list", "supports", "low",
        "Judgement: gb to match MEC-0137 (project owner decision 2026-11-24); not stated for the product.")
    cit("mechanism", k, "notes", s1, "see source", "supports", "medium", "Notes restate facts from the cited sources.")
cit("mechanism", "MEC-0192", "acronym", S["SPEC_DUK"], "contract symbol", "supports", "medium", "The spec table lists DUK against the contract symbol.")

# ------------------------------------------------------------------ MECHANISM edits (MEC-0137)
old_notes_m = ("Cap-and-trade scheme run by the UK ETS Authority for power, industry, aviation and (from 1 July 2026) domestic maritime emissions. "
               "Allowances are issued by free allocation and auctioned and traded. Auction and secondary-market mechanics are not covered here (R-050).")
# read the exact current text instead of retyping
rows = list(csv.DictReader(open(f"{ROOT}/CSV/MECHANISM.csv", encoding="utf-8-sig")))
cur = {r["mechanism_id"]: r for r in rows}["MEC-0137"]
new_notes_m = ("Cap-and-trade scheme run by the UK ETS Authority for power, industry, aviation and (from 1 July 2026) domestic maritime emissions. "
               "Allowances are issued by free allocation and auction and traded. The auctions are MEC-0190; the ICE futures and options that form the secondary market are MEC-0191 to MEC-0193.")
write(f"{BASE}/MECHANISM_edits.csv", ["mechanism_id", "field", "old_value", "new_value"], [
    dict(mechanism_id="MEC-0137", field="notes", old_value=cur["notes"], new_value=new_notes_m),
    dict(mechanism_id="MEC-0137", field="status_as_of", old_value=cur["status_as_of"], new_value=TODAY),
])
cit("mechanism", "MEC-0137", "notes", S["MKTS"], "Auctions; secondary market", "supports", "high",
    "ICE Futures Europe hosts the auctions and the secondary market for UKA derivatives.")
cit("mechanism", "MEC-0137", "status_as_of", S["MKTS"], "page updated 10 December 2026", "supports", "high",
    "Page of 10 December 2026 describes the scheme as operating, with 2026 and 2027 auctions.")

# ------------------------------------------------------------------ MARKET_INFO (MEC-0190)
MI_HDR = hdr("MARKET_INFO")
mi = [dict(mechanism_id="MEC-0190", market_structure="single_seller", gate_closure_time="14:00", gate_closure_time_zone="Europe/London",
           auction_type="sealed_single_sided", pricing_rule="pay_as_clear",
           notes=("Bidding window 12:00 to 14:00 UK time on fortnightly Wednesdays (ICE circulars); the auctioneer may set an earlier deadline for modifying or withdrawing bids (reg 5(4)). "
                  "One lot is 500 allowances and the minimum bid is one lot; the price is bid in pounds to two decimal places. Bids below the auction reserve price are not accepted. "
                  "All successful bidders pay the clearing price: the price of the bid at which the cumulative volume from the highest bid first reaches the volume auctioned; if too few bids, the lowest bid; "
                  "if the result would be significantly below the prevailing secondary price (method set by the platform and not public), the lowest bid that is not significantly below it. "
                  "Unsold allowances go to the next four auctions up to 125% of their volume, then to the market stability mechanism account. "
                  "The auctioned product is a standardised ICE contract (UK5, physical delivery from the ICE Clear Europe registry account the day after the last trading day). "
                  "Successful bidders pay ICE GBP 1.75 per contract (GBP 0.0035 per allowance). Gate closure offset is left blank: there is no delivery period."),
           record_status="proposed")]
write(f"{BASE}/MARKET_INFO.csv", MI_HDR, mi)
for f, sid, loc, conf, note in [
    ("market_structure", S["REGS"], "regs 20-23", "medium", "The Treasury-appointed auctioneer sells allowances to bidders through one platform: one seller, many buyers."),
    ("gate_closure_time", S["C26173"], "Auction Calendar table", "high", "Bidding window 12:00 to 14:00 UK time for every auction; gate closure is the close of the window."),
    ("gate_closure_time_zone", S["C26173"], "Auction Calendar table", "high", "Times are given as UK time."),
    ("auction_type", S["REGS"], "reg 4(3), reg 6", "high", "Bidders submit bids in one window without seeing others; only buyers bid."),
    ("pricing_rule", S["REGS"], "reg 4(4), reg 6(6)", "high", "Every successful bidder pays the same auction clearing price whatever it bid."),
    ("notes", S["REGS"], "regs 5, 6, 7", "high", "Lot size, bid format, reserve price, rollover and clearing price rules."),
    ("notes", S["SPEC_AUC"], "contract specification", "high", "Auction contract UK5, 500 allowances per lot, delivery the day after the last trading day."),
    ("notes", S["ICEPAGE"], "Auction fees", "medium", "Fee paid by successful bidders to ICE of GBP 1.75 per contract."),
]:
    cit("market_info", "MEC-0190", f, sid, loc, "supports", conf, note)

# ------------------------------------------------------------------ INSTRUMENT_INFO
II_HDR = hdr("INSTRUMENT_INFO")
ii = [
    dict(mechanism_id="MEC-0191", instrument_type="future", contract_code="UKA", contract_size="1000", contract_size_unit="tco2e",
         tick_size="0.01", tick_size_unit="gbp_per_tco2e", currency="GBP", settlement_type="physical",
         last_trading_rule=("Trading ceases on the last Monday of the contract month; if that Monday is a non-business day, or a non-business day falls in the following four days, "
                            "on the penultimate Monday of the month. Delivery takes place 3 days after the last trading day."),
         notes=("One lot is 1,000 UK allowances (one tonne of CO2e each); price in pounds and pence per tonne, GBP 0.01 minimum move (GBP 10 per lot). Up to 3 December, 3 March and 3 monthly contracts are listed, none beyond 2030 "
                "(an earlier version of the sheet listed fewer contracts). Block order of 10 lots; trade at settlement allowed. End-of-day settlement is the trade-weighted average from 16:05 to 16:15 UK time "
                "(quoted prices if liquidity is low). Delivery is by transfers at the UK Emissions Trading Registry through ICE Clear Europe's account. Launched 19 May 2021."),
         record_status="proposed"),
    dict(mechanism_id="MEC-0192", instrument_type="future", contract_code="DUK", contract_size="1000", contract_size_unit="tco2e",
         tick_size="0.01", tick_size_unit="gbp_per_tco2e", currency="GBP", settlement_type="physical",
         last_trading_rule="Trading ceases at close of business on the business day before the start of the delivery period. Delivery takes place 2 days after the last trading day.",
         notes=("One lot is 1,000 UK allowances; only one daily contract is listed at a time; price in pounds and pence per tonne, GBP 0.01 minimum move (GBP 10 per lot); block order of 10 lots. "
                "Daily settlement price is the trade-weighted average from 16:05 to 16:15 UK time. ICE's 19 May 2021 release said the daily futures were scheduled to launch on 21 May 2021 (launch not confirmed in a later source)."),
         record_status="proposed"),
    dict(mechanism_id="MEC-0193", instrument_type="option", exercise_style="european", contract_size="1000", contract_size_unit="tco2e",
         tick_size="0.01", tick_size_unit="gbp_per_tco2e", currency="GBP",
         last_trading_rule=("Trading ceases when the intraday reference price is set, three exchange trading days before the expiry of the matching March or December contract month of the UKA future. "
                            "The underlying is the December future of the relevant year."),
         notes=("One lot is 1,000 UK allowances and exercises into one lot of UKA Futures; futures-style premium; at least 5 strikes in GBP 0.50 steps either side of the at-the-money strike; block order of 5 lots. "
                "Options one or more ticks in the money are exercised automatically and cannot be abandoned; at-the-money and out-of-the-money options expire. Up to 3 December and 2 March contracts, none beyond December 2030. "
                "Contract symbol not legible in the extracted sheet, and settlement type of the option itself not stated, so both are blank."),
         record_status="proposed"),
]
write(f"{BASE}/INSTRUMENT_INFO.csv", II_HDR, ii)
SPC = {"MEC-0191": S["SPEC_FUT"], "MEC-0192": S["SPEC_DUK"], "MEC-0193": S["SPEC_OPT"]}
for r in ii:
    k = r["mechanism_id"]
    s = SPC[k]
    for f, loc, note in [
        ("instrument_type", "description", "Described as a deliverable futures contract." if r["instrument_type"] == "future" else "Described as an option on UKA Futures."),
        ("contract_size", "Contract Size", "One lot is 1,000 UK allowances."),
        ("contract_size_unit", "Contract Size", "Allowances, each one tonne of CO2e."),
        ("tick_size", "Minimum Price Fluctuation", "GBP 0.01 per tonne."),
        ("tick_size_unit", "Minimum Price Fluctuation", "Price per tonne of CO2e."),
        ("currency", "Price Quotation", "Pound sterling and pence per tonne."),
        ("last_trading_rule", "Last Trading Day", "Rule as stated in the sheet."),
        ("notes", "contract specification", "Notes restate the sheet."),
    ]:
        cit("instrument_info", k, f, s, loc, "supports", "high", note)
    if k != "MEC-0193":
        cit("instrument_info", k, "contract_code", s, "Contract Symbol", "supports", "medium", "Symbol appears in the sheet table (UKA for monthly, DUK for daily).")
        cit("instrument_info", k, "settlement_type", s, "Settlement Method", "supports", "high", "Physical delivery.")
    else:
        cit("instrument_info", k, "exercise_style", s, "Option Style", "supports", "high", "European, exercised automatically.")
cit("instrument_info", "MEC-0191", "notes", S["PR2021"], "first paragraph", "supports", "high", "UKA futures launched on 19 May 2021 and clear at ICE Clear Europe.")
cit("instrument_info", "MEC-0192", "notes", S["PR2021"], "UKA Daily Futures", "supports", "medium", "Release said daily futures were scheduled to launch on 21 May 2021.")

# ------------------------------------------------------------------ DESCRIPTION
D_HDR = hdr("DESCRIPTION")
desc = [
    dict(mechanism_id="MEC-0190", summary_paragraph=(
        "The UK ETS allowance auctions are the primary sale of new UK allowances (UKAs), each covering one tonne of CO2 equivalent. DESNZ is the auctioneer, appointed by HM Treasury, "
        "and ICE Futures Europe runs the auction platform. Auctions are held every other Wednesday with a bidding window from 12:00 to 14:00 UK time. Bids are sealed, in lots of 500 allowances, "
        "and every successful bidder pays the same clearing price, with no bid accepted below the auction reserve price (GBP 28 from 8 April 2026, rising to GBP 29.01 on 1 January 2027 by the annual GDP deflator). "
        "Unsold allowances roll into the next four auctions, and a cost containment mechanism lets the UK ETS Authority add supply if prices stay far above their two-year average. "
        "Bidders need an account in the UK Emissions Trading Registry. 2026 has 25 auctions of about 53 million allowances in total and 2027 has 25 of about 45.5 million.")),
    dict(mechanism_id="MEC-0191", summary_paragraph=(
        "ICE UKA Futures are exchange-traded contracts on ICE Futures Europe for the physical delivery of UK allowances, with one lot covering 1,000 allowances (tonnes of CO2 equivalent). "
        "Trading ceases on the last Monday of the contract month (adjusted if it is a non-business day) and delivery follows 3 days later by transfers at the UK Emissions Trading Registry through ICE Clear Europe. "
        "Up to three December, three March and three monthly contracts are listed, none beyond 2030. They form the secondary market in UKAs for hedging, launched on 19 May 2021 with the first UK ETS auction, "
        "and the December contract's settlement prices are the reference for the UK ETS cost containment mechanism.")),
    dict(mechanism_id="MEC-0192", summary_paragraph=(
        "The ICE UKA Daily Futures (symbol DUK) is a daily contract on ICE Futures Europe for the physical delivery of 1,000 UK allowances per lot. Only one daily contract is listed at a time; "
        "trading ceases at close of business on the business day before the delivery period and the allowances are delivered 2 days after the last trading day at the UK Emissions Trading Registry through ICE Clear Europe.")),
    dict(mechanism_id="MEC-0193", summary_paragraph=(
        "ICE UKA Options are European-style options on UKA Futures on ICE Futures Europe, with one lot of 1,000 allowances exercising into one lot of UKA futures. Strikes are at least five in GBP 0.50 steps either side of the at-the-money price. "
        "Options that are one or more ticks in the money are exercised automatically at expiry and cannot be abandoned. Up to three December and two March contracts are listed, none beyond December 2030, "
        "and the underlying is the December future of the relevant year.")),
]
for d in desc:
    d["record_status"] = "proposed"
write(f"{BASE}/DESCRIPTION.csv", D_HDR, desc)
for d in desc:
    k = d["mechanism_id"]
    s1, s2 = SP[k]
    cit("description", k, "summary_paragraph", s1, "see source", "supports", "high", "Facts in the summary come from the cited source.")
cit("description", "MEC-0190", "summary_paragraph", S["REGS"], "regs 4-7, 12, 20, 22", "supports", "high", "Sealed bids, lots, clearing price, rollover, cost containment, auctioneer appointment.")
cit("description", "MEC-0190", "summary_paragraph", S["SI2026"], "regs 6(9), 6(9A)", "supports", "high", "Reserve price GBP 28 from 8 April 2026 and annual uprating from 1 January 2027.")
cit("description", "MEC-0190", "summary_paragraph", S["C26173"], "ARP section", "supports", "high", "Reserve price GBP 29.01 from 1 January 2027; 2027 calendar.")
cit("description", "MEC-0190", "summary_paragraph", S["C26109"], "calendar", "supports", "high", "2026 calendar of 25 auctions.")
cit("description", "MEC-0191", "summary_paragraph", S["REGS"], "reg 12(4)", "supports", "medium", "Cost containment prices are the December futures' end-of-day settlement prices.")
cit("description", "MEC-0191", "summary_paragraph", S["PR2021"], "first paragraph", "supports", "high", "Futures launched 19 May 2021 alongside the first auction.")

# ------------------------------------------------------------------ CHARGE_INFO edits (MEC-0137)
ci = {r["mechanism_id"]: r for r in csv.DictReader(open(f"{ROOT}/CSV/CHARGE_INFO.csv", encoding="utf-8-sig"))}["MEC-0137"]
new_ci_notes = ("Allowances for a scheme year are surrendered by 30 April of the next year; missing the deadline triggers a mandatory penalty of GBP 100 per tonne of CO2 (adjusted for inflation) even if the "
                "allowances are surrendered later (PARAMETER_VALUES). Compliance cycle: emissions and verification reports by 31 March; free allocation provided by 28 February each year. "
                "The caps, auction reserve price, auction volumes and cost containment thresholds are in PARAMETER_VALUES; the auctions are MEC-0190 and the secondary market MEC-0191 to MEC-0193.")
new_ci_exempt = ("Free allocation goes to eligible installation operators to reduce carbon leakage. Installations classed as electricity generators (combustion as their only regulated activity and electricity sold for use outside the site, "
                 "with exceptions for certified CHP electricity and up to 5% of electricity) get free allocation only for measurable heat from high-efficiency cogeneration or district heating; natural gas used to make electricity is not eligible. "
                 "Northern Ireland electricity generators are not in the UK ETS.")
write(f"{BASE}/CHARGE_INFO_edits.csv", ["mechanism_id", "field", "old_value", "new_value"], [
    dict(mechanism_id="MEC-0137", field="notes", old_value=ci["notes"], new_value=new_ci_notes),
    dict(mechanism_id="MEC-0137", field="exemptions_summary", old_value=ci["exemptions_summary"], new_value=new_ci_exempt),
])
cit("charge_info", "MEC-0137", "notes", S["COMPLY"], "Surrender deadline; compliance cycle", "supports", "high",
    "Surrender by 30 April, mandatory GBP 100 per tonne penalty (inflation-adjusted), report date 31 March.")
cit("charge_info", "MEC-0137", "notes", S["PART"], "Key dates", "supports", "high",
    "Free allocation provided by 28 February each year; verified emissions report by 31 March; surrender by 30 April.")
cit("charge_info", "MEC-0137", "exemptions_summary", S["FAQ"], "Q9, Q10", "supports", "high",
    "Electricity generators get free allocation only for measurable heat from high-efficiency cogeneration or district heating; natural gas used for electricity is not eligible.")
cit("charge_info", "MEC-0137", "exemptions_summary", S["SI2023"], "policy note, free allocation for electricity generators", "supports", "high",
    "The 2023 Order's note gives the same rule and the exceptions for pre-2019 sales, up to 5% and certain CHP electricity.")
cit("charge_info", "MEC-0137", "exemptions_summary", S["PART"], "Electricity generators", "supports", "high",
    "Northern Ireland electricity generators remain in the EU ETS under the Ireland/Northern Ireland Protocol.")

# ------------------------------------------------------------------ PARAMETER_VALUES
P_HDR = hdr("PARAMETER_VALUES")
pars = []
pn = [1400]


def par(mec, parameter, qualifier, value, unit, vf, vt, src_id, notes="", status="final", loc="", conf="high", cnote=""):
    pid = f"PAR-{pn[0]:06d}"
    pn[0] += 1
    pars.append(dict(parameter_value_id=pid, mechanism_id=mec, parameter=parameter, qualifier=qualifier, value=value, unit=unit,
                     valid_from=vf, valid_to=vt, value_status=status, source_id=src_id, notes=notes, record_status="proposed"))
    cit("parameter_values", pid, "value", src_id, loc, "supports", conf, cnote or notes or "Value as stated in the source.")
    return pid


# --- Carbon Price Support rate history (MEC-0136); 2016 gas, LPG and coal already exist (PAR-000088..090)
etb = S["ETB"]
CPS = [  # from, to, carbon price eq, gas kWh, lpg kg, coal GJ, gas oil l, fuel oil l
    ("2013-04-01", "2014-03-31", "4.94", "0.00091", "0.01460", "0.44264", "0.01365", "0.01568"),
    ("2014-04-01", "2015-03-31", "9.55", "0.00175", "0.02822", "0.81906", "0.02642", "0.03011"),
    ("2015-04-01", "2016-03-31", "18.08", "0.00334", "0.05307", "1.56860", "0.04990", "0.05730"),
    ("2016-04-01", "", "18.00", "0.00331", "0.05280", "1.54790", "0.04916", "0.05711"),
]
for vf, vt, cpe, gas, lpg, coal, go, fo in CPS:
    loc = f"Table 3, rate from {vf}"
    last = vt == ""
    base_note = "Carbon Price Support rate; does not apply in Northern Ireland."
    par("MEC-0136", "rate", "carbon price equivalent", cpe, "gbp_per_tco2e", vf, vt, etb,
        base_note + (" Last row of the table; no end date stated." if last else ""), loc=loc)
    if not last:
        par("MEC-0136", "rate", "natural gas", gas, "gbp_per_kwh", vf, vt, etb, base_note, loc=loc)
        par("MEC-0136", "rate", "LPG", lpg, "gbp_per_kg", vf, vt, etb, base_note, loc=loc)
        par("MEC-0136", "rate", "coal and other solid fuels", coal, "gbp_per_gj", vf, vt, etb, base_note + " Per gross GJ.", loc=loc)
    par("MEC-0136", "rate", "gas oil and rebated bio blend", go, "gbp_per_litre", vf, vt, etb,
        base_note + (" Last row of the table; no end date stated." if last else ""), loc=loc)
    par("MEC-0136", "rate", "fuel oil, other heavy oil and rebated light oil", fo, "gbp_per_litre", vf, vt, etb,
        base_note + (" Last row of the table; no end date stated." if last else ""), loc=loc)
# cross-check citations for the existing 2016 rows
for pid, nm, v in [("PAR-000088", "natural gas", "0.00331"), ("PAR-000089", "LPG", "0.05280"), ("PAR-000090", "coal and other solid fuels", "1.54790")]:
    cit("parameter_values", pid, "value", etb, "Table 3, rate from 1 April 2016", "supports", "high",
        f"HMRC's historical rates table gives the same 2016 rate for {nm} ({v}), a cross-check of the existing citation.")

# --- Auction reserve price (MEC-0190)
par("MEC-0190", "auction_reserve_price", "", "22", "gbp_per_tco2e", "2021-04-22", "2026-04-07", S["SI2026"],
    "Set in regulation 6(9) as made (the Treasury could change it by direction; none is mentioned). ICE's 19 May 2021 release called it the floor price. Start is the date the Auctioning Regulations came into force.",
    loc="Explanatory text and reg 6(9)", cnote="The 2026 regulations raise the price from GBP 22; the 2021 regulations as made set GBP 22 from 22 April 2021 (reg 1, reg 6(9)).")
par("MEC-0190", "auction_reserve_price", "", "28", "gbp_per_tco2e", "2026-04-08", "2026-12-31", S["SI2026"],
    "Raised by SI 2026/214, in force 8 April 2026; unchanged until the annual uprating on 1 January 2027.", loc="reg 6(9) as amended")
par("MEC-0190", "auction_reserve_price", "", "29.01", "gbp_per_tco2e", "2027-01-01", "", S["C26173"],
    "Annual uprating by the GDP deflator formula in regulation 6(9A); effective from 1 January 2027, first affecting the 13 January 2027 auction. Later years follow the same rule.",
    loc="Auction Reserve Price Increase")

# --- Cost containment mechanism (MEC-0190)
for mult, months, vf, vt, per in [("2", "3", "2021-04-22", "2021-12-31", "last consecutive month in 2021"),
                                  ("2.5", "3", "2022-01-01", "2022-12-31", "last consecutive month in 2022"),
                                  ("3", "6", "2023-01-01", "", "last consecutive month in 2023 or later")]:
    note = (f"Regulation 12(3): applies when the monthly average carbon price exceeds {mult} times the 2-year average for {months} consecutive months, {per}. "
            "The monthly average uses the end-of-day settlement price of the relevant December futures contract. GOV.UK words the periods by month (to January 2022; February 2022 to January 2023; from February 2023): see the proposal.")
    par("MEC-0190", "cost_containment_trigger_multiple", "", mult, "multiplier", vf, vt, S["REGS"], note, loc="reg 12(3)")
    par("MEC-0190", "cost_containment_consecutive_months", "", months, "month", vf, vt, S["REGS"], note, loc="reg 12(3)")

# --- Caps (MEC-0137), as stated on the DESNZ page
caps = S["MKTS"]
for qual, vf, vt, base, final, hserf in [("allocation period 2021 to 2025", "2021-01-01", "2025-12-31", "633116297", "622911946", "98.3882344"),
                                         ("allocation period 2026 to 2030", "2026-01-01", "2030-12-31", "302924924", "296616764", "97.9175831")]:
    nt = "Figure for the allocation period as stated on the page; the page does not say whether it is a total for the period or per year. The final cap may change if the scheme expands."
    par("MEC-0137", "cap_base", qual, base, "tco2e", vf, vt, caps, nt, loc="Cap and HSERF table")
    par("MEC-0137", "cap_final", qual, final, "tco2e", vf, vt, caps, nt, loc="Cap and HSERF table")
    par("MEC-0137", "hospital_small_emitter_reduction_factor", qual, hserf, "percent", vf, vt, caps,
        "The base cap multiplied by this factor gives the final cap (reg 9(1)(a) of the Auctioning Regulations).", loc="Cap and HSERF table")

# --- Annual auction volumes (sums of the published calendars; GOV.UK says "just under 53 million" for 2026 and "just over 45.5 million" for 2027)
cal = {
    2025: ([2239000] * 6 + [2238500] * 17 + [2238000] * 2, S["C25098"], "Sum of the 25 auction volumes in the revised calendar of 3 September 2025."),
    2026: ([2075000] + [2074500] * 14 + [2173000] * 6 + [2172500] * 4, S["C26109"],
           "Sum of the 25 auction volumes in the revised calendar (circular 26/109), which includes the extra 983,000 for domestic maritime from 12 August 2026. GOV.UK says 'just under 53 million'."),
    2027: ([1820500] * 5 + [1820000] * 20, S["C26173"], "Sum of the 25 auction volumes in the 2027 calendar. GOV.UK says 'just over 45.5 million'."),
}
for y, (v, sid, note) in cal.items():
    assert len(v) == 25, (y, len(v))
    par("MEC-0190", "annual_auction_volume", f"{y} calendar", str(sum(v)), "tco2e", f"{y}-01-01", f"{y}-12-31", sid,
        note + " The total is computed here from the per-auction volumes.", loc="Auction Calendar table",
        conf="medium" if y != 2025 else "medium")
# --- First auction and the only partial clear
par("MEC-0190", "auction_volume_offered", "first auction, 19 May 2021", "6052000", "tco2e", "2021-05-19", "2021-05-19", S["PR2021"],
    "All allowances offered were sold. The release gives no clearing price (press reports of GBP 43.99 were not read in a primary source).", loc="Auction paragraph")
par("MEC-0190", "auction_volume_sold", "first auction, 19 May 2021", "6052000", "tco2e", "2021-05-19", "2021-05-19", S["PR2021"],
    "The release says all allowances offered were sold.", loc="Auction paragraph")
par("MEC-0190", "auction_volume_offered", "partial clear, 6 October 2021", "5187500", "tco2e", "2021-10-06", "2021-10-06", S["MKTS"],
    "The only auction that has partially cleared to date.", loc="Partially cleared auctions")
par("MEC-0190", "auction_volume_sold", "partial clear, 6 October 2021", "4149000", "tco2e", "2021-10-06", "2021-10-06", S["MKTS"],
    "1,038,500 unsold allowances were redistributed to the 20 October, 3 November, 17 November and 1 December 2021 auctions.", loc="Partially cleared auctions")
par("MEC-0190", "clearing_price", "partial clear, 6 October 2021", "60.00", "gbp_per_tco2e", "2021-10-06", "2021-10-06", S["MKTS"],
    "Clearing price of the 6 October 2021 auction (partially cleared).", loc="Partially cleared auctions")
par("MEC-0190", "min_trade_size", "minimum bid, one lot", "500", "tco2e", "2021-04-22", "", S["REGS"],
    "Regulation 5(1): the minimum bid is one lot and each lot is 500 allowances.", loc="reg 5(1)")
par("MEC-0137", "excess_emissions_penalty", "late surrender, per tonne", "100", "gbp_per_tco2e", "", "", S["COMPLY"],
    "Mandatory penalty per tonne for allowances not surrendered by 30 April, adjusted by an inflation factor (the factor is not given); payable even if the allowances are surrendered later.",
    loc="Surrender deadline")
assert pn[0] <= 1450, pn[0]
write(f"{BASE}/PARAMETER_VALUES.csv", P_HDR, pars)

# ------------------------------------------------------------------ MILESTONES
MS_HDR = hdr("MILESTONE")
ms = []
mn = [480]


def mile(mec, typ, date, prec, status, sid, notes, loc, conf="high"):
    mid = f"MIL-{mn[0]:06d}"
    mn[0] += 1
    ms.append(dict(milestone_id=mid, mechanism_id=mec, milestone_type=typ, milestone_date=date, date_precision=prec,
                   date_status=status, source_id=sid, notes=notes, record_status="proposed"))
    cit("milestone", mid, "milestone_date", sid, loc, "supports", conf, notes)


mile("MEC-0137", "launched", "2021-01-01", "day", "actual", "SRC-0108", "The UK ETS began on 1 January 2021 after the UK left the EU ETS.", "What is the UK ETS?")
mile("MEC-0190", "launched", "2021-05-19", "day", "actual", S["PR2021"], "First UK ETS auction, on ICE Futures Europe: 6,052,000 allowances offered and all sold. Auctioning Regulations in force 22 April 2021.", "Auction paragraph")
mile("MEC-0190", "auction_held", "2021-10-06", "day", "actual", S["MKTS"], "The only partially cleared auction: 4,149,000 of 5,187,500 allowances sold at GBP 60.00; the rest rolled into the next four auctions.", "Partially cleared auctions")
mile("MEC-0191", "launched", "2021-05-19", "day", "actual", S["PR2021"], "ICE launched UKA futures on 19 May 2021, cleared at ICE Clear Europe.", "first paragraph")
mile("MEC-0137", "scope_extended", "2026-07-01", "day", "actual", "SRC-0108", "Domestic maritime emissions came into the UK ETS on 1 July 2026; 983,000 extra allowances were added to the remaining 2026 auctions from 12 August 2026 (SRC-1300).", "What is the UK ETS?")
mile("MEC-0137", "announced", "2025-05-01", "month", "actual", S["MKTS"], "The UK and EU agreed in May 2025 to work towards linking their carbon markets; talks began in late 2025.", "UK-EU linking")
mile("MEC-0137", "announced", "2026-11-20", "day", "actual", S["MKTS"], "UK-EU Summit announced that a linking agreement had been concluded. SRC-0108 gives a target to operationalise the link from 1 January 2028.", "UK-EU linking")
mile("MEC-0190", "announced", "2025-12-01", "month", "actual", S["MKTS"], "The UK ETS Authority published its final decision on the future of the cost containment mechanism in December 2025 (its content was not read).", "Cost Containment Mechanism", conf="medium")
mile("MEC-0136", "launched", "2013-04-01", "day", "actual", S["ETB"], "First Carbon Price Support rate (GBP 4.94 per tCO2 equivalent) took effect on 1 April 2013.", "Table 3")
write(f"{BASE}/MILESTONE.csv", MS_HDR, ms)

# ------------------------------------------------------------------ RELATIONSHIPS
R_HDR = hdr("MECHANISM_RELATIONSHIP")
rels = [
    dict(relationship_id="REL-0450", from_mechanism_id="MEC-0190", to_mechanism_id="MEC-0137", relationship_type="part_of", source_id=S["MKTS"],
         notes="The auctions are the primary sale of UK ETS allowances under the Auctioning Regulations 2021 made under the scheme."),
    dict(relationship_id="REL-0451", from_mechanism_id="MEC-0191", to_mechanism_id="MEC-0137", relationship_type="has_underlying", source_id=S["SPEC_FUT"],
         notes="The future is physically delivered in UK allowances (decision D8 of R-089). Its December contract prices are the cost containment reference."),
    dict(relationship_id="REL-0452", from_mechanism_id="MEC-0192", to_mechanism_id="MEC-0191", relationship_type="variant_of", source_id=S["SPEC_DUK"],
         notes="Daily contract (DUK) with the same lot size and delivery in UK allowances as the monthly UKA future."),
    dict(relationship_id="REL-0453", from_mechanism_id="MEC-0193", to_mechanism_id="MEC-0191", relationship_type="has_underlying", source_id=S["SPEC_OPT"],
         notes="Option on UKA Futures; exercises into one lot of the December future of the relevant year."),
]
for r in rels:
    r["record_status"] = "proposed"
    cit("mechanism_relationship", r["relationship_id"], "relationship_type", r["source_id"], "see source", "supports", "high", r["notes"])
write(f"{BASE}/MECHANISM_RELATIONSHIP.csv", R_HDR, rels)

# ------------------------------------------------------------------ ELIGIBILITY
E_HDR = hdr("ELIGIBILITY")
elg = [dict(eligibility_id="ELG-001080", mechanism_id="MEC-0190", participant_type="generation", participation_role="provider", applies="yes",
            conditions="UK ETS operators (including those running power installations) that hold an account in the UK Emissions Trading Registry may bid directly; investment firms and credit institutions with the right permissions may also bid, for themselves or clients",
            record_status="proposed")]
write(f"{BASE}/ELIGIBILITY.csv", E_HDR, elg)
cit("eligibility", "ELG-001080", "applies", S["MKTS"], "Who Can Bid in Auctions", "supports", "medium",
    "Operators and groups, state bodies, investment firms and credit institutions with a registry account may bid; power-generating installations are UK ETS operators. Other participant types are not listed.")

# ------------------------------------------------------------------ ROLES
RO_HDR = hdr("MECHANISM_ORG_ROLE")
roles = []
rn = [1250]


def role(mec, org, rl, sid, notes, loc, conf="high", plat=""):
    rid = f"MOR-{rn[0]:06d}"
    rn[0] += 1
    roles.append(dict(role_id=rid, mechanism_id=mec, org_id=org, role=rl, platform_code=plat, source_id=sid, notes=notes, record_status="proposed"))
    cit("mechanism_org_role", rid, "org_id", sid, loc, "supports", conf, notes)


role("MEC-0190", "ORG-0007", "delivery_body", S["MKTS"], "DESNZ is the UK auctioneer, appointed by HM Treasury (regulation 20 lets the Treasury appoint the auctioneer); the auctioneer sets the calendar and volumes (regulation 8) and appoints the platform (regulation 22). Recorded as delivery_body because the auctioneer holds the auctions.", "Auctioneer and oversight")
role("MEC-0190", "ORG-0013", "market_platform", S["MKTS"], "ICE Futures Europe provides the auction platform; the auctioneer appoints a recognised auction platform for up to 3 years, renewable for up to 2 (regulation 22). The appointment term was not read in any notice.", "Key organisations")
role("MEC-0190", "ORG-0039", "policy_owner", S["SI2026"], "HM Treasury makes the Auctioning Regulations (SI 2026/214 was made by the Treasury), appoints the auctioneer, may set the reserve price by direction and takes the final cost containment decision if the Authority does not agree.", "Made by; regs 6(9D), 20", conf="medium")
role("MEC-0190", "ORG-0119", "regulator", S["MKTS"], "The FCA has a market and auction oversight role; the 2021 Recognised Auction Platforms regulations gave it this role.", "Key organisations")
role("MEC-0190", "ORG-0075", "clearing_house", S["SPEC_AUC"], "Allowances for the auction contract are delivered from ICE Clear Europe's account at the UK Emissions Trading Registry.", "Delivery Terms", conf="medium")
for org, nm, ptxt in [("ORG-0115", "Environment Agency", "England"), ("ORG-0116", "SEPA", "Scotland"), ("ORG-0117", "Natural Resources Wales", "Wales"),
                      ("ORG-0118", "OPRED", "the UK continental shelf")]:
    role("MEC-0137", org, "regulator", S["COMPLY"], f"{nm} is the UK ETS regulator for installations in {ptxt}; there are five regulators, assigned by location under article 10 of the Order. The Northern Ireland Environment Agency is the fifth and is not yet in ORGANISATIONS.", "Regulators")
role("MEC-0137", "ORG-0115", "registry_administrator", S["COMPLY"], "Day-to-day administration of the UK Emissions Trading Registry for the UK ETS authority is done by the Environment Agency; regulators instruct it to open operator holding accounts.", "Registry and registry administrator")
role("MEC-0191", "ORG-0013", "operator", S["SPEC_FUT"], "Contract listed on ICE Futures Europe under its regulations.", "Description")
role("MEC-0191", "ORG-0075", "clearing_house", S["PR2021"], "UKA futures clear at ICE Clear Europe; delivery is through its account at the registry.", "first paragraph")
role("MEC-0192", "ORG-0013", "operator", S["SPEC_DUK"], "Contract listed on ICE Futures Europe under its regulations.", "Description")
role("MEC-0192", "ORG-0075", "clearing_house", S["SPEC_DUK"], "Delivery is via ICE Clear Europe's account at the UK Emissions Trading Registry.", "Delivery Terms", conf="medium")
role("MEC-0193", "ORG-0013", "operator", S["SPEC_OPT"], "Contract listed on ICE Futures Europe under its regulations.", "Description")
assert rn[0] <= 1270
write(f"{BASE}/MECHANISM_ORG_ROLE.csv", RO_HDR, roles)

write(f"{BASE}/CITATIONS.csv", hdr("CITATIONS"), cits)
assert cn[0] <= 12500
print("citations", len(cits), "params", len(pars), "milestones", len(ms), "roles", len(roles))
