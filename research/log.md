# Research Log

One entry per run, newest at the top. Written by the researcher agent.

Entry template:

```
## YYYY-MM-DD · R-XXX · <short title>
**Outcome:** done | partial | blocked
**Summary:** what was done, in 2–4 sentences.
**Proposal:** research/proposals/<file>.md (if any)
**Sources consulted:** URLs
**Open questions for human:** list, or "none"
**Suggested new backlog items:** list, or "none"
```

---
## 2026-12-16 · R-156 · Capacity Market targets, price caps and exact volumes
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new; optional folder dry-run clean when merged).
**Summary:** The NESO Capacity Market Register datasets (NESO Open Data Licence) give each auction's clearing price, target and awarded MW, and the Secretary of State letters on GOV.UK give targets and caps. Drafted 18 new values (9 final targets and 9 price caps for the 2014 to 2016 T-4, Early Auction, T-3, T-4 2023/24, T-1 2020/21 and both TA auctions), exact MW for the February 2022 auctions (42,364.314 and 4,996.224), 16 sources (SRC-1750..1765) and 55 citations. Findings: the T-1 2019/20 target is 2.7 GW (letter and register), not Ofgem's 3,684 MW (edit proposed); the T-4 2021/22 target (49.2 / 49.5 / 50.1 GW) and two awarded volumes (monitor vs register) are unreconciled and left with `contradicts` citations. Optional: 11 superseded targets with a new `superseded` value status.
**Proposal:** research/proposals/2026-12-16-R-156-capacity-market-targets-caps-volumes.md (drafts research/drafts/R-156/, builder build_r156.py)
**Sources consulted:** NESO data portal `capacity_market_auction_static_data` and `capacity_market_auction_capacity_and_cost`; GOV.UK Capacity Market collections 2014 to 2022 and the SoS/BEIS/DECC letters to National Grid (27 Jun and 13 Oct 2014, 29 Jun and 12 Oct 2015, 6 Jul and 27 Oct 2016, Feb and 5 Jul 2017, 9 May, 9 and 18 Jul and 11 Dec 2019, 11 Feb 2020, 21 Jan 2022); Ofgem annual reports 2017/18 and 2018/19; Auction Monitor reports (checked, no targets in them).
**Open questions for human:** six, with recommendations, in the proposal (T-1 2019/20 target, keep-Ofgem alternative, exact volumes, superseded targets, units, publishers).
**Suggested new backlog items:** R-244 (open conflicts), R-245 (target history, demand-curve parameters), R-246 (register structure)

## 2026-12-16 · R-144 and R-220 · CfD round budgets, applications value, round dates and the AR8 timeline
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings: 3 new X25 for planned AR8 dates that have passed; main plus optional dry-run also 0 errors).
**Summary:** Drafted pot budgets from the AR7 and AR7a Contract Budget Notices (with the AR7 revision, 30 GW maxima, GBP 160m minimum and 295m maximum), estimated budget impact and value of applications at the administrative strike price for AR6, AR7 and AR7a, AR7 and AR7a round dates, contract lengths, and the AR8 notice of auction, sealed bid window (3 to 9 Dec 2026) and results (15 to 17 Feb 2027) as planned milestones from the indicative timeline PDF (the microsite pages return 403; a manual-source row was added). AR8 final pot budgets are not yet published. 90 main parameter values, 15 milestones, 14 sources, 5 codes, 125 citations; AR1 to AR5 and extras (165 rows) in optional/ because the PAR range was full. Found a conflict: AR7 floating offshore wind strike price 216.49 in the results document against 216.46 in the news item.
**Proposal:** research/proposals/2026-12-16-R-144-cfd-round-budgets-dates.md (drafts research/drafts/R-144/, builder build_r144.py)
**Sources consulted:** GOV.UK AR7, AR7a and AR8 statutory notices pages and AR7, AR7a results; AR1 budget and revision notices; AR1 to AR6 results (HTML and PDF); NESO AR8 guidance documents 383346, 383351, 383356, 383361; indicative AR8 timetable PDF; DESNZ CfD and CM scheme update 2026.
**Open questions for human:** eight, each with a recommendation, in the proposal.
**Suggested new backlog items:** R-240 (AR8 results and confirm the window), R-241 (AR3 to AR6 budget notices, AR1 strike prices), R-242 (AR7/AR7a results detail), R-243 (structure: pots and year flags)

---

## 2026-12-16 · R-219 · Industry relief schemes and RO to Exchequer
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 9 warnings, none new).
**Summary:** None of the schemes existed. Drafted MEC-0225 RO to Exchequer scheme, MEC-0226 Climate Change Agreements, MEC-0227 EII exemption (CfD, RO, FiT, CM), MEC-0228 Network Charging Compensation and MEC-0229 BICS under a new class `relief_scheme`, with descriptions, SCHEME_INFO, eligibility, roles, milestones, 10 `relieves` links, 18 dated values, ORG-0150 (DBT), 16 sources, 204 citations and 11 lookup additions. The existing 75% value on MEC-0131 (PAR-000077) kept and gained citations; MEC-0127, 0131 and 0132 exemption summaries edited.
**Proposal:** research/proposals/2026-12-16-R-219-industry-relief-schemes-ro-exchequer.md (drafts research/drafts/R-219/, builder build_r219.py)
**Sources consulted:** GOV.UK EII exemption page and May 2026 EII guidance PDF, NCC uplift consultation response, CCA statutory guidance 2026 and new-scheme response, BICS guidance, collection, July 2026 response and press release, DESNZ RO to Exchequer factsheet, supplier guidance and Q1 expenditure report, Supercharger release (April 2024), DESNZ RO 2024-25 revision page, legislation.gov.uk SI 2024/409 contents.
**Open questions for human:** eight, each with a recommendation, in the proposal (class, new codes, RO row, department name, BICS status, date conflicts, BICS bands, EII Support Levy).
**Suggested new backlog items:** R-236 (EII Support Levy and remaining links), R-237 (department name), R-238 (RO to Exchequer details), R-239 (CCA and EII follow-ups)

## 2026-12-16 · R-134 and R-135 · NESO stability, DfC and restoration sub-markets and follow-ups
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 9 warnings, none new; optional folder dry-run clean).
**Summary:** Read the Y-1 round ITTs and results, the Long-term 2029 ITT V5, the DfC slide pack (slide 15 read from a rendered image) and the restoration ITT Part 2 packages and results letters. Drafted 12 sub-markets with contract lengths and delivery dates, 32 values, 13 milestones, 2 delivery windows (24/7 for the two earlier restoration events), 1 relationship, 13 sources (SRC-1600..1612) and 132 citations. Findings: Round 3 awards were all one-year, the Y-4 ITT V5 contradicts itself on the end date (2039 versus 2040), the nationwide wind tender awarded no contract, Y-4 award and Y-1 Round 4 are still planned. SOURCES has no merge pointer, so the duplicate-source merge is only an optional citation re-point plus a structure item.
**Proposal:** research/proposals/2026-12-16-R-134-nesostability-dfc-restoration-sub-markets.md (drafts research/drafts/R-134/approved/, builder build_r134.py)
**Sources consulted:** https://www.neso.energy/industry-information/balancing-services/stability-market/mid-term-y-1-stability-market ; .../long-term-2029-tender ; .../system-security-services/restoration-services ; NESO documents 299646, 355656, 390696, 390711, 390716, 390756, 365156, 388931, 315541, 191171, 179711, 285631, 280516, 285626, 322536, 375156.
**Open questions for human:** eight, with recommendations, in the proposal (sub-market type, Round 3 range, Y-4 end date, MEC-0025 class, new codes, duplicate sources, blank statuses, dropped DfC milestone).
**Suggested new backlog items:** R-232 (SOURCES merge structure), R-233 (restoration outcomes and RFI), R-234 (re-check dates), R-235 (tender platforms)

## 2026-12-16 · R-217 and R-218 · SoLR levy, Ofgem licence fees and Smart DCC charges
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 9 warnings, none new; optional folders dry-run clean).
**Summary:** None of the three existed. Drafted MEC-0215 (SoLR levy / Last Resort Supply Payment, with the 1 October 2025 SoLR Levy Offset), MEC-0216 (Ofgem licence fee, paid only by network licensees) and MEC-0217 (Smart DCC Service Charges, licensee change to DCC 2 Ltd on 2 November 2026). 19 sources (SRC-1550..1568), 37 dated values (consented claims, licence fee income, DCC Fixed, CH and Alt HAN charges for RY2025/26 to RY2027/28, DCC Required Revenue), 10 milestones, 8 eligibility rows, 5 roles, 3 organisations, 160 citations and 10 new lookup codes. DCC documents carry no reuse licence (recorded as such). Optional: SoLR levy funded_by DUoS (inference) and gas charging groups.
**Proposal:** research/proposals/2026-12-16-R-217-solr-levy-licence-fees-dcc.md (drafts research/drafts/R-217/, builder build_r217.py)
**Sources consulted:** Ofgem SoLR Levy Offset decision (Aug 2025), true-up decision (Sep 2022), temporary process letter (Aug 2023), British Gas (Rebel) and EDF (Utility Point) consents and notices (Sep and Oct 2026), GoTo repayment direction page, licence fee cost recovery principles (May 2024), Ofgem annual report 2025-26 and Forward Work Programme 2026-27, Ofgem DCC Required Revenue determination (Sep 2026); smartdcc.co.uk charging statements RY2025/26, RY2026/27 and indicative RY2027/28 (Issue 3.0), notice letter (Mar 2026), SEC Section K Charging Methodology and charges page.
**Open questions for human:** nine, each with a recommendation, in the proposal (class for SoLR levy and licence fee, new codes, DCC reuse terms, indicative RY2027/28 values, DUoS link, gas groups, SECCo type, licence fee total).
**Suggested new backlog items:** R-228 (DCC reuse permission and explicit charges), R-229 (DCC indicative statements and DCC2 price control), R-230 (licence fee totals and allocation), R-231 (SoLR follow-ups)

## 2026-12-16 · R-051 · Connection charging and DUoS
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 9 warnings, none new).
**Summary:** The six DUoS operator roles and the CM supplier charge operator already existed (R-085), so the work was new connection charge mechanisms and DUoS details. Drafted MEC-0210 (transmission connection charges, CUSC Section 14 Part 1) and MEC-0211 (distribution connection charges, DCUSA CCCM after the Access SCR) with descriptions, CHARGE_INFO, roles, charged parties, relationships, 9 milestones, 4 parameters (high-cost thresholds GBP 200/kW and 1,720/kVA, 6% return, 40-year depreciation), 8 sources, 79 citations and 3 lookup codes plus 2 units. MEC-0124 got CHARGE_INFO and charged-party fixes from Electricity North West's 2026/27 statement. Zonal DUoS tariffs are only in optional/: 167 ENWL rates, 14 zone codes, component lookup and a schema proposal.
**Proposal:** research/proposals/2026-12-16-R-051-connection-charging-duos.md (drafts research/drafts/R-051/, builder build_r051.py)
**Sources consulted:** Ofgem Access SCR Final Decision and DCP406 decision; CUSC Section 14 v1.48a and NESO Connection Charges guide; Ofgem DUoS SCR launch and April 2025 update; ENWL 2026/27 charging statement; Ofgem CMP434/CMP435 decisions.
**Open questions for human:** six, with recommendations, in the proposal.
**Suggested new backlog items:** R-224, R-225, R-226, R-227

---
## 2026-12-16 · R-045 · CfD Allocation Round 8 framework, notices, budgets and ASPs
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 9 warnings, none new; optional folder dry-run clean).
**Summary:** Read the primary AR8 documents (allocation framework, application window, pot and price and contract budget notices, CIB initial and final budget notices, CfD agreement and standard terms, government response, NESO guidance). Drafted SUB-000068 edits (live, 15 to 20 years, notes), 25 parameter values (16 administrative strike prices in 2024 prices, notional pot budgets GBP 1 / GBP 0, CIB GBP 200m then 515m, flexible bids, phased unit cap), 7 milestones, 15 sources (SRC-1450..1464), 86 citations, 3 parameter codes and the technology code other_deepwater_offshore_wind. Optional: SCHEME_INFO allocation method `sealed_bid_auction`. The sealed-bid window, auction and results dates are in no source read (microsite 403; manual-source row added).
**Proposal:** research/proposals/2026-12-16-R-045-cfd-ar8-framework.md (drafts research/drafts/R-045/, builder build_r045.py)
**Sources consulted:** GOV.UK AR8 collection, framework, statutory notices, standard terms, CIB pages (content API and asset PDFs); NESO document 383361; government response July 2026.
**Open questions for human:** five, with recommendations, in the proposal.
**Suggested new backlog items:** R-220, R-221, R-222, R-223

## 2026-12-16 · R-053 · Other policy costs, levies and taxes (ECO4, GBIS, WHD, EGL, VAT)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 7 warnings, none new; optional folder dry-run clean).
**Summary:** None of the ten listed items had a mechanism row. Drafted five with primary sources (MEC-0200..0204): ECO4, GBIS, Warm Home Discount, Electricity Generator Levy (45% to 55% from 1 July 2026, benchmark GBP 82.61/MWh for 2026/27) and VAT on electricity (temporary 0% in Great Britain from 1 October 2026 to 30 June 2027). 20 sources (SRC-1400..1419), 22 dated values, 13 milestones, 186 citations, 7 parameter codes, 2 categories, 2 milestone types. SoLR levy, licence fees, DCC, CCA/BIC/network compensation and RO to Exchequer left as R-217..R-219 (ID range limit).
**Proposal:** research/proposals/2026-12-16-R-053-policy-costs-levies-taxes.md (drafts research/drafts/R-053/, builder build_r053.py)
**Sources consulted:** Ofgem ECO, GBIS and WHD pages and WHD guidance v3.0; GOV.UK ECO4 extension response and consultation, WHD consultation response, eligibility statement and news; HMRC EGL manual (EGL01100, 20500, 21000), EGL policy paper and technical note; legislation.gov.uk (SI 2022/875 art 4, SI 2026/389 contents, SI 2026/987, Finance (No. 2) Act 2023 s279); HMRC VAT Notice 701/19 and the zero-rate policy paper
**Open questions for human:** six, each with a recommendation, in the proposal (policy_levy class for obligations, new codes, VAT end date conflict, ECO4 status, WHD closed milestone, GBIS blanks).
**Suggested new backlog items:** R-216 (follow-up on the five rows), R-217 (SoLR levy), R-218 (licence fees, DCC), R-219 (CCA, BIC, network compensation, RO to Exchequer)

## 2026-12-16 · R-046 · Closed and legacy support schemes (FIDeR, SBR, DSBR, OHA pilot; RO and FIT histories)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 9 warnings: 3 new, on MEC-0195 roles).
**Summary:** Four new mechanisms (MEC-0195 FIDeR, 0196 SBR, 0197 DSBR, 0198 OHA pilot) with descriptions, scheme info, roles, relationships and milestones; the Transitional Arrangements already exist as SUB-000352 so were not duplicated. 46 parameter values: RO buy-out price and obligation level 2009-10 to 2024-25, 8 FIDeR strike prices (2012 prices), SBR/DSBR costs by winter, FIT year 17 mutualisation range. Closure milestones for RO and FIT; core-field citations and eligibility for both. FIT generation tariffs deferred (about 900 rows).
**Proposal:** research/proposals/2026-12-16-R-046-closed-legacy-support-schemes.md (drafts research/drafts/R-046/, builder build_r046.py)
**Sources consulted:** Grant Thornton FIDeR evaluation; GOV.UK FIDeR pages; Ofgem SBR/DSBR decision letters 2015-2017; National Grid SBR slides; Ofgem OHA decisions 2024-2026; Ofgem RO pages; FIT year 17 determination and tariff table; Capacity Market TA phase 3 evaluation.
**Open questions for human:** see proposal.
**Suggested new backlog items:** R-212, R-213, R-214, R-215

## 2026-12-16 · R-050 · UK ETS auctions, secondary market, regulators, caps and CPS rate history
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 6 warnings, none new).
**Summary:** Drafted MEC-0190 (UK ETS allowance auctions) and MEC-0191..0193 (ICE UKA futures, daily futures, options) with market and instrument info, descriptions, relationships, 15 roles, 5 organisations (EA, SEPA, NRW, OPRED, FCA), 46 parameter values (CPS rates 2013 to 2016, auction reserve price 22 / 28 / 29.01, cost containment thresholds, caps, annual auction volumes, the 6 Oct 2021 partial clear), 9 milestones, 17 sources and 220 citations. The auctioneer is DESNZ and ICE is the platform; the registry administrator is the Environment Agency.
**Proposal:** research/proposals/2026-12-16-R-050-uk-ets-auctions-cps-history.md (drafts research/drafts/R-050/, builder build_r050.py)
**Sources consulted:** GOV.UK Taking part in the UK ETS markets, Participating, How to comply, FAQs; ICE circulars 25/098, 26/109, 26/173 and UKA specs; ICE 2021 press release; SI 2021/484 and SI 2026/214; HMRC Environmental Taxes Bulletin; SI 2023/1387 note; local Written Statements copy (CPS).
**Open questions for human:** eight, with recommendations, in the proposal.
**Suggested new backlog items:** R-208, R-209, R-210, R-211


## 2026-12-16 · R-019 · Publication readiness: licence, reuse terms, wording check, notices
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 6 warnings, none new).
**Summary:** Recommends CC BY 4.0 for the dataset and site text (MIT for code), with OGL attribution; the ODbL, CC0 and CC BY-NC options are compared in the proposal. Read the terms of 17 publisher sites directly (Elexon, EMRS, Nord Pool, ICE, EEX, ECC, ENA, Northern Powergrid, ENWL, National Grid, NESO, Ofgem, Companies House, SEMOpx, OGL and the BMRS and NESO open licences) and drafted 105 `reuse_terms` edits, 17 terms-page sources (SRC-1200..1216), 106 citations (CIT-011000..011105) and 25 rewordings of notes that copied 12 or more words from restricted publishers (longest run found 17; the database is otherwise in own words). Elexon confirmed: browse and download only for operating or participating in the BSC arrangements, all commercial use prohibited. Not readable and recorded as not established: EPEX legal notice, SPEN, UKPN, SSEN, DCUSA, UK Parliament, Electron (manual-source rows added). Notice drafts (attribution, site footer and licence page, README section) are in research/drafts/R-019/notices/.
**Proposal:** research/proposals/2026-12-16-R-019-publication-readiness-licences.md (drafts research/drafts/R-019/approved/, builder build_r019.py)
**Sources consulted:** https://www.elexon.co.uk/disclaimer-and-reservation-of-rights/ ; https://www.nordpoolgroup.com/en/About-us/terms-and-conditions-for-useofwebsite/ ; https://www.ice.com/terms-of-use ; https://www.eex.com/en/disclaimer ; https://www.emrsettlement.co.uk/terms-conditions/ ; https://www.neso.energy/terms-and-conditions ; https://www.neso.energy/data-portal/neso-open-licence ; https://www.ofgem.gov.uk/copyright ; https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ ; https://www.energynetworks.org/terms-and-conditions ; https://www.northernpowergrid.com/terms-and-conditions ; https://www.enwl.co.uk/about-us/terms-and-conditions/ ; https://www.nationalgrid.co.uk/terms-and-conditions ; https://www.ecc.de/en/disclaimer ; https://www.gov.uk/government/publications/companies-house-accreditation-to-information-fair-traders-scheme/public-task-copyright-and-crown-copyright
**Open questions for human:** six, each with a recommendation, in the proposal (licence; restrictive publishers; deep links; quote cap; rights-holder name; apply).
**Suggested new backlog items:** R-200 (permission notes), R-201 (read blocked terms pages), R-202 (publication files and site notices), R-203 (wording sweep and release check)

