import csv
D = 'c:/Users/richn/code/GBPowerMarkets/research/drafts/R-006/batch3/'
T = '2026-11-24'


def w(name, hdr, rows):
    with open(D + name, 'w', encoding='utf-8-sig', newline='') as f:
        c = csv.writer(f, lineterminator='\r\n')
        c.writerow(hdr)
        c.writerows(rows)


NR = 'Terms not checked in this run (R-019).'
NESO = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site '
        'content; copies for own use only. Facts and links only; definitions are paraphrased.')
src = [
 ['SRC-0215', 'ICE Futures Europe Circular 25/144: Change of Minimum Trade Size of UK Electricity Futures and Delisting of UK Spark Spreads', 'ORG-0013', 'https://www.ice.com/publicdocs/circulars/25144.pdf', 'primary', 'other', '2025-12-01', T, '',
  'Exchange notice of 1 December 2025: minimum trade size of UBL and UPL futures falls from 3 lots to 1 lot from 30 January 2026 (subject to regulatory processes); UK Spark Spread trade facility discontinued at close of business on 12 December 2025, to allow a future relaunch. Read 24 November 2026.', NR],
 ['SRC-0216', 'EEX Customer Information: EEX Renewable Power Futures: Top-to-Bottom (TB) Power Futures confirmed for 21 September 2026 launch', 'ORG-0012', 'https://www.eex.com/fileadmin/Global/News/EEX/EEX_Customer_Information/2026/20260911_EEX_Customer_Information_-_Renewable_Power_Future_Update.pdf', 'primary', 'other', '2026-09-11', T, '',
  'Exchange notice of 11 September 2026 confirming the go-live of the full suite of TB power futures on 21 September 2026; solar block futures delayed. Read 24 November 2026.', NR],
 ['SRC-0217', 'EEX Group Volumes October 2026', 'ORG-0012', 'https://www.eex.com/fileadmin/Global/News/EEX/EEX_Press_Release/2026/261106_EEX_Group_Volumes_Oct_2026.pdf', 'primary', 'other', '2026-11-06', T, '',
  'Monthly volume table with a GB Power Futures line for October 2026 and October 2025 (not split into base, peak or TB2). Read 24 November 2026.', NR],
 ['SRC-0218', 'EEX Renewable Energy Hedging (EEX web page)', 'ORG-0012', 'https://www.eex.com/de/markets/power/renewable-energy-hedging', 'primary', 'webpage', '', T, '',
  'Lists GB TB2 futures (reference EPEX SPOT GB 60-minute auction, GBP/MWh, cash settled, maturities current plus 9 months, 11 quarters, 6 years) without a launch date or a status statement. Read 24 November 2026.', NR],
 ['SRC-0219', 'EPEX SPOT Annual Trading Results of 2025 (press release)', 'ORG-0010', 'https://www.epexspot.com/sites/default/files/download_center_files/2026-01-19_EPEX%20SPOT_Annual%20Power%20Trading%20Results%202025_final_0.pdf', 'primary', 'other', '2026-01-19', T, '',
  'Annual results: GB total with GB Day-Ahead auction (DAA1), GB 30 min Day-Ahead auction (DAA2), GB intraday continuous and GB intraday auction volumes for 2025, and 2025 average prices for GB, GB Half-Hour, GB IDA1 and GB IDA2. The table layout does not extract cleanly, so figures are not stored. Read 24 November 2026.', NR],
 ['SRC-0220', 'Nord Pool Day-ahead Market Regulations, GB Market', 'ORG-0011', 'https://nordpoolgroup.com/49b336/globalassets/download-center/rules-and-regulations/day-ahead-market-regulations---gb-market.pdf', 'primary', 'rulebook', '2024-05-13 (effective date)', T, '',
  'Rulebook: in the GB Market the Day-ahead Market offers Trading through the GB Auction and the Half-hourly Auction, each with its own Gate Closure and price report. File modified 29 October 2025. Read 24 November 2026.', NR],
 ['SRC-0221', 'Nord Pool Market Monthly Report, June 2026', 'ORG-0011', 'https://www.nordpoolgroup.com/49fce6/globalassets/trading-and-services/nord-pool-market-monthly-report-june-2026.pdf', 'primary', 'other', '2026-07-09', T, '',
  'Monthly slides: GB 24% of Nord Pool day-ahead volume (74.7 TWh in total) and GB 44% of intraday auction volume (1.3 TWh in total) in June 2026; GB is not listed in the intraday continuous distribution. Not split by product. File created 9 July 2026. Read 24 November 2026.', NR],
 ['SRC-0222', 'Day-Ahead Power Exchange prices (Nord Pool) (NESO Data Portal dataset)', 'ORG-0001', 'https://www.neso.energy/data-portal/day-ahead-power-exchange-prices-nordpool', 'primary', 'dataset', '', T, '',
  'NESO dataset (published under the EU Transparency Regulation 543/2013) with a file named N2EX GB Day-Ahead Price, in GBP/MWh, updated daily; page showed the file created 14 September 2026 and last changed 6 hours before the read. Read 24 November 2026.', NESO],
 ['SRC-0223', 'Intraday Auctions Market (SEMOpx web page)', '', 'https://www.semopx.com/markets/intraday-market', 'primary', 'webpage', '', T, '',
  'SEMOpx describes three daily intraday auctions (IDA-1, IDA-2, IDA-3); IDA-1 and IDA-2 are coupled with the GB bidding area through the Moyle and EWIC interconnectors, IDA-3 is local to the SEM. Order book closes 17:30 D-1 (IDA-1), 08:00 D (IDA-2), 14:00 D (IDA-3). Page is undated. Publisher left blank: SEMOpx has no ORGANISATIONS row yet (see the proposal). Read 24 November 2026.', NR],
 ['SRC-0224', 'Nord Pool Intraday Market Regulations (September 2025 version)', 'ORG-0011', 'https://www.nordpoolgroup.com/49f00c/globalassets/download-center/rules-and-regulations/intraday-market-regulations-september-2025.pdf', 'primary', 'rulebook', '2025-09-01 (September 2025 version; file created 27 June 2025)', T, '',
  'Rulebook: in the GB Market the Intraday Auctions are between SEM and the GB Market, consisting of SEM-GB IDA1 and SEM-GB IDA2; GB order prices are quoted in GBP per MWh. The effective-date marks in the redline are partly garbled in text extraction. Read 24 November 2026.', NR],
]
w('SOURCES.csv', ['source_id','title','publisher','url','source_type','doc_type','version_or_date','accessed_date','archive_url','notes','reuse_terms'], src)

