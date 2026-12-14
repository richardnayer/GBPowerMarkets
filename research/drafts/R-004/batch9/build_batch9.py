"""Builds the R-004 batch 9 drafts (DESCRIPTION, CITATIONS, SOURCES, PARAMETER_VALUES, MILESTONE)."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))

def write(name, header, rows):
    with open(os.path.join(here, name), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        w.writerow(header)
        for r in rows:
            w.writerow([r.get(h, "") for h in header])

# ---------------------------------------------------------------- SOURCES
OGL_OFGEM = "Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright)."
NC = "terms not checked in this run (R-019)."
sources = [
 dict(source_id="SRC-0330", title="Feed-in Tariffs (FIT) scheme page (Ofgem)", publisher="ORG-0008",
      url="https://www.ofgem.gov.uk/environmental-and-social-schemes/feed-tariffs-fit", source_type="primary", doc_type="webpage",
      accessed_date="2026-12-14",
      notes="Ofgem page: the FIT scheme started 1 April 2010 and closed to new applicants from 1 April 2019; legal framework is the Feed-in Tariffs Order 2012 (as amended) and the Standard Conditions of Electricity Supply Licence; FIT licensees pay generators at least quarterly; support lasts 10 to 25 years; the costs are spread across all licensed suppliers in GB through levelisation by share of the supply market; Ofgem runs the levelisation process. Read 14 December 2026.",
      reuse_terms=OGL_OFGEM),
 dict(source_id="SRC-0331", title="Nuclear RAB (EMR Settlement scheme page)", publisher="ORG-0004",
      url="https://www.emrsettlement.co.uk/schemes/nuclearrab/", source_type="primary", doc_type="webpage",
      accessed_date="2026-12-14",
      notes="EMRS page: Nuclear Energy (Financing) Act received Royal Assent on 31 March 2022; the revenue mechanics largely replicate the CfD supplier regime; the Nuclear Regulated Asset Base Model (Revenue Collection) Regulations 2023 set the supplier obligations; daily interim rate and operational costs levy payments, quarterly reserve and reconciliation payments; LCCC is the Revenue Collection Counterparty and EMRS the RAB Settlement Services Provider; first RAB site is Sizewell C. Read 14 December 2026.",
      reuse_terms=NC),
 dict(source_id="SRC-0332", title="In-Period Adjustment to Nuclear RAB Interim Levy Rate from 6 December 2026 (EMR Settlement news, 6 November 2026)", publisher="ORG-0004",
      url="https://www.emrsettlement.co.uk/in-period-adjustment-to-nuclear-rab-interim-levy-rate-from-6-december-2026-2/", source_type="primary", doc_type="webpage",
      version_or_date="2026-11-06", accessed_date="2026-12-14",
      notes="EMRS news summarising an LCCC Stakeholder Bulletin of 6 November 2026: Nuclear RAB Interim Levy Rate moves from GBP 3.754/MWh to GBP 5.151/MWh from 6 December 2026 because demand is lower than forecast; Total Reserve Amount GBP 13,034,986.98 unchanged from the 22 July 2026 announcement. Read 14 December 2026.",
      reuse_terms=NC),
 dict(source_id="SRC-0333", title="LCCC confirms Nuclear RAB Interim Levy Rate and Total Reserve Amount for Q1 2027 (EMR Settlement news, 27 October 2026)", publisher="ORG-0004",
      url="https://www.emrsettlement.co.uk/rab-ilr-and-tra-q1-2027/", source_type="primary", doc_type="webpage",
      version_or_date="2026-10-27", accessed_date="2026-12-14",
      notes="EMRS news summarising an LCCC Stakeholder Bulletin of 27 October 2026: for 1 January to 31 March 2027 the Nuclear RAB Interim Levy Rate is GBP 3.676/MWh and the Total Reserve Amount GBP 12,538,630.10; credit cover due by 5pm on 31 December 2026. Read 14 December 2026.",
      reuse_terms=NC),
 dict(source_id="SRC-0334", title="LCCC confirms CfD ILR and TRA for Q1 2027 (EMR Settlement news, 16 September 2026)", publisher="ORG-0004",
      url="https://www.emrsettlement.co.uk/lccc-confirms-cfd-ilr-and-tra-for-q1-2027-2/", source_type="primary", doc_type="webpage",
      version_or_date="2026-09-16", accessed_date="2026-12-14",
      notes="EMRS news summarising an LCCC Stakeholder Bulletin of 16 September 2026: for 1 January to 31 March 2027 the CfD Interim Levy Rate is GBP 2.979/MWh and the Total Reserve Amount GBP 603,629,535.31; suppliers must make interim rate payments and lodge credit cover if they supply electricity in the quarter. Read 14 December 2026.",
      reuse_terms=NC),
]
write("SOURCES.csv", ["source_id","title","publisher","url","source_type","doc_type","version_or_date","accessed_date","archive_url","notes","reuse_terms"], sources)

# ---------------------------------------------------------------- DESCRIPTION + CITATIONS
# each entry: mechanism, summary, [(source, locator, confidence, note)]
D = []
def add(mec, text, cites): D.append((mec, text, cites))

add("MEC-0123",
 "Transmission Network Use of System (TNUoS) charges recover the cost of installing and maintaining the transmission system in England, Wales, Scotland and offshore, and apply to transmission-connected generators and to suppliers. NESO publishes the final tariffs for each financial year under its licence condition E10 and paragraph 14.29 of the CUSC; the 2026/27 tariffs take effect from 1 April 2026. NESO's January 2026 statement forecasts about GBP 7.61 billion of revenue for 2026/27, split between about GBP 1.23 billion from generation and GBP 6.38 billion from demand, and says embedded generators below 100 MW can receive an Embedded Export Tariff credit.",
 [("SRC-0098","Executive Summary, first paragraph (PDF p.6)","high","Charges recover the cost of installing and maintaining the transmission system in England, Wales, Scotland and offshore; they apply to transmission-connected generators and suppliers."),
  ("SRC-0098","Executive Summary, second paragraph (PDF p.6)","high","Tariffs published under licence condition E10 and CUSC paragraph 14.29; the 2026/27 tariffs take effect from 1 April 2026."),
  ("SRC-0098","Executive Summary, revenue paragraphs (PDF p.6)","high","Total revenue to be collected GBP 7.61bn; generators GBP 1.23bn; demand GBP 6.38bn (forecasts)."),
  ("SRC-0098","Executive Summary (PDF p.6); Embedded Export Tariffs (p.28)","high","Embedded generators below 100 MW are paid through the Embedded Export Tariff.")])

add("MEC-0124",
 "Distribution Use of System (DUoS) charges are the charges for using the distribution networks, and their charging methodologies sit in the Distribution Connection and Use of System Agreement (DCUSA): Schedule 16 is the Common Distribution Charging Methodology and Schedules 17 and 18 are the two EHV charging methodologies (the FCP and LRIC models). Ofgem's April 2025 update says its Significant Code Review to reform DUoS charges is not a priority until more is known about the Review of Electricity Market Arrangements and its Energy Cost Allocation and Recovery review, and that it will instead address urgent issues as they arise.",
 [("SRC-0113","Sections and Schedules list","high","Schedule 16 Common Distribution Charging Methodology; Schedules 17 and 18 EHV charging methodologies (FCP and LRIC models)."),
  ("SRC-0114","Summary and Our ongoing approach to DUoS reform (published 22 April 2025)","high","Ofgem does not intend to prioritise DUoS reform until more is known about REMA and the Energy Cost Allocation and Recovery review; urgent issues are handled pragmatically.")])

add("MEC-0125",
 "Balancing Services Use of System (BSUoS) charges recover the cost of balancing the transmission system, plus some other non-balancing costs, through a single tariff in GBP per MWh. Since April 2023 the charge has fallen on final demand only (CMP308) and NESO has set it as a fixed tariff for six months ahead; the 2026/27 tariffs are the first under the CMP408 and CMP415 timetable, which cut the notice period from nine to three months. NESO's final tariffs are GBP 13.74/MWh for April to September 2026 and GBP 12.49/MWh for October 2026 to March 2027.",
 [("SRC-0099","Overview of Tariff Setting, Background (PDF p.5); Tariff Inputs (p.7)","high","Fixed tariff introduced in 2023 (CMP361); balancing costs plus other non-balancing costs divided by chargeable volume give the tariff for each six-month fixed period."),
  ("SRC-0099","BSUoS Chargeable Volume (PDF p.10)","high","CMP308 moved BSUoS charging from generation and demand to final demand only from April 2023."),
  ("SRC-0099","Background (PDF p.5)","high","CMP408 changes the notice period from 9 to 3 months; the 2026/27 tariffs (Fixed Tariffs 7 and 8) are the first under the new methodology."),
  ("SRC-0099","Executive Summary (PDF p.2)","high","Final Tariff 7 GBP 13.74/MWh (April to September 2026); Final Tariff 8 GBP 12.49/MWh (October 2026 to March 2027).")])

add("MEC-0126",
 "Elexon's costs and the contracted costs of the BSC Agents are paid for by BSC Parties under Section D of the Balancing and Settlement Code. Each party's Funding Share depends on its market role and on the volume of energy it generates, supplies or trades, and there are also fixed Main and SVA Specified Charges, set out in Annexes D-3.3 and D-3.4 and determined by the BSC Panel before each BSC Year. Elexon invoices monthly BSCCo charges ten business days before the payment date.",
 [("SRC-0115","Page introduction and Funding shares","medium","Elexon's and BSC Agents' costs are met by BSC Parties under BSC Section D; Funding Share depends on market role and volume. Elexon terms page did not load, so confidence is medium."),
  ("SRC-0115","Main & SVA Specified Charges","medium","Fixed charges set out in BSC Annex D-3.3 and D-3.4, determined by the BSC Panel before the start of each BSC Year."),
  ("SRC-0115","Late or failed payments","medium","Monthly BSCCo charges are invoiced 10 business days ahead of the payment date.")])

add("MEC-0127",
 "The CfD supplier obligation makes licensed electricity suppliers pay for the support given to Contracts for Difference generators, under the Contracts for Difference (Electricity Supplier Obligations) Regulations 2014. Suppliers make daily interim rate payments at a levy rate in GBP per MWh that is set for each quarter and can be adjusted within a quarter, pay a reserve amount for each quarter, and take part in reconciliation, mutualisation and collateral arrangements. The Low Carbon Contracts Company is the counterparty to the CfDs; for 1 January to 31 March 2027 it has set the interim levy rate at GBP 2.979/MWh with a total reserve amount of GBP 603.6 million.",
 [("SRC-0105","Contents: Part 2 Chapters 1 to 7 (regs 3 to 22)","high","Supplier obligation, daily contributions, interim daily levy and its setting (reg 6), in-period adjustments (regs 12-14), reserve payments (reg 10), reconciliation, mutualisation and collateral."),
  ("SRC-0112","Background paras 3 and 7","high","LCCC is the counterparty that enters into and manages CfDs and awards top-up payments."),
  ("SRC-0334","News item of 16 September 2026","high","Interim levy rate GBP 2.979/MWh and total reserve amount GBP 603,629,535.31 for 1 January to 31 March 2027; suppliers make interim rate payments and lodge credit cover.")])

add("MEC-0128",
 "The CfD operational costs levy is charged to electricity suppliers to cover the operating costs of the Low Carbon Contracts Company in running Contracts for Difference, under regulation 23 of the 2014 supplier obligation regulations. It is a rate in GBP per MWh of forecast gross demand, set for each financial year. DESNZ's government response confirms GBP 0.1463/MWh for 2026/27 and sets out rates of GBP 0.1714 for 2027/28 and GBP 0.1900 for 2028/29 that will be included in regulations.",
 [("SRC-0105","Contents: Part 3 Chapter 8, reg 23","high","The operational costs levy is regulation 23 of the CfD Supplier Obligations Regulations."),
  ("SRC-0112","Background paras 7-8; Table 2","high","LCCC operating costs recovered through levies on suppliers set in regulations; Table 2 rates GBP 0.1463, 0.1714 and 0.1900/MWh for 2026/27 to 2028/29 on forecast demand of about 261 TWh a year; rates to be included in regulations.")])

add("MEC-0129",
 "The Capacity Market supplier charge is paid by electricity suppliers under the Electricity Capacity (Supplier Payment etc.) Regulations 2014 to fund the Capacity Market. It is based on each supplier's chargeable demand in the periods of high demand, which for 2026/27 are 4pm to 7pm on working days from November to February; suppliers forecast that demand by 1 June each year, and EMR Settlement then issues each supplier's monthly charges and credit cover requirements. Since 1 April 2024 the forecast must exclude demand covered by the Energy Intensive Industries exemption.",
 [("SRC-0106","Contents: Part 3, reg 6 (Capacity market supplier charge)","high","Regulation 6 is the Capacity Market supplier charge."),
  ("SRC-0230","Page text on funding and billing","medium","Suppliers fund capacity payments, billed monthly on forecast demand 16:00 to 19:00 from November to February."),
  ("SRC-0119","News item of 1 May 2026","high","High-demand periods 4pm to 7pm on working days November to February for 2026/27; forecasts due 1 June 2026 feed monthly charges and credit cover; schedule of charges issued by end of July 2026; EII exemption applies to the Capacity Market from 1 April 2024.")])

add("MEC-0130",
 "The Capacity Market settlement costs levy is a charge on electricity suppliers, provided for in regulation 9 of the Electricity Capacity (Supplier Payment etc.) Regulations 2014, that covers the operating costs of the Electricity Settlements Company, which handles the Capacity Market's financial transactions. DESNZ's government response confirms a budget of GBP 9.112 million for 2026/27, up from GBP 7.734 million in 2025/26, and budgets of GBP 10.346 million for 2027/28 and GBP 11.474 million for 2028/29 that will be specified in regulations.",
 [("SRC-0106","Contents: Part 3, reg 9 (Settlement costs levy)","high","Regulation 9 is the settlement costs levy."),
  ("SRC-0112","Background paras 6-8; para 16","high","ESC is responsible for the financial transactions of the Capacity Market; its operational costs are recovered through supplier levies; budgets GBP 9.112m (2026/27), 10.346m (2027/28), 11.474m (2028/29), against 7.734m in 2025/26.")])

add("MEC-0131",
 "The Renewables Obligation requires electricity suppliers to present a set number of Renewables Obligation Certificates (ROCs) to Ofgem for each MWh they supply in an obligation period that runs from 1 April to 31 March. A supplier pays the buy-out price (GBP 69.34 per ROC in 2026/27) for each ROC it does not present, and Ofgem shares any shortfall in the buy-out fund among the remaining suppliers (mutualisation). The 2026/27 level is 0.472 ROCs per MWh in Great Britain, and the government has outlined plans, subject to putting the arrangements in place, to meet 75% of domestic RO costs from April 2026 to 2028/29.",
 [("SRC-0074","Opening paragraph","high","Annual obligation on suppliers to present ROCs per MWh to Ofgem; obligation period 1 April to 31 March."),
  ("SRC-0075","Page summary and 2026-27 figures","high","Buy-out price is what suppliers pay for each ROC not presented (GBP 69.34 in 2026/27); mutualisation spreads a buy-out fund shortfall across the remaining suppliers."),
  ("SRC-0074","The level of the obligation","high","0.472 ROCs per MWh in Great Britain for 2026/27 (0.184 in Northern Ireland)."),
  ("SRC-0111","PDF p.1","medium","Government outlined plans, subject to its putting the arrangements in place, to fund 75% of domestic RO costs from 2026/27 to 2028/29.")])

add("MEC-0132",
 "Feed-in Tariff levelisation shares the cost of the Feed-in Tariff scheme across all licensed electricity suppliers in Great Britain according to their share of the supply market. FIT licensees pay the owners of accredited installations at least quarterly for electricity generated and exported, and Ofgem runs the levelisation process and publishes quarterly levelisation reports; the April to June 2026 report was published on 31 August 2026. The scheme closed to new applicants from 1 April 2019, and accredited installations are supported for 10 to 25 years.",
 [("SRC-0330","How does the scheme work?","high","Costs spread across all licensed suppliers in GB through levelisation by share of the supply market; FIT licensees pay at least quarterly; support lasts 10 to 25 years."),
  ("SRC-0330","About the FIT scheme; Ofgem's role","high","Scheme closed to new applicants from 1 April 2019; Ofgem runs the levelisation process; legal framework is the Feed-in Tariffs Order 2012 and the supply licence standard conditions."),
  ("SRC-0116","Page header","high","Quarterly levelisation report for April to June 2026, published 31 August 2026.")])

add("MEC-0133",
 "The Nuclear RAB levy collects, from electricity suppliers, the revenue paid to a nuclear company under the Regulated Asset Base model, under the Nuclear Regulated Asset Base Model (Revenue Collection) Regulations 2023; Sizewell C is the first RAB site. Its mechanics largely follow the CfD supplier obligation: daily interim rate and operational costs levy payments, and quarterly reserve and reconciliation payments, backed by credit cover. The Low Carbon Contracts Company is the revenue collection counterparty; it raised the interim levy rate from GBP 3.754/MWh to GBP 5.151/MWh from 6 December 2026 because demand was lower than forecast, and has set GBP 3.676/MWh for 1 January to 31 March 2027.",
 [("SRC-0331","Page text","high","Revenue mechanics largely replicate the CfD supplier regime; 2023 Regulations set the supplier obligations; daily interim rate and operational costs levy, quarterly reserve and reconciliation payments; credit cover; Sizewell C is the first RAB site; LCCC is the Revenue Collection Counterparty."),
  ("SRC-0332","News item of 6 November 2026","high","Interim levy rate GBP 3.754 to GBP 5.151/MWh from 6 December 2026 because of lower demand than forecast."),
  ("SRC-0333","News item of 27 October 2026","high","Interim levy rate GBP 3.676/MWh for 1 January to 31 March 2027."),
  ("SRC-0112","Background paras 5 and 7","high","LCCC is the revenue collection counterparty for the RAB for new nuclear and channels funds between suppliers and the licensed nuclear companies.")])

add("MEC-0134",
 "Assistance for Areas with High Electricity Distribution Costs (AAHEDC) is a scheme under the Energy Act 2004 that lowers distribution charges in the North of Scotland, which is currently the only specified area. NESO recovers its cost from all licensed suppliers through a single tariff in pence per kWh of gross demand and passes the assistance to Scottish Hydro Electric Power Distribution; the scheme sits outside the CUSC and is governed by licence conditions. The 2026/27 tariff of 0.044269 p/kWh was published on 15 July 2026 and applies from 1 April 2026.",
 [("SRC-0101","Chapter 1 paras 1.1-1.5 (PDF p.5)","high","Scheme introduced by the Energy Act 2004; North of Scotland the only Specified Area; assistance passed to Scottish Hydro Electric Power Distribution; outside the CUSC; governed by licence conditions; suppliers pay the tariff."),
  ("SRC-0101","Introduction and Schedule 1 (PDF p.3-4); Chapter 2 para 2.8 (p.9)","high","Issue 21 published 15 July 2026, effective from 1 April 2026; 2026/27 tariff 0.044269 p/kWh; charging base is gross demand of licensed suppliers."),
  ("SRC-0118","Web page text","high","Cost recovered through a charge on all suppliers; tariffs published by 15 July each year and take effect from 1 April retrospectively.")])

add("MEC-0135",
 "The Climate Change Levy is a tax on business supplies of energy, including electricity, charged per kWh of electricity supplied, and suppliers are responsible for charging the correct rate to their customers. The electricity rate is 0.801 p/kWh from 1 April 2026 and will rise to 0.827 p/kWh from 1 April 2027. Domestic consumers and charities using energy for non-business purposes do not pay it, and holders of a climate change agreement get a 92% discount on electricity.",
 [("SRC-0109","Climate Change Levy section","high","Business energy suppliers charge the levy; rates in GBP per kWh for electricity and gas; rates do not apply to domestic consumers and charities' non-business use."),
  ("SRC-0109","Main rates table","high","Electricity GBP 0.00801/kWh from 1 April 2026 and GBP 0.00827/kWh from 1 April 2027 (0.801 and 0.827 p/kWh)."),
  ("SRC-0109","Percentage discount for climate change agreement holders","high","92% discount on electricity.")])

add("MEC-0136",
 "Carbon Price Support is a part of the Climate Change Levy, paid by owners of electricity generating stations and operators of combined heat and power stations on the gas, liquid petroleum gas, coal and other fossil fuels they use, and it sits on top of the UK Emissions Trading Scheme carbon price. The rates have been fixed from 1 April 2016 to 31 March 2028, at GBP 0.00331 per kWh of gas. The Treasury confirmed on 16 April 2026 that it will remove Carbon Price Support from April 2028 and will legislate for this in a future Finance Bill.",
 [("SRC-0109","Carbon Price Support rates section","high","Generating station owners and CHP operators pay CPS; liability arises when gas passes the station meter or when LPG, coal and solid fuels pass the entrance gate; rates 1 April 2016 to 31 March 2028 (gas GBP 0.00331/kWh)."),
  ("SRC-0117","Treasury statement HCWS1519, 16 April 2026 (read from a local copy)","high","CPS will be removed from April 2028; to be legislated in a future Finance Bill; described as a tax on fossil fuels used in electricity generation that strengthens the carbon price above the ETS price.")])

add("MEC-0137",
 "The UK Emissions Trading Scheme is a cap-and-trade scheme set up on 1 January 2021 by the UK, Scottish and Welsh governments and the Northern Ireland DAERA (together the UK ETS Authority), covering heavy industry, power, aviation and domestic maritime. Each year operators must surrender one UK allowance (UKA, equal to one tonne of CO2 equivalent) for each tonne emitted, obtaining allowances from Authority auctions, secondary markets or free allocation, and the cap falls over time. The Authority has announced a linking agreement with the EU ETS, with a target date to operationalise the link from 1 January 2028.",
 [("SRC-0108","What is the UK ETS?","high","Established 1 January 2021 by the UK ETS Authority (UK, Scottish and Welsh Governments and DAERA); covers heavy industry, power, aviation and domestic maritime."),
  ("SRC-0108","How do emissions trading schemes work?","high","Operators surrender UKAs each year to cover emissions; each allowance equals one tonne CO2e; allowances from auctions, secondary markets or free allocation; the cap decreases over time."),
  ("SRC-0108","Recent milestones (20 November 2026)","high","Linking agreement announced, with a target date to operationalise the link from 1 January 2028."),
  ("SRC-0107","Contents: Part 2 Chapter 2 and Part 3, regs 18-23 and 27","high","Order provides for allowances, the cap, trading in allowances and the requirement to surrender allowances.")])

desc, cits = [], []
n = 2500
for mec, text, cs in D:
    desc.append(dict(mechanism_id=mec, summary_paragraph=text, record_status="proposed"))
    for s, loc, conf, note in cs:
        cits.append(dict(citation_id=f"CIT-{n:06d}", table_name="description", record_key=mec, field_name="summary_paragraph",
                         source_id=s, locator=loc, support="supports", confidence=conf, quote_or_note=note))
        n += 1
write("DESCRIPTION.csv", ["mechanism_id","summary_paragraph","record_status","last_verified_date","last_verified_by"], desc)

# ---------------------------------------------------------------- PARAMETER_VALUES
P = []
def par(mec, param, value, unit, vf, vt, status, src, qual="", note=""):
    P.append(dict(mechanism_id=mec, parameter=param, qualifier=qual, value=value, unit=unit, valid_from=vf, valid_to=vt,
                  value_status=status, source_id=src, notes=note, record_status="proposed"))
par("MEC-0123","total_revenue","1.23","gbp_billion","2026-04-01","2027-03-31","final","SRC-0098","generation, 2026/27","Forecast revenue to be recovered from generators (Executive Summary).")
par("MEC-0123","total_revenue","6.38","gbp_billion","2026-04-01","2027-03-31","final","SRC-0098","demand, 2026/27","Forecast revenue to be recovered from demand (Executive Summary).")
par("MEC-0128","rate","0.1714","gbp_per_mwh","2027-04-01","2028-03-31","draft","SRC-0112","","Rate the government response says will be included in regulations (applied from 1 April); not yet in force.")
par("MEC-0128","rate","0.1900","gbp_per_mwh","2028-04-01","2029-03-31","draft","SRC-0112","","Rate the government response says will be included in regulations (applied from 1 April); not yet in force.")
par("MEC-0130","budget","10.346","gbp_million","2027-04-01","2028-03-31","draft","SRC-0112","","Budget to be specified in regulations (government response para 16).")
par("MEC-0130","budget","11.474","gbp_million","2028-04-01","2029-03-31","draft","SRC-0112","","Budget to be specified in regulations (government response para 16).")
par("MEC-0133","operational_cost_levy_rate","0.0068","gbp_per_mwh","2027-04-01","2028-03-31","draft","SRC-0112","","Rate the government response says will be included in regulations (Table 3); not yet in force.")
par("MEC-0133","operational_cost_levy_rate","0.0073","gbp_per_mwh","2028-04-01","2029-03-31","draft","SRC-0112","","Rate the government response says will be included in regulations (Table 3); not yet in force.")
par("MEC-0133","interim_levy_rate","3.754","gbp_per_mwh","","2026-12-05","final","SRC-0332","Q4 2026, before the in-period adjustment","The notice gives no start date for this rate or the period.")
par("MEC-0133","interim_levy_rate","5.151","gbp_per_mwh","2026-12-06","","final","SRC-0332","Q4 2026, after the in-period adjustment","Raised because demand is lower than forecast. The notice gives no end date for this rate or the period.")
par("MEC-0133","total_reserve_amount","13034986.98","gbp","","","final","SRC-0332","Q4 2026 (adjusted)","Unchanged from the announcement of 22 July 2026, and invoiced separately. The notice gives no start or end date.")
par("MEC-0133","interim_levy_rate","3.676","gbp_per_mwh","2027-01-01","2027-03-31","final","SRC-0333","Q1 2027","")
par("MEC-0133","total_reserve_amount","12538630.10","gbp","2027-01-01","2027-03-31","final","SRC-0333","Q1 2027","")
par("MEC-0134","rate","0.012766","p_per_kwh","2026-04-01","2027-03-31","final","SRC-0101","Shetland tariff component","Component of the 0.044269 p/kWh total (PAR-000081).")
par("MEC-0134","rate","0.031503","p_per_kwh","2026-04-01","2027-03-31","final","SRC-0101","excluding the Shetland assistance amount","Component of the 0.044269 p/kWh total (PAR-000081).")
par("MEC-0135","rate","92","percent","2024-04-01","","final","SRC-0109","climate change agreement discount, electricity","Page lists 92% for each rate year from 1 April 2024 to 1 April 2028; no end date.")
pars = []
for i, r in enumerate(P):
    r["parameter_value_id"] = f"PAR-{130+i:06d}"
    pars.append(r)
write("PARAMETER_VALUES.csv", ["parameter_value_id","mechanism_id","sub_market_id","order_type_id","parameter","qualifier","technology","zone","value","unit","price_base_year","valid_from","valid_to","as_of_date","value_status","source_id","notes","record_status","last_verified_date","last_verified_by"], pars)
# citations for the PARAMETER_VALUES rows use the record-level source_id; no extra CITATIONS rows needed.

# ---------------------------------------------------------------- MILESTONE
mil = [dict(milestone_id="MIL-000060", mechanism_id="MEC-0136", sub_market_id="", milestone_type="closed", milestone_date="2028-04-01",
            date_precision="month", date_status="planned", source_id="SRC-0117",
            notes="Treasury written statement HCWS1519 (16 April 2026): Carbon Price Support will be removed from April 2028; to be legislated in a future Finance Bill. Read from a local copy.",
            record_status="proposed")]
write("MILESTONE.csv", ["milestone_id","mechanism_id","sub_market_id","milestone_type","milestone_date","date_precision","date_status","source_id","notes","record_status","last_verified_date","last_verified_by"], mil)
cits.append(dict(citation_id=f"CIT-{n:06d}", table_name="milestone", record_key="MIL-000060", field_name="*", source_id="SRC-0117",
                 locator="HCWS1519, Treasury, Carbon Price Support (read from a local copy)", support="supports", confidence="high",
                 quote_or_note="CPS will be removed from April 2028; legislation to follow in a future Finance Bill."))
n += 1
write("CITATIONS.csv", ["citation_id","table_name","record_key","field_name","source_id","locator","support","confidence","quote_or_note"], cits)
print(len(desc), len(cits), len(sources), len(pars), len(mil))
