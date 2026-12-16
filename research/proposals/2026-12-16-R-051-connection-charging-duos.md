# Connection charging and DUoS: new connection charge mechanisms, DUoS charge details and a zonal tariff example
**Backlog item:** R-051
**Status:** pending review
**Date:** 2026-12-16

## Summary
R-051 asked for six DUoS operator roles, DUoS payers and zone basis, DUoS rates, connection charging as a new `network_charge` mechanism and the CM supplier charge operator. State of play:

- The six DNO group operator roles on MEC-0124 (MOR-001153..1158) and the CM supplier charge operator on MEC-0129 (MOR-001159, ORG-0006, SI 2014/3354 reg 6) were already added by R-085. Nothing more is needed; this run adds core-field citations from a DNO charging statement.
- Two new mechanisms: MEC-0210 Transmission connection charges (CUSC Section 14 Part 1) and MEC-0211 Distribution connection charges (DCUSA CCCM, as changed by the Access SCR from 1 April 2023), each with description, CHARGE_INFO, roles, charged parties, a relationship, milestones and parameters.
- DUoS (MEC-0124): CHARGE_INFO filled in (legal basis, charging basis, unit, tariff period, no single rate, exemption), the stale "no operator role" note replaced, the unconfirmed charged-party row ELG-000048 confirmed from the glossary of a charging statement, a generation charged-party row, three milestones.
- Zonal DUoS tariffs are NOT in the main drafts (per instruction). `optional/` holds one worked example (Electricity North West, 2026/27, 167 rates) and the schema proposal below.

Dry run (`python scripts/apply_research.py --item R-051 --tag r051 --dry-run`, drafts `research/drafts/R-051/`): validator 0 errors, 9 warnings, none new (same 9 as before: X13 on MEC-0121/0122/0195, X25 planned dates, X7 SRC-0117, X15 duplicate citation).

Only ENWL's statement could be read: SSEN's 2026/27 PDF still returns HTTP 500 (same as R-003); NGED, Northern Powergrid, UKPN and SPEN statements were not searched for further. Rates of the other 13 areas are therefore unread.