## 2026-12-16 · R-184 · Re-check EPEX GB rows (MEC-0057..0061) and Nord Pool GB continuous (MEC-0066)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 11 warnings; merged option folders dry-run clean).
**Summary:** The EPEX February 2026 trading brochure downloads directly from its old URL and repeats every GB value that rested on the 2024 brochure (gate closures 09:20 / 15:30 / 17:30 / 08:00, results times, limits, 15-minute continuous lead time), so citations and description/notes wording were refreshed and statuses stay `live`. No source newer than February 2026 could be read for MEC-0057, 0058, 0060, 0061 (MEC-0059 live as of 2026-12-14 already). MEC-0066: Nord Pool General Terms (17 Feb 2025) list the GB Continuous Intraday Market but nothing shows it trading, so it stays `live` with blank status_as_of and low-confidence citations. MEC-0061 description corrected: GB also has 60-minute contracts.
**Proposal:** research/proposals/2026-12-16-R-184-epex-nordpool-gb-recheck.md (drafts research/drafts/R-184/, builder build_r184.py)
**Sources consulted:** EPEX February 2026 brochure PDF; Nord Pool General Terms 17.02.2025, Intraday Market Regulations Sept 2025, Intraday trading page, mid-year review 2026 (no text layer); local manual sources (block parameters, GB DAA 1 results). epexspot.com web pages 403 or reset.
**Open questions for human:** three, with recommendations, in the proposal (status_as_of bump, MEC-0061 trading period, MEC-0066 status_as_of).
**Suggested new backlog items:** R-204 (EPEX auction rules for pricing rule and auction type), R-205 (late-2026 evidence for GB intraday auctions and Nord Pool GB continuous)

## 2026-12-16 · R-085 / R-145 · Operator roles for the R-064 schemes; DECC, BEIS and NGET organisations
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 6 warnings, none new; optional folders dry-run clean).
**Summary:** Added operator roles for MEC-0113, 0114, 0115 (LCCC), MEC-0124 (six DNO groups) and MEC-0129 (ESC), and an AR2 delivery-body role for the new ORG-0107 National Grid Electricity Transmission plc. Added DECC (ORG-0105) and BEIS (ORG-0106) with dates and predecessor links, gave DESNZ a start date and predecessor, and repointed the publisher of 29 sources (8 to DECC, 21 to BEIS). MEC-0121 and MEC-0122 have no body named in any source; rates were not drafted (left to R-045/050/051).
**Proposal:** research/proposals/2026-12-16-R-085-roles-and-decc-beis.md (drafts research/drafts/R-085/, builder build_r085.py)
**Sources consulted:** GOV.UK organisation pages (DECC, BEIS, DESNZ) and content API; BEIS Consumer-Funded Policies Report Nov 2016; BEIS Annual Report 2022-23; Companies House 02366977; HPC CfD (Nov 2022 copy); GOV.UK Sizewell C RAB page; DPA standard terms Nov 2022; Ofgem OFG1164 guidance; SI 2014/3354 reg 6; SI 2014/2011 regs 2 and 4; CfD AR1/AR2/AR3 notices and AR1 outcome; WCfD consultation and H2P factsheet. LCCC website returned 403 (added to manual_sources).
**Open questions for human:** seven, each with a recommendation, in the proposal.
**Suggested new backlog items:** R-196, R-197, R-198, R-199

## 2026-12-16 · R-099 · Re-check unconfirmed statuses and cite core fields (MEC-0018, 0019, 0033, 0034, 0035, 0037, 0054, 0063, 0066, 0069, 0080, 0089, 0104; R-006 remainder)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 11 warnings, none new; the three option folders dry-run clean).
**Summary:** Re-read current primary sources for the 13 rows still `draft` or without `status_as_of`. Settled: MW Dispatch live (NESO May 2026 slides), LCM closed and MIL-000007 actual (NESO Q&A Nov 2026), EEX GB TB2 launch MIL-000036 actual, Nord Pool GB Half Hour Auction live with replacement by N2EX IDA1 planned 20 Apr 2027 (new milestone), NPg FlexAdvance live (derogation obtained), ICE UBL/UBS options launched 28 Sept 2026 (two milestones), OTC physical live as of today (DESNZ report). MEC-0034, 0066, 0069, 0089, 0104 stay unconfirmed with context citations. 87 citations (CIT-009000..009086), 12 sources (SRC-1000..1011), 3 milestones, 7 description edits; core fields cited from primary sources.
**Proposal:** research/proposals/2026-12-16-R-099-recheck-statuses-core-citations.md (drafts research/drafts/R-099/, builder build_r099.py)
**Sources consulted:** NESO documents 381836 and 389511 and the MW Dispatch and LCM pages; Nord Pool support article 8000130426, June 2026 monthly report, Intraday Market Regulations; EEX Sept 2026 volumes release, TBx webinar, Release 0106a specification; ICE circulars 26/136, 26/138, C26/058, the 29 Sept 2026 release and product specifications; DESNZ Statutory Security of Supply Report 2026; Ofgem liquidity call for input and summary of responses; Ofgem SLC31E procurement statements and reports ZIPs (NPg, SPEN, NGED, SSEN). UKPN news pages and the SPEN and ENA sites returned 403 (manual sources README updated).
**Open questions for human:** seven, each with a recommendation, in the proposal (LCM `closed`, HHA closed milestone, UBS launch actual, OTC statuses, Restore category, keep unconfirmed `live` statuses, description edits).
**Suggested new backlog items:** R-184 (EPEX and Nord Pool GB continuous statuses), R-185 (N2EX IDA1/IDA2 and April 2027 changes), R-186 (DSO statuses and Restore category rule), R-187 (OTC rows)

## 2026-12-16 · R-052 · Apply rate histories for charges and levies (main session)
**Outcome:** done
**Summary:** Applied R-052: 77 dated rates and totals (FiT levelisation, CfD and Nuclear RAB levies, CM supplier charge, BSC charges, TNUoS, AAHEDC, RO), 17 sources, 83 citations, 7 new lookup codes. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-16-R-052-rate-histories-charges.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md (zonal tariffs in scope?)
**Suggested new backlog items:** none

## 2026-12-16 · R-052 · Rate histories for charges, levies and taxes (MEC-0123..0137)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new).
**Summary:** Drafted 77 `proposed` PARAMETER_VALUES rows (PAR-001050..001126) with 83 citations and 17 new primary sources (SRC-1050..1066): FiT levelisation fund, supply and EII-exempt supply for 7 quarters (Ofgem XLSX parsed directly), CfD and Nuclear RAB interim levy rates and reserve amounts (2024/25 to Q3 2026, including in-period adjustments), BSC Main and SVA Specified Charges 2026/27, TNUoS and AAHEDC 2025/26, RO 2025/26 level and EII exemption, and CM payment totals. 5 new LK_PARAMETER codes, 2 LK_UNIT codes, 2 SOURCES notes edits. Zonal and banded tariffs deliberately not stored (storage question in the proposal). One optional folder (2025/26 HH average tariff).
**Proposal:** research/proposals/2026-12-16-R-052-rate-histories-charges.md (drafts research/drafts/R-052/, builder build_r052.py)
**Sources consulted:** Ofgem FIT levelisation report pages and XLSX; https://www.emrsettlement.co.uk/document/settlement-data/key-figures-for-payments-2024-25/ and -2025-26/; EMRS CfD and Nuclear RAB ILR notices; https://bscdocs.elexon.co.uk/guidance-notes/schedule-of-main-and-sva-specified-charges ; https://www.neso.energy/document/356306/download ; /362106/download ; /364856/download ; GOV.UK RO level calculations 2024 to 2025 and 2025 to 2026
**Open questions for human:** five, each with a recommendation, in the proposal (new codes, BSC year dates, Q3 2026 original CfD rate, optional HH tariff, zonal storage).
**Suggested new backlog items:** R-188 (LCCC pages via manual source), R-189 (TNUoS history, zonal storage), R-190 (older rate histories), R-191 (BSC detail, UK ETS prices)

## 2026-12-16 · R-080 · Apply NESO contract lengths, EFA blocks and clearing prices (main session)
**Outcome:** done
**Summary:** Applied R-080: 14 auction-window sub-markets, 42 EFA-block delivery windows, 12 monthly average clearing prices, 2 sources, 161 citations. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-16-R-080-neso-contract-lengths-and-clearing-prices.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-16 · R-080 · Contract lengths and clearing prices for NESO services
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new).
**Summary:** Drafted 14 SUB_MARKET rows (daily auction windows for DC/DM/DR, Static FFR, QR, SR, BR and closed STOR), 42 DELIVERY_WINDOW rows for the six EFA blocks, 12 monthly average clearing prices (Aug and Sep 2026, NESO Monthly Balancing Cost Reports), 2 SOURCES and 161 citations. NESO publishes no administered price limits (notified in writing), so none are stored.
**Proposal:** research/proposals/2026-12-16-R-080-neso-contract-lengths-and-clearing-prices.md
**Sources consulted:** https://www.neso.energy/august-2026-monthly-balancing-cost-report ; https://www.neso.energy/september-2026-monthly-balancing-cost-report ; NESO documents 378246, 378266, 369921, 378251, 384306, 372476, 276606, 303546; STOR page
**Open questions for human:** five, with recommendations, in the proposal.
**Suggested new backlog items:** R-192, R-193, R-194, R-195

## 2026-12-16 · R-078 · Apply EEX GB power futures details (main session)
**Outcome:** done
**Summary:** Applied R-078: 3 INSTRUMENT_INFO rows, ECC (ORG-0080) with 3 clearing roles, 15 listed-maturity values, 2 peak sub-markets deprecated, venue-neutral load-shape definitions, 167 citations. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-15-R-078-eex-gb-power-futures-instrument-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-16 · R-111 · Apply reserve and restoration summaries (main session)
**Outcome:** done
**Summary:** Applied R-111: summaries for MEC-0010..0013 and MEC-0024 (every live market now has one), rewritten BR summaries, 8 reserve platform roles, 39 citations. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-16-R-111-reserve-descriptions-platform-roles.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-16 · R-111 · Reserve descriptions and platform roles (MEC-0010..0015, MEC-0024)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new).
**Summary:** Drafted DESCRIPTION rows for Quick Reserve, Slow Reserve and Restoration Services (5), rewrote the two Balancing Reserve summaries to remove the unsupported "ahead of the day-ahead energy market" timing (BR clears at 14:00 D-1 in the EAC auction), and added neso_eac and neso_smp platform roles for MEC-0012..0015 (8). 39 citations, no new sources.
**Proposal:** research/proposals/2026-12-16-R-111-reserve-descriptions-platform-roles.md (drafts research/drafts/R-111/approved/)
**Sources consulted:** https://www.neso.energy/document/364336/download ; https://www.neso.energy/document/375811/download ; https://www.neso.energy/document/377621/download ; https://www.neso.energy/document/303546/download ; https://www.neso.energy/document/378251/download ; https://www.neso.energy/industry-information/balancing-services/system-security-services/restoration-services
**Open questions for human:** four, with recommendations, in the proposal (BR wording, SMP roles, OBP wording, MEC-0024 status).
**Suggested new backlog items:** R-180, R-181, R-182

## 2026-12-16 · R-078 · Instrument details for the EEX GB power futures (MEC-0040, 0047, 0054)
**Outcome:** done, pending review (CSV/ untouched; dry run validator 0 errors, 12 warnings, none new; optional folders merge clean).
**Summary:** Read EEX Contract Specifications release 0106a in full for the GB parts (the current release, SRC-0228) plus the EEX power futures page and ECC company page. Drafted 3 INSTRUMENT_INFO rows (financial settlement, GBP 0.01 tick, 1 MW lot, last-trading rules; the web page's "cash/physical" is a contradicts citation), ECC clearing_house roles (new ORG-0080), 15 listed-maturity values and 3 minimum-lot values, 167 citations covering the mechanism, sub-market and instrument cells, and proposed deprecating peak Day and Weekend sub-markets SUB-000010/11 (not in the specification). No MARKET_INFO row (class exchange_derivative has none); descriptions already agree with the specification.
**Proposal:** research/proposals/2026-12-15-R-078-eex-gb-power-futures-instrument-details.md
**Sources consulted:** https://www.eex.com/fileadmin/EEX/Downloads/Rules/Contract_Specifications/20261120_EEX_Contract_Spezifications_0106a_E_FINAL.pdf ; https://www.eex.com/en/markets/power/power-futures ; https://www.eex.com/en/markets/trading-ressources/rules-and-regulations ; https://www.ecc.de/en/about-ecc/company
**Open questions for human:** six, in the proposal.
**Suggested new backlog items:** R-176, R-177, R-178, R-179

## 2026-12-16 · R-024 · Apply ICE contract details and clearing house (main session)
**Outcome:** done
**Summary:** Applied R-024: 5 INSTRUMENT_INFO rows (the first), ICE Clear Europe (ORG-0075) with 5 clearing-house roles, minimum trade sizes, 90 citations, new codes `spread` and `min_trade_size`. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-15-R-024-ice-instrument-info-clearing-house.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-16 · R-024 · Instrument details and clearing houses: ICE UK electricity contracts (MEC-0035..0039)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new; optional folder dry-runs clean).
**Summary:** Filled INSTRUMENT_INFO (5 rows) from ICE's contract specification PDFs, added ICE Clear Europe Limited (ORG-0075) with 5 clearing_house roles, confirmed REL-0031/0032 and added REL-0280 (spark spread to UBL), recorded the 3 lot to 1 lot minimum trade size change, replaced the copied MEC-0035 description. New codes: LK_INSTRUMENT_TYPE `spread`, LK_PARAMETER `min_trade_size`. Settlement type left blank for options and the spark spread (not stated).
**Proposal:** research/proposals/2026-12-15-R-024-ice-instrument-info-clearing-house.md (drafts research/drafts/R-024/, builder build_r024.py)
**Sources consulted:** ICE product pages and spec PDFs for 20788778, 20799523, 83049946, 83049566, 67738090; ICE circular 25/144; ICE Clear Europe EMIR Disclosure Statement v1.8; Companies House 06219884; Bank of England FMI supervision page (read only)
**Open questions for human:** eight, each with a recommendation, in the proposal (new codes, direction, ICEU mapping, settlement blanks).
**Suggested new backlog items:** R-172 (ICE tenors), R-173 (gas leg), R-174 (ICEU mapping, spark spread tick), R-175 (ICE contract rules)

---

## 2026-12-16 · R-073 · Apply UK Power Networks flexibility services (main session)
**Outcome:** done
**Summary:** Applied R-073 main drafts (106 citations, sub-market, market and technical edits, 5 parameter values, 2 milestones). This completes the per-DNO items R-068..R-073. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-15-R-073-ukpn-dso-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-073 · DSO details: UK Power Networks (MEC-0110..0111)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new; no lookup duplicates after R-071/R-072).
**Summary:** Cited and extended the two UKPN family rows and three sub-markets from the March 2026 statement (read in full with Appendix C) plus two new UKPN sources, the Participation Guidance v1.2 (SRC-0800) and the day-ahead launch webinar (SRC-0801). Added 106 citations, 18 sub-market edits (codes, directions, frequency, day-ahead lead time and band), market and technical values (single buyer, co-optimised, 12:00 gate closure, pay-as-bid day ahead, 10 kW and 30 minute minimums, operator dispatch), 6 eligibility rows, 5 parameter values (grace factor 5 percent, multiplier 3, LV fixed price GBP 70/kW/year), 2 milestones and a co_optimised_with link. Flagged a GBP/MWh versus GBP/MW/h availability unit discrepancy.
**Proposal:** research/proposals/2026-12-15-R-073-ukpn-dso-details.md (drafts research/drafts/R-073/, builder build_r073.py)
**Sources consulted:** Ofgem procurement statements ZIP (UKPN statement), https://files.dso.ukpowernetworks.co.uk/app/uploads/2024/10/Participation-Guidance-V1.2.pdf, https://files.dso.ukpowernetworks.co.uk/app/uploads/2024/04/Day-Ahead-Webinar-Slides-27.03.24.pdf
**Open questions for human:** ten, in the proposal (gate closure and pay-as-bid recency, mixed pricing, new codes, directions, optional TR milestones and example window).
**Suggested new backlog items:** R-168 (TR rounds and zones), R-169 (current guidance and clearing logic), R-170 (UKPN products without a row), R-171 (dispatch volumes)

## 2026-12-15 · R-072 · Apply SSEN Distribution flexibility services (main session)
**Outcome:** done
**Summary:** Applied R-072 with the legacy Dynamic/Restore and Emergency Flex options: new mechanism rows MEC-0140..0144, settlement parameters from the July 2026 service terms, 2025/26 and 2026/27 volumes. Decisions logged in research/review_queue.md. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-12-15-R-072-ssen-dso-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-072 · DSO details for SSEN Distribution (MEC-0104..0109)
**Outcome:** done, pending review (CSV/ untouched; dry run: validator 0 errors, 12 warnings, none new; the five optional folders dry-run clean when merged, `ou2_suspended` shows one more warning).
**Summary:** Read SSEN's March 2026 Procurement Statement in full (figures as images) and added three SSEN documents (SRC-0750 the April 2026 procurement report, SRC-0751 the July 2026 service terms, SRC-0752 the 2023 payment calculations). Drafted 184 citations, market structure and notes, dispatch fields from the service terms, grace factors and performance multipliers (code `availability_grace_factor` already added by R-071), 2026/27 planned and 2025/26 contracted MW, sub-market frequency and lead times, eligibility, the November 2025 day-ahead launch milestone, and two new mechanism rows: MEC-0140 LMA Interim Payment and MEC-0141 Secure ("Legacy-Secure"). Options: OU-2 suspended, direction up, day-ahead trial, legacy Dynamic and Restore (MEC-0142, 0143), Emergency Flex (MEC-0144). OU-2 `status` left `live` (no planned volume, 0 MW contracted in 2025/26).
**Proposal:** research/proposals/2026-12-15-R-072-ssen-dso-details.md (drafts research/drafts/R-072/, builder build_r072.py)
**Sources consulted:** https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/slc31e-reports--statements/slc31e--ssen-2026-27-flexibility-services-procurement-statement.pdf ; https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/slc31e-reports--statements/slc31e--ssen-2025-26-flexibility-services-procurement-report.pdf ; https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/service-documentation/std-agreement-for-flex-services-ver-3.0--ssen-service-terms_july-26.pdf ; https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/service-documentation/ssen-flexible-power---payment-calculations.pdf ; Find a Tender LMA notices (403, logged in manual_sources)
**Open questions for human:** ten, in the proposal (OU-2 status, direction, day-ahead trial, the two new rows, optional rows, new codes, blanks, SU mapping, dates).
**Suggested new backlog items:** R-164 (SSEN other non-standard services), R-165 (SSEN tender requirements, prices, bid assessment), R-166 (LMA tender notices, day-ahead full capability), R-167 (structure: notice and response periods)

