"""Build the R-067 drafts (Capacity Market auction history on MEC-0029).
Writes research/drafts/R-067/*.csv and optional/. Reads CSV/ for headers only.
Run: python research/drafts/R-067/build_r067.py
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
OPT = os.path.join(HERE, 'optional')
os.makedirs(OPT, exist_ok=True)
TODAY = '2026-12-15'
OGL = ('GOV.UK footer says content is available under the Open Government Licence v3.0 except where otherwise '
       'stated (Crown copyright).')
OFG = ('Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), '
       'except logos and third-party material (https://www.ofgem.gov.uk/copyright).')


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') for h in hdr])
    print('wrote', os.path.relpath(path, ROOT), len(rows))


A = 'https://assets.publishing.service.gov.uk/media/'
G = 'https://www.gov.uk/government/publications/'
SRCS = []
_s = [650]


def src(title, url, pub, ver, notes, ofgem=False):
    sid = 'SRC-%04d' % _s[0]
    _s[0] += 1
    SRCS.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type='other',
                     version_or_date=ver, accessed_date=TODAY, archive_url='', notes=notes,
                     reuse_terms=OFG if ofgem else OGL))
    return sid


def mon(title, path, page, ver, what):
    return src(title, A + path, 'ORG-0007', ver,
               'Written by Deloitte LLP as Auction Monitor for the EMR Delivery Body; published on GOV.UK (page: %s%s). %s' % (G, page, what))


M = {}
M['T4_2014'] = mon('T-4 Capacity Market auction report 2014 (Auction Monitor, delivery year 2018/19)', '5a81513fe5274a2e87dbcf6e/t4_cm_auction_2014.pdf', 't-4-capacity-market-auction-2014-auction-monitor-report', '2015-01-02', 'Auction 16 to 18 December 2014: clearing round, clearing price and aggregate capacity awarded.')
M['T4_2015'] = mon('Auction monitor report for the T-4 Capacity Market Auction 2015 (delivery year 2019/20)', '5a7f7ce740f0b6230268fcb7/CM_AM_Assurance_Report_T-4_CM_Auction_2015__Final_1.pdf', 't-4-capacity-market-auction-2015-auction-monitor-report', '2016-01-07', 'Auction 8 to 10 December 2015.')
M['T4_2016'] = mon('Auction monitor report for the T-4 Capacity Market Auction 2016 (delivery year 2020/21)', '5a7f98c7ed915d74e33f7675/T-4_Capacity_Market_Auction_2016_Auction_Monitor_Report_for_publishing.pdf', 't-4-capacity-market-auction-2016-auction-monitor-report', '2016-12-16', 'Auction 6 to 9 December 2016.')
M['T4_2017'] = mon('2017 T-4 Capacity Auction for delivery year 2021 to 2022: Auction Monitor report', '5b3f541ced915d39deab9422/Auction_Monitor_report_T-4_2017_for_Delivery_2021_2022__1_.pdf', 'capacity-market-auction-auction-monitors-reports-for-2018-to-2019-and-2021-to-2022', '2018-07-09', 'Auction 6 to 8 February 2018.')
M['T1_2017'] = mon('2017 T-1 Capacity Auction for delivery year 2018 to 2019: Auction Monitor report', '5b3f53eee5274a377c1fc2d8/Auction_Monitor_Report_T-1_2017_for_delivery_2018_2019.pdf', 'capacity-market-auction-auction-monitors-reports-for-2018-to-2019-and-2021-to-2022', '2018-07-09', 'Auction 30 January to 1 February 2018.')
M['T1_2018'] = mon('2018 Year Ahead Capacity Auction (T-1) Delivery Year 2019/20: Auction Monitor report', '68149a9ca87f19ba7b3a82a7/capacity-auction-monitor-report-t1-delivery-year-2019-2020.pdf', 'capacity-market-auction-auction-monitor-reports-for-t-1-auction-for-2019-to-2020', '2019-07-11', 'Auction 11 to 12 June 2019. The PDF text layer has spaced-out letters; read after removing the spaces.')
M['T3_2019'] = mon('2019 three years ahead Capacity Auction (T-3) delivery year 2022 to 2023: auction monitor report', '5e418622ed915d091db899af/T-3_2020_for_delivery_2021_22_Auction_Monitor_Report_Final_v1.pdf', 'capacity-market-auction-auction-monitor-report-for-t-3-auction-for-2022-to-2023', '2020-02-10', 'Auction 30 to 31 January 2020. The file name says 2021_22 but the report and page are for delivery year 2022/23.')
M['T1_2019'] = mon('2019 year ahead capacity auction (T-1) delivery year 2020 to 2021: Auction Monitor Report', '5e45460ded915d4ff4ba9f6d/T-1_2020_for_delivery_2020_21_Auction_Monitor_Report.pdf', 'capacity-market-auction-auction-monitor-report-for-t-1-auction-for-2020-to-2021', '2020-02-14', 'Auction 6 to 7 February 2020.')
M['T4_2019'] = mon('2019 four year ahead Capacity Auction (T-4) Delivery Year 2023 to 2024: auction monitor report', '5e6a43d0d3bf7f269dbeeefa/Auction_Monitor_Report_-_T-4_2020.pdf', 'capacity-market-auction-auction-monitor-report-for-t-4-auction-for-2023-to-2024', '2020-03-12', 'Auction 5 to 6 March 2020.')
M['T1_2020'] = mon('2020 one year ahead capacity auction (T-1) delivery year 2021 to 2022: Auction Monitor report', '6045d3b8d3bf7f1d0fdfd450/T-1_2020_for_delivery_2021_22_Auction_Monitor_Report_Accessibility_Final.pdf', 'capacity-market-auction-auction-monitor-report-for-t-1-auction-for-2021-to-2022', '2021-03-08', 'Auction held 2 March 2021.')
M['T4_2020'] = mon('2020 four years ahead capacity auction (T-4) delivery year 2024 to 2025: Auction Monitor report', '604f8e33e90e077fe16cfa1b/T-4_2020_for_delivery_2024_25_Auction_Monitor_Report.pdf', 'capacity-market-auction-auction-monitor-report-for-t-4-auction-for-2024-to-2025', '2021-03-15', 'Auction 9 to 10 March 2021. The GOV.UK attachment title says T-1 but the report is the T-4.')
M['T4_2022'] = mon('Auction Monitor report for 4 year ahead Capacity Auction (T-4), delivery year 2026 to 2027', '681356eb70b095d0d7011811/capacity-auction-monitor-report-t4-delivery-year-2026-2027.pdf', 'capacity-market-auction-auction-monitor-report-for-t-4-auction-for-2026-to-2027', '2023-02-24', 'Auction held 21 February 2023.')
M['T1_2022'] = mon('Auction Monitor report for 1 year ahead Capacity Auction (T-1), delivery year 2023 to 2024', '63ef8f22e90e077bb13a6567/auction-monitor-report-t1-delivery-year-2023-2024.pdf', 'capacity-market-auction-auction-monitor-report-for-t-1-auction-for-2023-to-2024', '2023-02-17', 'Auction held 14 February 2023.')
M['T4_2023'] = mon('2023 four year ahead Capacity Auction (T-4) delivery year 2027 to 2028: Auction Monitor report', '65e7a1bf08eef600155a561c/t4-2023-for-delivery-2027-2028-auction-monitor-report.pdf', 'capacity-market-auction-auction-monitor-report-for-t-4-auction-for-2027-to-2028', '2024-03-15', 'Auction held 27 February 2024.')
M['T1_2023'] = mon('2023 one year ahead capacity auction (T-1) delivery year 2024 to 2025: Auction Monitor report', '65dd9bcccf7eb10011f57f6c/capacity-market-auction-monoitor-report-t1-2023.pdf', 'capacity-market-auction-auction-monitor-report-for-t-1-auction-for-2024-to-2025', '2024-02-27', 'Auction held 20 February 2024.')
M['T4_2024'] = mon('2024 four year ahead Capacity Auction (T-4) delivery year 2028 to 2029: Auction Monitor report', '67d44b1db1e34f07631b5bf8/t4-2024-for-delivery-2028-2029-auction-monitor-report.pdf', 'capacity-market-auction-auction-monitor-report-for-t-4-auction-for-2028-to-2029', '2025-03-17', 'Auction held 11 March 2025.')
M['T1_2024'] = mon('2024 one year ahead capacity auction (T-1) Delivery Year 2025 to 2026: Auction Monitor report', '67d02232ad017430364eeed8/t-1-2024-for-delivery-2025-2026-auction-monitor-report.pdf', 'capacity-market-t-1-auction-monitor-report-for-2025-to-2026-delivery-year', '2025-03-11', 'Auction 4 to 5 March 2025.')
M['EA'] = mon('Supplementary (Early) Capacity Auction 2017 auction monitor report (delivery year 2017/18)', '5a7f4fc340f0b6230268ebbc/EA_2017_Auction_Monitor_Report.pdf', 'supplementary-capacity-auction-2017-auction-monitor-report', '2017-02-24', 'Early Auction 31 January to 3 February 2017.')
M['TA16'] = mon('TA Auction Monitor report (Transitional Arrangements auction 2016, delivery year 2016/17)', '5a814d4ae5274a2e87dbce12/CM_AM_Assurance_Report_Transitional_Auction_2016_no_pass.pdf', 'transitional-arrangements-capacity-market-auction-2016-final-results', '2016-02-08', 'Transitional Arrangements auction 26 to 27 January 2016.')
M['TA17'] = mon('The Transitional Capacity Auction for Delivery in 2017/18 - Auction Monitor Report', '5a81dec540f0b623026999a8/TA_2017_Auction_Monitor_Report.pdf', 'transitional-arrangements-auction-2017-auction-monitor-report', '2017-04-12', 'Transitional Arrangements auction held 22 March 2017.')

OF = 'https://www.ofgem.gov.uk/'


def ofg(title, url, ver, notes):
    return src(title, url, 'ORG-0008', ver, 'Ofgem annual report on the operation of the Capacity Market. ' + notes, ofgem=True)


O = {}
O['1718'] = ofg('Annual Report on the Operation of the Capacity Market in 2017/18', OF + 'system/files/docs/2018/08/20180802_annual_report_on_the_operation_of_cm_2017-18_final.pdf', '2018-08', 'Used for the 2017 T-4 (delivery year 2021/22) and 2017 T-1 (2018/19) target volumes and price cap. Ofgem reports are labelled by the year they cover, not by delivery year.')
O['1819'] = ofg('Annual Report on the Operation of the Capacity Market in 2018/19', OF + 'sites/default/files/docs/2020/03/2018-19_annual_report_on_the_operation_of_cm.pdf', '2020-03', 'Used for the 2018 T-1 (delivery year 2019/20) target and price cap. Its history table gives 2 January 2015 for the first T-4 auction, which is the monitor report publication date; the clearing round closed on 18 December 2014.')
O['2021'] = ofg('Annual Report on the Operation of the Capacity Market in 2020/21 and 2021/22', OF + 'sites/default/files/2022-08/Annual%20Report%20on%20the%20Operation%20of%20CM%202020-21%20and%202021-22_Final_with_Accessibility-Adressed.pdf', '2022-08', 'Covers the March 2021 T-4 (2024/25) and T-1 (2021/22) and the February 2022 T-4 (2025/26) and T-1 (2022/23). No Auction Monitor report for the February 2022 auctions was found on GOV.UK, so this report is the source for their price, volume and target.')
O['2223'] = ofg('Annual Report on the Operation of the Capacity Market in 2022/23', OF + 'sites/default/files/2023-08/Final%20Annual%20Report%20on%20the%20Operation%20of%20the%20Capacity%20Market%20in%202022-23.pdf', '2023-08', 'Used for the February 2023 T-4 (2026/27) and T-1 (2023/24) target volumes and price cap.')
O['2324'] = ofg('Final Annual Report on the operation of the Capacity Market in 2023/24', 'https://ofgem.gov.uk/sites/default/files/2024-08/Final_Annual_Report_on_the_operation_of_the_Capacity_Market_in_2023_24.pdf', '2024-08', 'Used for the February 2024 T-4 (2027/28) and T-1 (2024/25) target volumes and price cap.')
O['2425'] = ofg('Annual report on the operation of the Capacity Market in 2024/25', OF + 'sites/default/files/2025-09/annual-report-capacity-market-operations-2024-25.pdf', '2025-09', 'Used for the March 2025 T-4 (2028/29) and T-1 (2025/26) target volumes and price cap.')
O['2526'] = ofg('Annual report on the operation of the Capacity Market in 2025/26', OF + 'sites/default/files/2026-09/Annual-report-on-the-operation-of-the-capacity-market-in-2025-26.pdf', '2026-09', 'Historical overview tables 1 to 4 list every T-4/T-3, T-1, Transitional Arrangement and Early auction with a conclusion date and clearing price; used for the dates of the February 2022 auctions and as a cross-check on all prices.')

# ---------------- SUB_MARKET (SUB-000350..352)
SUBS = [
    dict(sub_market_id='SUB-000350', mechanism_id='MEC-0029', sub_market_type='auction_window', name='T-3 auction',
         procurement_lead_time='P3Y', status='closed', status_as_of=TODAY,
         notes='One T-3 auction only (held 30 to 31 January 2020, for delivery year 2022/23), run in place of the 2018 T-4 auction, which was suspended. Later auctions are T-4 and T-1.'),
    dict(sub_market_id='SUB-000351', mechanism_id='MEC-0029', sub_market_type='auction_window', name='Early Auction',
         procurement_lead_time='', status='closed', status_as_of=TODAY,
         notes='One-year-ahead auction introduced by BEIS in 2017 to procure additional capacity for delivery year 2017/18; held 31 January to 3 February 2017 (called the Supplementary Capacity Auction on GOV.UK). One auction only.'),
    dict(sub_market_id='SUB-000352', mechanism_id='MEC-0029', sub_market_type='auction_window', name='Transitional Arrangements auction',
         procurement_lead_time='', status='closed', status_as_of=TODAY,
         notes='Two auctions (January 2016 for delivery year 2016/17; March 2017 for 2017/18) that gave targeted support to demand-side response ahead of full Capacity Market delivery in 2018/19.'),
]
for s in SUBS:
    s['record_status'] = 'proposed'


def dy(y):
    a = int(y[:4])
    return '%d-10-01' % a, '%d-09-30' % (a + 1)


RND = 'Confirmation of the list of Bidders to be awarded Capacity Agreements'
T21 = 'paras 4.26 and 4.27 (price, volume); date from the 2025/26 report table 1'
T1_22 = 'paras 4.40 and 4.41; date from the 2025/26 report table 2'
AUC = [
    ('SUB-000002', '2018/19', '2014-12-18', '19.40', '49258.938', 'mw', M['T4_2014'], RND, 'Auction 16 to 18 December 2014, clearing round 12.'),
    ('SUB-000002', '2019/20', '2015-12-10', '18.00', '46353.569', 'mw', M['T4_2015'], RND, 'Auction 8 to 10 December 2015, clearing round 12.'),
    ('SUB-000002', '2020/21', '2016-12-09', '22.50', '52425.302', 'mw', M['T4_2016'], RND, 'Auction 6 to 9 December 2016, clearing round 11.'),
    ('SUB-000002', '2021/22', '2018-02-08', '8.40', '50410.119', 'mw', M['T4_2017'], RND, 'Auction 6 to 8 February 2018, clearing round 14.'),
    ('SUB-000350', '2022/23', '2020-01-31', '6.44', '45058.832', 'mw', M['T3_2019'], RND, 'T-3 auction 30 to 31 January 2020, clearing round 14.'),
    ('SUB-000002', '2023/24', '2020-03-06', '15.97', '43748.988', 'mw', M['T4_2019'], RND, 'Auction 5 to 6 March 2020, clearing round 12.'),
    ('SUB-000002', '2024/25', '2021-03-10', '18.00', '40819.895', 'mw', M['T4_2020'], RND, 'Auction 9 to 10 March 2021, clearing round 12.'),
    ('SUB-000002', '2025/26', '2022-02-22', '30.59', '42.4', 'gw', O['2021'], T21, 'Cleared in round 9; volume stated as approximately 42.4 GW awarded (Ofgem rounding; no Auction Monitor report found for this auction).'),
    ('SUB-000002', '2026/27', '2023-02-21', '63.00', '43000.955', 'mw', M['T4_2022'], RND, 'Auction held 21 February 2023, clearing round 3.'),
    ('SUB-000002', '2027/28', '2024-02-27', '65.00', '42830.829', 'mw', M['T4_2023'], RND, 'Auction held 27 February 2024, clearing round 2.'),
    ('SUB-000002', '2028/29', '2025-03-11', '60.00', '43055.073', 'mw', M['T4_2024'], RND, 'Auction held 11 March 2025, clearing round 3.'),
    ('SUB-000001', '2018/19', '2018-02-01', '6.00', '5782.892', 'mw', M['T1_2017'], RND, 'Auction 30 January to 1 February 2018, clearing round 14.'),
    ('SUB-000001', '2019/20', '2019-06-12', '0.77', '3626.196', 'mw', M['T1_2018'], RND, 'Auction 11 to 12 June 2019, clearing round 15 (postponed from January 2019).'),
    ('SUB-000001', '2020/21', '2020-02-07', '1.00', '1024.409', 'mw', M['T1_2019'], RND, 'Auction 6 to 7 February 2020, clearing round 15.'),
    ('SUB-000001', '2021/22', '2021-03-02', '45.00', '2252.116', 'mw', M['T1_2020'], RND, 'Auction held 2 March 2021, clearing round 6.'),
    ('SUB-000001', '2022/23', '2022-02-15', '75.00', '4.996', 'gw', O['2021'], T1_22, 'Cleared in round 1 at the price cap; 4.996 GW awarded, below the 5.361 GW target because less capacity entered than the target (no Auction Monitor report found for this auction).'),
    ('SUB-000001', '2023/24', '2023-02-14', '60.00', '5782.777', 'mw', M['T1_2022'], RND, 'Auction held 14 February 2023, clearing round 3.'),
    ('SUB-000001', '2024/25', '2024-02-20', '35.79', '7639.609', 'mw', M['T1_2023'], RND, 'Auction held 20 February 2024, clearing round 8.'),
    ('SUB-000001', '2025/26', '2025-03-05', '20.00', '7936.289', 'mw', M['T1_2024'], RND, 'Auction 4 to 5 March 2025, clearing round 11.'),
    ('SUB-000351', '2017/18', '2017-02-03', '6.95', '54433.634', 'mw', M['EA'], RND, 'Early Auction 31 January to 3 February 2017, clearing round 14.'),
    ('SUB-000352', '2016/17', '2016-01-27', '27.50', '802.710', 'mw', M['TA16'], RND, 'Transitional Arrangements auction 26 to 27 January 2016, clearing round 5.'),
    ('SUB-000352', '2017/18', '2017-03-22', '45.00', '312.171', 'mw', M['TA17'], RND, 'Transitional Arrangements auction held 22 March 2017, clearing round 6.'),
]
TGT = [
    ('SUB-000002', '2021/22', '49.2', 'gw', O['1718'], 'para 3.1', 'Final target volume for the 2017 T-4 auction.'),
    ('SUB-000002', '2024/25', '40.1', 'gw', O['2021'], 'para 3.6', 'Target level of capacity for the March 2021 T-4 auction.'),
    ('SUB-000002', '2025/26', '42.1', 'gw', O['2021'], 'para 3.28', 'Target level of capacity for the February 2022 T-4 auction.'),
    ('SUB-000002', '2026/27', '43.9', 'gw', O['2223'], 'para 3.6', 'Target level of capacity for the February 2023 T-4 auction.'),
    ('SUB-000002', '2027/28', '44.0', 'gw', O['2324'], 'para 3.5', 'Target level of capacity for the February 2024 T-4 auction.'),
    ('SUB-000002', '2028/29', '43.7', 'gw', O['2425'], 'para 3.5', 'Central target capacity for the March 2025 T-4 auction.'),
    ('SUB-000001', '2018/19', '4.9', 'gw', O['1718'], 'para 4.1', 'Final target volume for the 2017 T-1 auction.'),
    ('SUB-000001', '2019/20', '3684', 'mw', O['1819'], 'para 3.7', 'Target capacity for the 2018 T-1 auction (3,684 MW).'),
    ('SUB-000001', '2021/22', '2.4', 'gw', O['2021'], 'para 3.17', 'Target level of capacity for the March 2021 T-1 auction.'),
    ('SUB-000001', '2022/23', '5.361', 'gw', O['2021'], 'para 4.41', 'Target set by the Secretary of State on 21 January 2022 (originally 4.5 GW, then 4.7 GW).'),
    ('SUB-000001', '2023/24', '5.8', 'gw', O['2223'], 'para 3.16', 'Target level of capacity for the February 2023 T-1 auction.'),
    ('SUB-000001', '2024/25', '7.7', 'gw', O['2324'], 'para 3.16', 'Target level of capacity for the February 2024 T-1 auction.'),
    ('SUB-000001', '2025/26', '7.5', 'gw', O['2425'], 'para 3.16', 'Target level of capacity for the March 2025 T-1 auction.'),
]
CAP = [
    ('SUB-000002', '2021/22', O['1718'], 'para 3.1'), ('SUB-000001', '2018/19', O['1718'], 'para 4.1'),
    ('SUB-000001', '2019/20', O['1819'], 'para 4.2'), ('SUB-000002', '2024/25', O['2021'], 'para 4.1'),
    ('SUB-000001', '2021/22', O['2021'], 'para 4.15'), ('SUB-000002', '2025/26', O['2021'], 'para 4.26'),
    ('SUB-000001', '2022/23', O['2021'], 'para 4.40'), ('SUB-000002', '2026/27', O['2223'], 'para 4.1'),
    ('SUB-000001', '2023/24', O['2223'], 'para 4.16'), ('SUB-000002', '2027/28', O['2324'], 'para 4.1'),
    ('SUB-000001', '2024/25', O['2324'], 'para 4.16'), ('SUB-000002', '2028/29', O['2425'], 'para 4.1'),
    ('SUB-000001', '2025/26', O['2425'], 'para 4.15'),
]

PARS = []
CITS = []
MILS = []
MILS_OPT = []
CITS_OPT = []
_p = [600]
_c = [5500]
_m = [200]
NAME = {'SUB-000001': 'T-1', 'SUB-000002': 'T-4', 'SUB-000350': 'T-3', 'SUB-000351': 'Early Auction', 'SUB-000352': 'Transitional Arrangements'}


def cit(table, key, field, s, loc, conf, note, opt=False):
    if opt:
        cid = 'CIT-%06d' % (9900 + len(CITS_OPT) + 1)
        CITS_OPT.append(dict(citation_id=cid, table_name=table, record_key=key, field_name=field, source_id=s, locator=loc,
                             support='supports', confidence=conf, quote_or_note=note))
    else:
        CITS.append(dict(citation_id='CIT-%06d' % _c[0], table_name=table, record_key=key, field_name=field, source_id=s,
                         locator=loc, support='supports', confidence=conf, quote_or_note=note))
        _c[0] += 1


def par(sub, parameter, y, value, unit, asof, s, note):
    pid = 'PAR-%06d' % _p[0]
    _p[0] += 1
    vf, vt = dy(y)
    PARS.append(dict(parameter_value_id=pid, mechanism_id='MEC-0029', sub_market_id=sub, parameter=parameter,
                     qualifier='delivery year ' + y, value=value, unit=unit, valid_from=vf, valid_to=vt,
                     as_of_date=asof, value_status='final', source_id=s, notes=note, record_status='proposed'))
    return pid


for sub, y, d, price, mw, unit, s, loc, note in AUC:
    ofg_src = (s == O['2021'])
    p1 = par(sub, 'clearing_price', y, price, 'gbp_per_kw_year', d, s, note)
    cit('parameter_values', p1, 'value', s, loc, 'high', 'Clearing price GBP %s per kW per year, %s auction for delivery year %s.' % (price, NAME[sub], y))
    cit('parameter_values', p1, 'as_of_date', O['2526'] if ofg_src else s, 'Table 1 or 2 (conclusion date)' if ofg_src else 'Clearing round close time',
        'medium' if ofg_src else 'high', 'Auction concluded on %s.' % d)
    p2 = par(sub, 'capacity_procured', y, mw, unit, d, s,
             'De-rated capacity awarded agreements (aggregate bidding capacity at the clearing price).' if unit == 'mw' else note)
    cit('parameter_values', p2, 'value', s, loc, 'high' if unit == 'mw' else 'medium',
        'Capacity awarded: %s %s%s.' % (mw, unit.upper(), '' if unit == 'mw' else ' as rounded by Ofgem'))
    if sub != 'SUB-000352':
        m = 'MIL-%06d' % _m[0]
        _m[0] += 1
        MILS.append(dict(milestone_id=m, mechanism_id='MEC-0029', sub_market_id=sub, milestone_type='auction_held', milestone_date=d,
                         date_precision='day', date_status='actual', source_id=O['2526'] if ofg_src else s,
                         notes='%s auction for delivery year %s: clearing round closed on this date.' % (NAME[sub], y), record_status='proposed'))
        cit('milestone', m, 'milestone_date', O['2526'] if ofg_src else s, 'Table 1 or 2' if ofg_src else RND,
            'medium' if ofg_src else 'high', 'Auction concluded on %s.' % d)
    else:
        m = 'MIL-%06d' % (9900 + len(MILS_OPT) + 1)
        MILS_OPT.append(dict(milestone_id=m, mechanism_id='MEC-0029', sub_market_id=sub, milestone_type='auction_held', milestone_date=d,
                             date_precision='day', date_status='actual', source_id=s,
                             notes='Transitional Arrangements auction for delivery year %s: clearing round closed on this date.' % y,
                             record_status='proposed'))
        cit('milestone', m, 'milestone_date', s, RND, 'high', 'Auction concluded on %s.' % d, opt=True)
for sub, y, v, unit, s, loc, note in TGT:
    p = par(sub, 'target_capacity', y, v, unit, '', s, note)
    cit('parameter_values', p, 'value', s, loc, 'high', note)
for sub, y, s, loc in CAP:
    p = par(sub, 'price_cap', y, '75', 'gbp_per_kw_year', '', s, 'Auction price cap stated for this auction.')
    cit('parameter_values', p, 'value', s, loc, 'high', 'Auction price cap GBP 75 per kW per year.')

cit('sub_market', 'SUB-000350', 'name', M['T3_2019'], 'title', 'high', 'Report is for the 2019 three-years-ahead (T-3) auction, delivery year 2022/23.')
cit('sub_market', 'SUB-000350', 'procurement_lead_time', M['T3_2019'], 'title', 'high', 'Three years ahead of the delivery year.')
cit('sub_market', 'SUB-000350', 'status', O['2526'], 'para 1.20 and table 1', 'medium', 'Only one T-3 auction listed (delivery year 2022/23); none after.')
cit('sub_market', 'SUB-000350', 'notes', O['2526'], 'para 1.20', 'high', 'The 2018 T-4 auction was suspended and a T-3 auction scheduled in its place for 2022/23.')
cit('sub_market', 'SUB-000351', 'name', M['EA'], 'title', 'high', 'Report names the Early Auction (EA).')
cit('sub_market', 'SUB-000351', 'status', O['2526'], 'para 1.23 and table 4', 'medium', 'One Early Auction, held 2017 for 2017/18.')
cit('sub_market', 'SUB-000351', 'notes', O['2526'], 'para 1.23', 'high', 'Introduced by BEIS in 2017 as an additional one-year-ahead auction for 2017/18.')
cit('sub_market', 'SUB-000351', 'notes', M['EA'], RND, 'high', 'Auction started 31 January 2017; clearing round closed 3 February 2017.')
cit('sub_market', 'SUB-000352', 'name', M['TA16'], 'title', 'high', 'Report is for the Transitional Arrangements (TA) auction 2016.')
cit('sub_market', 'SUB-000352', 'status', O['2526'], 'para 1.22 and table 3', 'medium', 'Two TA auctions listed (2016/17 and 2017/18); none since.')
cit('sub_market', 'SUB-000352', 'notes', O['2526'], 'para 1.22', 'high', 'Purpose: targeted support for DSR before full delivery in 2018/19.')

write(os.path.join(HERE, 'SOURCES.csv'), header('SOURCES'), SRCS)
write(os.path.join(HERE, 'SUB_MARKET.csv'), header('SUB_MARKET'), SUBS)
write(os.path.join(HERE, 'PARAMETER_VALUES.csv'), header('PARAMETER_VALUES'), PARS)
write(os.path.join(HERE, 'MILESTONE.csv'), header('MILESTONE'), MILS)
write(os.path.join(HERE, 'CITATIONS.csv'), header('CITATIONS'), CITS)
write(os.path.join(OPT, 'MILESTONE_TA.csv'), header('MILESTONE'), MILS_OPT)
write(os.path.join(OPT, 'CITATIONS_TA.csv'), header('CITATIONS'), CITS_OPT)
print('last ids: PAR', _p[0] - 1, 'CIT', _c[0] - 1, 'MIL', _m[0] - 1, 'SRC', _s[0] - 1)