## Changes
Main drafts are in `research/drafts/R-051/` (builder `build_r051.py`). IDs used: SRC-1500..1507, CIT-014000..014078, PAR-001600..1603, MIL-000560..568, ELG-001160..1164, REL-0490..0491, MEC-0210..0211, MOR-001330..1338.

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| SOURCES | SRC-1500 | row | none | Ofgem Access SCR Final Decision, 3 May 2022 (OGL) | https://www.ofgem.gov.uk/sites/default/files/2022-05/Access%20SCR%20-%20Final%20Decision.pdf |
| SOURCES | SRC-1501 | row | none | Ofgem DCP406 Authority decision, 9 Feb 2023 | https://ofgem.gov.uk/sites/default/files/2023-02/DCUSA%20DCP406%20Authority%27s%20Decision%20.pdf |
| SOURCES | SRC-1502 | row | none | CUSC Section 14 v1.48a (NESO, 1 Apr 2026) | https://www.neso.energy/document/301931/download |
| SOURCES | SRC-1503 | row | none | NESO Connection Charges Summary (effective 1 Apr 2024) | https://www.neso.energy/document/148276/download |
| SOURCES | SRC-1504 | row | none | Ofgem DUoS SCR launch page, 25 Feb 2022 | https://www.ofgem.gov.uk/publications/distribution-use-system-charges-significant-code-review-launch |
| SOURCES | SRC-1505 | row | none | ENWL Use of System Charging Statement 2026/27 v1.0 (publisher ORG-0025; reuse terms as SRC-0014) | https://enwl.co.uk/globalassets/about-us/regulatory-information/documents/current-charging-information/26-27/enwl-lc14-statement-2026-27_v1.0-final.docx |
| SOURCES | SRC-1506, 1507 | row | none | Ofgem CMP434 and CMP435 final decisions, 15 Apr 2025 | https://ofgem.gov.uk/sites/default/files/2025-04/CMP434-Final-Decision.pdf ; .../CMP435-Final-Decision.pdf |
| LK_PARAMETER | new codes | rows | none | `high_cost_project_threshold`, `rate_of_return`, `depreciation_period` | SRC-1500, SRC-1502 |
| LK_UNIT | new codes | rows | none | `gbp_per_kva`, `year` | SRC-1500, SRC-0129 |
| LK_MILESTONE_TYPE | new code | row | none | `rules_changed` (a change to the rules or parameters of an existing mechanism takes effect; the announcement stays `announced`) | SRC-0129 |
| MECHANISM | MEC-0210 | new row | none | Transmission connection charges (network_charge, network_cost_recovery, gb, live) | SRC-1502, SRC-1503 |
| MECHANISM | MEC-0211 | new row | none | Distribution connection charges (same class and category) | SRC-1500, SRC-1501 |
| MECHANISM | MEC-0124 | notes | "...No operator role is recorded until each DNO charging statement is read (R-051)." | Stale sentence replaced; says 14 areas and that the six operator rows exist | SRC-1505 |
| DESCRIPTION | MEC-0210, MEC-0211 | summary_paragraph | none | Own-words summaries | SRC-1502/1503; SRC-1500/1501 |
| CHARGE_INFO | MEC-0210 | new row | none | cusc, Section 14 Part 1, gbp, financial_year, no single rate | SRC-1502 |
| CHARGE_INFO | MEC-0211 | new row | none | dcusa, Schedules 22 and 32, gbp, no single rate | SRC-1500, SRC-1501 |
| CHARGE_INFO | MEC-0124 | legal_basis, charging_basis, charging_unit (`p_per_kwh`), tariff_period (`financial_year`), single_published_rate (`no`), exemptions_summary, notes | blank | filled from the ENWL statement | SRC-1505 |
| ELIGIBILITY | ELG-001160..1164 | new rows | none | charged_party: MEC-0210 generation, demand; MEC-0211 generation, demand; MEC-0124 generation | SRC-1502, SRC-1500, SRC-1505 |
| ELIGIBILITY | ELG-000048 | conditions | "Not confirmed from a source: suppliers, and some generators and licensed distribution network operators (R-051)" | Users with a use of system agreement (supplier, generator, other LDNO), invoiced per metering point | SRC-1505 glossary |
| MECHANISM_ORG_ROLE | MOR-001330..1338 | new rows | none | MEC-0210 operator NESO and regulator Ofgem; MEC-0211 operator x6 DNO groups and regulator Ofgem | SRC-1503, SRC-1507, SRC-1500, SRC-1501 |
| MECHANISM_RELATIONSHIP | REL-0490 | new row | none | MEC-0123 coupled_with MEC-0210 (connection/infrastructure boundary, CUSC 14.2.4) | SRC-1502 |
| MECHANISM_RELATIONSHIP | REL-0491 | new row | none | MEC-0124 coupled_with MEC-0211 (reinforcement split between connection charge and DUoS) | SRC-1500 |
| PARAMETER_VALUES | PAR-001600, 1601 | rows | none | High-cost project threshold from 2023-04-01: GBP 200/kW (generation), GBP 1,720/kVA (demand) | SRC-1501, SRC-1500 |
| PARAMETER_VALUES | PAR-001602, 1603 | rows | none | MEC-0210 rate of return 6 percent and depreciation period 40 years (as at CUSC v1.48a, 1 Apr 2026) | SRC-1502, SRC-1503 |
| MILESTONE | MIL-000560..568 | rows | none | Access SCR launch (Dec 2018), decision (3 May 2022), DCP406/406A approval (9 Feb 2023), new boundary in force (1 Apr 2023); DUoS SCR launch (25 Feb 2022), surplus residual guidance (14 Nov 2024), DUoS reform deprioritised (22 Apr 2025); CMP434/435 decision (15 Apr 2025) and in force (10 Jun 2025) | SRC-1500, 1501, 1504, 1158, 0114, 1506 |
| CITATIONS | CIT-014000..014078 | rows | none | core-field and row-level citations for all of the above | as above |