## 2026-12-15 · R-071 · Apply SP Energy Networks North West flexibility services (main session)
**Outcome:** done
**Summary:** Applied R-071 (281 citations, 47 parameter values, 18 eligibility rows, 4 milestones, direction up, long-term bands blanked). Decisions logged in research/review_queue.md. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-12-15-R-071-spenw-dso-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-071 · DSO details for SP Energy Networks North West (MEC-0094..0103)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 12 warnings, none new; each optional folder dry-run 0 errors).
**Summary:** Read the April 2026 SP ENW statement (SRC-0014, from the Ofgem ZIP) in full and found three more SP ENW documents with the payment, settlement and dispatch detail the statement lacks: the May 2026 procurement report, the monthly-tender Appendix 2 technical specification and the January 2026 process-steps note. Drafted 281 citations, pay-as-bid and single-buyer fields, OU 24/7 window, minimum sizes, operator or self dispatch, grace factors and multipliers, 2026/27 requirements and 2025/26 tendered, contracted and dispatched volumes, 18 eligibility rows, monthly-launch milestones, monthly vs long-term sub-market naming, and direction both to up. R-011 settled (VA OU-2 name correct). Used build/scratch_r071 for the dry run so build/scratch_apply was not touched.
**Proposal:** research/proposals/2026-12-15-R-071-spenw-dso-details.md (drafts research/drafts/R-071/, builder build_r071.py)
**Sources consulted:** https://www.ofgem.gov.uk/sites/default/files/2026-06/Procurement-statements-2026-2027.zip (SP ENW statement); https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/document-library/ofgem-dfp-reporting/distribution-flexibility-services-procurement-report-2026.pdf; https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/monthly-tender/itt111546---sp-enw-flexibility-services-monthly-tenders-2026---appendix-2---technical-specification.pdf; https://www.enwl.co.uk/globalassets/future-energy/dso/reports/dso-governance/flexibility-procurement-and-dispatch-process-steps.pdf; FMR-PD v4.2 (SRC-0026, existing)
**Open questions for human:** twelve, each with a recommendation, in the proposal (families kept per response time, direction up, long-term bands, round milestones, new codes, minimum capacity, others).
**Suggested new backlog items:** R-160 (parent product grouping), R-161 (SP ENW tender appendices and agreement), R-162 (monthly tender calendar and results), R-163 (SP ENW document locations)

---

## 2026-12-15 · R-067 · Apply Capacity Market auction history (main session)
**Outcome:** done
**Summary:** Applied R-067: 22 auctions before 2026 (70 parameter values, 22 milestones, 3 one-off sub-markets, 27 sources, 125 citations). Decisions logged in research/review_queue.md. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-12-15-R-067-capacity-market-auction-history.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-067 · Capacity Market auction history (MEC-0029)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 12 warnings, none new).
**Summary:** Drafted 22 pre-2026 auctions (T-4 2014 to 2024, one T-3, T-1 2017 to 2024, the Early Auction and two TA auctions) as 70 parameter values (clearing price and capacity awarded for all; target and GBP 75 price cap where an Ofgem report states them), 20 `auction_held` milestones, 3 closed sub-markets for the one-off auction types (SUB-000350..352), 27 sources (Deloitte Auction Monitor reports on GOV.UK, Ofgem annual reports) and 123 citations. All 22 prices agree with Ofgem's history tables. Two TA milestones are in optional/ (milestone range was 20 ids). The two February 2022 auctions have no monitor report on GOV.UK, so their volumes are Ofgem-rounded.
**Proposal:** research/proposals/2026-12-15-R-067-capacity-market-auction-history.md (drafts research/drafts/R-067/, builder build_r067.py)
**Sources consulted:** GOV.UK Auction Monitor report pages (T-4 2014 to 2028/29, T-3, T-1 2018/19 to 2025/26, Early Auction, TA 2016 and 2017); Ofgem annual reports on the operation of the Capacity Market 2017/18, 2018/19, 2020/21 and 2021/22, 2022/23, 2023/24, 2024/25, 2025/26
**Open questions for human:** six, in the proposal (TA milestone ids, new sub-markets, rounded Ofgem volumes, auction date convention, publisher DESNZ, status closed).
**Suggested new backlog items:** R-156 (missing targets, caps and exact volumes), R-157 (agreement lengths and capex thresholds before 2026)

## 2026-12-15 · R-069 · Apply Northern Powergrid flexibility services (main session)
**Outcome:** done
**Summary:** Applied R-069 main drafts (136 citations, 15 parameter values, 12 eligibility rows, FlexAdvance market and technical rows, family direction up, SUB-000032 moved to MEC-0075). Decisions logged in research/review_queue.md. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-12-15-R-069-npg-dso-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-069 · DSO details: Northern Powergrid (MEC-0075..0082)
**Outcome:** done, pending review (CSV/ untouched; dry run: validator 0 errors, 12 warnings of which 2 are new X25 "planned date has passed" on the planned milestones; the three optional folders dry-run clean when merged).
**Summary:** Read NPg's April 2026 statement (SRC-0012) in full and added the June 2026 outage invitation to tender NPg26308 (SRC-0550) and the 2025/26 statement (SRC-0551). Mapped Figure 2's eight sub-markets to rows (moved SUB-000032 to the SU family; bands, DTD/GTU direction, frequencies, lead times, notes), added FlexAdvance MARKET_INFO and TECHNICAL rows, eligibility, requirement volumes, the 80 percent up-front share, June 2026 outage tender prices, two planned milestones and two relationships (136 citations).
**Proposal:** research/proposals/2026-12-15-R-069-npg-dso-details.md (drafts research/drafts/R-069/, builder build_r069.py)
**Sources consulted:** https://www.northernpowergrid.com/sites/default/files/assets/Distribution%20Flexibility%20Services%20Procurement%20Statement%202026-27.pdf ; https://piclo-so-docs.s3.eu-west-2.amazonaws.com/Northern+Powergrid+/06.2026/Document+2+-+Scope+and+Specification.pdf ; https://www.northernpowergrid.com/sites/default/files/assets/Distribution%20Flexibility%20Services%20Procurement%20Statement%202025-26%20v2.pdf ; NPg procurement outcomes workbook (not aggregated)
**Open questions for human:** twelve, in the proposal (direction `up`, SUB-000032 move, legacy-name rows, FlexAdvance status, 10 kW minimum, new codes, June tender values, past planned milestones, lead times, coupled_with, windows).
**Suggested new backlog items:** R-148 (outcomes workbook), R-149 (FlexAdvance derogation, FLX CP003, 2026 tender outcomes), R-150 (service terms and dated platform roles)

## 2026-12-15 · R-070 · Apply SP Energy Networks flexibility services (main session)
**Outcome:** done
**Summary:** Applied R-070 main drafts (58 citations, market and technical fields, 3 target capacities, 6 eligibility rows, 1 milestone). Decisions logged in research/review_queue.md. Validator 0 errors, 10 warnings.
**Proposal:** research/proposals/2026-12-15-R-070-spen-dso-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-070 · DSO details for SP Energy Networks (MEC-0089..0092)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 10 warnings, none new; optional folder dry-runs 0 errors).
**Summary:** Re-read the April 2026 SPEN Procurement Statement (SRC-0013, from the Ofgem ZIP; SPEN site returns 403) in full and drafted 58 citations, market structure and pay-as-bid pricing, 0 MW minimum capacity and operator dispatch fields, SU month-ahead sub-market details (monthly, P1M), 2026/27 requirements (149, 223, 100 MW), 6 eligibility rows and the June 2024 month-ahead launch milestone. Flagged unsupported legacy bands on SUB-000042/043/044/046 and that OU alone is not in the 2026/27 product list. No new sources, codes or relationships; B6 day-ahead DTU has no MEC range so it is an optional stop-gap and R-152.
**Proposal:** research/proposals/2026-12-15-R-070-spen-dso-details.md (drafts research/drafts/R-070/, builder build_r070.py)
**Sources consulted:** https://www.spenergynetworks.co.uk/userfiles/file/SP5175_SPEN_DSO_C31E_Procurement_Statement_2026_v8_003.pdf (read from https://www.ofgem.gov.uk/sites/default/files/2026-06/Procurement-statements-2026-2027.zip); SPEN ITT letter 2026 v3 (403, logged in manual_sources)
**Open questions for human:** eight, in the proposal (OU-15 status, B6 DTU row, min capacity and dispatch fields, unsupported bands, forecast status, others).
**Suggested new backlog items:** R-152 (B6 DTU row), R-153 (StormFlex and bilateral operational flexibility), R-154 (SPEN ITT letter and guidance), R-155 (legacy contract volumes)

## 2026-12-15 · R-065 · Apply CfD allocation rounds AR1 to AR6 (main session)
**Outcome:** done
**Summary:** Applied R-065: 6 allocation-round sub-markets, 19 milestones, 97 parameter values (strike prices, capacities, administrative strike prices), 20 sources, 224 citations, new code administrative_strike_price, indexation cpi. Roles held back. Decisions logged in research/review_queue.md.
**Proposal:** research/proposals/2026-12-15-R-065-cfd-allocation-rounds-ar1-ar6.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-065 · CfD allocation rounds AR1 to AR6 (MEC-0031)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 10 warnings, none new; the optional rows dry-run clean too).
**Summary:** Drafted AR1..AR6 as `allocation_round` sub-markets (SUB-000200..205, closed, 15-year contract from each round's generic CfD Agreement), 19 milestones (round notice dates, application windows, results), 45 parameter values for AR3 to AR6 (strike prices in 2012 prices, capacity awarded by technology), 20 GOV.UK sources (SRC-0500..0519) and 127 citations (CIT-004000..). The PAR range (50) could not hold AR1/AR2 and the administrative strike prices, so those 52 rows, 4 AR3-AR6 delivery-body roles (they add X11 warnings), an `administrative_strike_price` lookup code and a SCHEME_INFO `indexation` cell are in `research/drafts/R-065/optional/` with a renumbering script. AR4 to AR6 results PDFs scramble when extracted, so figures were read from the GOV.UK accessible webpages.
**Proposal:** research/proposals/2026-12-15-R-065-cfd-allocation-rounds-ar1-ar6.md (drafts research/drafts/R-065/, builder build_r065.py)
**Sources consulted:** https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-{4,5,6}-results (and accessible webpages, round-3-results, round-one-outcome, second-allocation-round-results PDFs) ; the statutory notices pages for AR2 to AR6 ; the standard terms pages for AR1 to AR6 (generic agreements) ; the AR1 allocation framework and budget notice ; https://www.gov.uk/government/publications/investing-in-renewable-technologies-cfd-contract-terms-and-strike-prices
**Open questions for human:** eight, in the proposal (apply optional AR1/AR2 and ASP rows, ASP lookup code, derived AR1 totals, DECC/BEIS publisher, delivery-body roles, `closed` round-end milestones, indexation cpi, MEC-0031 notes).
**Suggested new backlog items:** R-144 (budgets, applications and AR7/AR7a/AR8 dates), R-145 (DECC, BEIS, NGET orgs and AR1 to AR6 delivery-body roles), R-146 (allocation method and price basis)

## 2026-12-15 · R-077 · Apply power exchange rows (main session)
**Outcome:** done
**Summary:** Applied R-077 (290 citations, 35 parameter values, 8 order types, SEMOpx organisation, corrections to MEC-0060 gate closure and acronym, Nord Pool delivery windows in UK time, pre/post-fault blanked on exchange rows). Decisions per the agent's recommendations; logged in research/review_queue.md. Validator 0 errors, 10 warnings.
**Proposal:** research/proposals/2026-12-15-R-077-cite-wholesale-auctions-continuous.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-077 · Cite and verify the wholesale auction and continuous rows (MEC-0057..0066)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 10 warnings, none new; optional folder dry-runs clean).
**Summary:** Cited the ten EPEX, Nord Pool and SEMOpx rows from the local EPEX block-parameter, EPEX market-results and SEMOpx files and from Nord Pool's GB Product Specifications (2023), Day-ahead Regulations (2024), Intraday Regulations (2025) and support articles: 290 citations (supports coverage of the rows' values 29 to 186 of 228), 6 sources, SEMOpx organisation, 35 parameter values, 8 order-type rows, 1 MARKET_INFO row (MEC-0066), 4 lookup codes. All 16 stored EPEX order limits agree with the sheet. Corrections: MEC-0060 gate closure 09:20 to 15:30 and acronym DAA 1 to DAA 2; MEC-0062..0065 delivery windows (23:00 start UK time, were CET-based); SEM-GB IDA trading and settlement maxima 60 to 30; GMT to Europe/London where sources say GMT/BST or UK time; MEC-0062/0063 summaries rewritten in own words. Lead (b) settled: 17:30/08:00 is correct, 17:55/08:25 is in no source. EPEX brochure (SRC-0194) could not be re-read; EPEX uncited values left and flagged (R-137). ELIGIBILITY not drafted (R-136).
**Proposal:** research/proposals/2026-12-15-R-077-cite-wholesale-auctions-continuous.md (drafts research/drafts/R-077/, builder build_r077.py)
**Sources consulted:** research/manual_sources/ (EPEX block parameters, EPEX market results, SEMOpx page and Operating Procedures v9.0); https://www.nordpoolgroup.com/497dea/globalassets/download-center/rules-and-regulations/product-specifications-gb-18.04.23.pdf ; https://nordpoolgroup.com/49b336/globalassets/download-center/rules-and-regulations/day-ahead-market-regulations---gb-market.pdf ; https://www.nordpoolgroup.com/49f00c/globalassets/download-center/rules-and-regulations/intraday-market-regulations-september-2025.pdf ; Nord Pool support articles 8000086528, 8000077433, 8000088463
**Open questions for human:** ten, in the proposal (time-zone labels, MEC-0060 corrections, delivery windows, blank pre/post fault, GBP 3000/4000, new lookup codes, SEMOpx organisation and role, MEC-0066 1440, uncited EPEX values, ID collision check for ORG-0045 and ORD-000018..025).
**Suggested new backlog items:** R-136 (eligibility), R-137 (EPEX brochure local copy), R-138 (SEM-GB IDA links and structure), R-139 (newer Nord Pool GB specification)

## 2026-12-15 · R-068 · Apply NGED flexibility services (main session)
**Outcome:** done
**Summary:** Applied R-068 main drafts (107 citations, 2 sub-markets, 15 parameter values, 6 milestones, 4 lookup codes, 46 edits). All 11 questions decided per the agent's recommendations; logged in research/review_queue.md. Validator 0 errors, 11 warnings.
**Proposal:** research/proposals/2026-12-15-R-068-nged-dso-details.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-15 · R-068 · DSO details for NGED (MEC-0067..0072)
**Outcome:** done, pending review (CSV/ untouched; dry-run validator 0 errors, 11 warnings, none new; the four options dry-run clean on top of the main drafts).
**Summary:** Read the April 2026 statement and May 2026 report in full, plus the October 2025 deck and April 2025 statement (new sources SRC-0450, SRC-0451). Drafts: 107 citations (CIT-003500..003606), 2 new sub-markets (SU_HV_DTUGTD, SAOU_DA_DTUGTD; DTD/GTU = up, DTU/GTD = down), 18 sub-market edits (week-ahead SU closed April 2026, day ahead launched March 2026, Market Gateway codes, frequency, lead time), MARKET_INFO and TECHNICAL edits (pricing rules, gate closure 12:00 D-1, dispatch, no minimum capacity), 6 eligibility rows, 15 parameter values (grace factor and multiplier, volumes), 6 milestones (including legacy products ceasing in 2029), 2 OU_15 coupling links and 4 new lookup codes. Platform roles confirmed unchanged. Not stored: SU_SPP, SU_SEP, Sustain, FlexUp codes, SU's four 4-hour windows (need a delivery_window table), contract-length bands.
**Proposal:** research/proposals/2026-12-15-R-068-nged-dso-details.md (drafts research/drafts/R-068/, builder build_r068.py)
**Sources consulted:** https://dso.nationalgrid.co.uk/downloads/15141/nged-dso-distribution-flexibility-services-procurement-statement-2026-27.pdf ; https://dso.nationalgrid.co.uk/downloads/15152/nged-distribution-flexibility-services-procurement-report-2025-26.pdf ; https://dso.nationalgrid.co.uk/downloads/15098/unlocking-the-power-of-flexibility-deep-dive-oct-2025-1-.pdf ; https://www.nationalgrid.co.uk/downloads-view-reciteme/697312 ; https://www.nationalgrid.co.uk/downloads-view-reciteme/616794 (Nov 2022, background only) ; research/manual_sources/fmr-pd-product-definitions v4.2.pdf
**Open questions for human:** eleven, in the proposal (OU_15 direction, Restore status, 2029 milestones, DTU/GTD sub-markets, SU dispatch, new codes, coupled_with, min capacity 0, delivery windows, contract lengths).
**Suggested new backlog items:** R-140 (delivery_window table), R-141 (SU_SPP, SU_SEP, Sustain, FlexUp, Restore status), R-142 (requirement tables), R-143 (FMR-VSM settlement rules)

## 2026-12-15 · R-076 · Apply NESO constraint, stability, restoration, BM, trading and DFS rows (main session)
**Outcome:** done
**Summary:** Applied R-076. Q1 decided by the human (LCM stays live). The human then switched to autonomous build mode: Q2-Q10 decided by the main session per the agent's recommendations and logged in research/review_queue.md (new). Validator 0 errors, 11 warnings.
**Proposal:** research/proposals/2026-12-14-R-076-cite-neso-constraint-services.md
**Sources consulted:** none beyond the agent's
**Open questions for human:** see research/review_queue.md
**Suggested new backlog items:** none

## 2026-12-14 · R-004 batch 9 · Apply charges, levies and taxes summaries (main session)
**Outcome:** done
**Summary:** Applied batch 9 (MEC-0123..0137) after review: 15 summaries, 16 parameter values, 1 milestone, 5 sources, 47 citations. TNUoS revenue figures set to `forecast`; future levy rates and budgets kept `draft`; the 92% CCA discount stored under the new parameter code `rate_discount`; CPS closure milestone accepted with MEC-0136 left `live`; the UK-EU ETS link stays a note in the summary. Validator 0 errors, 11 warnings.
**Proposal:** research/proposals/2026-12-14-R-004-description-batch9.md
**Sources consulted:** research/manual_sources/Written Statements 2026-04-16.txt (checked the CPS removal wording)
**Open questions for human:** none
**Suggested new backlog items:** none (R-130 reworded)

