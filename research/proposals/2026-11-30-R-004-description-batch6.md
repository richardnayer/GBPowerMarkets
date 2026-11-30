# R-004 batch 6: DESCRIPTION summaries for the Capacity Market, CfD, LDES and the government schemes
**Backlog item:** R-004 (batch 6)
**Status:** pending review
**Date:** 2026-11-30

## Summary
Drafts 13 `proposed` DESCRIPTION rows: MEC-0029 (Capacity Market), MEC-0031 (CfD), MEC-0032 (LDES cap and floor), MEC-0113 (Hinkley Point C CfD), MEC-0114 (nuclear RAB), MEC-0115 (Dispatchable Power Agreement), MEC-0116 (Renewables Obligation), MEC-0117 (FIT), MEC-0118 (SEG), MEC-0119 (REGO), MEC-0120 (interconnector cap and floor), MEC-0121 (hydrogen to power) and MEC-0122 (wholesale CfD). Skipped: MEC-0030 (deprecated, merged into MEC-0029). None of the others had a DESCRIPTION row. Also 2 SOURCES, 24 CITATIONS and 9 MILESTONE rows. `CSV/` is not changed; no status or value edits.

Facts held by earlier decisions are not in the summaries: no AR8 administrative strike prices, pots or sealed bids (SRC-0066 dropped; R-045), and no HM Treasury roles (R-054). The WCfD, hydrogen, LDES final decisions, RO fixed price certificates and the CM/CfD future events are written in the conditional, present or future tense; nothing proposed is described as done.

Drafts: `research/drafts/R-004/batch6/` (`DESCRIPTION.csv`, `SOURCES.csv`, `CITATIONS.csv`, `MILESTONE.csv`, generator `build_batch6.py`).

IDs used: SRC-0230..SRC-0231, CIT-001213..CIT-001236, MIL-000037..MIL-000045. Unused of the reserved ranges: SRC-0232..0254, CIT-001237..001299, MIL-000046..000049. No new R-numbers (R-102 and R-103 unused).

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0029 | summary_paragraph | no row | descending-clock auctions, delivery year, March 2026 results, suppliers fund, NESO and EMRS roles, stress-event penalties | SRC-0067, SRC-0230, SRC-0051, SRC-0119 |
| DESCRIPTION | MEC-0031 | summary_paragraph | no row | CfD: LCCC contract, two-way difference payments, NESO delivery body, 15 or 20 years, AR7/AR7a results, supplier obligation | SRC-0231, SRC-0065, SRC-0095 |
| DESCRIPTION | MEC-0032 | summary_paragraph | no row | cap and floor, Window 1 dates, 16 minded-to projects, 20-year minimum, BSUoS funding | SRC-0090, SRC-0096, SRC-0089 |
| DESCRIPTION | MEC-0113 | summary_paragraph | no row | HPC: 35 years, GBP 92.50 / 89.50 (2012 prices), LCCC directed | SRC-0086 |
| DESCRIPTION | MEC-0114 | summary_paragraph | no row | nuclear RAB: Act Part 2, supplier payments, Sizewell C FID 22 July 2025 | SRC-0084, SRC-0085 |
| DESCRIPTION | MEC-0115 | summary_paragraph | no row | DPA: availability and variable payments, 10 to 15 years, first contracts 10 Dec 2024 | SRC-0087, SRC-0088 |
| DESCRIPTION | MEC-0116 | summary_paragraph | no row | RO: ROCs or buy-out, recycling, closure date, consultation on fixed price certificates | SRC-0072, SRC-0076, SRC-0077 |
| DESCRIPTION | MEC-0117 | summary_paragraph | no row | FIT: generation and export payments, levelisation, closed 1 April 2019 | SRC-0078 |
| DESCRIPTION | MEC-0118 | summary_paragraph | no row | SEG: licensees set rate and term, rate above zero, 5 MW / 50 kW | SRC-0080 |
| DESCRIPTION | MEC-0119 | summary_paragraph | no row | REGO: 1 per MWh, Ofgem for DESNZ, Fuel Mix Disclosure, GoO recognition | SRC-0082 |
| DESCRIPTION | MEC-0120 | summary_paragraph | no row | cap and floor: 25 years, five-year comparison, TNUoS route, twelve interconnectors | SRC-0092 |
| DESCRIPTION | MEC-0121 | summary_paragraph | no row | planned H2P support: rounds then bilateral contracts, counterparty, levy envisaged | SRC-0093 |
| DESCRIPTION | MEC-0122 | summary_paragraph | no row | proposed WCfD: voluntary, 5/10 years, consultation to 9 Dec 2026 | SRC-0094 |
| SOURCES | SRC-0230 | new | none | EMRS Capacity Market page | https://www.emrsettlement.co.uk/about-emr/capacity-market/ |
| SOURCES | SRC-0231 | new | none | GOV.UK CfD explainer | https://www.gov.uk/government/publications/contracts-for-difference/contract-for-difference |
| CITATIONS | CIT-001213..001236 | new | none | 24 `description` rows | as above |
| MILESTONE | MIL-000037..000045 | new | none | LDES Window 1 opened (8 Apr 2025), closed (9 Jun 2025), minded-to published (26 Jun 2026); CM T-1 and T-4 auction dates (4 and 10 March 2026); FIT launched (1 Apr 2010); SEG launched (1 Jan 2020); RO began 2002 (year precision); interconnector cap and floor rolled out August 2014 (month precision) | SRC-0096, SRC-0090, SRC-0067, SRC-0078, SRC-0080, SRC-0072, SRC-0092 |