ev = {
 'MEC-0036': [('SRC-0215','Circular 25/144, UBL row of the contract table','supports','medium','ICE Futures Europe notice of 1 Dec 2025 amends the UBL minimum trade size from 30 Jan 2026, so the contract was trading and continuing at that date; no later withdrawal notice was found. The notice is a schedule, so medium.'),
              ('SRC-0010','Whole page','context','low','ICE product page lists UBL with up to 156 consecutive monthly contracts but states no status (the page for the delisted UK Spark Spread also still shows), so context only.')],
 'MEC-0038': [('SRC-0215','Circular 25/144, UPL row of the contract table','supports','medium','ICE Futures Europe notice of 1 Dec 2025 amends the UPL minimum trade size from 30 Jan 2026, so the contract was trading and continuing at that date; no later withdrawal notice was found.'),
              ('SRC-0125','Whole page','context','low','ICE product page lists UPL with a 156-month listing cycle but states no status; context only.')],
 'MEC-0040': [('SRC-0217','GB Power Futures line, October 2026','supports','medium','EEX Group monthly volumes (6 Nov 2026) report a GB Power Futures volume for October 2026; the line is not split into base, peak or TB2.'),
              ('SRC-0009','GB Power Future section','supports','medium','EEX power futures page lists a GB Power Future with tenors, tick size and cash or physical fulfilment; no status statement.')],
 'MEC-0047': [('SRC-0217','GB Power Futures line, October 2026','supports','medium','EEX Group monthly volumes (6 Nov 2026) report a GB Power Futures volume for October 2026; the line is not split into base, peak or TB2.'),
              ('SRC-0009','GB Power Future section','supports','medium','EEX power futures page lists a GB Power Future with tenors, tick size and cash or physical fulfilment; no status statement.')],
 'MEC-0057': [('SRC-0219','Intraday tables (GB intraday auction; GB IDA1 price line)','supports','medium','EPEX SPOT annual results published 19 Jan 2026 report GB intraday auction volume and a GB IDA1 average price for 2025; nothing seen about a later end. Evidence is 2025 trading.')],
 'MEC-0058': [('SRC-0219','Intraday tables (GB intraday auction; GB IDA2 price line)','supports','medium','EPEX SPOT annual results published 19 Jan 2026 report GB intraday auction volume and a GB IDA2 average price for 2025; nothing seen about a later end. Evidence is 2025 trading.')],
 'MEC-0059': [('SRC-0219','Day-ahead table (GB Day-Ahead auction DAA1; GB price line)','supports','medium','EPEX SPOT annual results published 19 Jan 2026 report GB DAA1 volume and a GB average price for 2025; nothing seen about a later end. Evidence is 2025 trading.')],
 'MEC-0060': [('SRC-0219','Day-ahead table (GB 30min Day-Ahead auction DAA2; GB Half-Hour price line)','supports','medium','EPEX SPOT annual results published 19 Jan 2026 report GB 30 min DAA2 volume and a GB Half-Hour average price for 2025, so the 30-minute auction still ran in 2025. Evidence is 2025 trading.')],
 'MEC-0061': [('SRC-0219','Intraday table (GB intraday continuous)','supports','medium','EPEX SPOT annual results published 19 Jan 2026 report GB intraday continuous volume for 2025. Evidence is 2025 trading.')],
 'MEC-0062': [('SRC-0222','Dataset file N2EX GB Day-Ahead Price','supports','high','NESO dataset of the N2EX GB day-ahead price, updated daily; created 14 Sep 2026 and changed hours before the read.'),
              ('SRC-0220','Section 1.2','supports','medium','Nord Pool GB day-ahead rulebook (effective 13 May 2024) provides trading through the GB Auction.'),
              ('SRC-0221','Day-ahead distribution slide','context','medium','GB is 24% of Nord Pool day-ahead volume in June 2026; not split between the GB (N2EX) auction and the half-hourly auction.')],
 'MEC-0063': [('SRC-0220','Sections 1.2 and 3.2','supports','low','Nord Pool GB day-ahead rulebook (effective 13 May 2024) provides the Half-hourly Auction with its own orders and price report. A rulebook shows the product exists in current rules; no 2026 result was read.'),
              ('SRC-0007','Page text','supports','low','Nord Pool day-ahead page lists a half hour auction in the UK in the present tense; the page is undated.'),
              ('SRC-0221','Day-ahead distribution slide','context','medium','GB is 24% of Nord Pool day-ahead volume in June 2026; not split by auction.')],
 'MEC-0064': [('SRC-0223','Intraday auctions description','supports','medium','SEMOpx says IDA-1 and IDA-2 are coupled with the GB bidding area through Moyle and EWIC (present tense, undated page); order book closes 17:30 D-1.'),
              ('SRC-0224','Section 1.1','supports','medium','Nord Pool Intraday Market Regulations (Sept 2025) list SEM-GB IDA1 and SEM-GB IDA2.'),
              ('SRC-0221','Intraday auctions slide','context','medium','GB is 44% of Nord Pool intraday auction volume in June 2026; not split between IDA1 and IDA2.')],
 'MEC-0065': [('SRC-0223','Intraday auctions description','supports','medium','SEMOpx says IDA-1 and IDA-2 are coupled with the GB bidding area through Moyle and EWIC (present tense, undated page); order book closes 08:00 D for IDA-2.'),
              ('SRC-0224','Section 1.1','supports','medium','Nord Pool Intraday Market Regulations (Sept 2025) list SEM-GB IDA1 and SEM-GB IDA2.'),
              ('SRC-0221','Intraday auctions slide','context','medium','GB is 44% of Nord Pool intraday auction volume in June 2026; not split between IDA1 and IDA2.')],
}
edits = []
cit = []
n = 1000
for m, items in ev.items():
    edits.append([m, 'status_as_of', '', T])
    for s, loc, sup, conf, note in items:
        cit.append([f'CIT-{n:06d}', 'mechanism', m, 'status', s, loc, sup, conf, note]); n += 1
    s0 = items[0]
    cit.append([f'CIT-{n:06d}', 'mechanism', m, 'status_as_of', s0[0], s0[1], 'supports', s0[3], 'Date the source was read.']); n += 1
