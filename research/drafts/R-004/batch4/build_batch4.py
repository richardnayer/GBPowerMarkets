import csv, os
d = os.path.dirname(os.path.abspath(__file__))


def w(name, hdr, rows):
    with open(os.path.join(d, name), 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f, lineterminator='\r\n')
        c.writerow(hdr)
        c.writerows(rows)


src = [
    ("SRC-0193", "Balancing Mechanism (Elexon web page)", "ORG-0003", "https://www.elexon.co.uk/operations-settlement/balancing-and-settlement/balancing-mechanism/", "primary", "webpage", "", "2026-11-24", "",
     "Elexon page: the BM is the System Operator's tool for matching supply and demand in each half-hour; BM Units are the units of trade; parties send contract notifications, bids and offers to BSC Central Services; imbalance settlement compares contracted and metered volumes. Does not explain bid-offer pairs, gate closure or acceptances (points to BSC Section Q). Shows no date of its own.",
     "not checked (R-019)."),
    ("SRC-0194", "Trading at EPEX SPOT 2024 (trading brochure)", "ORG-0010", "https://www.epexspot.com/sites/default/files/2024-07/Trading%20brochure%20July%202024.pdf", "primary", "other", "2024 (file title: Trading brochure June 2024 V2; URL dated July 2024)", "2026-11-24", "",
     "EPEX SPOT 12-page brochure. GB items: local 60 min day-ahead auction 09:20 GMT (moved from 11:00 after GB left SDAC on 31 Dec 2020), 30 min day-ahead auction 15:30 GMT, results from 09:30 and 15:45; GB intraday auctions IDA1 and IDA2 (order book closes 17:30 and 08:00, results 18:00 and 08:30, 30 min contracts, coupled with Ireland, GMT/BST); GB continuous trading on M7 with 30 min contracts and 15 min lead time; price limits per market; clearing via ECC. A 2024 edition, so times may since have changed. Read as text extracted from the PDF.",
     "no statement found; the brochure carries EPEX SPOT branding. Facts only; text paraphrased (R-019)."),
    ("SRC-0195", "Nord Pool Intraday Market Regulations (September 2025 version)", "ORG-0011", "https://www.nordpoolgroup.com/49efe0/globalassets/download-center/rules-and-regulations/intraday-market-regulations-september-2025.pdf", "primary", "rulebook", "2025-09 (text shows 'Effective from 13 June September 2024' with tracked-change artefacts; PDF metadata 27 June 2025)", "2026-11-24", "",
     "Nord Pool rulebook part: section 1 defines the intraday market as continuous trading plus intraday auctions, including SEM-GB IDA1 and IDA2 in the GB Market; section 2 ranks orders by price then registration time and quotes GB order prices in GBP/MWh; sections 4 to 7 cover auction timings, curve and block orders and price from the crossing of aggregated bid and offer curves; section 7.3 describes the social-welfare algorithm for SIDC auctions only. Copy has tracked-change artefacts.",
     "Pages carry 'Copyright Nord Pool AS'; no reuse statement found. Facts only; text paraphrased (R-019)."),
]
w("SOURCES.csv", "source_id,title,publisher,url,source_type,doc_type,version_or_date,accessed_date,archive_url,notes,reuse_terms".split(","), src)

