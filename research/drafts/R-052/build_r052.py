"""Build the R-052 drafts: dated rates for the charges, levies and taxes (MEC-0123..0137) into PARAMETER_VALUES.
Writes research/drafts/R-052/ (and approved/, optional/). Reads CSV/ only.  Run: python -I research/drafts/R-052/build_r052.py
"""
import csv, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CSVD = os.path.join(ROOT, 'CSV')
ACC = '2026-12-16'


def read(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def header(n):
    with open(os.path.join(CSVD, n + '.csv'), encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write(path, hdr, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, lineterminator='\r\n')
        w.writerow(hdr)
        for r in rows:
            w.writerow([r.get(h, '') for h in hdr])


OGL_OFGEM = 'Ofgem says its material is Crown copyright and may be reused free of charge (Open Government Licence), except logos and third-party material (https://www.ofgem.gov.uk/copyright).'
OGL_GOV = 'GOV.UK footer says content is available under the Open Government Licence v3.0 except where otherwise stated.'
EMRS_T = 'terms not checked in this run (R-019).'
NESO_T = 'NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual property in site content; copies for own use only. Facts and links only.'
ELX_T = 'Document IPR notice: Elexon owns the copyright; the material may be viewed, downloaded, copied and used for participation in the electricity industry or for personal, academic or other non-commercial purposes, with copyright notices retained; no warranty of accuracy.'

# ---------------------------------------------------------------- sources
SRC_ROWS = []


def src(sid, title, pub, url, dt, ver, notes, terms):
    SRC_ROWS.append(dict(source_id=sid, title=title, publisher=pub, url=url, source_type='primary', doc_type=dt,
                         version_or_date=ver, accessed_date=ACC, archive_url='', notes=notes, reuse_terms=terms))


def fit_src(sid, period, url, xlsx, pubnote, ver):
    src(sid, 'Feed-in Tariff Levelisation Report %s (Ofgem)' % period, 'ORG-0008', url, 'dataset', ver,
        'Ofgem report page; the XLSX (%s) was downloaded and read. Its sheet 2 gives total levelisation fund (GBP), total electricity supplied (MWh) and electricity exempt as Energy Intensive Industries (MWh) for the quarter. %s' % (xlsx, pubnote), OGL_OFGEM)


O = 'https://www.ofgem.gov.uk'
fit_src('SRC-1050', 'January to March 2025', O + '/transparency-document/feed-tariff-fit-levelisation-report-1-january-31-march-2025', O + '/sites/default/files/2025-06/Feed-in-Tariff-Levelisation-Report-January-to-March-2025.xlsx', '', '2025-06')
fit_src('SRC-1051', 'April to June 2025', O + '/transparency-document/feed-tariff-fit-levelisation-report-1-april-30-june-2025', O + '/sites/default/files/2025-09/Feed-in-Tariff-Levelisation-Report-April-to-June.xlsx', '', '2025-09')
fit_src('SRC-1052', 'July to September 2025', O + '/data/feed-tariff-levelisation-report-july-september-2025', O + '/sites/default/files/2025-12/FIT-Levelisation-Report-July-to-September-2025-20251119102315.xlsx', '', '2025-12')
fit_src('SRC-1053', 'October to December 2025', O + '/transparency-document/feed-tariff-levelisation-report-october-december-2025', O + '/sites/default/files/2026-06/fit_levelisation_report_october_to_december_2025_20260527152736.xlsx', 'The fund has fractions of a penny in the XLSX; rounded to 2 decimal places here.', '2026-06')
fit_src('SRC-1054', 'January to March 2026', O + '/transparency-document/feed-tariff-levelisation-report-january-march-2026', O + '/sites/default/files/2026-06/fit_levelisation_report_january_to_march_2026_20260527154325.xlsx', 'The fund has fractions of a penny in the XLSX; rounded to 2 decimal places here.', '2026-06')
fit_src('SRC-1055', 'July to September 2026', O + '/transparency-document/feed-tariff-levelisation-report-july-september-2026', O + '/sites/default/files/2026-12/Y17%20Q2%20FIT%20Levelisation%20Report-20261104092120.xlsx', '', '2026-12')
src('SRC-1056', 'Key figures for payments in 2024/25 (EMR Settlement)', 'ORG-0004', 'https://www.emrsettlement.co.uk/document/settlement-data/key-figures-for-payments-2024-25/', 'dataset', '',
    'PDF (3 pages) read with text extraction. CfD Operational Costs Levy Rate 2024/25; CfD Interim Levy Rate and Total Reserve Amount by quarter; Total Annual Capacity Payments and Total Gross Demand for Periods of High Demand for the 2024/25 delivery year (three updates each); Settlement Costs Levy 2024/25.', EMRS_T)
src('SRC-1057', 'LCCC confirms CfD ILR and TRA for Q2 2026 (EMR Settlement news, 16 December 2025)', 'ORG-0004', 'https://www.emrsettlement.co.uk/lccc-confirms-cfd-ilr-and-tra-for-q2-2026/', 'webpage', '2025-12-16',
    'News item: LCCC Stakeholder Bulletin of 16 December 2025 confirming for 1 April to 30 June 2026 a CfD Interim Levy Rate of GBP 10.260/MWh and Total Reserve Amount of GBP 188,846,044.78.', EMRS_T)
src('SRC-1058', 'LCCC confirms CfD ILR and TRA for Q3 2026 (EMR Settlement news, 17 March 2026, updated 12 August 2026)', 'ORG-0004', 'https://www.emrsettlement.co.uk/lccc-confirms-cfd-ilr-and-tra-for-q3-2026/', 'webpage', '2026-03-17',
    'News item: Total Reserve Amount GBP 178,346,116.46 for 1 July to 30 September 2026. The body text was edited on 12 August 2026 and now shows the adjusted rate GBP 2.068/MWh for the whole quarter; the in-period adjustment is described in SRC-1059.', EMRS_T)
src('SRC-1059', 'Adjustment to CfD Interim Levy Rate for Q3 and Q4 2026 (EMR Settlement news, 12 August 2026)', 'ORG-0004', 'https://www.emrsettlement.co.uk/adjustment-to-cfd-interim-levy-rate-for-q3-q4-2026/', 'webpage', '2026-08-12',
    'News item: LCCC Stakeholder Bulletin of 12 August 2026. For 17 August to 30 September 2026 the CfD ILR falls from GBP 10.599/MWh to GBP 2.068/MWh (in-period); for 1 October to 31 December 2026 it falls from GBP 8.176/MWh to GBP 5.529/MWh (before the period). Cause: elevated market prices.', EMRS_T)
src('SRC-1060', 'LCCC confirms Nuclear RAB Interim Levy Rate and Total Reserve Amount for Q2 2026 (EMR Settlement news, 26 January 2026)', 'ORG-0004', 'https://www.emrsettlement.co.uk/lccc-confirms-nuclear-rab-interim-levy-rate-and-total-reserve-amount-for-q2-2026/', 'webpage', '2026-01-26',
    'News item: Nuclear RAB Interim Levy Rate GBP 4.683/MWh and Total Reserve Amount GBP 19,092,336.26 for 1 April to 30 June 2026.', EMRS_T)
src('SRC-1061', 'LCCC confirms Nuclear RAB Interim Levy Rate and Total Reserve Amount for Q3 2026 (EMR Settlement news, 28 April 2026)', 'ORG-0004', 'https://www.emrsettlement.co.uk/lccc-confirms-nuclear-rab-interim-levy-rate-and-total-reserve-amount-for-q3-2026/', 'webpage', '2026-04-28',
    'News item: Nuclear RAB Interim Levy Rate GBP 4.488/MWh and Total Reserve Amount GBP 14,540,388.25 for 1 July to 30 September 2026.', EMRS_T)
src('SRC-1062', 'Schedule of Main and SVA Specified Charges, version 24.0 (Elexon BSC guidance note)', 'ORG-0003', 'https://bscdocs.elexon.co.uk/guidance-notes/schedule-of-main-and-sva-specified-charges', 'other', '2026-05-12 (version 24.0)',
    'Elexon Digital BSC page; the table text is embedded in the page data and was read from there (the rendered page and the Download button need JavaScript). Columns: original charge (set at NETA go-live) and 2026/27 charge for each Main and SVA Specified Charge under BSC Annex D-3. The intro text still says "2025/26 BSC Year" while the column is headed 2026/27 (stale wording in the source). The Base BM Unit Charge section shows no values.', ELX_T)
src('SRC-1063', 'Final TNUoS Tariffs for 2025/26 - Webinar (NESO Revenue Team, February 2025)', 'ORG-0001', 'https://www.neso.energy/document/356306/download', 'other', '2025-02',
    'Webinar slides read in full by text extraction. Summary of revenue to be recovered (January final column), generation tariff table (average generation tariff 12.726944 GBP/kW), average HH 8.49 GBP/kW, NHH 0.38 p/kWh, embedded export 3.08 GBP/kW, and the demand residual banded charges (domestic 0.135043 GBP/site/day). The full Final TNUoS tariffs report for 2025/26 was not found.', NESO_T)
src('SRC-1064', 'The Statement of Use of System Charges effective from 1 April 2025 (NESO, based on CUSC 14, issue revision 7.1)', 'ORG-0001', 'https://www.neso.energy/document/362106/download', 'other', '2025-04-01',
    'Charging statement read by text extraction (tariff schedule). The demand residual (TDR) table gives the 2025/26 charges in GBP/site/day by band (domestic 0.135043); not otherwise used here.', NESO_T)
src('SRC-1065', 'Charging Statement: Assistance for Areas with High Electricity Distribution Costs Scheme, effective from 1 April 2025 (NESO, issue revision 20)', 'ORG-0001', 'https://www.neso.energy/document/364856/download', 'other', '2025-07-15 (effective 2025-04-01)',
    'Schedule 1: 2025/26 Total Scheme Energy Consumption Tariff 0.040984 p/kWh, composed of the Shetland tariff 0.012247 p/kWh and 0.028737 p/kWh excluding the Shetland Assistance Amount.', NESO_T)
src('SRC-1066', 'Calculating the level of the Renewables Obligation for 2025 to 2026 (DESNZ, published 30 September 2024)', 'ORG-0007', 'https://www.gov.uk/government/publications/renewables-obligation-level-calculations-2025-to-2026/calculating-the-level-of-the-renewables-obligation-for-2025-to-2026', 'webpage', '2024-09-30',
    'GOV.UK guidance read in full. Obligation level for 2025/26: 0.493 ROCs/MWh in GB (0.193 in Northern Ireland). EII exemption from the indirect costs of the RO: up to 85% from 2018/19 to 2023/24, up to 100% from 2024/25.', OGL_GOV)

# ---------------------------------------------------------------- parameter rows
PAR = []   # dict rows
CIT = []   # (par index, src, locator, support, conf, note)


def par(mech, parameter, qual, value, unit, vf, vt, status, sid, locator, note, asof='', pnote='', conf='high', tech='', zone=''):
    PAR.append(dict(mechanism_id=mech, parameter=parameter, qualifier=qual, technology=tech, zone=zone, value=value, unit=unit,
                    valid_from=vf, valid_to=vt, as_of_date=asof, value_status=status, source_id=sid, notes=pnote))
    CIT.append((len(PAR) - 1, sid, locator, 'supports', conf, note))


# FiT levelisation (MEC-0132)
fit = [
    ('SRC-1050', '2025-01-01', '2025-03-31', '1 January to 31 March 2025', '340851252.74', '70285798.556', '3006544.9'),
    ('SRC-1051', '2025-04-01', '2025-06-30', '1 April to 30 June 2025', '546336933.16', '57949233.552', '3089840.295'),
    ('SRC-1052', '2025-07-01', '2025-09-30', '1 July to 30 September 2025', '540865854.37', '58141564.409', '3272540.757'),
    ('SRC-1053', '2025-10-01', '2025-12-31', '1 October to 31 December 2025', '432300086.74', '67525489.023', '3211180.166'),
    ('SRC-1054', '2026-01-01', '2026-03-31', '1 January to 31 March 2026', '358081232.28', '70354600.239', '3230871.986'),
    ('SRC-0116', '2026-04-01', '2026-06-30', '1 April to 30 June 2026', '556039966.19', '59217531.266', '3293227.124'),
    ('SRC-1055', '2026-07-01', '2026-09-30', '1 July to 30 September 2026', '581645476.06', '58864502.547', '2991416.38'),
]
for sid, vf, vt, lab, fund, sup, ex in fit:
    q = 'levelisation, ' + lab
    par('MEC-0132', 'levelisation_fund', q, fund, 'gbp', vf, vt, 'final', sid, 'XLSX sheet 2, "Total levelisation fund"', 'Total levelisation fund for %s.' % lab, pnote='Ofgem total across FIT licensees for the quarter, rounded to pence.')
    par('MEC-0132', 'electricity_supplied', q, sup, 'mwh', vf, vt, 'final', sid, 'XLSX sheet 2, "Total electricity supplied (MWh)"', 'Total electricity supplied used in the levelisation for %s.' % lab)
    par('MEC-0132', 'eii_exempt_supply', q, ex, 'mwh', vf, vt, 'final', sid, 'XLSX sheet 2, "Total electricity exempt from Energy Intensive Industries (MWh)"', 'Electricity exempt as Energy Intensive Industries in the levelisation for %s.' % lab)

# CfD interim levy rates and reserve amounts (MEC-0127)
K24 = 'SRC-1056'
for q, vf, vt, ilr, tra, conf_d in [
        ('Q1 2024/25', '2024-04-01', '2024-06-30', '11.522', '190369345.01', '7 Feb 2024'),
        ('Q2 2024/25', '2024-07-01', '2024-09-30', '11.816', '213397705.39', '29 Feb 2024'),
        ('Q3 2024/25', '2024-10-01', '2024-12-31', '8.750', '386993619.59', '18 Jun 2024'),
        ('Q4 2024/25', '2025-01-01', '2025-03-31', '7.608', '369958541.78', '11 Sep 2024')]:
    par('MEC-0127', 'interim_levy_rate', q, ilr, 'gbp_per_mwh', vf, vt, 'final', K24, 'Table 3, Interim Levy Rate', 'CfD interim levy rate for the quarter, confirmed %s.' % conf_d)
    par('MEC-0127', 'total_reserve_amount', q, tra, 'gbp', vf, vt, 'final', K24, 'Table 4, Total Reserve Amount', 'CfD total reserve amount for the quarter, confirmed %s.' % conf_d)
K25 = 'SRC-0103'
par('MEC-0127', 'interim_levy_rate', 'Q1 2025/26, as first confirmed 17 Dec 2024', '9.257', 'gbp_per_mwh', '2025-04-01', '2025-05-22', 'final', K25, 'Table 3, Interim Levy Rate', 'Rate confirmed 17 December 2024; an in-period adjustment took effect 23 May 2025.')
par('MEC-0127', 'interim_levy_rate', 'Q1 2025/26, after the in-period adjustment (confirmed 22 Apr 2025)', '11.959', 'gbp_per_mwh', '2025-05-23', '2025-06-30', 'final', K25, 'Table 3, Interim Levy Rate (adjusted rate)', 'Adjusted rate effective 23 May 2025.')
par('MEC-0127', 'interim_levy_rate', 'Q2 2025/26', '8.812', 'gbp_per_mwh', '2025-07-01', '2025-09-30', 'final', K25, 'Table 3, Interim Levy Rate', 'Rate confirmed 18 March 2025.')
par('MEC-0127', 'interim_levy_rate', 'Q3 2025/26', '10.298', 'gbp_per_mwh', '2025-10-01', '2025-12-31', 'final', K25, 'Table 3, Interim Levy Rate', 'Rate confirmed 17 June 2025.')
par('MEC-0127', 'interim_levy_rate', 'Q4 2025/26', '10.576', 'gbp_per_mwh', '2026-01-01', '2026-03-31', 'final', K25, 'Table 3, Interim Levy Rate', 'Rate confirmed 16 September 2025.')
for q, vf, vt, tra, d in [('Q1 2025/26', '2025-04-01', '2025-06-30', '165771306.92', '17 Dec 2024'), ('Q2 2025/26', '2025-07-01', '2025-09-30', '235897859.06', '18 Mar 2025'),
                          ('Q3 2025/26', '2025-10-01', '2025-12-31', '360719889.83', '17 Jun 2025'), ('Q4 2025/26', '2026-01-01', '2026-03-31', '332542576.55', '16 Sep 2025')]:
    par('MEC-0127', 'total_reserve_amount', q + ', as first confirmed ' + d, tra, 'gbp', vf, vt, 'final', K25, 'Table 4, Total Reserve Amount', 'Reserve amount confirmed %s.' % d)
par('MEC-0127', 'interim_levy_rate', 'Q2 2026', '10.260', 'gbp_per_mwh', '2026-04-01', '2026-06-30', 'final', 'SRC-1057', 'News item body', 'LCCC bulletin of 16 December 2025.', asof='2025-12-16')
par('MEC-0127', 'total_reserve_amount', 'Q2 2026', '188846044.78', 'gbp', '2026-04-01', '2026-06-30', 'final', 'SRC-1057', 'News item body', 'LCCC bulletin of 16 December 2025.', asof='2025-12-16')
par('MEC-0127', 'interim_levy_rate', 'Q3 2026, as first determined (17 Mar 2026)', '10.599', 'gbp_per_mwh', '2026-07-01', '2026-08-16', 'final', 'SRC-1059', 'Bulletin text, 17 August to 30 September 2026 item ("from")', 'The rate before the in-period adjustment, as quoted by EMRS.', asof='2026-08-12',
    pnote='EMRS quotes GBP 10.599; a search snippet of the LCCC page showed 10.559 (not opened, 403). Follow-up R-188.', conf='medium')
par('MEC-0127', 'interim_levy_rate', 'Q3 2026, after the in-period adjustment', '2.068', 'gbp_per_mwh', '2026-08-17', '2026-09-30', 'final', 'SRC-1059', 'Bulletin text, 17 August to 30 September 2026 item ("to")', 'In-period adjustment from 17 August 2026 because of elevated market prices.', asof='2026-08-12')
par('MEC-0127', 'total_reserve_amount', 'Q3 2026', '178346116.46', 'gbp', '2026-07-01', '2026-09-30', 'final', 'SRC-1058', 'News item body', 'Total reserve amount confirmed 17 March 2026; the August adjustment changed only the interim rate.', asof='2026-03-17')

# CfD operational costs levy and CM settlement costs levy, 2024/25
par('MEC-0128', 'rate', '', '0.1089', 'gbp_per_mwh', '2024-04-01', '2025-03-31', 'final', K24, 'Table 1, Operational Costs Levy Rate', 'Confirmed 28 March 2024.')
par('MEC-0130', 'budget', '', '7.734', 'gbp_million', '2024-04-01', '2025-03-31', 'final', K24, 'Table 6, Settlement Costs Levy', 'Amount of GBP 7,734,000.00 confirmed 28 March 2024.', pnote='Same figure as 2025/26 (PAR-000070).')

# Nuclear RAB
par('MEC-0133', 'interim_levy_rate', 'Q2 2026', '4.683', 'gbp_per_mwh', '2026-04-01', '2026-06-30', 'final', 'SRC-1060', 'News item body', 'LCCC bulletin of 26 January 2026.', asof='2026-01-26')
par('MEC-0133', 'total_reserve_amount', 'Q2 2026', '19092336.26', 'gbp', '2026-04-01', '2026-06-30', 'final', 'SRC-1060', 'News item body', 'LCCC bulletin of 26 January 2026.', asof='2026-01-26')
par('MEC-0133', 'interim_levy_rate', 'Q3 2026', '4.488', 'gbp_per_mwh', '2026-07-01', '2026-09-30', 'final', 'SRC-1061', 'News item body', 'LCCC bulletin of 28 April 2026.', asof='2026-04-28')
par('MEC-0133', 'total_reserve_amount', 'Q3 2026', '14540388.25', 'gbp', '2026-07-01', '2026-09-30', 'final', 'SRC-1061', 'News item body', 'LCCC bulletin of 28 April 2026.', asof='2026-04-28')
par('MEC-0133', 'total_reserve_amount', 'Q1 2026 (Q4 2025/26)', '17967925.87', 'gbp', '2026-01-01', '2026-03-31', 'final', K25, 'Table 8, Nuclear RAB Total Reserve Amount', 'Confirmed 7 November 2025.')

# Capacity Market totals
par('MEC-0129', 'total_capacity_payments', 'delivery year 2024/25, latest update', '1258936499.07', 'gbp', '2024-10-01', '2025-09-30', 'final', K24, 'Table 5, Total Annual Capacity Payments (third row)', 'Updated 28 January 2026 at the first annual reconciliation; earlier updates 1,311,259,613.08 (31 Jul 2024) and 1,263,843,403.99 (28 Mar 2025).', asof='2026-01-28')
par('MEC-0129', 'total_capacity_payments', 'delivery year 2025/26, latest update', '1892071536.46', 'gbp', '2025-10-01', '2026-09-30', 'draft', K25, 'Table 9, Total Annual Capacity Payments (third row)', 'Updated 19 May 2026; earlier 1,924,547,185.77 (31 Jul 2025) and 1,892,087,521.17 (31 Mar 2026). Footnote: updated again at the first annual reconciliation (January after the delivery year).', asof='2026-05-19', pnote='draft: the footnote says it is revised again in January 2027.')
par('MEC-0129', 'high_demand_gross_demand', 'delivery year 2024/25, latest update', '10889881.84', 'mwh', '2024-10-01', '2025-09-30', 'final', K24, 'Table 8, Total Gross Demand for Periods of High Demand', 'Gross demand 4pm to 7pm on working days in Nov to Feb; updated 28 January 2026.', asof='2026-01-28')
par('MEC-0129', 'high_demand_gross_demand', 'delivery year 2025/26, latest update', '10666580.16', 'mwh', '2025-10-01', '2026-09-30', 'draft', K25, 'Table 12, Total Gross Demand for Periods of High Demand', 'Updated 31 March 2026; revised again at the January reconciliation.', asof='2026-03-31', pnote='draft: revised again in January 2027.')

# BSC specified charges (MEC-0126)
B = 'SRC-1062'
bsc = [
    ('Base Monthly Charge (Annex D-3 3.1(a)): per Party per month', '250', 'gbp_per_month', 'Base Monthly Charge'),
    ('CVA Metering System Charge (D-3 3.1(b)): per registered CVA Metering System', '50', 'gbp_per_item_month', 'CVA Metering System Charge'),
    ('CVA BM Unit Charge (D-3 3.1(c)): per CVA BM Unit', '0', 'gbp_per_item_month', 'CVA BM Unit Charge (original charge GBP 100)'),
    ('Notified Volume Charge (D-3 3.1(f)): on Gross Contract Volume', '0.0005', 'gbp_per_mwh', 'Notified Volume Charge'),
    ('Additional BM Unit Charge (D-3 3.1(i)): per additional Supplier BM Unit', '60', 'gbp_per_item_month', 'Additional BM Unit Charge (original charge GBP 100)'),
    ('Base VLP or AMVLP Monthly Charge (D-3 3.1(j)): per VLP or AMVLP per month', '125', 'gbp_per_month', 'Base VLP or AMVLP Monthly Charge'),
    ('Secondary BM Unit Monthly Charge (D-3 3.1(k)): per Secondary BM Unit', '60', 'gbp_per_item_month', 'Secondary BM Unit Monthly Charge'),
    ('SVA Metering System Charge (D-3 4): per SVA Metering System', '0.00868', 'gbp_per_item_month', 'SVA Metering System Charge (original charge GBP 0.35)'),
    ('MHHS Implementation Management (D-3 3.1(l)): per SVA Metering System', '0.04141', 'gbp_per_item_month', 'MHHS Implementation Management charge (original GBP 0.03847)'),
    ('RTS Monthly Charge (D-3 3.1(m)): per premises with a teleswitch', '0.00', 'gbp_per_item_month', 'RTS Monthly Charge (original charge GBP 7.99)'),
]
for qual, val, unit, lab in bsc:
    par('MEC-0126', 'rate', qual, val, unit, '2026-04-01', '2027-03-31', 'final', B, 'Section "%s", column 2026/27 Charge' % lab.split(' (')[0], '%s: 2026/27 charge in schedule version 24.0.' % lab, asof='2026-05-12',
        pnote='Dates assume the BSC Year runs 1 April to 31 March; the schedule gives only the label 2026/27 and the version effective date 12 May 2026.', conf='medium')

# TNUoS 2025/26 (MEC-0123)
T = 'SRC-1063'
par('MEC-0123', 'total_revenue', 'all TNUoS revenue, 2025/26', '5087.0', 'gbp_million', '2025-04-01', '2026-03-31', 'final', T, 'Slide "Summary of Revenue to be Recovered", MAR, January Final column', 'Total allowed revenue 5,087.0m in the final tariffs.')
par('MEC-0123', 'total_revenue', 'generation, 2025/26', '1129.3', 'gbp_million', '2025-04-01', '2026-03-31', 'final', T, 'Same slide, G.R row', 'Revenue recovered from generation, final.')
par('MEC-0123', 'total_revenue', 'demand, 2025/26', '3957.6', 'gbp_million', '2025-04-01', '2026-03-31', 'final', T, 'Same slide, D.R row', 'Revenue recovered from demand, final.')
par('MEC-0123', 'average_tariff', 'generation', '12.726944', 'gbp_per_kw', '2025-04-01', '2026-03-31', 'final', T, 'Slide "Generation Tariffs", Average Generation Tariff, 2025/26 Final', 'Average generation tariff (includes local charges).')
par('MEC-0123', 'average_tariff', 'non-half-hourly demand', '0.38', 'p_per_kwh', '2025-04-01', '2026-03-31', 'final', T, 'Slide "NHH Tariffs"', 'Average NHH tariff, as rounded on the slide.', pnote='Rounded to 2 decimals in the source slide.', conf='medium')
par('MEC-0123', 'average_tariff', 'embedded export', '3.08', 'gbp_per_kw', '2025-04-01', '2026-03-31', 'final', T, 'Slide "Embedded Export"', 'Final average embedded export tariff, as rounded on the slide.', pnote='Rounded to 2 decimals in the source slide.', conf='medium')
par('MEC-0123', 'demand_residual_tariff', 'domestic', '0.135043', 'gbp_per_site_day', '2025-04-01', '2026-03-31', 'final', 'SRC-1064', 'TDR table, Domestic row', 'Demand residual charge for the domestic band, final.')

# AAHEDC 2025/26 (MEC-0134)
A = 'SRC-1065'
par('MEC-0134', 'rate', '', '0.040984', 'p_per_kwh', '2025-04-01', '2026-03-31', 'final', A, 'Schedule 1', 'Total Scheme Energy Consumption Tariff for 2025/26.')
par('MEC-0134', 'rate', 'Shetland tariff component', '0.012247', 'p_per_kwh', '2025-04-01', '2026-03-31', 'final', A, 'Schedule 1, composition', 'Shetland component of the 2025/26 tariff.')
par('MEC-0134', 'rate', 'excluding the Shetland assistance amount', '0.028737', 'p_per_kwh', '2025-04-01', '2026-03-31', 'final', A, 'Schedule 1, composition', 'AAHEDC tariff excluding the Shetland Assistance Amount.')

# Renewables Obligation (MEC-0131)
R = 'SRC-1066'
par('MEC-0131', 'obligation_level', 'GB', '0.493', 'roc_per_mwh', '2025-04-01', '2026-03-31', 'final', R, 'Section "The level of the obligation"', 'GB level for 2025/26 (0.193 in Northern Ireland), on a 100% EII exemption basis.')
par('MEC-0131', 'rate_discount', 'EII exemption from the indirect costs of the RO, GB, up to 85%', '85', 'percent', '2018-04-01', '2024-03-31', 'final', R, 'Section "Support for Energy Intensive Industries"', 'Exemption up to 85% introduced for 2018/19 and continued up to and including 2023/24.', pnote='Obligation level applies to 15% of EII supply.')
par('MEC-0131', 'rate_discount', 'EII exemption from the indirect costs of the RO, GB, up to 100%', '100', 'percent', '2024-04-01', '', 'final', R, 'Section "Support for Energy Intensive Industries"', 'Exemption raised to up to 100% from 2024/25 onwards (obligation level applies to 0% of EII supply).')

# ---------------------------------------------------------------- number rows
ph = header('PARAMETER_VALUES')
last = max(int(r['parameter_value_id'][4:]) for r in read('PARAMETER_VALUES'))
assert not any(1050 <= int(r['parameter_value_id'][4:]) <= 1149 for r in read('PARAMETER_VALUES'))
for i, r in enumerate(PAR):
    r['parameter_value_id'] = 'PAR-%06d' % (1050 + i)
    r.setdefault('sub_market_id', ''); r.setdefault('order_type_id', ''); r.setdefault('price_base_year', '')
    r['record_status'] = 'proposed'; r['last_verified_date'] = ''; r['last_verified_by'] = ''
assert 1050 + len(PAR) - 1 <= 1149, len(PAR)

ex = {(r['mechanism_id'], r['parameter'], r['qualifier'], r['valid_from'], r['valid_to']) for r in read('PARAMETER_VALUES')}
for r in PAR:
    assert (r['mechanism_id'], r['parameter'], r['qualifier'], r['valid_from'], r['valid_to']) not in ex, r

# ---------------------------------------------------------------- lookups
LKP = [
    ('levelisation_fund', 'Levelisation fund', 'The total sum, across all licensed suppliers, that the administrator spreads between suppliers in a levelisation period (Feed-in Tariff levelisation: total FIT payments by licensees for the quarter). Unit gbp.', 'SRC-1054'),
    ('electricity_supplied', 'Electricity supplied', 'Total electricity supplied by licensed suppliers in a period, the base over which a scheme cost is shared (Feed-in Tariff levelisation, MWh).', 'SRC-1054'),
    ('eii_exempt_supply', 'Energy Intensive Industries exempt supply', 'The part of the electricity supplied that is exempt from a scheme because it goes to Energy Intensive Industries (Feed-in Tariff levelisation, MWh).', 'SRC-1054'),
    ('total_capacity_payments', 'Total annual capacity payments', 'The total of capacity payments due to capacity providers for a Capacity Market delivery year, used by EMR Settlement to calculate the supplier charge; updated during and after the delivery year. Unit gbp.', 'SRC-1056'),
    ('high_demand_gross_demand', 'Gross demand in periods of high demand', 'Total gross demand across the periods of high demand (4pm to 7pm on working days in November to February) in a Capacity Market delivery year, the base for the supplier charge. Unit mwh.', 'SRC-1056'),
]
lkp_rows = [dict(code=c, label=l, definition=d, source_id=s) for c, l, d, s in LKP]
LKU = [
    ('gbp_per_month', 'GBP per month', 'Pounds sterling per month, a flat monthly charge per party (BSC Base Monthly Charge).', 'SRC-1062'),
    ('gbp_per_item_month', 'GBP per item per month', 'Pounds sterling per month for each item charged (a metering system, BM Unit or premises); the qualifier names the item (BSC Main and SVA Specified Charges).', 'SRC-1062'),
]
lku_rows = [dict(code=c, label=l, definition=d, source_id=s) for c, l, d, s in LKU]
for c in lkp_rows:
    assert c['code'] not in {r['code'] for r in read('LK_PARAMETER')}
for c in lku_rows:
    assert c['code'] not in {r['code'] for r in read('LK_UNIT')}

# ---------------------------------------------------------------- citations
ch = header('CITATIONS')
cit = []
n = 9500
for idx, sid, loc, sup, conf, note in CIT:
    cit.append(dict(citation_id='CIT-%06d' % n, table_name='parameter_values', record_key=PAR[idx]['parameter_value_id'], field_name='value', source_id=sid, locator=loc, support=sup, confidence=conf, quote_or_note=note)); n += 1
dom = [r for r in PAR if r['parameter'] == 'demand_residual_tariff'][0]
cit.append(dict(citation_id='CIT-%06d' % n, table_name='parameter_values', record_key=dom['parameter_value_id'], field_name='value', source_id=T, locator='Slide "TDR Banded Charges", Domestic row, January Final TDR charge', support='supports', confidence='high', quote_or_note='Same value in the final-tariffs webinar.')); n += 1
for c, l, d, s in LKP:
    cit.append(dict(citation_id='CIT-%06d' % n, table_name='lk_parameter', record_key=c, field_name='definition', source_id=s, locator='see source', support='supports', confidence='medium', quote_or_note='Definition paraphrased from the cited source; code chosen for this project.')); n += 1
assert n <= 9900

# ---------------------------------------------------------------- source edits
S = {r['source_id']: r for r in read('SOURCES')}
old103 = S['SRC-0103']['notes']
new103 = old103.replace('The table columns did not extract cleanly, so quarter-by-quarter interim rates for 2025/26 were not used.',
                        'The table columns did not extract cleanly in layout mode; in R-052 they were read with raw extraction and checked against page images, and the CfD interim levy rates and reserve amounts by quarter, the Nuclear RAB reserve amount, the capacity payment totals and the high-demand gross demand are now used.')
assert new103 != old103
sed = [('SRC-0103', 'notes', old103, new103),
       ('SRC-0116', 'notes', S['SRC-0116']['notes'],
        'Report page. The XLSX (https://www.ofgem.gov.uk/sites/default/files/2026-08/fit_levelisation_report_april_june_2026_20260803084017.xlsx) was downloaded and read in R-052: total levelisation fund GBP 556,039,966.19, total electricity supplied 59,217,531.266 MWh, EII-exempt 3,293,227.124 MWh for 1 April to 30 June 2026. Related schedule page: https://www.ofgem.gov.uk/data/feed-tariff-levelisation-schedule-year-17.')]
sed_rows = [dict(source_id=a, field=b, old_value=c, new_value=d) for a, b, c, d in sed]

# ---------------------------------------------------------------- optional: HH average
OPT = os.path.join(HERE, 'optional', 'tnuos_hh_average_2025_26')
op = dict(mechanism_id='MEC-0123', sub_market_id='', order_type_id='', parameter='average_tariff', qualifier='half-hourly demand, gross', technology='', zone='', value='8.49', unit='gbp_per_kw',
          price_base_year='', valid_from='2025-04-01', valid_to='2026-03-31', as_of_date='', value_status='final', source_id=T,
          notes='Rounded to 2 decimals on the slide. Possibly not comparable with the 2026/27 half-hourly row PAR-000052 (2.79 GBP/kW): the 2025/26 slide calls it the average locational HH tariff; check the methodology before use.',
          record_status='proposed', last_verified_date='', last_verified_by='', parameter_value_id='PAR-%06d' % (1050 + len(PAR)))
opc = dict(citation_id='CIT-009900', table_name='parameter_values', record_key=op['parameter_value_id'], field_name='value', source_id=T, locator='Slide "HH Demand Tariffs"', support='supports', confidence='medium', quote_or_note='Final average locational HH tariff for 2025/26 is 8.49 GBP/kW (+0.68 on the draft).')


def out(base):
    write(os.path.join(base, 'PARAMETER_VALUES.csv'), ph, PAR)
    write(os.path.join(base, 'SOURCES.csv'), header('SOURCES'), SRC_ROWS)
    write(os.path.join(base, 'CITATIONS.csv'), ch, cit)
    write(os.path.join(base, 'LK_PARAMETER.csv'), header('LK_PARAMETER'), lkp_rows)
    write(os.path.join(base, 'LK_UNIT.csv'), header('LK_UNIT'), lku_rows)
    write(os.path.join(base, 'SOURCES_edits.csv'), ['source_id', 'field', 'old_value', 'new_value'], sed_rows)


out(HERE)
if os.path.isdir(os.path.join(HERE, 'approved')):
    shutil.rmtree(os.path.join(HERE, 'approved'))
out(os.path.join(HERE, 'approved'))
write(os.path.join(OPT, 'PARAMETER_VALUES.csv'), ph, [op])
write(os.path.join(OPT, 'CITATIONS.csv'), ch, [opc])
print(len(PAR), 'parameter rows;', len(cit), 'citations;', len(SRC_ROWS), 'sources')