extra = [
 ('MEC-0039', 'status', 'SRC-0215', 'Discontinuing UK Spark Spreads', 'context', 'high', 'ICE Futures Europe notice of 1 Dec 2025 discontinues the UK Spark Spread trade facility at close of business on 12 Dec 2025. A schedule that is now past; no source read reports it as done, so the status is unchanged (see Q1).'),
 ('MEC-0054', 'status', 'SRC-0216', 'Whole notice', 'context', 'high', 'EEX notice of 11 Sep 2026 confirms the TB power futures go-live for 21 Sep 2026. A schedule that is now past; no source read reports the launch as done, so the status is unchanged.'),
 ('MEC-0054', 'status', 'SRC-0218', 'GB row of the TBx table', 'context', 'medium', 'EEX page lists GB TB2 futures with product codes and maturities, without a launch date or a status statement.'),
]
for m, f, s, loc, sup, conf, note in extra:
    cit.append([f'CIT-{n:06d}', 'mechanism', m, f, s, loc, sup, conf, note]); n += 1
w('CITATIONS.csv', ['citation_id','table_name','record_key','field_name','source_id','locator','support','confidence','quote_or_note'], cit)
w('MECHANISM_edits.csv', ['mechanism_id','field','old_value','new_value'], edits)
mil = [
 ['MIL-000035','MEC-0039','','closed','2025-12-12','day','planned','SRC-0215','ICE Futures Europe discontinued the UK Spark Spread trade facility at close of business on 12 December 2025 (notice of 1 December 2025) to allow a relaunch with enhanced functionality. No source read reports the discontinuation as done.','proposed','',''],
 ['MIL-000036','MEC-0054','','launched','2026-09-21','day','planned','SRC-0216','EEX confirmed on 11 September 2026 that the TB power futures suite goes live on 21 September 2026 (the press release of 22 July said subject to regulatory approval). No source read reports the launch as done.','proposed','',''],
]
w('MILESTONE.csv', ['milestone_id','mechanism_id','sub_market_id','milestone_type','milestone_date','date_precision','date_status','source_id','notes','record_status','last_verified_date','last_verified_by'], mil)
w('optional/MECHANISM_edits.csv', ['mechanism_id','field','old_value','new_value'], [['MEC-0039','status','live','closed'],['MEC-0039','status_as_of','',T]])
print(len(src), len(cit), len(edits), n)