desc = {
    "MEC-0026": "The Balancing Mechanism is NESO's main tool for matching supply and demand on the GB system in each half-hour trading period. Market participants submit bids (to use more or generate less) and offers (to use less or generate more) for their BM Units, the units of trade in the mechanism. After gate closure for a half hour, NESO's control centre selects the most competitive and technically deliverable options, generally by price, and issues Bid-Offer Acceptances that instruct a change of output. The bids and offers also feed imbalance settlement, in which parties' contracted and metered volumes are compared.",
    "MEC-0033": "Over-the-counter physical trading is bilateral buying and selling of GB power for physical delivery, agreed directly between parties rather than through an exchange order book. Ofgem's December 2023 call for input counts it, alongside exchanges, as one of the venues when measuring GB power market liquidity, and says OTC trading has historically been mostly physical. Ofgem reports that OTC traded volumes have fallen in recent years, especially for curve products.",
    "MEC-0034": "Over-the-counter financial trading covers bilateral power contracts that do not lead to physical delivery and instead work as a hedge against spot prices. Ofgem's December 2023 call for input says such trades have historically been negligible next to OTC physical trades in GB and most of Europe, although they have grown considerably in some other markets, and it invited views on their role in the GB power market.",
    "MEC-0057": "The GB Intraday 1 Auction (GB IDA1) is a blind half-hour-contract auction run by EPEX SPOT once a day, coupled with Ireland. EPEX's 2024 trading brochure shows the order book closing at 17:30 (GMT/BST), results published from 18:00 and an order book that opens 14 days ahead. Prices are limited to between -450 and 4500 GBP/MWh, with a price tick of 0.01 and a volume tick of 0.1 MW, and trades are passed to the ECC central counterparty for settlement.",
    "MEC-0058": "The GB Intraday 2 Auction (GB IDA2) is the second blind half-hour-contract auction run by EPEX SPOT each day, coupled with Ireland. EPEX's 2024 trading brochure shows the order book closing at 08:00 (GMT/BST), results published from 08:30 and an order book that opens 14 days ahead. Prices are limited to between -450 and 4500 GBP/MWh, with a price tick of 0.01 and a volume tick of 0.1 MW, and trades are passed to the ECC central counterparty for settlement.",
    "MEC-0059": "The GB Day Ahead 60 min Auction is EPEX SPOT's hourly day-ahead auction for Great Britain, held once a day throughout the year. It is a local auction because GB left European single day-ahead coupling on 31 December 2020, and EPEX moved it from 11:00 to 09:20 GMT so that participants can react to the results of the daily interconnector capacity auctions. Results are published from 09:30 GMT, prices can range between -9000 and 9000 GBP/MWh, and the price tick is 0.01 GBP/MWh (EPEX's 2024 trading brochure).",
    "MEC-0060": "The GB Day Ahead 30 min Auction is EPEX SPOT's half-hourly day-ahead auction for Great Britain, held once a day throughout the year. It runs at 15:30 GMT, after the hourly day-ahead auction, and lets participants trade half-hour contracts and arbitrage between the two (EPEX's 2024 trading brochure). Results are published from 15:45 GMT, and prices can range between -500 and 6000 GBP/MWh.",
    "MEC-0061": "The EPEX Continuous Intraday Market for GB is a continuous order-book market on EPEX SPOT's M7 trading system, open every hour of every day of the year. In GB it trades 30-minute contracts, with a lead time of 15 minutes between the end of trading and the start of delivery, and prices are limited to between -500 and 6000 GBP/MWh (EPEX's 2024 trading brochure). Trades are passed to the ECC central counterparty, which nominates to the TSO on the exchange member's behalf.",
    "MEC-0064": "The SEM-GB Auction 1 (IDA1) is the first of two daily intraday auctions run by Nord Pool that link the GB network to the Single Electricity Market through the Moyle and East-West interconnectors. Nord Pool's support article gives gate closure at 18:30 CET, results at 19:00 CET and delivery over the full next day. Traders can submit hourly curve orders, block orders (normal, profile, linked and spread) and exclusive orders, and prices are quoted in GBP/MWh. Nord Pool's rules describe the auction price as the point where the aggregated bid and offer curves cross.",
    "MEC-0065": "The SEM-GB Auction 2 (IDA2) is the second of two daily intraday auctions run by Nord Pool that link the GB network to the Single Electricity Market through the Moyle and East-West interconnectors. Nord Pool's support article gives gate closure at 09:00 CET, results at 09:30 CET and delivery from 12:00 to 24:00. Traders can submit hourly curve orders, block orders (normal, profile, linked and spread) and exclusive orders, and prices are quoted in GBP/MWh. Nord Pool's rules describe the auction price as the point where the aggregated bid and offer curves cross.",
    "MEC-0066": "The GB Continuous Intraday Market is Nord Pool's continuous intraday trading offer for GB, a market where orders are matched automatically as soon as concurring orders are registered. Orders are ranked by price and then by time of registration, and prices are quoted in GBP per MWh. Nord Pool states that its intraday markets run 24 hours a day all year; traders need Nord Pool membership and a portfolio for each market, and use the Intraday Web interface or the Intraday API.",
}
w("DESCRIPTION.csv", "mechanism_id,summary_paragraph,record_status,last_verified_date,last_verified_by".split(","), [(k, v, "proposed", "", "") for k, v in desc.items()])