Reused (not duplicated): SRC-0051, 0065, 0067, 0072, 0076, 0077, 0078, 0080, 0082, 0084..0090, 0092, 0093, 0094, 0095, 0096, 0119. The MILESTONE rows carry their provenance in `source_id`, so no CITATIONS rows for them.

## Sample summaries
- **MEC-0029:** "The Capacity Market pays providers for being available to supply electricity when the system is stressed, rather than for energy delivered. Capacity is bought in descending-clock auctions for delivery years that run from 1 October to 30 September: in March 2026 the T-1 auction bought 7,192.317 MW for 2026/27 and the T-4 auction 40,108.608 MW for 2029/30. ..."
- **MEC-0120:** "The interconnector cap and floor regime is Ofgem's regulated route for new GB interconnectors, rolled out in August 2014 ... revenue is compared with them every five years by default (yearly where Ofgem has approved it) ..."

## Contradictions and gaps in existing data (not changed)
1. **GOV.UK CfD explainer says 15 years.** SRC-0231 gives "15 years" as the contract length; NESO (SRC-0065) and SCHEME_INFO say 15 or 20 years by technology. The page is undated and older; SCHEME_INFO and the summary follow NESO.
2. **Interconnector Window 2 count (SUB-000072, `projects_selected` 3).** The handbook (SRC-0092, p.7-8 and footnote 3) says the Window 2 projects are GridLink, NeuConnect and NorthConnect, and that Ofgem withdrew NorthConnect's regime in 2022. The PARAMETER_VALUES row cites the 3 without that caveat; the summary's "twelve interconnectors, 12.05 GW, not counting NorthConnect" is the handbook's figure. Check in R-047 whether SUB-000072 should read 2 (awarded and still standing) or 3 (selected).
3. **Interconnector funding route (SCHEME_INFO notes, low confidence).** SCHEME_INFO MEC-0120 says the nature of the charge for top-ups and clawback was "not read". The handbook s4.6 (p.84) states that cap payments to consumers and floor payments to licensees go through the TNUoS charging process; the summary uses it. R-047 can record it as a `funded_by` link to the TNUoS mechanism (MEC-0123) from the handbook, replacing the low-confidence note.
4. **HPC strike price.** The GOV.UK page says GBP 89.50 applies "if EDF takes a final investment decision on Sizewell C"; EMRS (SRC-0085) reports that decision on 22 July 2025 (MIL-000001). PARAMETER_VALUES MEC-0113 holds both prices with no validity dates. No source I read says which price now applies, so the summary repeats the page's conditional. Lead for R-047.
5. **LDES status.** The Ofgem decision page (SRC-0096) still says the first projects are targeted for approval by Q2 2026, while SRC-0090 (26 June 2026) shows only minded-to decisions with final decisions later in 2026. MEC-0032 status `planned` is consistent with SRC-0090; the summary says "minded-to".
6. **WCfD allocation format.** SCHEME_INFO (MEC-0122) says the consultation does not state a format, so no `allocation_method` code is held. A page summariser described the proposed round as a one-off sealed-bid auction. Only the first 100,000 characters of SRC-0094 were read, so I did not store it; the summary says only "a one-off auction". Needs the full read (also touches the sealed-bid decision for AR8 in R-045; sealed bids were not stated for any round).
7. **DPA status wording.** The government summary (SRC-0087, November 2022) calls the DPA "proposed"; the first contracts were signed on 10 December 2024 (SRC-0088). The summary reports both, dated.
8. **Capacity Market agreement lengths.** SCHEME_INFO holds 1 to 15 years (SRC-0068); NESO's page (SRC-0067) does not state lengths and I did not repeat them in the summary. EMRS (SRC-0230) names the payment route; SCHEME_INFO's note "funded by the supplier charge (relationship)" matches REL to MEC-0129.
9. **Counterparty roles.** MEC-0029 counterparty is ESC (SRC-0020) while EMRS, which acts for ESC, is the `settlement_agent`; the summary follows SRC-0230.
10. **MEC-0113 SCHEME_INFO allocation_method** `ministerial_direction` cites "collection page ... counterparty" (CIT-000353); the page names negotiation with EDF and a Secretary of State direction. Consistent; no change.
11. **RO start year.** SRC-0072 says the RO began in GB in 2002. MIL-000044 is year precision (2002-01-01).

## Confidence and caveats
- Pages were read through a page summariser (NESO, GOV.UK, Ofgem, EMRS, legislation.gov.uk); the two PDFs (interconnector handbook and DPA summary) were extracted with pdftotext and read directly. The Electricity Capacity Regulations were seen as a contents page only.
- The CM summary's figures (7,192.317 MW and 40,108.608 MW) match PARAMETER_VALUES (SRC-0071, SRC-0070).
- MEC-0122 is at medium confidence (only the first 100,000 characters of the consultation were read).
- The MEC-0114 summary names Ofgem as "the Authority" (the Gas and Electricity Markets Authority of the Act), in line with SRC-0084.
- Reuse terms: GOV.UK content is OGL v3.0; EMRS terms are not checked (R-019).

## Follow-up
- R-047: contradictions 2, 3, 4, 6 above.
- R-045: full read of the AR8 framework (unchanged).
- R-085: counterparty and operator roles for the R-064 schemes.

## Test
`python scripts/apply_research.py --item R-004 --tag r004-b6 --proposal research/proposals/2026-11-30-R-004-description-batch6.md --drafts research/drafts/R-004/batch6 --dry-run`

## Applied

Approved 2026-11-30 as drafted; contradictions passed to R-047. Applied with `scripts/apply_research.py` from `research/drafts/R-004/batch6/` (backup `research/backups/2026-11-30-pre-r004-b6/`, CHANGE_LOG +48).