## 2026-12-14 · R-076 · Cite and verify the NESO constraint, voltage, stability, restoration, BM, trading and DFS rows (MEC-0019..0028)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 11 warnings, none new; the optional files dry-run clean too).
**Summary:** None of the ten rows had MARKET_INFO, TECHNICAL or ELIGIBILITY rows, so the drafts add 8 MARKET_INFO, 5 TECHNICAL, 16 ELIGIBILITY, 2 PARAMETER_VALUES (the 14 May 2026 interconnector within-day trading limit, 1,500 MW total and 300 MW per link), 3 milestones and 2 platform roles, with 164 citations (CIT-002051..002214) and 12 sources (SRC-0302..0313: LCM terms, guidance and glossary, DFS rules, terms and guidance v19, Q3 2026 routes-to-market review, DfC slides, Y-1 round 3 and long-term 2029 ITTs, Elexon gate closure glossary, trading notice). All 163 in-scope values are cited (was 20 of 73 on the mechanism table). Corrections: names and acronyms of MEC-0020 (DfC), MEC-0024 (renamed Restoration Services; no NESO page says "Electricity System Restoration Events") and MEC-0026 (Balancing Mechanism, BM), five blank directions filled. The LCM replacement by DFS from 7 October 2026 is still in the future tense in every source, so MEC-0019 stays `live`; the Y-1 page now reports Round 3 awarded (18.1 GVA.s) and Round 4 at EOI. BSC Section Q could not be read (JavaScript page; manual source row added).
**Proposal:** research/proposals/2026-12-14-R-076-cite-neso-constraint-services.md (drafts research/drafts/R-076/, builder build_r076.py)
**Sources consulted:** https://www.neso.energy/industry-information/balancing-services/{local-constraint-market,demand-flexibility-service,trading,constraints-collaboration-project,system-security-services/restoration-services,stability-market/mid-term-y-1-stability-market,stability-market/long-term-2029-tender} ; https://www.neso.energy/document/{277791,352126,277801,379391,379396,346011,388931,390696,365156}/download ; https://www.neso.energy/q3-2026-demand-side-flexibility-route-market-quarterly-update ; https://www.elexon.co.uk/glossary/gate-closure/
**Open questions for human:** ten, in the proposal (LCM status, directions, renames, LCM unit, Y-1 summary refresh, MEC-0025 class, duplicate milestone, DFS category, new codes and gate-closure structure, DFS BM-unit eligibility).
**Suggested new backlog items:** R-131 (relative gate closure structure), R-132 (re-check LCM close), R-133 (BSC Sections Q and T), R-134 (sub-markets and DfC technical table), R-135 (stability and restoration follow-ups)

## 2026-12-14 · R-004 batch 9 · DESCRIPTION summaries for charges, levies and taxes (MEC-0123..0137)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 11 warnings, none new).
**Summary:** 15 `proposed` summaries (every active row; none deprecated), 47 citations (CIT-002500..002546), 5 new primary sources (SRC-0330..0334: Ofgem FIT page, EMRS Nuclear RAB scheme page and three EMRS news items), 16 parameter values (PAR-000130..000145: 2027/28 and 2028/29 levy rates and budgets as `draft`, Nuclear RAB Q4 2026 adjustment and Q1 2027 rates, TNUoS generation and demand revenue, AAHEDC components, CCA discount) and 1 milestone (MIL-000060, Carbon Price Support removal planned April 2028, from the Treasury statement read from the local copy). Found that SRC-0104's URL now returns the EMRS news index, and that Ofgem's FIT page gives the FiT legal basis (leads on R-130).
**Proposal:** research/proposals/2026-12-14-R-004-description-batch9.md (drafts research/drafts/R-004/batch9/)
**Sources consulted:** https://www.neso.energy/document/{376336,375086,384481}/download ; https://www.gov.uk/guidance/climate-change-levy-rates ; https://www.gov.uk/government/publications/uk-emissions-trading-scheme-uk-ets-policy-overview/uk-emissions-trading-scheme-uk-ets-a-policy-overview ; https://www.ofgem.gov.uk/environmental-and-social-schemes/feed-tariffs-fit ; https://www.emrsettlement.co.uk/schemes/nuclearrab/ ; https://www.legislation.gov.uk/uksi/2014/{2014,3354}/contents ; the Treasury statement (research/manual_sources/)
**Open questions for human:** six, in the proposal (accept summaries, `draft` status for future levy rates, CCA discount coding, CPS milestone, no UK-EU link milestone type, R-130).
**Suggested new backlog items:** R-130

## 2026-12-14 · R-075 · Apply NESO reserve citations (main session)
**Outcome:** done
**Summary:** Nine questions decided one by one, plus one human query. The 300 s QR initiation value was really the Minimum Activation Period, so it is now recorded as a parameter (with the recovery period, for QR and SR) before the correction to 0. The human pointed to the QR Service Summary (SRC-0300) and to the Linking Notice's two-hour maximum utilisation period, which is stored from the market side as `min_continuous_delivery` (SRC-0301). OFR closed 17 April 2026 (date kept on its original source). Positive SR trading period 30 to 360; SR and QR minimum ramp rates; SR pre_fault unknown. Applied from `research/drafts/R-075/approved/`; validator 0 errors, 11 warnings (the OFR milestone warning cleared).
**Proposal:** research/proposals/2026-12-14-R-075-cite-neso-reserve.md
**Sources consulted:** https://www.neso.energy/document/{364336,365006,369916,377621,375811,369921}/download
**Open questions for human:** none
**Suggested new backlog items:** none (leads added to R-108 and R-113)

## 2026-12-14 · R-004 batch 8 · Apply DSO family summaries (main session)
**Outcome:** done
**Summary:** Human approved the 14 summaries (MEC-0091..0111) with one fix: MEC-0109 reworded so VA OU-WA reads availability refined month ahead, utilisation confirmed week ahead. The human downloaded the FMR-PD v4.2 PDF (and other blocked documents) to `research/manual_sources/`; all 14 FMR-PD citations were re-checked against Table 3 (PDF p.7) and their locators updated. Applied with `scripts/apply_research.py` from `research/drafts/R-004/batch8/approved/`; validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-12-14-R-004-description-batch8.md
**Sources consulted:** research/manual_sources/ (local copy of https://bscdocs.elexon.co.uk/flex-market/flexibility-market-rules/fmr-pd-product-definitions)
**Open questions for human:** none
**Suggested new backlog items:** R-114 (FMR-PD effective date; use the other manual downloads)

## 2026-12-14 · R-075 · Cite and verify the NESO reserve rows (MEC-0010..0018)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 11 warnings, one fewer than before).
**Summary:** 264 citations (CIT-001727..001990) and 13 new NESO sources (SRC-0287..0299: Retired Reserve services page, SR go-live notice, QR/SR/BR guidance, SR and BR service terms and procurement rules, STOR auction rules and guidance, Fast Reserve tender rules, MW Dispatch UKPN guidance). 294 of 298 values in scope are now cited (was 32 of 131). Corrections: QR `max_initiation_time_s` 300 to 0 (notice to start ramping is 0 minutes); OFR `status` live to closed (NESO: "Fast reserve service has now ceased"), MIL-000004 planned to actual. New: MARKET_INFO MEC-0012..0018, TECHNICAL MEC-0014..0018, ELG-000068..085, MIL-000046/47 (Slow Reserve launched 31 March 2026 from the go-live notice), REL-0046..0085 (QR replaces OFR; 38 co-optimisation links), LK_UNIT `gbp_per_h`. All delivery windows use the R-110 offset (23:00 service day for QR/SR/BR, 05:00 for STOR and MW Dispatch). Resolved the R-076 leads on OFR closure and the SR go-live notice. Found that BR summaries say BR is bought before the day-ahead energy market although the v3 rules close it at 14:00 D-1 in the EAC auction.
**Proposal:** research/proposals/2026-12-14-R-075-cite-neso-reserve.md (drafts research/drafts/R-075/)
**Sources consulted:** https://www.neso.energy/industry-information/balancing-services/reserve-services/retired-reserve-services ; https://www.neso.energy/document/{378736,378266,364276,365006,369916,369921,375811,369846,378251,303546,189891,189926,134361,300496}/download
**Open questions for human:** nine, in the proposal (QR initiation correction, OFR closure, gbp_per_h unit, SR linked windows, ramp-rate bounds, SR pre_fault, co-optimisation links, MW Dispatch gate closure, BR non-BM no).
**Suggested new backlog items:** R-111 (QR/SR descriptions, BR summary check, platform roles), R-112 (MW Dispatch variants and status), R-113 (reserve milestones, pending Article 18 changes, price limits)


## 2026-12-14 · R-004 batch 8 · DESCRIPTION summaries for DSO families MEC-0091..0111
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 12 warnings unchanged).
**Summary:** 14 `proposed` DESCRIPTION rows (SPEN 2, SP Electricity North West 6, SSEN 4, UKPN 2) and 35 citations (CIT-002000..002034), each tied to the DNO's 2026/27 statement and the FMR-PD v4.2 variant; 7 deprecated rows skipped. No new sources or milestones. Contradictions (SPEN inferred SA OU-DA, ENWL payment wording and 2/15-minute split, SSEN post-fault wording, UKPN LTSU/DA SU) are leads on R-070..R-073.
**Proposal:** research/proposals/2026-12-14-R-004-description-batch8.md
**Sources consulted:** https://www.ofgem.gov.uk/sites/default/files/2026-06/Procurement-statements-2026-2027.zip (SPEN, UKPN) ; https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/document-library/ofgem-dfp-reporting/sp-enw-distribution-flexibility-services-procurement-statement-2026..pdf ; https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/slc31e-reports--statements/slc31e--ssen-2026-27-flexibility-services-procurement-statement.pdf ; https://rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions
**Open questions for human:** see the proposal (3, all with recommendations)
**Suggested new backlog items:** none

---

## 2026-12-14 · R-074 · Apply NESO frequency response citations (main session)
**Outcome:** done
**Summary:** Human decisions taken one by one, then applied with `scripts/apply_research.py` from `research/drafts/R-074/approved/` (built by `build_approved.py`). LFSM payment flags `no` with a clarifying description sentence (class kept); FSM dispatcher `self`, `automatic_frequency`, note on the NESO instruction; supplier eligibility `unknown`; DC/DM/DR delivery window 23:00 to 23:00 next day via R-110; DC/DM/DR direction cited to the Provider Guidance v14 p.6 (medium) and the Procurement Rules p.27 (context). CIT-001674 dropped (contradicted the old MEC-0009 value now corrected). Validator 0 errors, 12 warnings (unchanged).
**Proposal:** research/proposals/2026-11-30-R-074-cite-neso-frequency-response.md
**Sources consulted:** https://www.neso.energy/document/276606/download ; https://www.neso.energy/document/378246/download
**Open questions for human:** none
**Suggested new backlog items:** none (R-108 widened)

## 2026-12-14 · R-110 · Delivery window end offset (main session)
**Outcome:** done
**Summary:** Human decision: record delivery windows that cross midnight rather than leave them blank. Added MARKET_INFO `delivery_window_end_offset_days` (integer 0 or 1) after `delivery_window_end`, validator X28 (offset 0 or 1, needs both times, end after start unless offset 1, at most 24 hours) with 7 mutation tests, CHANGE_LOG rows, coverage report treats the column as optional, agent Data section updated.
**Proposal:** research/proposals/2026-12-14-R-110-delivery-window-end-offset.md
**Sources consulted:** https://www.neso.energy/document/378246/download (Service Day definition, PDF p.27)
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-30 · R-074 · Cite and verify the NESO frequency response rows (MEC-0001..0009)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors).
**Summary:** 261 citations (CIT-001430..001690) and 7 new sources (SRC-0280..0286: Response Service Terms, Dynamic Provider Guidance v14, Static FFR Service Terms, MFR FAQ, CUSC section 4 v1.33, MFR prices Oct 2026, Serviced Grid Code Rev 33). 318 of 330 values in scope are now cited; 12 are unsupported. One correction: MEC-0009 `max_capacity_mw` not_applicable to 100 (Maximum Sell Size). New rows: MEC-0008 MARKET_INFO and TECHNICAL, 5 ELIGIBILITY rows. The MFR holding payment attaches to FSM (MEC-0008): CUSC 4.1.3 pays Mode A only when NESO instructs, and the NESO FAQ says LFSM is not an ancillary service and is unpaid; unit GBP/MW/h. The supplier `no` values are not supported by the service terms (optional edit to `unknown`).
**Proposal:** research/proposals/2026-11-30-R-074-cite-neso-frequency-response.md (drafts research/drafts/R-074/)
**Sources consulted:** https://www.neso.energy/document/{384606,276606,384301,352396,91361,276961,362676,378246,384306,372476,282401}/download; NESO Dynamic Services, MFR and SFFR pages
**Open questions for human:** seven, in the proposal (LFSM class, LFSM payment flags, supplier values, MEC-0008 dispatcher, unit, delivery window, unsupported direction).
**Suggested new backlog items:** R-108 (direction convention, CC.8.1), R-109 (MFR monthly prices)

---

## 2026-11-30 · R-004 batch 7 · DESCRIPTION summaries for the DSO families
**Outcome:** done (pending review).
**Summary:** Drafted 11 `proposed` DESCRIPTION rows for the non-deprecated DSO families in MEC-0067..0090 (NGED legacy Dynamic, Restore, Secure and its OU-15, SA OU-DA and SU; NPg SU, SA OU-WA, FlexAdvance and SA OU-15; SPEN OU-15), each tied to its FMR-PD product and the DNO's April 2026 statement, plus 24 citations. No new sources or milestones. Contradictions for R-068..R-070: NPg sub-market numbering (Figure 2 shows eight sub-markets, none numbered 9 or 10; SUB-000032 is Sub-market 2, LV SU), NPg direction (DTD/GTU only), NGED legacy products absent from the 2026/27 list, SPEN OU-15 not supported, FLX CP003 date (12 May 2026). Dry-run passes (validator 0 errors, 12 warnings).
**Proposal:** research/proposals/2026-11-30-R-004-description-batch7.md
**Sources consulted:** SRC-0011, SRC-0012, SRC-0013, SRC-0043 (re-read from the DNO PDFs); https://rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions; SRC-0029 (ENA, HTTP 403, relied on the R-008 reading)
**Open questions for human:** none that block; see the proposal's contradictions.
**Suggested new backlog items:** none

---

## 2026-11-30 · R-004 batch 6 and R-087/R-027 applied (main session)
**Outcome:** done.
**Summary:** Human took eight decisions one by one. Batch 6: 13 scheme summaries and 9 milestones. R-087/R-027: trading period 240 for DC/DM/DR and Static FFR; Static FFR gate closure 11:00 and not co-optimised; MFR auction fields blanked and `co_optimised` `not_applicable`; three unsupported platform roles deprecated; the MFR holding payment held for R-074. R-104 folded into R-077. `apply_research.py` allows a decided `record_status` edit. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-11-30-R-004-description-batch6.md; research/proposals/2026-11-30-R-087-mfr-sffr-trading-period.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-30 · R-087 and R-027 · MFR and Static FFR market fields, trading period
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 12 warnings).
**Summary:** `min/max_trading_period_minutes` goes from 30 to 240 for DC, DM, DR High/Low and Static FFR (Response Window is a four-hour block, SRC-0047 p.27; Static FFR Guidance July 2026); QR stays at 30 (SRC-0048). Static FFR gate closure becomes 11:00 D-1 and `co_optimised` no (standalone auction, new SRC-0255). MEC-0007 auction, gate closure, trading and settlement fields are blanked (SRC-0121: Grid Code obligation with monthly holding prices); MEC-0008 gets a MARKET_INFO row with the availability payment flag and unit. 29 edits, 1 new row, SRC-0255..0257, CIT-001300..001353. Optional role deprecations (MOR-000020, 21, 24) are in `optional/`. No relationship rows exist for MEC-0007/0009, so none changed (R-041 b).
**Proposal:** research/proposals/2026-11-30-R-087-mfr-sffr-trading-period.md (drafts research/drafts/R-087/)
**Sources consulted:** NESO Response Procurement Rules v6 (doc 378246); Static FFR Procurement Rules v2.0 (384306), Service Terms (384301), Guidance (372476); Frequency Response Market Information Reports (321086, 321111); QR Procurement Rules v4.0 (378266); NESO MFR, SFFR and EAC pages; MFR prices spreadsheet (276961)
**Open questions for human:** seven, in the proposal (MFR payment fields and the LFSM/FSM split, MEC-0007 settlement period, co_optimised code, role deprecations).
**Suggested new backlog items:** R-104 (exchange and SEM auction trading periods), R-105 (Static FFR platform and a 2026 market information report), both added.

---

## 2026-11-30 · R-004 batch 6 · Descriptions for the CM, CfD, LDES and government schemes
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 12 warnings).
**Summary:** 13 `proposed` DESCRIPTION rows (MEC-0029, 0031, 0032, 0113..0122); MEC-0030 skipped (deprecated). SOURCES +2 (SRC-0230 EMRS CM page, SRC-0231 GOV.UK CfD explainer), CITATIONS +24 (CIT-001213..001236), MILESTONE +9 (MIL-000037..000045). No AR8 values or HM Treasury roles used. Contradictions recorded, not changed: the interconnector handbook puts NorthConnect (withdrawn 2022) in Window 2, and states the TNUoS route for top-ups; the GOV.UK CfD explainer says 15 years; HPC GBP 89.50 conditional vs the Sizewell C FID.
**Proposal:** research/proposals/2026-11-30-R-004-description-batch6.md (drafts research/drafts/R-004/batch6/)
**Sources consulted:** NESO CM and CfD pages, EMRS CM page, GOV.UK CfD, HPC, WCfD and hydrogen pages, Ofgem RO, FIT, SEG, REGO and LDES pages, the interconnector handbook and DPA summary PDFs, legislation.gov.uk (Nuclear Energy (Financing) Act 2022 Part 2; Electricity Capacity Regulations 2014 contents).
**Open questions for human:** none
**Suggested new backlog items:** none (leads go to R-047 and R-045).

## 2026-11-30 · R-015 and R-004 batch 5 applied (main session)
**Outcome:** done.
**Summary:** Human took the six decisions one by one, all as recommended. R-015: payment and response fields for the 21 standard DSO families from FMR-PD (minimum utilisation time held for R-101). R-004 batch 5: 7 futures summaries; EEX settlement and peak-tenor contradictions to R-078. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-11-30-R-015-dso-payment-fields.md; research/proposals/2026-11-30-R-004-description-batch5.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** R-101 (added).

## 2026-11-30 · R-004 batch 5 · Descriptions for the futures (MEC-0036..0056)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 12 warnings).
**Summary:** 7 `proposed` DESCRIPTION rows for the family rows (ICE UBL, options, UPL, Spark Spread in past tense; EEX GB base, peak, TB2 with the go-live described as confirmed, not done). SOURCES +5 (SRC-0225..0229), CITATIONS +14 (CIT-001041..001054). EEX contract specification (release 0106a) contradicts the EEX web page (financial only, no physical) and the peak Day/Weekend sub-markets.
**Proposal:** research/proposals/2026-11-30-R-004-description-batch5.md (drafts research/drafts/R-004/batch5/)
**Sources consulted:** ice.com product pages 20799523, 83049946, 67738090; https://www.ice.com/publicdocs/circulars/25144.pdf; EEX Contract Specifications 0106a; EEX TBx webinar (17 Sep 2026); EEX power futures and renewable hedging pages
**Open questions for human:** none blocking; see contradictions 1 and 2 in the proposal (settlement type and peak tenors, for R-078).
**Suggested new backlog items:** none

## 2026-11-30 · R-015 · DSO payment and response fields from FMR-PD
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 12 warnings).
**Summary:** 21 standard-variant DSO families get a `proposed` MARKET_INFO row (availability/utilisation payment flags and units) and a TECHNICAL row (`max_time_to_full_delivery_s` 120/900/not_applicable, `delivery_duration_minutes` 30), all from FMR-PD v4.2 Table 3. CITATIONS +114 (CIT-001100..001213). Legacy NGED and NPg FlexAdvance rows skipped.
**Proposal:** research/proposals/2026-11-30-R-015-dso-payment-fields.md (drafts research/drafts/R-015/)
**Sources consulted:** https://rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions
**Open questions for human:** six, in the proposal (initiation vs full delivery, not_applicable codes, 30 minutes as delivery duration, DNO derogations).
**Suggested new backlog items:** none

