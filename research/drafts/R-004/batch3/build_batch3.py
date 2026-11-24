import csv, os
d = os.path.dirname(os.path.abspath(__file__))


def w(name, hdr, rows):
    with open(os.path.join(d, name), 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f, lineterminator='\r\n')
        c.writerow(hdr)
        c.writerows(rows)


TERMS = "NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site content; copies for own use only. Facts and links only; definitions are paraphrased."
U = "https://www.neso.energy/"
src = [
    ("SRC-0190", "Restoration Services (NESO web page)", "ORG-0001", U + "industry-information/balancing-services/system-security-services/restoration-services", "primary", "webpage", "", "2026-11-24", "", "NESO page (formerly Black Start): restoration arrangements after a total or partial shutdown, providers (Power Generating Modules or HVDC systems able to restart without external supply, plus top-up services), Distributed ReStart described as a DER initiative that informs the 2022 restoration tenders, regional tenders, availability payment per settlement period, testing at least every three years, ESRS compliance by 31 December 2026. The page does not use the name Electricity System Restoration Events. It shows no date of its own.", TERMS),
    ("SRC-0191", "Distributed ReStart (NESO project page)", "ORG-0001", U + "about/our-projects/distributed-restart", "primary", "webpage", "", "2026-11-24", "", "NESO project page: a three-way project of NESO, SP Energy Networks and TNEI testing whether distributed energy resources can restart the grid bottom-up; January 2019 to October 2023; Ofgem Network Innovation Competition funding of 10.3 million GBP of an 11.7 million GBP budget; four workstreams; follow-on Redhouse live trial. The page shows no date of its own.", TERMS),
    ("SRC-0192", "Trading (NESO web page)", "ORG-0001", U + "industry-information/balancing-services/trading", "primary", "webpage", "", "2026-11-24", "", "NESO page: NESO buys and sells with market parties before the Balancing Mechanism, to balance, to secure against constraints and to meet forecast needs at minimum cost; half-hour blocks; forward bilateral trades typically day-ahead to one hour ahead; Grid Trade Master Agreement with Schedule 7A (BMU-specific) and Schedule 8 (PELI interconnector trades); credit and bank requirements; trade data and DISBSAD reporting. The page gives little price detail and shows no date of its own.", TERMS),
]
w("SOURCES.csv", "source_id,title,publisher,url,source_type,doc_type,version_or_date,accessed_date,archive_url,notes,reuse_terms".split(","), src)

desc = {
    "MEC-0019": "The Local Constraint Market is a NESO market that buys flexibility to manage transmission constraints in heavily constrained areas, mainly the B6 boundary between Scotland and England. Trials ran through 2023 and it went live in December 2023; NESO compares next-day LCM offers with Balancing Mechanism prices and, from October 2023, dispatched only bids that saved money against the BM. NESO extended it in July 2025 to January 2027, and says the Demand Flexibility Service will replace it from 7 October 2026.",
    "MEC-0020": "Demand for Constraints is a planned NESO service, still in design, aimed at reducing the cost of thermal network constraints. It is being developed in the Constraints Collaboration Project with an expert group and industry webinars, the latest listed covering commercial design (23 June 2026) and progress to implementation (20 October 2026). NESO states the project is not part of a formal procurement, and no go-live date is given.",
    "MEC-0021": "The short-term day-ahead (D-1) reactive power market was proposed as the shortest timescale of NESO's voltage support markets, alongside the long-term (Y-4) and mid-term (Y-1) markets. NESO's analysis found no net benefit to consumers under current conditions, so it is not implementing the market now. It will revisit the decision in 2027 at the earliest.",
    "MEC-0022": "The mid-term (Y-1) stability market is NESO's tender route for buying stability services, measured as inertia in GVA.s (gigavolt-ampere-seconds), about a year ahead of delivery. Providers register interest first and are then invited to tender for a delivery year running October to September. Round 1 awarded five contracts for 5 GVA.s on 22 November 2024 for October 2025 to September 2026, and round 2 awarded 7.3 GVA.s to four providers on 24 February 2026 for October 2026 to September 2027. A third round, for 2027/28, is in its tender stage.",
    "MEC-0023": "The long-term (Y-4) stability market is NESO's route for buying stability services years ahead; its first tender is for services from 2029. The tender is run as a simultaneous procurement that bundles stability, voltage and restoration needs, and is the first long-term tender under both the stability and reactive power markets. After the expression of interest stage (deadline 28 April 2025) and an invitation to tender launch notice on 18 July 2025, NESO's assessment of tenders is under way and the contract award is still planned.",
    "MEC-0025": "Distributed ReStart was a NESO-led innovation project, run with SP Energy Networks and the consultancy TNEI from January 2019 to October 2023, to test whether distributed energy resources such as wind, solar and hydro could restart the transmission network after a blackout. This bottom-up approach contrasts with today's reliance on large fossil-fuel generators. Ofgem funded 10.3 million GBP of the 11.7 million GBP budget through the Network Innovation Competition, and NESO says the work informs its 2022 restoration tenders and later regional procurements.",
    "MEC-0027": "NESO trades electricity bilaterally with market parties before the Balancing Mechanism, to balance the system, to avoid constraints and to meet forecast needs at minimum cost. The smallest tradable period is a half-hour, and forward trades are typically agreed between day ahead and one hour ahead. Counterparties sign a Grid Trade Master Agreement, whose schedules cover trades with specific BM Units and interconnector trades linked to the counterparty's outcome on European power exchanges.",
    "MEC-0028": "The Demand Flexibility Service lets NESO pay homes and businesses to shift or reduce electricity use, and launched for winter 2022/23 after Ofgem approval on 4 November 2022. It has run year-round since 27 November 2024 as an in-merit margin tool, and from 9 April 2026 added bi-directional flexibility, zonal procurement and a 0.1 MW eligibility threshold. NESO says DFS will also procure constraint management actions from 7 October 2026, replacing the Local Constraint Market. Providers register through the Single Markets Platform.",
}
w("DESCRIPTION.csv", "mechanism_id,summary_paragraph,record_status,last_verified_date,last_verified_by".split(","), [(k, v, "proposed", "", "") for k, v in desc.items()])

