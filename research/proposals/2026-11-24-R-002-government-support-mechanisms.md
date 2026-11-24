# Government power-support mechanisms: inventory, draft rows and corrections
**Backlog item:** R-002
**Status:** pending review
**Date:** 2026-11-24

Drafts are in `research/drafts/R-002/`. `CSV/` and `scripts/` are untouched. Every row is a proposal for human review. IDs are provisional (MEC-0113..0122, SRC-0062..0097, MOR-000500..000522; the apply step assigns final ones). R-003 covers the levies that fund these schemes; the `funded_by` links are listed below for it.

## Summary

- Inventory of 22 entries: 3 are already in `CSV/` (4 IDs, as CM is T-1 and T-4), 10 are drafted here, and 9 are listed but not drafted (reasons in the table; 4 are out of scope).
- 10 new core rows (8 live, 2 planned), 23 role rows, 36 sources, 2 new lookup codes (`certificate_scheme`, `decarbonisation`), no new organisations, 10 corrections to MEC-0029..0032.
- 80 Phase 4 facts and 95 draft citations.
- Test: `build/scratch_r002/` (a copy of `CSV/` with the additions and corrections applied) gives **0 errors, 48 warnings** with `python scripts/validate.py --package build/scratch_r002/datapackage.json`. About 36 are X9 (sources not yet reached by a foreign key, which R-023's CITATIONS removes), 13 are X7 (publisher given as a name; R-032), and 1 is X3 (MEC-0076 on hold). No schema change is needed.

## 1. Inventory

Status uses `LK_STATUS`: `live` includes "still running under existing contracts", so schemes closed to new entrants are `live` with the closure in `Notes` (see D1).

| Mechanism | Status | In CSV? | Primary source |
|---|---|---|---|
| Capacity Market T-1 / T-4 | live (T-1 2027/28 and T-4 2030/31 parameters set July 2026) | MEC-0029/0030 | SRC-0067, 0068, 0069 |
| CfD allocation rounds (AR1-AR7a done; AR8 in progress, framework 6 July 2026) | live | MEC-0031 | SRC-0062, 0063, 0064, 0065 |
| LDES cap and floor (Window 1: 16 projects minded-to, 26 June 2026) | planned (D2) | MEC-0032 | SRC-0090, 0091, 0089 |
| Hinkley Point C CfD | live | new MEC-0113 | SRC-0086 |
| Nuclear RAB (Sizewell C; FID 22 July 2025) | live | new MEC-0114 | SRC-0084, 0085 |
| Dispatchable Power Agreement, power CCUS (NZT Power signed 10 Dec 2024) | live | new MEC-0115 | SRC-0087, 0088 |
| Renewables Obligation (GB) | live, closed to new capacity 2017 | new MEC-0116 | SRC-0072, 0073, 0076 |
| Feed-in Tariffs | live, closed to new applicants 1 Apr 2019 | new MEC-0117 | SRC-0078, 0079 |
| Smart Export Guarantee | live (from 1 Jan 2020) | new MEC-0118 | SRC-0080, 0081 |
| REGOs | live | new MEC-0119 | SRC-0082, 0083 |
| Interconnector cap and floor (pilot, W1, W2, W3) | live | new MEC-0120 | SRC-0092, 0097 |
| Hydrogen to Power business model | planned (Bill factsheet 4 Nov 2026) | new MEC-0121 | SRC-0093 |
| Wholesale CfDs for existing generators | planned (consultation to 9 Dec 2026) | new MEC-0122 | SRC-0094 |
| RO fixed price certificates (replaces tradable ROCs) | proposed (consultation to 12 Jan 2027) | not drafted (D7); noted on MEC-0116 | SRC-0077 |
| FIDeR investment contracts (8 projects, 2014) | closed to new entrants, still settled | not drafted: source found by search, not read | https://assets.publishing.service.gov.uk/media/5a7e3b6940f0b6230268a03d/Successful_Projects.pdf |
| CM Transitional Arrangements auctions (2016, 2017; DSR only) | closed | not drafted: not read | https://www.gov.uk/government/collections/transitional-arrangements-auction |
| Offshore Hybrid Asset pilot (cap and floor variant) | planned | not drafted: Ofgem consultation only | SRC-0097 |
| Northern Ireland RO / NI schemes | out of GB scope | no | - |
| SBR / DSBR (NESO reserve schemes) | closed | not drafted: no source found | - |
| Industrial carbon capture and hydrogen production business models | not power | no | - |
| Consumer-side support (Warm Home Discount, ECO, energy-intensive industry relief) | not provider support | no | - |
| Small modular reactor support (GB Energy - Nuclear) | no contract model found | no | - |

`funded_by` links for R-003 (sources in PHASE4_FACTS.csv): CfD (and HPC, WCfD, H2P) to the CfD supplier obligation levy (Energy Act 2013 s.9); Nuclear RAB to the Nuclear RAB levy (Act 2022 s.19); FIT to FIT levelisation; RO to the buy-out fund; LDES cap and floor to BSUoS (SRC-0089 section 8). Not sourced in this run, R-003 to read: Capacity Market supplier charge, DPA levy, interconnector cap and floor payments (via NESO).

## 2. Draft rows

- `KEY_DATA_additions.csv`: 10 rows. Class `revenue_support_scheme` except RO and REGO (`certificate_scheme`); category `investment_support` except REGO (`decarbonisation`); commodity `active_power`; direction `not_applicable`; contract length band blank. Notes carry closure dates and "status checked 2026-11-23" (no `status_as_of` column yet).
- The five other mechanism files hold ID and name only.
- `MECHANISM_ORG_ROLE_additions.csv`: 23 rows (MOR-000500..522). Ofgem is operator of RO, FIT, SEG, REGO and the interconnector regime; LCCC is counterparty (HPC, RAB, DPA); DESNZ is policy owner. LCCC is also recorded as `operator` for the three contract schemes, and DESNZ for H2P and WCfD, only so validator X13 passes (D6). One row adds NESO as `counterparty` for LDES (payment intermediary).
- `ORGANISATIONS_additions.csv`: header only. No new organisation was needed; ORG-0039..0049 are unused.
- `SOURCES_additions.csv`: 36 sources, 35 primary and 1 secondary (SRC-0066, a law-firm summary of the AR8 framework, flagged). `reuse_terms` is filled for GOV.UK, Ofgem and legislation.gov.uk (Open Government Licence); NESO and EMRS say "not checked".
- Lookups: `LK_MECHANISM_CLASS` `certificate_scheme` (source SRC-0072) and `LK_CATEGORY` `decarbonisation` (source SRC-0082). R-003 may add `decarbonisation` too; merge on one definition.
- `SRC-0061` is used by R-023 for its internal source, so these drafts start at SRC-0062.

## 3. Corrections to MEC-0029..0032 (`KEY_DATA_corrections.csv`)

| ID | Column | Now | Proposed | Why |
|---|---|---|---|---|
| MEC-0029 | Direction | blank | not_applicable | capacity payment has no direction |
| MEC-0029 | Contract Length Band | blank | month_to_year | T-1 gives one-year agreements only (SRC-0068) |
| MEC-0030 | Status | blank | live | T-4 for 2029/30 held 10 March 2026 (SRC-0070) |
| MEC-0030 | Direction | blank | not_applicable | as above |
| MEC-0031 | Direction | blank | not_applicable | as above |
| MEC-0031 | Notes | blank | scope: AR1-AR8, AR7a; 15 or 20 years | SRC-0065 |
| MEC-0032 | Status | live | planned | only a minded-to list exists (SRC-0090, 0091) |
| MEC-0032 | Direction | blank | not_applicable | as above |
| MEC-0032 | Commodity | blank | active_power | low confidence (D5) |
| MEC-0032 | Notes | blank | 20-25 years, CPIH, BSUoS-funded | SRC-0089 |

Existing role rows MOR-000049..65 stay correct. The CfD row names NESO as delivery body.

## 4. Phase 4 evidence (`PHASE4_FACTS.csv`)

80 facts with mechanism, attribute, value, unit, valid_from/valid_to, source and locator. They cover legal basis, allocation method and frequency, contract length, clearing prices (CM T-1 2026/27 GBP 5.00/kW/yr; T-4 2029/30 GBP 27.10), CfD strike prices (AR7, AR7a) and AR8 administrative strike prices, indexation, counterparty and funding route. The fact that needs a table, not a cell: values by round and by year (strike prices, clearing prices, RO buy-out price, thresholds by agreement length). Attribute names are free text and not a design.

## 5. Decisions needed

- **D1.** Schemes closed to new entrants (RO, FIT) are `live` with closure in `Notes`, as the `live` definition allows. Alternative: add `closed_to_new_entrants` to `LK_STATUS`.
- **D2.** MEC-0032 `live` to `planned` (no award is final). Confirm.
- **D3.** `LK_CONTRACT_LENGTH_BAND` stops at one year and `max_duration_inclusive` is required, so no code fits multi-year contracts (CM up to 15 years, CfD 15-20, HPC 35). I left the band blank and put lengths in PHASE4_FACTS. Decide as part of R-022: add `gt_year` with an open upper bound (needs a schema change), or record lengths per sub-market.
- **D4.** Widen the `investment_support` definition to include interconnection, or add a code? Interconnector cap and floor fits "reducing long-term revenue risk" but the definition says generation or storage.
- **D5.** MEC-0032 commodity `active_power`, or add `none` (reserved in Change 6)?
- **D6.** X13 placeholders (LCCC/DESNZ as `operator`). Alternative: relax X13 for schemes with only a counterparty and policy owner.
- **D7.** Add a planned row for RO fixed price certificates, or keep it as a note on MEC-0116 until the policy is decided?
- **D8.** Accept SRC-0066 (secondary) for AR8 administrative strike prices until the primary framework is read (follow-up R-045).
- **D9.** REGO uses commodity `active_power` and category `decarbonisation`; SEG and RO use `investment_support`. Confirm.

## Confidence and caveats

- High: statutory and Ofgem facts (RO, FIT, SEG, REGO closure and scope), CM clearing prices and parameters (auction monitor reports read in full), LDES funding via BSUoS (decision text read).
- Medium: AR8 prices (secondary source); AR7 contract lengths (NESO page gives 15 or 20 years by technology, not the split); LDES status (nothing found after the August 2026 consultation, which may have moved); the NI/SEG policy-owner role omitted because the Order's maker was not read.
- Not read: LCCC website (403), cfdallocationround.uk (403), the AR8 Allocation Framework itself, the base 2003 REGO regulations, supply licence conditions for SEG, the HPC contract text, and the last 54,000 characters of the WCfD consultation page.
- GOV.UK pages sometimes mix dates (AR8 collection); recorded in SRC-0062 notes.