Non-zonal DUoS headline parameters: none stated by a primary source. The only national DUoS numbers are the residual band boundaries (set by DCUSA Schedule 32, stored in each DNO's spreadsheet, not read) and are per-DNO outputs. So no PARAMETER_VALUES rows were drafted for MEC-0124 in the main drafts.

## Optional: zonal and banded DUoS tariffs (not in the main drafts)
Files in `research/drafts/R-051/optional/`:

- `TARIFF_RATE_example.csv`: all 167 non-blank rates of ENWL's Annex 1 (LV and HV designated properties, unmetered supplies, generation), one DNO area (North Western, distributor ID 16), 1 April 2026 to 31 March 2027.
- `LK_ZONE_example.csv`: the 14 distribution service areas with distributor IDs 10 to 23 (company names from the ENWL glossary).
- `LK_TARIFF_COMPONENT_example.csv`: the seven components.

Scale: ENWL's Annex 1 has 32 tariffs and 167 rates, so LV/HV alone is roughly 2,300 rates for 14 areas and one year. ENWL's other annexes hold further tables (a table of about 190 rows in the EHV/site-specific annex and about 160 in the LDNO annex; not extracted), so a complete year is plausibly several thousand rows and a multi-year history tens of thousands. These are order-of-magnitude estimates from one DNO.

Why PARAMETER_VALUES does not fit well: a rate here is identified by area, tariff name, component and time band, which `zone` plus `qualifier` could only hold as a packed string, and the red/amber/green hours differ by area and year.

Schema proposal (needs the human's decision, not applied):
1. New table `TARIFF_RATE`: `tariff_rate_id` (TRF-NNNNNN), `mechanism_id`, `zone` (LK_ZONE), `tariff_name`, `llfc_list`, `profile_classes`, `component` (LK_TARIFF_COMPONENT), `value`, `unit` (LK_UNIT), `valid_from`, `valid_to`, `value_status`, `source_id`, notes, record_status columns. Key (mechanism, zone, tariff_name, component, valid_from).
2. New lookups `LK_TARIFF_COMPONENT` (example file) and populate the empty `LK_ZONE` with the 14 areas; add `p_per_mpan_day`, `p_per_kva_day`, `p_per_kvarh` to LK_UNIT.
3. If the hours matter: a `TIME_BAND` table (zone, tariff group, band red/amber/green, day type, start, end, valid dates). ENWL's statement text points to Annex 1 for the hours but they were not in the text read, so I could not check them.
4. Alternative with no new table: keep only "headline" tariffs per area (domestic unrestricted, a small non-domestic and an LV/HV site-specific tariff, 3 units and the fixed charge) in PARAMETER_VALUES with `zone` set and the tariff in `qualifier`; about 14 x 6 x 4 = 336 rows a year. Cheaper but not queryable by tariff.
5. Recommendation: do not store all tariffs. Store the 14 LK_ZONE rows and a decision-neutral `charging statement` source per area per year (links, so a website user reaches the primary source), and add TARIFF_RATE only for a headline set (domestic and one commercial tariff) if the website needs a comparison map. Reason: all rates are republished each year by each DNO in spreadsheets, the full set is large, and the reuse terms of DNO sites are restrictive (ENWL: facts and links only, SRC-1213), so a link plus a few headline numbers fits the permissions best.

## Confidence and caveats
- Access SCR facts (decision date, boundary depths, GBP 200/kW and GBP 1,720/kVA, 1 April 2023) were read from the Ofgem PDF text, and the thresholds also from the DCP406 decision letter. I did not check whether the thresholds have been revised since 2023 (R-224).
- The 6% rate of return is stated in CUSC para 14.4.4 for the one-off charge, and in the NESO guide (effective 1 April 2024) as the rate applied to net asset value; CUSC 14.11 uses 6% only as an illustration. Confidence medium; the row notes say so.
- MEC-0210 milestones for CMP434/CMP435 change the connection application and queue (TMO4+ reform), not the charging methodology; I kept them because the brief mentioned connections reform, but they may be better on a separate mechanism or dropped (Q3).
- Roles: DNO operator rows for MEC-0211 are by group (as R-085 did for DUoS); independent DNOs also set connection charges (decision footnote 58) and are not listed. NESO as operator of transmission connection charges rests on the NESO guide (NESO invoices); transmission owners' own roles were not recorded.
- ENWL's statement says it is "in a form to be approved by the Authority"; the tariffs are as published in January 2025 for April 2026, and ENWL got an Ofgem derogation from the CDCM for 2026/27 (search results only; documents not read), so the tariffs may differ from an unmodified CDCM run. This is only an issue for the optional example.
- ENWL's reuse terms allow personal reference copies and links, not republishing; the 167 example rates are facts but the example is for review, and should not be published unless the human decides (R-019 policy).

## Questions for the human (recommendation first)
1. Transmission and distribution connection charges as two mechanisms (MEC-0210 and MEC-0211) rather than one: recommend yes, because methodologies, operators and parameters differ.
2. DUoS operator rows are by group (six). Recommend keep as is.
3. Keep or drop the CMP434/CMP435 milestones on MEC-0210 (reform of the queue, not of charging): recommend drop them unless a "connections reform" mechanism is created (R-226); if dropped, delete MIL-000567 and MIL-000568 and their citations.
4. Zonal tariffs: recommend option 5 above (zones and links now; headline TARIFF_RATE rows later only if the website needs them).
5. New code `rules_changed` in LK_MILESTONE_TYPE for the 1 April 2023 and 10 June 2025 effective dates: recommend accept; otherwise use `announced` with the effective date in the note.
6. `high_cost_project_threshold` stored with `valid_from` 2023-04-01 for the generation GBP 200/kW although that figure pre-dates the reform: recommend accept, with the note, until the older start date is found (R-224).

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r051`, backup `research/backups/2026-12-16-pre-r051/`), main drafts only. Q1, Q2, Q5, Q6 as recommended; Q3 kept the CMP434/435 milestones (sourced data is not dropped); Q4 (zonal tariffs) left for the human. Decided by the main session (autonomous build mode).
