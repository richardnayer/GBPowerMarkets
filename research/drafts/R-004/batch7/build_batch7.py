"""Build the R-004 batch 7 drafts (DESCRIPTION.csv, CITATIONS.csv) for the DSO flexibility families."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

D = {}   # mechanism_id -> (paragraph, [(source, locator, confidence, note)])

ENA_LOC = ('Section on the four legacy products, definition of {} (p.9, as read in R-008; '
           'the ENA site returned HTTP 403 in this run)')

D['MEC-0067'] = (
    "Dynamic is one of the four active power products that the Energy Networks Association defined before the 2024 "
    "alignment: the network operator buys in advance the ability to call on a provider to deliver an agreed change in "
    "output after a network abnormality. NGED's May 2026 procurement report for 2025/26 calls it a legacy ENA product "
    "and shows 93.47 MW contracted in prior years and 0.02 MW tendered and contracted in the reporting year. NGED's "
    "April 2026 statement lists only SU, SAOU_DA and OU_15 among the products it procures for 2026/27, so Dynamic is "
    "not part of that list. It has no FMR-PD standard variant.",
    [('SRC-0029', ENA_LOC.format('Dynamic'), 'medium',
      'ENA definition of Dynamic: the DNO procures ahead of time the ability of a provider to deliver an agreed change in output following a network abnormality.'),
     ('SRC-0043', 'Section 2.1 (PDF p.5) and Table 1 (PDF p.6)', 'high',
      'Report calls Dynamic a legacy ENA product; Table 1 gives 93.47 MW contracted in prior years and 0.02 MW tendered and contracted in the reporting year.'),
     ('SRC-0011', 'Section 2.2.1 and Figure 3 (PDF p.6)', 'high',
      'The 2026/27 statement lists SU, SAOU_DA and OU_15 as the products procured; Dynamic is not named.')])

D['MEC-0069'] = (
    "Restore is one of the four active power products that the Energy Networks Association defined before the 2024 "
    "alignment: after a loss of supply, the network operator instructs a provider to stay off supply, or to reconnect "
    "with lower demand or with generation, so that supplies can be restored faster. NGED's May 2026 procurement "
    "report for 2025/26 lists it as a legacy ENA product but shows no volume in any column of its summary table. "
    "NGED's April 2026 statement does not list Restore among the products it procures for 2026/27 (it names SU, "
    "SAOU_DA and OU_15). It has no FMR-PD standard variant.",
    [('SRC-0029', ENA_LOC.format('Restore'), 'medium',
      'ENA definition of Restore: following a loss of supply the DNO instructs a provider to remain off supply or reconnect with lower demand or supplying generation, to speed load restoration.'),
     ('SRC-0043', 'Section 2.1 (PDF p.5) and Table 1 (PDF p.6)', 'high',
      'Restore is in the legacy ENA product list; every volume column in Table 1 is blank (shown as a dash).'),
     ('SRC-0011', 'Section 2.2.1 and Figure 3 (PDF p.6)', 'high',
      'The 2026/27 statement lists SU, SAOU_DA and OU_15 as the products procured; Restore is not named.')])

D['MEC-0071'] = (
    "Secure is one of the four active power products that the Energy Networks Association defined before the 2024 "
    "alignment: the network operator buys in advance the ability to call on a pre-agreed change in a provider's input "
    "or output, depending on network conditions close to real time. NGED's May 2026 procurement report for 2025/26 "
    "lists it as a legacy ENA product and shows no volume in its summary table, although a few high-voltage zone "
    "entries in the same report still name Secure among their products. NGED's April 2026 statement does not list "
    "Secure among the products it procures for 2026/27 (it names SU, SAOU_DA and OU_15). The database does not map "
    "it to a single FMR-PD variant.",
    [('SRC-0029', ENA_LOC.format('Secure'), 'medium',
      'ENA definition of Secure: the DNO procures ahead of time the ability to access a pre-agreed change in provider input or output based on network conditions close to real time.'),
     ('SRC-0043', 'Table 1 (PDF p.6) and Table 3 (PDF p.6-7)', 'high',
      'Secure shows no volume in Table 1; several HV zone rows in Table 3 still list Secure among their products (0.00 MW contracted in the year).'),
     ('SRC-0011', 'Section 2.2.1 and Figure 3 (PDF p.6)', 'high',
      'The 2026/27 statement lists SU, SAOU_DA and OU_15 as the products procured; Secure is not named.')])

D['MEC-0068'] = (
    "NGED's Operational Utilisation product with a 15-minute response (OU_15) is a utilisation-only service: there is "
    "no availability payment, only a premium utilisation payment, and NGED calls on it in response to real-time "
    "network conditions. NGED describes it as supporting power restoration after rare fault conditions, keeps its "
    "price fixed rather than pay-as-clear so that it can be used quickly, and applies a 10% utilisation grace factor "
    "with a performance multiplier of 2 to under-delivery. Under FMR-PD, OU-15 means a maximum response time of 15 "
    "minutes from a real-time instruction, paid in GBP/MWh.",
    [('SRC-0011', 'Section 2.2.1 and Figure 3 (PDF p.6); section 2.3.1 (PDF p.15); section 3.2 (PDF p.21)', 'high',
      'OU_15 supports restoration after rare faults, utilisation payment only, instructed from real-time conditions, fixed price, 10% grace factor and multiplier 2.'),
     ('SRC-0026', 'Table 3, OU-15 column', 'high',
      'Utilisation-only structure, maximum response time 15 minutes, utilisation payment unit GBP/MWh, real-time instruction timing.')])

D['MEC-0070'] = (
    "NGED's Scheduled Availability + Operational Utilisation, day ahead product (SAOU_DA) pays for availability "
    "(GBP/MW/h) and for utilisation (GBP/MWh), and NGED says it was developed to support the network under specific "
    "network conditions. NGED buys the availability in its annual long-term procurement, which it plans to open in "
    "September 2026, with availability declarations in October and November and acceptances by the end of December. "
    "Utilisation is decided closer to real time and instructed through the API the day before, and under-delivery "
    "below a 5% grace factor is clawed back with a multiplier of 3, plus a monthly performance percentage on "
    "availability payments. Providers holding a long-term position can offer a lower utilisation price in the "
    "short-term market through NGED's Joint Utilisation Competition.",
    [('SRC-0011', 'Section 2.2.1 (PDF p.6); sections 2.3 and 2.3.1 (PDF p.15); section 3.3.1 (PDF p.22)', 'high',
      'SAOU_DA: availability and utilisation payments, availability bought in long-term procurement, utilisation instructed day ahead via the API; 5% grace factor and multiplier 3; long-term timeline; Joint Utilisation Competition.'),
     ('SRC-0026', 'Table 3, SA OU-DA column', 'high',
      'Availability and utilisation payment structure; availability payment unit GBP/MW/h; utilisation payment GBP/MWh; operational day-ahead utilisation instruction.')])

D['MEC-0072'] = (
    "NGED's Scheduled Utilisation (SU) is a scheduled constraint-management service with fixed delivery periods, paid "
    "on utilisation only (GBP/MWh) with no availability payment. By default a provider is called to deliver once a "
    "trade is accepted, although it may choose to schedule its own operation and receive an API instruction 15 "
    "minutes before the requirement. NGED's April 2026 statement says its short-term market has moved from a "
    "week-ahead tender to a day-ahead tender, and that the default pricing is pay-as-clear. Under-delivery below a 5% "
    "grace factor is clawed back with a multiplier of 3.",
    [('SRC-0011', 'Section 2.2.1 (PDF p.6); sections 2.3 and 2.3.1 (PDF p.15); section 3.2 (PDF p.21)', 'high',
      'SU: fixed delivery periods, utilisation-only, API instruction 15 minutes ahead if scheduled; short-term market moved from week-ahead to day-ahead tender; pay-as-clear default; 5% grace factor and multiplier 3.'),
     ('SRC-0026', 'Table 3, SU column', 'high',
      'Utilisation-only payment structure, GBP/MWh, utilisation scheduled and priced at trade.')])

D['MEC-0075'] = (
    "Northern Powergrid (NPg) uses Scheduled Utilisation (SU) to optimise the timing of reinforcement on its "
    "secondary network: it agrees a schedule of days and times in advance, the provider must turn up or down to that "
    "schedule, and payment is for utilisation only (GBP/MWh), with no availability payment. In its April 2026 "
    "statement NPg plans to tender low-voltage requirements at 13 distribution substations for delivery in 2026/27, "
    "as Sub-market 1 (winter ahead) and Sub-market 2 (month ahead), with monthly tenders in autumn and winter. "
    "Tendering, dispatch and settlement run on the Piclo Flex platform.",
    [('SRC-0012', 'Table 3 (PDF p.5, p.8); Table 8 (PDF p.15); Table 6 (PDF p.13); Figure 2 (PDF p.16); dispatch section (PDF p.10)', 'high',
      'SU is used for LV reinforcement optimisation on the secondary network; schedule agreed in advance; utilisation-only GBP/MWh; Sub-markets 1 and 2 (Figure 2 shows both as LV SU, DTD/GTU); 13 distribution substations; Piclo Flex used for dispatch and settlement.'),
     ('SRC-0026', 'Table 3, SU column', 'high',
      'Utilisation-only payment structure, GBP/MWh, utilisation scheduled and priced at trade.')])

D['MEC-0077'] = (
    "Northern Powergrid (NPg) plans to buy Scheduled Availability + Operational Utilisation with week-ahead dispatch "
    "(SAOU_WA) for reinforcement optimisation at high-voltage zones on its primary network (up to 33 kV). NPg agrees "
    "a capacity to be made available at the time of the trade, pays for availability (GBP/MW/h) and utilisation "
    "(GBP/MWh), and confirms the utilisation by a dispatch instruction a week ahead. In 2026/27 it plans to tender "
    "it as Sub-markets 3, 4 and 5 (winter+1 ahead, winter ahead and month ahead), with the same zones also tendered "
    "under its FlexAdvance variant of SU in Sub-markets 6 and 7. NPg's statement makes the week-ahead variant subject to change proposal FLX "
    "CP003; FMR-PD v4.2 now defines it as SA OU-WA.",
    [('SRC-0012', 'Section on flexibility products (PDF p.8); Table 4 (PDF p.11); Table 8 and footnote 3 (PDF p.15); Figure 2 (PDF p.16)', 'high',
      'SAOU_WA for HV reinforcement optimisation on the primary network; capacity agreed at trade, availability GBP/MW/h plus utilisation GBP/MWh, week-ahead dispatch; Sub-markets 3, 4 and 5; subject to change proposal FLX CP003; tendered with FlexAdvance.'),
     ('SRC-0026', 'Table 3, SA OU-WA column; amendment record', 'high',
      'Availability and utilisation payment structure; operational week-ahead utilisation instruction; amendment record shows a CP003 revision published 12 May 2026.')])

D['MEC-0080'] = (
    "FlexAdvance is Northern Powergrid's own variant of the standard Scheduled Utilisation product, designed to bring "
    "forward new flexible capacity: requirements are set at the point of the trade award and payment is for "
    "utilisation only, but NPg pays 80% of the forecast flexibility value up front, when the assets are built, and "
    "the remaining 20% at utilisation, with a reconciliation that claws back payment for under-delivery. NPg says the "
    "product grew out of its 2025 Empower Flex pilot with Eon Next. Its April 2026 statement plans monthly tenders "
    "from July 2026 to March 2027, alongside week-ahead SAOU in the same high-voltage zones, with bidders submitting "
    "a plan for building the assets. The statement makes procurement subject to approval of a derogation from the "
    "Flexibility Market Rules on standard products.",
    [('SRC-0012', 'Figure 1 (PDF p.9); summary and footnote 1 (PDF p.3); section on flexibility products (PDF p.8); Figure 2 (PDF p.16)', 'high',
      'FlexAdvance: SU variant, 80% of forecast value paid up front at build and 20% at utilisation, clawback reconciliation; pilot with Eon Next in 2025; tenders July 2026 to March 2027; subject to derogation approval.')])

D['MEC-0082'] = (
    "Northern Powergrid (NPg) plans to buy Scheduled Availability + Operational Utilisation with 15-minute dispatch "
    "(SAOU_15) to manage the risk during planned outages at high-voltage sites. NPg pays for availability (GBP/MW/h) "
    "and for utilisation (GBP/MWh), and tenders for delivery about eight weeks ahead as its Sub-market 8. The April "
    "2026 tender was for up to 27 MW at six locations; dispatch is within the day and instructions are issued by "
    "telephone. NPg's statement says it sought a derogation to use this variant while change proposal FLX CP003 was "
    "decided; FMR-PD v4.2 now defines it as SA OU-15.",
    [('SRC-0012', 'Summary (PDF p.3); section on flexibility products (PDF p.8); dispatch section (PDF p.10); Table 7 (PDF p.14); Table 8 (PDF p.15); Figure 2 (PDF p.16)', 'high',
      'SAOU_15 for planned outage support; availability GBP/MW/h plus utilisation GBP/MWh; Sub-market 8 about 8 weeks ahead; April 2026 tender for up to 27 MW at six locations; telephone dispatch within day; derogation sought while FLX CP003 in flight.'),
     ('SRC-0026', 'Table 3, SA OU-15 column', 'high',
      'Availability and utilisation payment structure; maximum response time 15 minutes; real-time instruction.')])

D['MEC-0089'] = (
    "SP Energy Networks (SPEN) describes Operational Utilisation as a product where the amount of flexibility "
    "delivered is agreed nearer to real time and dispatched against measured network conditions; it uses it where "
    "regulatory funding does not allow availability payments, for example customer interruptions. SPEN's April 2026 "
    "statement lists only two product types for 2026/27, Scheduled Utilisation and Operational Utilisation with "
    "Scheduled Availability, tendered month ahead from April 2026 on the ElectronConnect platform after its Piclo "
    "contract ended. It does not state a response time for Operational Utilisation; this record follows the FMR-PD "
    "OU-15 definition (utilisation only, 15-minute maximum response from a real-time instruction).",
    [('SRC-0013', 'Sections 2.6.1 and 2.6.2 (PDF p.7-8); platform section (PDF p.10)', 'high',
      'OU described as agreed nearer real time and used where funding does not allow availability payments; only SU and OU + Scheduled Availability listed for 2026/27; month-ahead tenders from April 2026; ElectronConnect replaces Piclo; no response time stated.'),
     ('SRC-0026', 'Table 3, OU-15 column', 'high',
      'Utilisation-only structure, maximum response time 15 minutes, real-time instruction.')])

hdr_d = ['mechanism_id', 'summary_paragraph', 'record_status', 'last_verified_date', 'last_verified_by']
hdr_c = ['citation_id', 'table_name', 'record_key', 'field_name', 'source_id', 'locator', 'support', 'confidence',
         'quote_or_note']
n = 1350
with open(os.path.join(HERE, 'DESCRIPTION.csv'), 'w', encoding='utf-8-sig', newline='') as fd, \
        open(os.path.join(HERE, 'CITATIONS.csv'), 'w', encoding='utf-8-sig', newline='') as fc:
    wd = csv.writer(fd, lineterminator='\r\n')
    wc = csv.writer(fc, lineterminator='\r\n')
    wd.writerow(hdr_d)
    wc.writerow(hdr_c)
    for k in sorted(D):
        p, cites = D[k]
        wd.writerow([k, p, 'proposed', '', ''])
        for s, loc, conf, note in cites:
            wc.writerow([f'CIT-{n:06d}', 'description', k, 'summary_paragraph', s, loc, 'supports', conf, note])
            n += 1
print('rows', len(D), 'citations through CIT-%06d' % (n - 1))