c = []
n = 930


def cit(t, k, f, s, loc, conf, note, sup="supports"):
    global n
    c.append(("CIT-%06d" % n, t, k, f, s, loc, sup, conf, note))
    n += 1


cit("description", "MEC-0019", "summary_paragraph", "SRC-0036", "Purpose, procurement and status sections", "high", "Purpose (B6 boundary), trials 2023 and go-live December 2023, comparison with BM prices, October 2023 saving rule, July 2025 extension to January 2027, DFS replaces LCM from 7 October 2026.")
cit("description", "MEC-0019", "summary_paragraph", "SRC-0160", "DFS page, constraint management section", "high", "DFS adds constraint management actions from 7 October 2026; NESO no longer procures through the LCM.")
cit("description", "MEC-0020", "summary_paragraph", "SRC-0166", "Demand for Constraints items and project notice", "medium", "Webinars 23 June 2026 (commercial design) and 20 October 2026 (progress to implementation); project not a formal procurement; no go-live date. The thermal-constraint cost purpose is read from the page's assessment wording.")
cit("description", "MEC-0021", "summary_paragraph", "SRC-0162", "Short-term D-1 page", "high", "No consumer benefit found; not implemented now; revisit in 2027 at the earliest.")
cit("description", "MEC-0021", "summary_paragraph", "SRC-0161", "Overview of the three timescales", "high", "Y-4, Y-1 and D-1 timescales of the reactive power market; D-1 not being pursued.")
cit("description", "MEC-0022", "summary_paragraph", "SRC-0163", "Tender rounds table", "high", "Inertia in GVA.s; rounds 1 to 3, delivery years October to September, awards 22 Nov 2024 and 24 Feb 2026 (7.3 GVA.s, four providers); round 3 for 2027/28 at tender stage; EOI then ITT.")
cit("description", "MEC-0022", "summary_paragraph", "SRC-0165", "News item 22 November 2024", "high", "Five contracts, 5 GVA.s, delivery October 2025 to September 2026.")
cit("description", "MEC-0023", "summary_paragraph", "SRC-0164", "Overview and status steps", "high", "First long-term tender for services from 2029; simultaneous procurement; EOI deadline 28 April 2025; ITT launch notice 18 July 2025; assessment ongoing, award planned. Bundling of stability, voltage and restoration is read from the tender document listing.")
cit("description", "MEC-0025", "summary_paragraph", "SRC-0191", "Project overview and funding", "high", "Partners, January 2019 to October 2023, bottom-up DER approach, Ofgem NIC funding of 10.3 of 11.7 million GBP.")
cit("description", "MEC-0025", "summary_paragraph", "SRC-0190", "Distributed ReStart paragraph", "medium", "Described as an initiative informing the 2022 restoration tenders and later regional procurements.")
cit("description", "MEC-0027", "summary_paragraph", "SRC-0192", "Overview, GTMA and schedule sections", "high", "Trading before the BM for three purposes; half-hour blocks; forward trades day ahead to one hour ahead; GTMA, Schedule 7A (BMU) and Schedule 8 (PELI interconnector).")
cit("description", "MEC-0028", "summary_paragraph", "SRC-0160", "Overview and key dates", "high", "Launch winter 2022/23 after Ofgem approval 4 Nov 2022; year-round from 27 Nov 2024; 9 April 2026 changes including 0.1 MW; constraint management from 7 Oct 2026; Single Markets Platform registration.")
cit("milestone", "MIL-000025", "milestone_date", "SRC-0036", "Launch section", "high", "Trials through 2023 and service live in December 2023.")
cit("milestone", "MIL-000026", "milestone_date", "SRC-0191", "Project dates", "high", "Project ran January 2019 to October 2023.")
w("CITATIONS.csv", "citation_id,table_name,record_key,field_name,source_id,locator,support,confidence,quote_or_note".split(","), c)
w("MILESTONE.csv", "milestone_id,mechanism_id,sub_market_id,milestone_type,milestone_date,date_precision,date_status,source_id,notes,record_status,last_verified_date,last_verified_by".split(","), [
    ("MIL-000025", "MEC-0019", "", "launched", "2023-12-01", "month", "actual", "SRC-0036", "LCM service went live in December 2023 after trials through 2023.", "proposed", "", ""),
    ("MIL-000026", "MEC-0025", "", "launched", "2019-01-01", "month", "actual", "SRC-0191", "Start of the Distributed ReStart innovation project (it ended in October 2023, so the project is not an ongoing service).", "proposed", "", "")])