## 2026-11-30 · R-006 batch 3 and R-004 batch 4 applied (main session)
**Outcome:** done.
**Summary:** Human approved both as recommended. Exchange statuses: 12 `live` confirmations with `status_as_of`, ICE UK Spark Spread `closed` (delisting circular), TB2 launch kept `planned`, Nord Pool half-hourly confirmation dropped. 11 summaries for the BM, OTC and exchange markets. Leads passed to R-076 and R-077. Validator 0 errors, 12 warnings.
**Proposal:** research/proposals/2026-11-24-R-006-status-batch3.md; research/proposals/2026-11-24-R-004-description-batch4.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-24 · R-006 batch 3 · Status of exchanges, auctions and futures (MEC-0033..0066)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 13 warnings: 10 before, plus the blank SRC-0223 publisher and 2 expected X25 notes).
**Summary:** 13 `live` confirmations with `status_as_of` 2026-11-24 (MEC-0036, 0038, 0040, 0047, 0057..0065; MEC-0063 low confidence). N2EX still runs (NESO daily dataset); the EPEX 30-minute auction ran through 2025; SEMOpx says IDA-1 and IDA-2 are coupled with GB. UK Spark Spread (ICE Circular 25/144, discontinuation 12 Dec 2025) and EEX GB TB2 (launch 21 Sep 2026) kept `live` with `planned` milestones MIL-000035/36 because no source reports them done. MEC-0033/34/35/37/66 unchanged. SOURCES +10 (SRC-0215..0224), CITATIONS +41 (CIT-001000..001040), MILESTONE +2. epexspot.com blocked automated reads (403).
**Proposal:** research/proposals/2026-11-24-R-006-status-batch3.md (drafts research/drafts/R-006/batch3/)
**Sources consulted:** https://www.ice.com/publicdocs/circulars/25144.pdf; https://www.eex.com/fileadmin/Global/News/EEX/EEX_Customer_Information/2026/20260911_EEX_Customer_Information_-_Renewable_Power_Future_Update.pdf; https://www.eex.com/fileadmin/Global/News/EEX/EEX_Press_Release/2026/261106_EEX_Group_Volumes_Oct_2026.pdf; EPEX SPOT annual results 2025 (SRC-0219); Nord Pool GB day-ahead and intraday regulations and June 2026 report; https://www.neso.energy/data-portal/day-ahead-power-exchange-prices-nordpool; https://www.semopx.com/markets/intraday-market
**Open questions for human:** seven, in the proposal (Spark Spread `closed`?, GB TB2, MEC-0063 weak evidence, EPEX 2025 evidence, ICE/EEX confirmations, SEMOpx organisation, N2EX name).
**Suggested new backlog items:** R-099 (re-check unconfirmed exchange statuses), R-100 (SEMOpx and Utility Regulator organisations)

---

## 2026-11-24 · R-004 batch 4 · DESCRIPTION summaries: BM, OTC, exchange auctions and continuous (MEC-0026, 0033, 0034, 0057..0061, 0064..0066)
**Outcome:** done, pending review (CSV/ untouched; dry-run passes, validator 0 errors, 10 warnings).
**Summary:** 11 `proposed` summaries (MEC-0062/0063 skipped), SOURCES +3 (SRC-0193..0195), CITATIONS +15 (CIT-000944..000958). EPEX facts rest on one 2024 brochure (epexspot.com pages returned 403). Found: MEC-0060 gate closure 09:20 GMT contradicts the brochure (15:30 GMT); SEMOpx timings (17:55, 08:25) differ from the stored 17:30 and 08:00; time zone GMT vs GMT/BST (R-061).
**Proposal:** research/proposals/2026-11-24-R-004-description-batch4.md
**Sources consulted:** https://www.neso.energy/what-we-do/systems-operations/what-balancing-mechanism; https://www.elexon.co.uk/operations-settlement/balancing-and-settlement/balancing-mechanism/; https://www.epexspot.com/sites/default/files/2024-07/Trading%20brochure%20July%202024.pdf; https://www.nordpoolgroup.com/49efe0/globalassets/download-center/rules-and-regulations/intraday-market-regulations-september-2025.pdf; https://support.nordpoolgroup.com/support/solutions/articles/8000086528-about-the-sem-gb-intraday-auction; https://www.nordpoolgroup.com/en/trading/Intraday-trading/; https://www.ofgem.gov.uk/sites/default/files/2023-12/Call%20for%20Input%20-%20Power%20Market%20Liquidity.pdf
**Open questions for human:** accept a 2024 EPEX brochure as the source for GB times, or hold MEC-0057..0061 until a current EPEX page is readable?
**Suggested new backlog items:** none

---

## 2026-11-24 · R-006 batch 2 and R-004 batch 3 applied (main session)
**Outcome:** done.
**Summary:** Human approved both as recommended. R-006 batch 2: statuses and `status_as_of` for 20 NESO mechanisms (STOR and Distributed ReStart `closed`; OFR kept `live`), 5 milestones, Slow Reserve `replaces` STOR; unconfirmed items held (Slow Reserve go-live date, Quick Reserve replaces OFR). R-004 batch 3: 8 summaries. Leads passed to R-076. Validator 0 errors, 10 warnings.
**Proposal:** research/proposals/2026-11-24-R-006-status-batch2.md; research/proposals/2026-11-24-R-004-description-batch3.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-24 · R-006 batch 2 · status and `status_as_of`, NESO services (MEC-0001..0017, 0024..0028)
**Outcome:** partial, pending review (CSV/ untouched; dry-run passes, validator 0 errors).
**Summary:** 20 mechanisms get `status_as_of` 2026-11-24; MEC-0016 STOR and MEC-0025 Distributed ReStart (a project that ended Oct 2023) go to `closed`; MEC-0017 OFR stays `live` with no date (closure still in the future tense); MEC-0024 ESRE untouched. Drafted SRC-0168..0173, CIT-000866..000909, MIL-000012..000018, REL-0044..0047 (SR replaces STOR, QR replaces OFR).
**Proposal:** research/proposals/2026-11-24-R-006-status-batch2.md
**Sources consulted:** NESO pages for dynamic services, MFR, SFFR, quick, slow, balancing reserve, STOR, fast reserve, Distributed ReStart, restoration services, BM, trading, DFS
**Open questions for human:** see the proposal (8 questions: MEC-0025 closed, MFR live, unread Slow Reserve go-live notice PDF, STOR milestone date, undated replaces rows, OFR, ESRE, Trading restriction notice).
**Suggested new backlog items:** none

## 2026-11-24 · R-004 batch 3 · DESCRIPTION summaries, NESO constraint, voltage, stability, restoration (MEC-0019..0028)
**Outcome:** partial, pending review (CSV/ untouched).
**Summary:** Drafted 8 `proposed` DESCRIPTION rows (MEC-0019..0023, 0025, 0027, 0028), 3 SOURCES (SRC-0190..0192), 14 CITATIONS (CIT-000930..000943) and 2 MILESTONE rows (MIL-000025..000026). MEC-0024 held back (no NESO page uses the name "Electricity System Restoration Events"); MEC-0026 belongs to batch 4. Found that MEC-0025 Distributed ReStart was a project (Jan 2019 to Oct 2023) though `live`. Dry-run of apply_research.py passes (validator 0 errors, 10 warnings).
**Proposal:** research/proposals/2026-11-24-R-004-description-batch3.md
**Sources consulted:** NESO pages: demand-flexibility-service, local-constraint-market, constraints-collaboration-project, reactive-power-market, stability-market pages, restoration-services, electricity-system-restoration-standard, trading, about/our-projects/distributed-restart
**Open questions for human:** what is MEC-0024 ESRE meant to be; MEC-0025 status (project, not a service).
**Suggested new backlog items:** none

---

## 2026-11-24 · R-004 batch 2 and R-006 batch 1 applied (main session)
**Outcome:** done.
**Summary:** The human approved both runs as recommended. New generic apply step `scripts/apply_research.py` (approved-drafts folder: `<TABLE>.csv` appends and `<TABLE>_edits.csv` cell edits; backup, validation, rollback, CHANGE_LOG). R-004 batch 2: 5 reserve summaries, OFR closure milestone kept `planned` and its summary in the present tense. R-006 batch 1: MEC-0021 `shelved`, MEC-0022 `live`, MEC-0020/0023 `planned` with `status_as_of`; MEC-0019 LCM stays `live` (switch to DFS unconfirmed, recorded as planned). Validator 0 errors, 10 warnings.
**Proposal:** research/proposals/2026-11-24-R-004-description-batch2.md; research/proposals/2026-11-24-R-006-status-batch1.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-24 · R-006 batch 1 · Status of MEC-0018..0023
**Outcome:** done, pending review (CSV/ untouched).
**Summary:** Checked the six doubtful NESO mechanisms against NESO pages read on 2026-11-24. Proposed: MEC-0019 LCM `closed` (DFS replaces it from 7 Oct 2026; medium, sources still in future tense), MEC-0021 `shelved` (new LK_STATUS code; NESO will not implement a D-1 reactive market, revisit 2027 at the earliest), MEC-0022 `live` (contracts awarded Nov 2024 and Feb 2026), MEC-0020 and MEC-0023 stay `planned`, MEC-0018 left blank (page does not state status). Drafted SRC-0160..0167, CIT-000850..000865, MIL-000007..000011, REL-0043 (DFS replaces LCM). Scratch validation 0 errors (9 warnings; new X25 on the planned LCM closure date, now past); SQLite builds.
**Proposal:** research/proposals/2026-11-24-R-006-status-batch1.md (drafts in research/drafts/R-006/batch1/)
**Sources consulted:** NESO pages on LCM, DFS, reactive power (market, short-term D-1), stability market (Y-1, long-term 2029 tender), news 22 Nov 2024, Constraints Collaboration Project, Megawatt Dispatch (URLs in the proposal)
**Open questions for human:** accept `closed` for LCM now or wait for a post-7-Oct source; accept new code `shelved`; MEC-0023 `planned` vs `live`.
**Suggested new backlog items:** none (leads for MEC-0018 go-live date and DFC go-live date are in the proposal; fold into R-076)

---

## 2026-11-24 · R-004 batch 2 · DESCRIPTION summaries, NESO reserve (MEC-0014..0018)
**Outcome:** done, pending review (CSV/ untouched).
**Summary:** Drafted 5 `proposed` DESCRIPTION rows, 4 SOURCES (SRC-0147..0150, NESO pages), 7 CITATIONS (CIT-000807..000813) and 2 MILESTONE rows (MIL-000003 last STOR auction 2026-03-30; MIL-000004 OFR cessation 2026-04-17). Scratch validation 0 errors, SQLite builds. Found that STOR and OFR are still `live` in MECHANISM though NESO says both have ended (for R-006), and MW Dispatch status and direction are not confirmed by the page.
**Proposal:** research/proposals/2026-11-24-R-004-description-batch2.md
**Sources consulted:** NESO pages: balancing-reserve, short-term-operating-reserve-stor, fast-reserve, megawatt-dispatch (neso.energy/industry-information/balancing-services/...)
**Open questions for human:** none
**Suggested new backlog items:** none (follow-ups are in the proposal; add `replaces` relationships and read the Balancing Reserve and MW Dispatch Service Terms)

---

## 2026-11-24 · R-035 · Extend the SQLite views
**Outcome:** done, pending review (tooling only; CSV/ untouched).
**Summary:** `scripts/build_sqlite.py` now has `v_all_citations` (field citations plus record-level `source_id` rows from five tables), `v_current_parameter_values`, SCHEME_INFO and CHARGE_INFO columns in `v_mechanism_full`, and lookup labels in `v_dso_variant`. R-089 coded columns show labels through the shared lookup join. Builds from empty tables; the build now checks the `v_all_citations` row count.
**Proposal:** none (tooling)
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

---

## 2026-11-24 · R-086 · Coverage report: release check and sources
**Outcome:** done, pending review.
**Summary:** `scripts/coverage_report.py` gains `--check` (12 configurable thresholds, `--thresholds FILE.json`, exit 1 on a miss) and a SOURCES/MILESTONE profile. Today 8 of 12 checks fail, as expected. The 73-resource package loads fine. CSV/ untouched.
**Proposal:** research/proposals/2026-11-24-R-086-coverage-release-check.md
**Sources consulted:** none (tooling)
**Open questions for human:** default thresholds (see proposal); whether `archive_url` is a release requirement.
**Suggested new backlog items:** none

## 2026-11-24 · R-032 and R-090 · Lookups and publisher key; R-089 structure applied (main session)
**Outcome:** done.
**Summary:** The human approved R-032 (D5: UK Parliament dropped for now, so SRC-0117 has a blank publisher, which `validate.py` X7 now warns on) and all 16 R-089 decisions. Applied with `scripts/apply_r032.py` and `scripts/apply_r090.py`, with backups. The package has 73 resources: MILESTONE, technology, zone, trading-period, clearing-algorithm and instrument lookups and columns, and validator rules X25-X27. Validator 0 errors, 8 warnings. The researcher agent's Data section and the "How to fill" note describe the new structure. Part A now has R-035 and R-086 left.
**Proposal:** research/proposals/2026-11-24-R-032-lookups-and-publisher-fk.md; research/proposals/2026-11-24-R-089-structure-completeness.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-24 · R-089 · Structure completeness check before research
**Outcome:** done as a draft (pending human decisions D1-D16). Nothing in `CSV/`, `scripts/` or git changed.
**Summary:** Walked every open Part B item and the R-066 coverage report and found 13 gaps (D1-D13) plus 3 rules (D14-D16). Recommended structure: a `MILESTONE` table (MIL- IDs, date precision and status; seeded with the Sizewell C FID and the first DPA contract); `LK_TECHNOLOGY` (15 CfD technology types, AR7 framework) and `parameter_values.technology` (9 MEC-0031 rows re-mapped); `parameter_values.zone` with header-only `LK_ZONE`; `sub_market.direction`; `payment_unit` split into availability and utilisation units; seeded instrument type, load shape and settlement type lookups, `exercise_style`, and a `clearing_house` role and org type; new classes `allowance_auction` (UK ETS auctions) and `imbalance_settlement` (cash-out) with relationship types `part_of` and `price_derived_from`; `market_info.clearing_algorithm` (euphemia seeded, nothing filled); `description.useful_references` dropped (the readable NESO page became SRC-0128). No new column for DSO instruction timing (it comes from the variant) or for MVAr limits (PARAMETER_VALUES). Scratch test (`build/scratch_r089/`): unchanged validator 0 errors, 29 warnings (3 new X7 publisher names); draft validator with X25-X27 the same; SQLite builds 67 tables, 20 views with the draft build; 20 of 20 mutation tests pass.
**Proposal:** research/proposals/2026-11-24-R-089-structure-completeness.md (drafts, patches and tests in research/drafts/R-089/)
**Sources consulted:** https://assets.publishing.service.gov.uk/media/6880ff3f9fab8e2e86160f7a/ar7-contract-allocation-framework.pdf ; https://www.legislation.gov.uk/eur/2012/648/article/2 ; https://www.ice.com/products/83049946/UK-Base-Electricity-Options ; https://www.ice.com/products/20799523/UK-Peak-Electricity-Future-Gregorian ; https://www.ice.com/products/20788778/UK-Base-Electricity-Future-Gregorian ; https://elexon.co.uk/settlement/imbalance-pricing ; https://www.legislation.gov.uk/uksi/2021/484/contents ; https://www.legislation.gov.uk/uksi/2014/2010/schedule ; https://www.neso.energy/industry-information/balancing-services/reserve-services/quick-reserve ; https://www.ofgem.gov.uk/sites/default/files/2023-12/Call%20for%20Input%20-%20Power%20Market%20Liquidity.pdf ; https://www.ice.com/clear-europe
**Open questions for human:** decisions D1-D16 in the proposal. D10 reverses part of the 2026-11-23 R-020 D9 amendment (add the clearing-algorithm column now, empty). D14: may research runs add lookup codes without a structure item?
**Suggested new backlog items:** R-090 (apply R-089), R-091 (DSO locations, only if asked).

## 2026-11-24 · R-032 · Lookups for the remaining coded columns, and the publisher foreign key
**Outcome:** done as a draft (pending human decisions D1-D8). Nothing in `CSV/`, `scripts/` or git changed.
**Summary:** Drafted 6 sourced lookups (`LK_SOURCE_TYPE`, `LK_DOC_TYPE`, `LK_PRODUCT_FIT`, `LK_PAYMENT_STRUCTURE`, `LK_AVAILABILITY_REFINEMENT`, `LK_UTILISATION_INSTRUCTION_TIMING`, from R-001 Change 5 and FMR-PD v4.2 Tables 2-3), 5 new org-type codes, 5 organisations (ORG-0041..0045: Companies House, The National Archives, All NEMO Committee, DCUSA Limited, UK Parliament), 7 sources (SRC-0140..0146), 8 citations (CIT-000800..000807), 19 `SOURCES.publisher` edits and the datapackage foreign keys. Draft X7 turns publisher names into errors and allows a blank only for internal sources. Scratch test (`build/scratch_r032/`): 0 errors, 7 warnings (X13 only; the 19 X7 warnings are gone). The SQLite build needs a small `load_order` fix (cycle sources <-> organisations), drafted and tested (65 tables, 19 views). CMS is not added: its only source SRC-0066 was dropped in R-059. UK Parliament rests on a page that returned HTTP 403 (low confidence, D5).
**Proposal:** research/proposals/2026-11-24-R-032-lookups-and-publisher-fk.md (drafts in research/drafts/R-032/)
**Sources consulted:** https://bscdocs.elexon.co.uk/flex-market/flexibility-market-rules/fmr-pd-product-definitions ; https://www.gov.uk/government/organisations/companies-house ; https://www.legislation.gov.uk/about-us ; https://nemo-committee.eu/nemo_committee ; https://www.ofgem.gov.uk/sites/default/files/docs/2008/11/annex-4-dcusa_0.pdf ; https://www.ofgem.gov.uk/sites/default/files/2024-11/Authority_decision_to_designate_DCUSA_Secretariat.pdf ; https://find-and-update.company-information.service.gov.uk/search/companies?q=DCUSA+LIMITED ; https://www.parliament.uk/about/how/role/ (not opened, via search extract)
**Open questions for human:** D1-D8 in the proposal; most important: D5 (open the Parliament page), D6 (builder fix), D7 (CMS not added).
**Suggested new backlog items:** R-095 (legacy DSO rows `not_applicable` vs their descriptions), R-096 (re-check DCUSA Limited, dcusa.co.uk operator, Parliament page).