c = []
n = 944


def cit(k, s, loc, conf, note, t="description", f="summary_paragraph", sup="supports"):
    global n
    c.append(("CIT-%06d" % n, t, k, f, s, loc, sup, conf, note))
    n += 1


cit("MEC-0026", "SRC-0037", "Page body", "high", "Continuously open online auction run by NESO; bids and offers per half-hour period; gate closure then selection by price and technical parameters; Bid Offer Acceptances instruct output changes.")
cit("MEC-0026", "SRC-0193", "Page body", "medium", "BM Units are the units of trade; bids and offers go to BSC Central Services; imbalance settlement compares contracted and metered volumes. The page does not describe selection or acceptances.")
cit("MEC-0033", "SRC-0041", "Paras 2.13 and 3.3; section 1 OTC volume figures", "medium", "OTC data covers trades with physical delivery; OTC bilateral trading counted among venues for liquidity; financial trades historically negligible; OTC volumes falling, especially curve products.")
cit("MEC-0034", "SRC-0041", "Paras 2.13 and 2.14", "high", "OTC Financial trades involve no physical delivery and hedge against spot prices; historically negligible against OTC Physical in GB and most of Europe; Ofgem invites feedback on their role in GB.")
cit("MEC-0057", "SRC-0194", "GB 30 min Intraday coupled auctions with Ireland; timing diagram", "high", "Blind auction twice a day; order book opens 14 days ahead; GB IDA1 closes 17:30, results 18:00 (GMT/BST); 30 min contracts; GBP -450 to 4500; price tick 0.01, volume tick 0.1 MW; ECC settlement.")
cit("MEC-0058", "SRC-0194", "GB 30 min Intraday coupled auctions with Ireland; timing diagram", "high", "GB IDA2 closes 08:00, results 08:30 (GMT/BST); same price limits and ticks as IDA1; ECC settlement.")
cit("MEC-0059", "SRC-0194", "Local GB 60 min Day-Ahead Auction section", "high", "Decoupled from SDAC since 31 Dec 2020; moved from 11:00 to 09:20 GMT; results from 09:30 GMT; limits -9000 to 9000 GBP/MWh; tick 0.01.")
cit("MEC-0060", "SRC-0194", "Local GB 30 min Day-Ahead Auction section", "high", "30 min auction at 15:30 GMT; results from 15:45 GMT; limits -500 to 6000 GBP/MWh; allows half-hour contract trading and arbitrage.")
cit("MEC-0061", "SRC-0194", "Intraday continuous section", "high", "M7 system; 24/7; GB lead time 15 minutes for 30-minute contracts; GB 30-minute contracts only; GB limits -500 to 6000; ECC nominates to the TSO.")
cit("MEC-0064", "SRC-0060", "Article body", "high", "Two daily auctions between GB and SEM over Moyle and East-West; IDA1 gate closure 18:30 CET, results 19:00 CET, full next day; curve, block and exclusive orders.")
cit("MEC-0064", "SRC-0195", "Sections 1, 2.1 and 7.1-7.2", "medium", "SEM-GB IDA1 and IDA2 are the GB Market intraday auctions; GB prices in GBP/MWh; price from intersection of aggregated bid and offer curves. Section 7.3 names the social-welfare algorithm for SIDC auctions only, so no algorithm is claimed for SEM-GB.")
cit("MEC-0065", "SRC-0060", "Article body", "high", "IDA2 gate closure 09:00 CET, results 09:30 CET, delivery 12:00 to 24:00; same order types.")
cit("MEC-0065", "SRC-0195", "Sections 1, 2.1 and 7.1-7.2", "medium", "As MEC-0064: GB Market auction, GBP/MWh, price from the crossing of aggregated curves.")
cit("MEC-0066", "SRC-0008", "Page body", "medium", "Nord Pool offers GB intraday trading; markets run 24/7 all year; membership and a portfolio per market; access via Intraday Web or API. The page links to GB only indirectly.")
cit("MEC-0066", "SRC-0195", "Sections 1.1, 2.1-2.2", "high", "Continuous trading matches orders automatically when concurring orders are registered; ranked by price then time; GB order prices in GBP per MWh.")
w("CITATIONS.csv", "citation_id,table_name,record_key,field_name,source_id,locator,support,confidence,quote_or_note".split(","), c)
print(n - 1)