## 2026-11-24 · R-088 and backlog · Trading period rename; structure before research (main session)
**Outcome:** done.
**Summary:** The human approved R-004 batch 1 (applied with `scripts/apply_r004_b1.py`) and decided that the MARKET_INFO period column means the traded block, named `trading_period`: `min/max_market_period_minutes` became `min/max_trading_period_minutes` (`scripts/apply_r088.py`; values unchanged, R-087 corrects them). The human also decided to complete all database structuring before research: the Open list is now Part A (structure: R-089 (opus) completeness check, which absorbs R-062 and R-063; R-032; R-035; R-086) and Part B (research, in the order R-066 suggested, with R-074 widened to draft missing TECHNICAL and MARKET_INFO rows).
**Proposal:** research/proposals/2026-11-24-R-088-trading-period.md
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** R-089 (added).

## 2026-11-24 · R-004 batch 1 · DESCRIPTION summaries for NESO frequency response (MEC-0001..0009)
**Outcome:** done (pending main-session review). Nothing in `CSV/` changed; nothing committed.
**Summary:** Drafted 9 `proposed` DESCRIPTION rows (own-words summaries), 2 new SOURCES rows (SRC-0120 NESO Dynamic Services page, SRC-0121 NESO MFR/CFR page, with reuse terms) and 17 CITATIONS rows (CIT-000715..000731); also used SRC-0047, SRC-0050 and SRC-0038. Scratch test (`build/scratch_r004_b1/`): `validate.py --package` 0 errors, 26 warnings (unchanged). Contradictions found (not changed): MEC-0007 auction-style MARKET_INFO versus an obligation-based service; 30-minute market period versus four-hour EFA blocks; unconfirmed Static FFR gate closure.
**Proposal:** research/proposals/2026-11-24-R-004-description-batch1.md
**Sources consulted:** https://neso.energy/industry-information/balancing-services/Frequency-Response-Services/Dynamic-Regulation ; https://neso.energy/industry-information/balancing-services/Frequency-Response-Services/Mandatory-Frequency-Response ; https://www.neso.energy/document/378246/download ; https://www.neso.energy/document/384306/download ; https://www.neso.energy/document/382376/download
**Open questions for human:** what "market period" means in MARKET_INFO (traded block or settlement period).
**Suggested new backlog items:** R-087 (added).

## 2026-11-24 · R-066 · Coverage and gap report
**Outcome:** done (pending main-session review). Nothing committed.
**Summary:** Wrote `scripts/coverage_report.py` (stdlib only, about 1 s; reuses `validate.py`'s reader). It counts non-deprecated mechanisms only (101), prints per-table and per-column filled, blank, `not_applicable` and cited counts with confidence, and writes `build/coverage/gaps.csv`, `columns.csv` and `mechanisms.csv`. First run: 5,079 filled and 3,406 blank cells; 68% of filled cells cited (the NESO-style `mechanism`, `market_info` and `technical` tables 14-29%); 98 of 101 mechanisms have no summary, 73 no `status_as_of`, 25 DSO families no variant details, 14 no citation row. Added a "Find gaps first" line to the backlog note, moved R-066 to Done, and pointed R-074 at `gaps.csv`. No `CSV/` change.
**Proposal:** research/proposals/2026-11-24-R-066-coverage-and-gap-report.md (headline numbers, top gaps, suggested re-ordering; not applied)
**Sources consulted:** none (repository files only).
**Open questions for human:** approve or reject the suggested backlog re-ordering (move R-006 batches 2-3 up to P1; widen R-074..R-077 to fill missing NESO `technical` and `market_info` rows).
**Suggested new backlog items:** R-085 (counterparty roles and first rates for the R-064 schemes), R-086 (coverage `--check` mode and sources profile).

---

## 2026-11-24 · R-081 and R-054 note · Drop two HM Treasury role rows; update the researcher instructions
**Outcome:** done (pending main-session review). Nothing committed.
**Summary:**
- **Task A.** `scripts/apply_hmt_drop.py` (dry run to `build/scratch_hmt_drop/`, SHA-256 backup in `research/backups/2026-11-24-pre-hmt-drop/`, refuses a second run, restores on a failed check) dropped MOR-000298 (HM Treasury, CCL policy owner) and MOR-000300 (HM Treasury, CPS policy owner) on the human's decision of 2026-11-24 (unsourced, provisional; store only what a source supports). Removed 2 role rows and their 2 CITATIONS rows; CHANGE_LOG +4 `drop_record` rows (CHG-003704..003707, item R-054, `project owner`, decided 2026-11-24). ORG-0039 kept (the validator did not object; it keeps its own citation CIT-000539). A note was added to R-054.
- **Task B (R-081).** `.claude/agents/gb-markets-researcher.md` updated in place (frontmatter unchanged): new mechanism classes, SCHEME_INFO and CHARGE_INFO as filled (INSTRUMENT_INFO still empty), `not_applicable` charge commodity, org types `statutory_authority` and `tax_authority`, jurisdiction codes with meanings, SUB_MARKET delivery dates and the derived status, and the standing preference to store only primary-source-supported values. The "How to fill the database" note in `research/backlog.md` gained the same rule.
- **Checks.** `validate.py` 0 errors, 26 warnings (unchanged); `build_sqlite.py` builds (59 tables, 19 views); `test_validate_r058.py` passes; a second run of the script is refused.
**Proposal:** none (human decision; see R-059 proposal for the original rows)
**Sources consulted:** none (repository files only).
**Open questions for human:** none.
**Suggested new backlog items:** none.

## 2026-11-24 · R-064 · Apply the R-002/R-003 drafts
**Outcome:** done (pending main-session review). Nothing committed.
**Summary:**
- **Drafts adjusted** to the human's 13 decisions through `research/drafts/R-059/build_r059.py` (still regenerable): MEC-0032 `planned` with commodity blank; the 5 placeholder, 6 DUoS and 1 CM supplier charge operator rows dropped with their citations (role IDs not renumbered); the AR8 values held (4 administrative strike prices, the Clean Industry Bonus budget, `allocation_method` and `indexation` of MEC-0031, the three lookup codes `sealed_bid`, `administrative_strike_price`, `clean_industry_bonus_budget`) and SRC-0066 dropped (nothing else cited it); `investment_support` definition widened (an edit to LK_CATEGORY); `tax_authority` org type for HMRC; jurisdiction CCL `uk`, UK ETS `gb`, CPS `gb`. The charge commodity `not_applicable`, RO date 2017-04-01 with both sources and CPS `live` without closure were already as drafted.
- **Apply.** `scripts/apply_r064.py` (dry run, SHA-256 backup in `research/backups/2026-11-24-pre-r064/`, refuses a second run, restores the backup on a failed check). Rows added: 25 MECHANISM, 8 SUB_MARKET, 13 SCHEME_INFO, 15 CHARGE_INFO, 17 ELIGIBILITY, 74 PARAMETER_VALUES, 44 MECHANISM_ORG_ROLE, 10 MECHANISM_RELATIONSHIP, 3 ORGANISATIONS, 57 SOURCES, 511 CITATIONS, 52 lookup rows; 23 cell edits; CHANGE_LOG +853. No existing non-blank value changed except the edits.
- **Schema (decision 12).** SUB_MARKET already had `delivery_start_date` and `delivery_end_date` (R-056), so no column was added; their descriptions now say the delivery status is derived. `v_sub_market` gains `Delivery Status` (not started / ongoing / ended from today's date, blank without dates). No draft fact gave a delivery period, so no date was filled.
- **Checks.** `validate.py` 0 errors, 26 warnings (7 new X13 for mechanisms left without an operator, 12 new X7 publisher names, 7 old); `build_sqlite.py` builds (59 tables, 19 views); `test_validate_r058.py` passes; a second run is refused.
**Proposal:** research/proposals/2026-11-24-R-059-convert-r002-r003-drafts.md ("Applied" note added)
**Sources consulted:** none new (repository files only).
**Open questions for human:** none blocking. See the report for the HM Treasury roles (MOR-000298 and MOR-000300 stay provisional).
**Suggested new backlog items:** R-081 (update the researcher agent's Data section); R-045, R-051, R-054 extended with what was held.

## 2026-11-24 · R-059 · After the restructure (convert R-002/R-003, views, re-plan)
**Outcome:** done (pending main-session review and the human's decisions). Nothing applied to `CSV/`; nothing committed.
**Summary:**
- **Conversion.** The R-002 and R-003 drafts are rebuilt for the 59-table structure in `research/drafts/R-059/R-002/` and `R-003/` (generator `build_r059.py`; ID map `ID_MAP.csv`; where each of the 208 old facts went: `FACT_PLACEMENT.csv`). R-002 keeps MEC-0113..0122 and SRC-0062..0097; R-003 becomes MEC-0123..0137, SRC-0098..0119 (two sources merged into R-002's SRC-0074/0075 because the URLs are identical), ORG-0038..0040. Contents: 25 MECHANISM rows (with `jurisdiction`, `status_as_of`, `closed_to_new_entrants_from` for RO and FIT) and 23 cell edits to MEC-0029/0031/0032 and the CM sub-markets; 8 SUB_MARKET rows (CfD AR7, AR7a, AR8; LDES Window 1; interconnector windows); 13 SCHEME_INFO and 15 CHARGE_INFO rows; 79 PARAMETER_VALUES; 17 `charged_party` ELIGIBILITY rows; 10 `funded_by` relationships; 56 role rows; 58 sources; 526 citations (CIT-000204..000729); new lookup codes (6 mechanism classes, 3 categories, 2 commodities, 23 parameters and codes in the five empty Phase 4 lookups, each with a definition and source).
- **Test.** `apply_r059_test.py` applies both drafts to `build/scratch_r059/` (refuses `CSV/`): `validate.py --package` gives 0 errors, 20 warnings (8 known and 12 new X7 publisher-name warnings); `build_sqlite.py --csv-dir ... --no-export` builds (59 tables, 19 views). `CSV/` still gives 0 errors and 8 warnings.
- **Views.** `scripts/build_sqlite.py` gains `v_scheme_info`, `v_charge_info`, `v_instrument_info` (row counts checked; they build while empty). R-035 reduced.
- **Decisions.** The proposal lists which R-002 and R-003 decisions the structure settles (D1, D3, R-003 D3, D5, D8, D9) and which remain (R-002 D2, D4-D9; R-003 D1, D2, D4, D6, D7), plus 10 new points raised by the conversion.
- **Backlog.** Re-planned for the "fill the database" phase with a "How to fill the database" note. R-059 done; R-005, R-013, R-016, R-011 closed or folded; old table and column names rewritten; new items R-064..R-080 (apply, coverage report, CfD and CM histories, per-DNO DSO details, citation backfill, instrument details, NESO contract lengths and rates).
**Proposal:** research/proposals/2026-11-24-R-059-convert-r002-r003-drafts.md
**Sources consulted:** none new (the facts and sources are those read in R-002 and R-003; repository files only).
**Open questions for human:** the decisions listed in the proposal ("Decisions still for the human" and "New points").
**Suggested new backlog items:** R-064..R-080 (added).

## 2026-11-24 · R-058 · Apply R-001 Phase 4 (per R-056)
**Outcome:** done (pending main-session review). Nothing committed.
**Summary:**
- **Apply.** `scripts/apply_r058.py` builds Phase 4 from the Phase 3 `CSV/` and the R-056 seed and lookup files (not `migrate_r056.py`), checks it in `build/scratch_r058/`, backs up the 6 changed files (SHA-256 confirmed) to `research/backups/2026-11-24-pre-r058/`, writes `CSV/` and re-checks it. It has `--dry-run` and refuses a second run (tested).
- **Result.** 59 resources, row counts match `EXPECTED_ROW_COUNTS.csv` (after_phase4): MECHANISM_RELATIONSHIP 32, INSTRUMENT_INFO / SCHEME_INFO / CHARGE_INFO 0, CITATIONS 203, CHANGE_LOG 2,850 (177 new). `jurisdiction` on all 112 mechanisms (MEC-0064/0065 `gb_sem`). The 8 co-optimisation / "via BM" notes are cleared and covered by relationship rows. The output is byte-identical to the R-056 reference Phase 4 package; no non-blank cell is lost.
- **Validator.** X22 and the `has_*` form of X1 are required (no fallback). 0 errors, 8 warnings. `scripts/test_validate_r058.py` (renamed from `test_validate_r057.py`) mutation-tests them against the real `CSV/` (all caught).
- **Build.** `v_mechanism_relationship` (both directions), `vh_record_mechanism` for the new tables; 59 tables, 12 exported views.
- **Instructions.** The Data section of `.claude/agents/gb-markets-researcher.md` covers the Phase 4 tables and where facts go.
**Proposal:** research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md ("Applied (Phase 4)" note added)
**Sources consulted:** none (repository files only).
**Open questions for human:** none.
**Suggested new backlog items:** none. R-059 notes updated.

## 2026-11-24 · R-057 · Apply R-001 Phase 3 (per R-056)
**Outcome:** done (pending main-session review). Nothing committed.
**Summary:**
- **Apply.** `scripts/apply_r057.py` imports the build stage of `research/drafts/R-056/migrate_r056.py` and builds Phase 3 in `build/scratch_r057/`. It checks the result, backs up 12 files (SHA-256 confirmed) to `research/backups/2026-11-24-pre-r057/`, writes `CSV/`, removes KEY_DATA, DISPATCH and PARTICIPANTS, and re-checks. It has `--dry-run` and refuses a second run (tested).
- **Result.** 45 resources. Row counts match `EXPECTED_ROW_COUNTS.csv` (after_phase3): MECHANISM 112 (36 deprecated), MARKET_INFO 19, TECHNICAL 46, DESCRIPTION 7, SUB_MARKET 65, ORDER_TYPES 17, ELIGIBILITY 45, PARAMETER_VALUES 16, MECHANISM_ORG_ROLE 245 (81 deprecated), CITATIONS 201 (321 cells re-pointed), CHANGE_LOG 2,673 (1,295 new). No non-blank old value is lost.
- **Validator.** `scripts/validate.py` now has X1 (rewritten), X3, X10, X11, X13, X18 (adapted) and X19-X24 (new); X2 is retired. X22 and the `has_*` form of X1 are written but only testable once Phase 4 exists (tested on the R-056 Phase 4 scratch package). `scripts/test_validate_r057.py` mutation-tests them (28 mutations, all caught). 0 errors, 8 warnings (X7 publisher names).
- **Build.** `scripts/build_sqlite.py` views rewritten for the new structure, with `v_sub_market` (derived contract-length flags), `v_mechanism_all`, `v_eligibility`, `v_parameter_values`, and a `missing_value_codes` table. It builds (45 tables, 11 exported views).
- **Instructions.** The Data section of `.claude/agents/gb-markets-researcher.md` describes the Phase 3 tables, snake_case headers and `deprecated` rows.
**Proposal:** research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md ("Applied (Phase 3)" note added)
**Sources consulted:** none (repository files only).
**Open questions for human:** none.
**Suggested new backlog items:** none. R-059 notes updated (the views are done; `v_relationship` and Phase 4 instructions remain).

## 2026-11-24 · R-056 (settles R-022) · R-001 Phases 3 and 4: detailed design and migration spec
**Outcome:** done (pending main-session review). `CSV/` and `scripts/` untouched; nothing committed.
**Summary:**
- **Design.**
  - KEY_DATA becomes MECHANISM and keeps every ID.
  - The 46 DSO rows become 25 families (R-008). CM T-1/T-4 become 1 family and the 17 EEX rows become 3. Each family reuses its lowest non-anomalous ID. The other 36 rows are `deprecated` with `merged_into_mechanism_id`, and all 65 old rows become SUB_MARKET rows.
  - MARKET_INFO is slimmed, with new ORDER_TYPES and PARAMETER_VALUES tables. DISPATCH is merged into TECHNICAL, with unit-suffixed snake_case columns; numeric `not_applicable` is a labelled missing value. PARTICIPANTS becomes the long-format ELIGIBILITY.
  - Phase 4 adds the class-driven subtypes, MECHANISM_RELATIONSHIP (32 seeded rows) and `jurisdiction`.
  - R-022 is settled: min/max ISO durations on SUB_MARKET, the band kept, yes/no flags derived in a view.
- **Spec.** Mapping tables, lookups and the end-state `datapackage.json` (the data dictionary) are in `research/drafts/R-056/`. `migrate_r056.py` builds both phases from them.
- **Tests.**
  - The proposed rules (`validate_end_state.py`) give 0 errors.
  - The unchanged validator gives 42 X18 errors, as expected.
  - SQLite loads with keys enforced, the data-loss check passes, and all 13 mutation tests are caught.
  - 196 of the 208 R-002/R-003 facts fit the schema.
**Proposal:** research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md
**Sources consulted:** https://datapackage.org/standard/table-schema/ (field-level and labelled `missingValues` in Table Schema v2). Otherwise only repository files and existing SOURCES rows.
**Open questions for human:** judgement calls J1-J10 in the proposal. The main session decides them under the delegation; none loses data.
**Suggested new backlog items:** R-060 (NESO OBP platform), R-061 (gate-closure time zones), R-062 (dated milestones), R-063 (technology vocabulary). Notes added to R-040, R-041, R-057, R-058 and R-059.

## 2026-11-24 · R-055 (with R-043) · Apply R-023, Phase 2 completion
**Outcome:** done (pending main-session review)
**Summary:** `scripts/apply_r055.py` (with `--dry-run`, backup, refuse-twice) applied the R-023 drafts: CITATIONS (201 rows), CHANGE_LOG (1,339 migrated rows plus 39 for this apply), 5 lookups, SRC-0061, record columns on 8 tables, 6 PARTICIPANTS notes cleared, schema 27 to 34 resources. `scripts/validate.py` now has X9 as an error, the X10 skip and MOR/CIT/CHG, and X14-X18 (each mutation-tested in a scratch copy). `scripts/build_sqlite.py` loads the new tables, checks citation targets and exports `v_citation`. Validator: 0 errors, 9 warnings; build passes. The agent instructions were updated.
**Note:** `research/change_log.csv` is now a frozen archive. From now on apply steps log to `CSV/CHANGE_LOG.csv`.
**Proposal:** research/proposals/2026-11-23-R-023-governance-tables-and-citations.md (Applied note)
**Sources consulted:** none (apply step)
**Open questions for human:** none new. The X18 rule lets `annotation` rows leave `record_key` blank (see the Applied note).
**Suggested new backlog items:** none. R-002 and R-003 apply scripts must log to `CSV/CHANGE_LOG.csv`, and start new citations at `CIT-000202` and changes at `CHG-001379`.

## 2026-11-24 · R-002 · Government power-support mechanisms
**Outcome:** done (pending review). The run was resumed once after a session closed; nothing had been written before then.
**Summary:** Inventory of 22 mechanisms. Drafted 10 new core rows (HPC CfD, Nuclear RAB, DPA, RO, FIT, SEG, REGO, interconnector cap and floor live; Hydrogen to Power and Wholesale CfD planned), 23 role rows, 36 sources, the classes `certificate_scheme` and `decarbonisation`, 10 corrections to MEC-0029..0032 (for example MEC-0030 status blank to live, MEC-0032 live to planned), 80 Phase 4 facts and 95 draft citations. Scratch copy `build/scratch_r002/` validates with 0 errors and 48 warnings (X9 and X7 only, plus the known X3). `CSV/` and `scripts/` untouched. SRC-0061 is used by R-023, so sources start at SRC-0062; role IDs use MOR-000500+.
**Proposal:** research/proposals/2026-11-24-R-002-government-support-mechanisms.md
**Sources consulted:** gov.uk (CfD AR8 collection, AR7 press releases, CM parameter letters, auction monitor reports, RO/FIT guidance, HPC, DPA, H2P, WCfD consultation), Ofgem (RO, FIT, SEG, REGO, LDES decision and minded-to documents, interconnector handbook), NESO (CM, CfD role), EMR Settlement (Sizewell C), legislation.gov.uk (RO Order 2015, FIT Order 2012, SEG Order 2019, SI 2022/1247, Nuclear Energy (Financing) Act 2022, Energy Act 2013). One secondary source: CMS law firm summary of the AR8 framework.
**Open questions for human:** D1-D9 in the proposal. Main ones: status for schemes closed to new entrants; MEC-0032 live to planned; contract length bands above one year (R-022); X13 placeholders.
**Suggested new backlog items:** R-045 (primary AR8 framework), R-046 (closed schemes), R-047 (medium-confidence checks)

## 2026-11-24 · R-003 · Charges, levies and taxes
**Outcome:** done (pending review)
**Summary:** Inventoried GB power-system charges, levies and taxes and drafted 15 core rows (TNUoS, DUoS, BSUoS, BSC costs, CfD levy and operational levy, CM supplier charge and settlement levy, RO obligation, FiT levelisation, Nuclear RAB levy, AAHEDC, CCL, CPS, UK ETS) in `research/drafts/R-003/`, with roles, organisations (HMRC, HM Treasury, UK ETS Authority), 24 sources, lookup rows (the five reserved classes, `balancing_cost_recovery`, `not_applicable` commodity, `statutory_authority`), 151 draft citations and 128 Phase 4 facts. Scratch copy of `CSV/` with the drafts appended: validator 0 errors, 30 warnings (12 mine). The run was resumed once after the session closed. Not opened: the Treasury statement on CPS removal (403), the SSEN DUoS statement, the FiT spreadsheet; those rows are low confidence or provisional.
**Proposal:** research/proposals/2026-11-24-R-003-charges-levies-and-taxes.md
**Sources consulted:** NESO final TNUoS and BSUoS reports, AAHEDC statement; EMRS notices and key figures; GOV.UK CCL/CPS, UK ETS overview, RO level, levy response; Ofgem RO buy-out, ECO/RO paper, DUoS SCR; Elexon BSC costs; DCUSA index; legislation.gov.uk contents pages (full URLs in SOURCES_additions.csv).
**Open questions for human:** D1-D9 in the proposal (categories for levies, commodity `not_applicable`, contract length blank, HMRC org type, `operator` role for charging bodies, provisional DUoS/CM operators, CPS removal unverified, overlap with R-002, Phase 4 evidence).
**Suggested new backlog items:** R-050 to R-054 (added).


## 2026-11-23 · Overnight plan (human delegation)
**Outcome:** plan
**Summary:** The human asked the main session to take over and run agents to complete the R-001 phases overnight, so that detailed research can start tomorrow. The steps run one at a time, each committed separately, with a backup before any data change and nothing pushed:
1. R-055: apply R-023 (Phase 2), once R-002/R-003 finish.
2. R-056: Phase 3+4 design (Opus).
3. R-057: apply Phase 3.
4. R-058: apply Phase 4.
5. R-059: views, instructions and backlog.

The main session reviews each step (validator, SQLite build and spot checks) before committing. R-023 decisions D1-D11 were taken under the delegation, as recommended, with D5 = `project owner`. R-002/R-003 content stays pending for the human; only their Phase 4 facts are used as design input. Any step that would lose data, or needs a judgement beyond the human's answered questions, stops and is left for the human.
**Proposal:** n/a
**Sources consulted:** none
**Open questions for human:** review the overnight decisions and commits
**Suggested new backlog items:** R-055 to R-059

## 2026-11-23 · R-023 + R-033 · Phase 2 governance tables and machine-readable citations
**Outcome:** done (pending review of D1-D11). `CSV/` and `scripts/` untouched.
**Summary:** Drafted in `research/drafts/R-023/` (BOM, CRLF, `csv` module; `build/build_r023.py` and `build/build_schema_fragment.py` regenerate them and fail on a bad reference).
- **Tables:** CITATIONS (polymorphic `table_name` + `record_key`, field-level, `support` and `confidence` columns), CHANGE_LOG, and 5 lookups (`LK_RECORD_STATUS`, `LK_CONFIDENCE`, `LK_CITATION_SUPPORT`, `LK_CHANGE_STATUS`, `LK_CHANGE_TYPE`). New internal source SRC-0061 (the original six-file dataset).
- **Design settled in the proposal:** `confidence` lives on citations only (record confidence is derived); the three record columns go on 8 curated tables (not SOURCES or lookups); no `mechanism_id` on CITATIONS (a derived view instead).
- **Seeded 201 citations** from existing provenance: 51 Standard Variant (R-008 evidence file), 15 for the X9 sources, 135 from the R-009/R-020 mapping notes. Seven `contradicts` rows record doubts (MEC-0019 and MEC-0023 status; MEC-0035..0039 Direction).
- **Notes:** the 6 PARTICIPANTS `Suppliers` qualifiers are cleared (moved to low-confidence citations). The co-optimisation, via-BM, EUPHEMIA and EPEX-URL notes stay until Phase 4 or R-026 or R-040.
- **Migration:** `research/change_log.csv` (407 rows) becomes 1,339 CHANGE_LOG rows, one per ID, with `legacy_log_row` to regroup them; the old file is frozen after the apply.
- **Test:** on a scratch copy with the drafts and `datapackage_fragment.json` merged, the validator gives 0 errors and 12 warnings (all 10 X9 warnings gone; 3 new X10 warnings come from verbatim old log text naming ORG-0038). Mutation tests for a bad status, bad confidence and duplicate change ID each fail. X9 should become an error; X10 should skip the log text; new rules X14..X18 are proposed.
**Proposal:** research/proposals/2026-11-23-R-023-governance-tables-and-citations.md
**Sources consulted:** none new (all from existing SOURCES rows and repository files)
**Open questions for human:** D1-D11 in the proposal; in particular D5 (the published form of `reviewer` and `last_verified_by`) and D4 (whether approval of a proposal sets `verified`).
**Suggested new backlog items:** R-040 (SOURCES rows for URLs cited only in notes), R-041 (Phase 4 relationship rows from the notes), R-042 (citation coverage and the Suppliers check), R-043 (validator and agent-instruction changes)

## 2026-11-23 · R-018 · Human decisions and review fixes
**Outcome:** done
**Summary:** Main session. The human approved R-018 D1-D5, with D5 = add `build_info` (build time, git commit, uncommitted-changes flag, row counts). `.gitignore` gained `__pycache__/`. Review fix: the view export now deletes only its own `v_*.csv` files, not every CSV in the folder. Rebuilt and checked: 27 tables, 6 views exported, build_info filled, validator 0 errors.
**Proposal:** research/proposals/2026-11-23-R-018-sqlite-build-and-views.md ("Human decisions")
**Sources consulted:** none
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-23 · R-018 · SQLite build with readable views
**Outcome:** done (pending review of D1-D5)
**Summary:** Wrote `scripts/build_sqlite.py` (standard library only). It imports the validator and stops on any error, builds 27 STRICT tables with keys and foreign keys from `datapackage.json`, loads in one transaction, runs `foreign_key_check`, and creates 6 `v_*` views (mechanism, full, role, DSO variant, organisation, platform) with lookup labels and `; `-joined organisation and platform names. Views export to `build/views/*.csv` (BOM, CRLF). Added `.gitignore` with `build/`. Tests: current data builds (112 mechanism rows, 245 roles); a broken foreign key and a broken type in scratch copies each fail with a clear message, also with the validator bypassed. No file in `CSV/` or `scripts/validate.py` was changed.
**Proposal:** research/proposals/2026-11-23-R-018-sqlite-build-and-views.md
**Sources consulted:** none (engineering; R-010 section 5 and R-001 Question 6)
**Open questions for human:** D1 snake_case now or Phase 3; D2 labels under original column names; D3 meaning of "current" role; D4 when to run the build; D5 optional `build_info` table; whether to add `__pycache__/` to `.gitignore`
**Suggested new backlog items:** R-035 (extend views as new tables land)

## 2026-11-23 · R-025 + R-031 · Apply R-020 and declare its tables in the schema
**Outcome:** done
**Summary:** Main session, on the human's instruction, in one commit as R-031 requires.
- **Decisions:** the human approved R-020 D1-D12, with two amendments:
  - D5: Flexible Power is a platform operated by NGED, not an organisation. ORG-0038 is not created; its 14 role rows, the platform's operator and SRC-0057's publisher point to ORG-0014.
  - D9: EUPHEMIA is kept in MARKET_INFO `Notes` for MEC-0064/0065, with no new column, until R-026 sources it.
- **Applied with `scripts/apply_r025.py`:**
  - 9 new tables: 8 lookups and MECHANISM_ORG_ROLE (245 rows).
  - Appended ORG-0036/0037, SRC-0046..0060 and `platform_provider`.
  - 6 text columns converted to codes. KEY_DATA `Market Operator` and MARKET_INFO `Market Platform` dropped, after a check that every value is held as a role row.
  - `CSV/datapackage.json` updated to 27 resources (R-031).
- **Validator:** X11 now reads roles; X12 (platform rows) and X13 (every mechanism except OTC has an operator) added.
- **Dry run:** run against a scratch copy with the real validator, it caught 3 schema errors in new SOURCES rows: `version_or_date` given as a phrase, not a date. They were reworded date-first, with the meaning unchanged.
- **Result:** 0 errors, 18 warnings. The warnings are publishers given as names (R-032), sources cited only in free text (R-033) and MEC-0076 on hold. 46 change-log rows. Backup: research/backups/2026-11-23-pre-r025/.
**Proposal:** research/proposals/2026-11-23-R-020-remaining-lookups-and-org-roles.md ("Human decisions")
**Sources consulted:** none new
**Open questions for human:** none
**Suggested new backlog items:** none (R-026, R-032 and R-033 updated)

## 2026-11-23 · R-020 · Remaining lookups, LK_PLATFORM and MECHANISM_ORG_ROLE
**Outcome:** done (pending review). The run was resumed once after a usage limit.
**Summary:** Drafted in `research/drafts/R-020/` (BOM, CRLF, `csv` module). `build/build_r020.py` regenerates the drafts and fails on any coverage or reference error. `CSV/` is untouched.
- **New lookups (9):**
  - LK_PLATFORM: NESO EAC and SMP, NGED Market Gateway, Flexible Power, Piclo Flex, ElectronConnect, EPEX Localflex;
  - LK_ORG_ROLE: 8 roles; `platform` is split into market and dispatch platforms;
  - LK_PRICING_RULE, LK_AUCTION_TYPE, LK_MARKET_STRUCTURE, LK_MARKET_OBJECTIVE, LK_CLEARING_ALGORITHM (EUPHEMIA, D4), LK_DISPATCHER (operator/self/not_applicable, so the column holds no ORG IDs) and LK_AGGREGATION_LEVEL.
- **MECHANISM_ORG_ROLE:** 245 rows with `MOR-` IDs:
  - operators carried over from KEY_DATA;
  - CM and CfD NESO rows corrected to `delivery_body`;
  - 13 new DESNZ/LCCC/ESC/EMRS/Ofgem role rows;
  - 28 platform rows carried over from MARKET_INFO;
  - 94 new DSO platform rows from the 2026-27 procurement statements.
- **Additions:** ORG-0036..0038, SRC-0046..0060, org type `platform_provider`.
- **Mapping:** VALUE_MAPPING (51 rows) and COLUMN_ACTIONS. The proposal recommends dropping `Market Operator` and `Market Platform` once the role rows exist.

Findings:
- NESO's delivery-body role for the CM and CfD is now sourced from legislation.
- NESO's rules say aggregation is within a GSP Group, not a GSP.
- MEC-0061 (continuous trading) is mis-recorded as pay-as-clear.
- SPEN moved from Piclo to ElectronConnect in April 2026.

LK_SETTLEMENT_TYPE and the clearing houses moved to R-024.
**Proposal:** research/proposals/2026-11-23-R-020-remaining-lookups-and-org-roles.md
**Sources consulted:**
- NESO:
  - https://www.neso.energy/industry-information/balancing-services/enduring-auction-capability-eac
  - .../frequency-response-services/dynamic-containment
  - .../reserve-services/quick-reserve
  - .../frequency-response-services/static-firm-frequency-response-sffr
  - documents 282401, 286021, 290566, 290571, 290576, 286031, 378246, 378266, 364276, 384301, 384306, 377331 (https://www.neso.energy/document/<n>/download)
- Legislation:
  - https://www.legislation.gov.uk/uksi/2014/2043/regulation/2 and /regulation/24
  - https://www.legislation.gov.uk/ukpga/2013/32/section/8 and /section/27
  - https://www.legislation.gov.uk/uksi/2024/706/regulation/9/made and /regulation/1/made
  - https://www.legislation.gov.uk/uksi/2014/2011/regulation/2
  - https://www.legislation.gov.uk/help
- DNO statements:
  - SRC-0011..0016 URLs, re-read; NGED, SPEN and UKPN from the Ofgem ZIP
  - https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/service-documentation/flexible-power---ssen-fsp-user-guide-v1.1.pdf
- Platforms:
  - https://web.archive.org/web/20260115015058/https://www.flexiblepower.co.uk/ and https://www.flexiblepower.co.uk/about
  - https://electron.net/ and /electron-privacy-policy/
- Companies House: 09914060, 14266869, 06219884; searches for piclo, open utility, electron connect, ICE Clear Europe
- NEMO Committee:
  - https://www.nemo-committee.eu/sdac and /publications
  - euphemia-public-description-2024.pdf
  - public-description-continuous-trading-matching-algorithm-updated.pdf
- Nord Pool:
  - https://support.nordpoolgroup.com/support/solutions/articles/8000086528-about-the-sem-gb-intraday-auction
  - https://www.nordpoolgroup.com/en/trading/Intraday-trading/
- SEMOpx: https://www.semopx.com/ and /markets/
- Ofgem: the 2019 EPEX/EEX commitments notice and decision (no EUPHEMIA mention)
- SEMO: the EU re-integration response
- Not readable: piclo.com (connection reset), www.flexiblepower.co.uk home page (live), nationalgrid.co.uk news page (404).

**Open questions for human:** D1-D12 in the proposal, and approval of the 12 flagged mapping rows, the 94 DSO platform fills and the 13 new role rows. Main points:
- the `MOR-` prefix and validity dates;
- splitting the platform role;
- dropping `Market Operator` / `Market Platform`;
- keeping `Market Structure` / `Market Objective`;
- the new `Clearing Algorithm` column;
- MEC-0061 changing to `pay_as_bid`;
- GSP becoming `gsp_group`.

**Suggested new backlog items:**
- R-024: settlement type and clearing houses;
- R-025: apply R-020, blocked on approval and paired with R-031;
- R-026: SEM-GB algorithm, objective and pricing (the open EUPHEMIA point);
- R-027: verify the carried-over EAC values for MEC-0007/0009.

## 2026-11-23 · R-030 · Apply R-010 decisions (human decisions)
**Outcome:** done
**Summary:** Main session, on the human's instruction. The human approved R-010 D1-D8, with D3 amended:
- **D3 (line endings):** no `.gitattributes`. Validator check F1 now accepts LF or CRLF, one style per file, because git stores LF and checkouts on other systems and release downloads get LF. Tested in a scratch copy: the all-LF files pass, and a mixed file fails. The hook needs no `eol=lf` rule either.
- **D5/D6:** carried out in R-032.
- **D7:** the hook is not installed, at the human's request (R-034).
- **Checks:** before committing, the main session re-ran the validator (0 errors, 12 expected warnings) and its staged-copy mode in a throwaway clone (pass).
**Proposal:** research/proposals/2026-11-23-R-010-schema-and-validator.md ("Human decisions")
**Sources consulted:** none
**Open questions for human:** when to install the hook (R-034)
**Suggested new backlog items:** R-034 (install the hook)

## 2026-11-23 · R-010 · Schema metadata (datapackage.json), validator and pre-commit hook
**Outcome:** done (pending review)
**Summary:** Built the R-001 Question 6 design. No CSV data file was changed, and the hook is not installed.
- `CSV/datapackage.json` (Frictionless Data Package v2) describes all 18 CSVs: 146 fields, each with a type, a description and constraints; 18 primary keys; 42 foreign keys. Allowed values are foreign keys to the `LK_*` files, ORGANISATIONS or SOURCES, never enums.
- `missingValues` is `[""]`, so a blank still means not yet researched. `not_applicable` and `unknown` stay codes, because declaring them missing would merge them with blank in typed readers and break the lookups' primary keys.
- The 8 R-020 text columns and the `N/A`/multi-value columns are typed as they are today, with their targets in the descriptions.
- `scripts/validate.py` (stdlib only) checks files, types, keys and 11 cross-table rules (X1-X11). On today's data it passes: 0 errors, 12 warnings. It was tested with 29 mutation cases, and the hook end to end in a scratch repository.
- `scripts/hooks/pre-commit` validates the staged copies.
- Main finding: git stores the CSVs with LF (`i/lf w/crlf`), so CRLF holds only in Windows checkouts; `.gitattributes` is proposed. Also, 9 sources have no foreign-key reference: 4 are cited only in the R-009 draft evidence for `Standard Variant`, and 5 only in ORGANISATIONS notes.
**Proposal:** research/proposals/2026-11-23-R-010-schema-and-validator.md
**Sources consulted:**
- https://datapackage.org/standard/table-schema/
- https://datapackage.org/standard/data-resource/
- https://datapackage.org/standard/data-package/
- https://datapackage.org/standard/table-dialect/
- https://git-scm.com/docs/gitattributes
- https://org-id.guide/about
**Open questions for human:** decisions D1-D8 in the proposal:
- adopt the files;
- codes rather than missing values for `not_applicable` / `unknown`;
- `.gitattributes` for line endings;
- the required fields;
- `SOURCES.publisher` as a strict foreign key;
- lookups for coded columns that have none;
- installing the hook (`git config core.hooksPath scripts/hooks`);
- warning and error levels.
**Suggested new backlog items:** R-030 apply the R-010 decisions; R-031 schema entries for R-020's tables; R-032 lookups for the remaining coded columns and the publisher foreign key; R-033 move the R-009 per-row citations into CITATIONS.

## 2026-11-23 · R-021 · Apply R-009 lookups, ORGANISATIONS and SOURCES
**Outcome:** done
**Summary:** Main session, on the human's instruction.
- **Decisions:** the human approved R-009 D1-D11. D8 was amended: only `Standard Variant` is added, since the variant lookup already records the product.
- **Human change 1:** `LK_CONTRACT_LENGTH_BAND` now holds min/max ISO 8601 durations instead of a range in one cell. A later review of a yes/no-per-duration design is R-022.
- **Human change 2:** `LK_MECHANISM_CLASS` must allow for charges and taxes (BSUoS, carbon taxes), recorded in R-001 Change 6 and R-003.
- **Applied with `scripts/apply_r021.py`:**
  - 12 new tables added to `CSV/`.
  - KEY_DATA `Market Type` replaced by `Mechanism Class` + `Category`; `Standard Variant` added for 45 DSO rows (MEC-0076 on hold).
  - Market Operator, Status, Commodity, Direction, Contract Length Band and 13 yes/no columns converted to codes in place.
  - 8 columns whose lookups don't exist yet are left as text (R-020).
  - The qualifiers dropped by a mapping are kept in Notes.
- **Checks:** all passed: same IDs and order; no cell outside the converted columns changed; Notes only appended to; every code resolves to its lookup; every source and organisation reference resolves; BOM and CRLF kept. 141 change-log rows. Backup: research/backups/2026-11-23-pre-r021/.
**Proposal:** research/proposals/2026-11-23-R-009-lookups-and-organisations.md ("Human decisions")
**Sources consulted:** none new (sources are in CSV/SOURCES.csv)
**Open questions for human:** none
**Suggested new backlog items:** R-022 contract-length representation; R-023 Phase 2 governance tables (CITATIONS, record status and confidence, CHANGE_LOG).

## 2026-11-23 · R-009 · Lookup tables, ORGANISATIONS, SOURCES and the value mapping
**Outcome:** done (scope items 1-3 complete; item 4 moved to R-020)
**Summary:** Drafted the Phase 2 reference tables in `research/drafts/R-009/` (UTF-8 BOM, CRLF, `csv` module; `CSV/` untouched):
- ORGANISATIONS: 35 rows. These are 13 bodies (including the NGESO predecessor), 6 DNO groups plus the WPD and ENWL former brands, and the 14 DNO licensees with Companies House numbers.
- SOURCES: 45 rows, all cited. Reuse terms are in `notes`: GOV.UK and Ofgem are under the OGL; NESO's website and Grid Code are all rights reserved, so every definition is paraphrased.
- 10 lookups: LK_DSO_STANDARD_PRODUCT (5), LK_DSO_PRODUCT_VARIANT (17, with FMR-PD Table 3 parameters re-checked), LK_MECHANISM_CLASS, LK_CATEGORY, LK_STATUS, LK_COMMODITY, LK_DIRECTION, LK_YESNO, LK_CONTRACT_LENGTH_BAND, and a new LK_ORG_TYPE.
- VALUE_MAPPING.csv: 111 rows covering every value in 27 categorical columns (64 clean, 28 flagged, 3 sourced fills, 5 unmapped, 11 deferred). Its build script fails unless the ID sets match `CSV/` exactly.
- KEY_DATA_DSO_COLUMNS.csv: R-008 Change 2 in the new codes (40 standard, 3 legacy, 2 non-standard, MEC-0076 on hold).

Main findings:
- `Market Type` doesn't map cleanly for CM, CfD and LDES (re-typed), MEC-0022/0023 (stability, not voltage) and MEC-0027/0028 (NESO Trading and DFS are not BM actions).
- NESO says DFS replaces the Local Constraint Market from 7 Oct 2026. NESO's own name is "Single Markets Platform".
**Proposal:** research/proposals/2026-11-23-R-009-lookups-and-organisations.md
**Sources consulted:**
- Government and Companies House:
  - https://www.gov.uk/government/publications/designation-of-the-national-energy-system-operator-neso
  - https://www.gov.uk/government/collections/contracts-for-difference
  - https://www.gov.uk/government/collections/electricity-market-reform-capacity-market
  - https://www.gov.uk/government/organisations/department-for-energy-security-and-net-zero
  - https://find-and-update.company-information.service.gov.uk/ (company pages 11014226, 03600574, 02366949, 03782949, 08818711, 08961281, 08924703, 01528617; searches)
- Ofgem:
  - https://www.ofgem.gov.uk/sites/default/files/2026-03/all-electricity-licensees.pdf
  - https://www.ofgem.gov.uk/copyright
  - https://www.ofgem.gov.uk/about-us
  - https://www.ofgem.gov.uk/sites/default/files/docs/final_decisions_on_applications_to_be_designated_a_nemo_in_gb_10122015_2.pdf
  - https://www.ofgem.gov.uk/sites/default/files/docs/2016/11/final_decisions_on_epex_spot_nemo_designation_and_revocation_of_apx_nemo_designation_in_gb.pdf
  - https://www.ofgem.gov.uk/call-for-input/ldes-cap-and-floor-regime-our-role-plan-and-response-desnz-publication
  - https://www.ofgem.gov.uk/decision/long-duration-electricity-storage-ldes-window-1-eligibility-assessment-outcome
  - https://www.ofgem.gov.uk/sites/default/files/2023-12/Call%20for%20Input%20-%20Power%20Market%20Liquidity.pdf
- NESO:
  - https://www.neso.energy/industry-information/balancing-services and its sub-pages: response-and-reserve, stability-market, electricity-system-restoration-standard, reactive-power-services, local-constraint-market, trading, demand-flexibility-service-dfs, enduring-auction-capability-eac, single-markets-platform
  - https://www.neso.energy/what-we-do/systems-operations/what-balancing-mechanism
  - https://www.neso.energy/document/382376/download (Grid Code GD Issue 6 Rev 40)
  - https://www.neso.energy/terms-and-conditions
- Elexon and EMR Settlement:
  - https://www.elexon.co.uk/flexibility-markets/about/elexons-role/
  - https://www.elexon.co.uk/what-we-do/
  - https://www.emrsettlement.co.uk/
- Exchanges:
  - https://www.nordpoolgroup.com/en/about-us/
  - https://www.nordpoolgroup.com/en/trading/Day-ahead-trading/
  - https://www.nordpoolgroup.com/en/trading/Intraday-trading/
  - https://www.eex.com/en/markets/power/power-futures
  - https://www.ice.com/products/20788778/UK-Base-Electricity-Future-Gregorian
- Other:
  - https://www.ssen.co.uk/about-ssen/
  - https://org-id.guide/list/GB-COH
- R-008 sources were re-used from that run's copies.
- Not readable: ukpowernetworks.co.uk, enwl.co.uk (only the about page loaded), epexspot.com, lowcarboncontracts.uk, emrdeliverybody.com, energynetworks.org and the Iberdrola press release.

**Open questions for human:** R-009 decisions D1-D11 and approval of the D7 re-typings and fills. In short:
- extra columns (`registry_id`, `source_id`, `reuse_terms`);
- drop `licence_id`;
- a platform lookup;
- commodity Option A vs B;
- `Flat` -> `both`;
- DSO columns (variant + product, with fit in the lookup) and their code style;
- replace text with codes in place.

**Suggested new backlog items:**
- R-020: the remaining lookups and MECHANISM_ORG_ROLE.
- R-021: apply R-009 after approval (blocked).
- Annotated R-002, R-003, R-006 and R-010.

## 2026-11-23 · R-008 · Apply approved changes (human decisions)
**Outcome:** done
**Summary:** Main session, on the human's instruction. The human confirmed that the DSO rows came from Elexon's Flexibility Market Catalogue, and that the catalogue has no export option.
- **Applied with `scripts/apply_r008.py`** (9 rows in research/change_log.csv): Change 5 filled NPg `Contract Length Band` for MEC-0075 and MEC-0077 to MEC-0082 from NPg's 2026-27 statement; Change 4 added a flag note to MEC-0083 and MEC-0084.
- **Applied in the R-001 proposal text:** Change 7 corrected R-001 Change 12 (FMR-PD products, not ENA families), and the Phase 3 child table became `SUB_MARKET` (prefix `SUB-`).
- **Folded into R-009:** Changes 1-2 (standard product and variant columns).
- **On hold:** Change 3 (rename 076). The name probably matches what the catalogue said, so it needs checking by eye.
- **Passed to R-006:** Change 6.
**Proposal:** research/proposals/2026-11-23-R-008-dso-product-taxonomy.md
**Sources consulted:** https://www.northernpowergrid.com/sites/default/files/assets/Distribution%20Flexibility%20Services%20Procurement%20Statement%202026-27.pdf (as cited in the proposal)
**Open questions for human:** none new (076 needs the catalogue entry checked by eye; see R-014)
**Suggested new backlog items:** none

## 2026-11-23 · R-017 · Prefixed permanent IDs (MEC-0001..MEC-0112) and R-001 decisions
**Outcome:** done
**Summary:** Main session, on the human's instruction. The human answered all remaining R-001 questions: rename "market" to "mechanism"; `snake_case` headers with unit suffixes; one row per product family with child tables; field-level citations; include SEM-GB and interconnector mechanisms with a `jurisdiction` column. Storage stays CSV as the master copy, plus `datapackage.json`, a pre-commit validator and a generated SQLite build that is not committed. Phase 2 design is approved. The human also approved R-001 Change 1a (prefixed, permanent IDs for every table), because the dataset will be published and its IDs will appear in website URLs. `scripts/apply_mec_ids.py` renamed the ID column in all six CSVs from `001`-`112` to `MEC-0001`-`MEC-0112`, keeping the same number. Nothing else changed: the script verified every non-ID cell, the BOM and CRLF. 112 mapping rows were added to research/change_log.csv. Backup: research/backups/2026-11-23-pre-mec-ids/.
**Proposal:** research/proposals/2026-11-23-R-001-database-structure-review.md (Change 1a; Questions 2-7)
**Sources consulted:** none (internal change)
**Open questions for human:** none
**Suggested new backlog items:** R-018 SQLite build with views; R-019 publication readiness.

## 2026-11-23 · R-008 · DSO flexibility product taxonomy and mapping
**Outcome:** done
**Summary:** The ENA Feb 2024 alignment report was read from a Wayback snapshot, since the direct URL still returns 403. Its five aligned products (PR, SU, OU, OU+SA, OU+VA) replaced Sustain/Secure/Dynamic/Restore, which it calls "historical nomenclature". The standard is now Elexon's Flexibility Market Rule FMR-PD v4.2 (25/08/2026): 5 products with 12 variants, of which SA OU-2/15/WA were added by NPg's change proposal FLX CP003 (11/06/2026). All 46 DSO rows were mapped from each DNO's own 2026/27 statement: 41 standard, 3 NGED legacy, 2 NPg FlexAdvance (non-standard). The NPg numbers 1)-10) are NPg's sub-market numbers, of which only 8 exist. 076 is probably a mislabelled Sub-Market 2 (LV SU month-ahead), 083/084 are windows or duplicates of 082 (SA OU-15), and 085-088 are NPg's 2025/26 sub-markets.
**Proposal:** research/proposals/2026-11-23-R-008-dso-product-taxonomy.md
**Sources consulted:**
- ENA and Elexon:
  - https://web.archive.org/web/20240503005600/https://www.energynetworks.org/assets/images/2023/Aug/on-flexibility-products-alignment-(feb-2024).pdf
  - https://www.energynetworks.org/assets/images/202412-rationalisation-of-dso-flexibility-products-(1)-(2).pdf
  - https://www.energynetworks.org/assets/images/Resource%20library/ON22-WS1A-P6%20Active%20Power%20Products%20Review%20(01%20Aug%202022).pdf
  - https://bscdocs.elexon.co.uk/flex-market/flexibility-market-rules/fmr-pd-product-definitions
  - https://bscdocs.elexon.co.uk/flex-market/flexibility-market-rules/fmr-smd-sub-market-definitions
  - https://www.elexon.co.uk/flexibility-markets/change-proposals/flx-cp003/
  - https://www.elexon.co.uk/flexibility-markets/implementation-monitoring/flexibility-market-catalogue/ (Power BI, not read)
- NGED:
  - https://dso.nationalgrid.co.uk/downloads/15141/nged-dso-distribution-flexibility-services-procurement-statement-2026-27.pdf
  - https://dso.nationalgrid.co.uk/downloads/15152/nged-distribution-flexibility-services-procurement-report-2025-26.pdf
  - https://dso.nationalgrid.co.uk/downloads/15098/unlocking-the-power-of-flexibility-deep-dive-oct-2025-1-.pdf
- NPg:
  - https://www.northernpowergrid.com/sites/default/files/assets/Distribution%20Flexibility%20Services%20Procurement%20Statement%202026-27.pdf
  - https://www.northernpowergrid.com/sites/default/files/assets/Distribution%20Flexibility%20Services%20Procurement%20Statement%202025-26%20v2.pdf
  - https://piclo-so-docs.s3.eu-west-2.amazonaws.com/Northern+Powergrid+/2025.12/Document+2+-+Scope+and+Specification.pdf
  - https://piclo-so-docs.s3.eu-west-2.amazonaws.com/Northern+Powergrid+/06.2026/Document+2+-+Scope+and+Specification.pdf
- SPEN, SP ENW, SSEN and UKPN:
  - https://www.spenergynetworks.co.uk/userfiles/file/SP5175_SPEN_DSO_C31E_Procurement_Statement_2026_v8_003.pdf (403; read from the Ofgem ZIP)
  - https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/document-library/ofgem-dfp-reporting/sp-enw-distribution-flexibility-services-procurement-statement-2026..pdf
  - https://www.ssen.co.uk/globalassets/our-services/flexibility-services-document-library/slc31e-reports--statements/slc31e--ssen-2026-27-flexibility-services-procurement-statement.pdf
- Ofgem:
  - https://www.ofgem.gov.uk/transparency-document/electricity-distribution-standard-licence-condition-31e-flexibility-procurement-statements-2026-2027
  - https://www.ofgem.gov.uk/sites/default/files/2026-06/Procurement-statements-2026-2027.zip (SPEN and UKPN statements)

**Open questions for human:**
1. The R-001 proposal now records Question 4 as answered (product family plus child tables), which was edited during this run. My brief said it was still open. Which is correct?
2. Add `Standard Product` / `Standard Variant` / `Product Fit` columns to KEY_DATA now, or wait for the Phase 2 lookups?
3. Do you know where the DSO rows came from (e.g. an Elexon catalogue export)? That would confirm the 076 rename and what 083/084 are.
4. For 083/084: keep them as windows until Phase 3, or delete them now?

**Suggested new backlog items:**
- R-013: DSO `Direction` values.
- R-014: Elexon Flexibility Market Catalogue export.
- R-015: fill DSO MARKET_INFO/TECHNICAL from FMR-PD.
- R-016: DSO coverage gaps.
- R-011 has been annotated with evidence that likely closes it.

## 2026-11-23 · R-012 · Nord Pool spelling in Market Platform (human decisions)
**Outcome:** done
**Summary:** Applied by the main session on the human's instruction. MARKET_INFO `Market Platform` for IDs 062-065 changed from `Nordpool` to `Nord Pool` (4 cells, logged in research/change_log.csv). The human also decided that duplicate market names (e.g. 092/093 `Scheduled Utilisation (SU)`) are acceptable until Phase 3 (R-001 Change 12).
**Proposal:** n/a (follow-up to research/proposals/2026-11-23-R-001-database-structure-review.md)
**Sources consulted:** https://www.nordpoolgroup.com/
**Open questions for human:** none
**Suggested new backlog items:** none

## 2026-11-23 · R-007 · Apply R-001 Phase 1
**Outcome:** done
**Summary:** The human approved Phase 1, and this run applied it. Before any edit, the six CSVs were backed up to `research/backups/2026-11-23-pre-phase1/` and SHA-256 hashes confirmed identical copies.
- **Change 1:** `ID` (text `001`-`112`) was added as the first column of the five child files using the positional mapping. The blank `Capacity Market` row was split into 029/030, and `Distributed Restart` was renamed `Distributed ReStart`.
- **Change 2:** header typos were fixed, and KEY_DATA `Notes` became `Contract Length Band`, with a new empty `Notes` column.
- **Change 3:** the name typos were fixed. ID 103 got a spelling fix only. The DESCRIPTION typos `Epiry`/`minushed` were also fixed.
- **Change 4:** `Pay-as-Clear`, `GBP/MW/h` and `Nord Pool` (KEY_DATA operator) were applied.

A verification script passed. All six files have IDs 001-112 (112 rows, unique, same order), and Market Name matches KEY_DATA for every ID. The files are still UTF-8 with BOM and CRLF line endings. A diff against the backup shows only the intended changes. 95 rows were logged in `research/change_log.csv`.
**Proposal:** research/proposals/2026-11-23-R-001-database-structure-review.md (Phase 1 marked approved and applied; Phases 2-4 pending)
**Sources consulted:** https://www.nordpoolgroup.com/ ; https://www.iso.org/iso-4217-currency-codes.html ; https://www.iberdrola.com/press-room/news/detail/sp-electricity-north-west-unveiled-new-name-visual-identity-part-iberdrola-group ; https://www.enwl.co.uk/about-us/ ; https://www.enwl.co.uk/globalassets/future-energy/flexibility-hub/monthly-tender/itt111546---sp-enw-flexibility-services-monthly-tenders-2026---appendix-2---technical-specification.pdf (password-protected, not read)
**Open questions for human:** R-001 Questions 2-7 are still open. Should `Nordpool` in `MARKET_INFO.Market Platform` (IDs 062-065) also become `Nord Pool`? (logged as R-012). Note that ID 092 now has the same name as 093 (both SPEN); they are told apart by `Contract Length Band`.
**Suggested new backlog items:** R-011 confirm the ID 103 SPENW product name; R-012 `Nordpool` in Market Platform.

## 2026-11-23 · R-001 · Review database structure
**Outcome:** done
**Summary:** Profiled every column of the six CSVs. `Market Name` is not a unique key: 4 names are duplicated, and they can only be told apart by KEY_DATA `Notes`. The 112 vs 111 mismatch comes from KEY_DATA splitting `Capacity Market` into T-1/T-4 (IDs 029/030) while the other files have one blank `Capacity Market` row, plus a `Distributed ReStart`/`Restart` case mismatch. Row order otherwise matches, so IDs can be back-filled by position. MARKET_INFO has 7 fully blank columns and the child tables are 83-99% blank. The proposal has four phases: (1) ID key and typo fixes; (2) lookups, SOURCES/CITATIONS, review status and CHANGE_LOG; (3) long-format restructure (order types, eligibility, procurement windows); (4) a mechanism supertype with INSTRUMENT/SCHEME/CHARGE subtype tables, relationships and time-varying parameters for CfD, CM, futures, UoS charges and carbon taxes.
**Proposal:** research/proposals/2026-11-23-R-001-database-structure-review.md
**Sources consulted:** https://www.w3.org/TR/tabular-data-primer/ ; https://www.w3.org/TR/tabular-metadata/ ; https://datapackage.org/standard/table-schema/ ; https://www.rfc-editor.org/rfc/rfc4180 ; https://www.ice.com/products/20788778/UK-Base-Electricity-Future-Gregorian ; https://www.iberdrola.com/press-room/news/detail/sp-electricity-north-west-unveiled-new-name-visual-identity-part-iberdrola-group ; https://www.enwl.co.uk/about-us/ ; https://www.energynetworks.org/assets/images/2023/Aug/on-flexibility-products-alignment-(feb-2024).pdf (403, not read) ; https://www.emrdeliverybody.com/ ; https://www.lowcarboncontracts.uk/
**Open questions for human:** (1) approve Phase 1 ID back-fill and typo fixes; (2) rename "market" to "mechanism"; (3) snake_case headers plus data dictionary, or keep human headers; (4) product-family rows with child tables for DSO windows, CM/CfD rounds and futures tenors; (5) field-level vs record-level citations; (6) CSV-only vs a SQLite build, and whether to keep the BOM; (7) GB-only, or include SEM-GB/interconnector products.
**Suggested new backlog items:** R-007 apply Phase 1; R-008 ENA DSO product taxonomy; R-009 lookups and ORGANISATIONS; R-010 datapackage.json and validator. Data-quality findings were added to the proposal for R-005.

