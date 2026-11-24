# Structure completeness check before research
**Backlog item:** R-089 (absorbs R-062 and R-063)
**Status:** pending review
**Date:** 2026-11-24

## Summary

The human decided on 2026-11-24 to finish the database structure before any research fills it. This run read every open Part B item, the R-066 coverage report (re-run today) and the R-056 design, and checked that each fact those items will collect has a home. It found 13 gaps, listed below as decisions D1-D13. D14-D16 are rules that stop later research runs from needing a schema change.

With the recommended options, the package goes from 59 to 67 resources:
- 1 new table, `MILESTONE`;
- 7 new lookups (technology, zone, exercise style, clearing algorithm, milestone type, date precision, date status);
- 6 new columns, 1 renamed column and 1 dropped column;
- 3 validator rules (X25-X27), a new `MIL-` ID prefix and one new view (`v_milestone`);
- codes added to 7 existing lookups. Three of them (instrument type, load shape, settlement type) have been empty since R-058.

Every domain code cites a primary source read today (SRC-0122..SRC-0128). The structural codes (milestone types, date precision and status, two relationship types) cite SRC-0129, this proposal, in the same way that R-001's structural codes cite SRC-0042 (D16).

**Draft only.** `CSV/`, `scripts/validate.py` and `scripts/build_sqlite.py` are unchanged, and nothing is committed. Applying this proposal is a separate item, R-090.

**Scratch test (build/scratch_r089):**
- `apply_r089_test.py` applies every draft and writes 108 CHANGE_LOG rows (CHG-003739..003846).
- The unchanged `scripts/validate.py --package build/scratch_r089/datapackage.json` gives **0 errors** and 29 warnings: the 26 known ones, plus 3 X7 warnings for publishers given as names (SRC-0123, SRC-0127, SRC-0129; see "Interaction with R-032").
- The draft validator `validate_r089.py` (with X25-X27) gives 0 errors and the same 29 warnings. On the real `CSV/` it gives 0 errors and 26 warnings, the same as today.
- `scripts/build_sqlite.py --csv-dir build/scratch_r089` builds 67 tables and 19 views. The draft `build_sqlite_r089.py` builds 67 tables and 20 views; `v_milestone` lists the 2 seed rows, and `v_mechanism` gains "Clearing Houses".
- `test_r089.py`: 20 of 20 pass (a 0-error baseline, 16 mutations each caught at the expected check and level, and 3 controls that must not fire).

## Decisions for the human

Each decision gives the options and a recommendation. The drafts implement the recommended option. If you reject one, R-090 leaves it out of `schema_r089.json` and the draft files.

| # | Gap (items that need it) | Options | Recommendation |
|---|---|---|---|
| **D1** | **Dated milestones** (R-062; R-045, R-046, R-047, R-054, R-065, R-006). R-059 kept 13 facts as cited notes. More are coming: CfD round windows and results, scheme closures, the LCM end in October 2026, the CPS removal in 2028. | (a) a `MILESTONE` table; (b) keep the facts as notes | **(a).** One row per event: `milestone_id` (`MIL-` + 6 digits), `mechanism_id`, optional `sub_market_id`, `milestone_type`, `milestone_date`, `date_precision` (day, month or year, so that "late 2027" is stored honestly as 2027 at year precision), `date_status` (actual, planned or proposed), a record `source_id`, notes and the record columns. 9 milestone types: launched, first_delivery, closed, final_investment_decision, first_contract_signed, application_window_opened, application_window_closed, auction_held, results_published. It deliberately does not duplicate `status`, `status_as_of` or `closed_to_new_entrants_from` (MECHANISM), or the delivery dates (SUB_MARKET). Seeded with the 2 day-precise facts already cited: the Sizewell C final investment decision of 22 July 2025 (MEC-0114, SRC-0085) and the first DPA contract, Net Zero Teesside, signed 10 December 2024 (MEC-0115, SRC-0088). The other notes (RO exits 2027-2037, WCfD "late 2027", CPS 2028) are left for R-047 and R-054, because their sources give only ranges or were not read. Validator X25 and view `v_milestone`. |
| **D2** | **Technology vocabulary** (R-063; R-065, R-045, R-067). | (a) `LK_TECHNOLOGY` and a `parameter_values.technology` column; (b) keep the free-text qualifier | **(a).** 15 codes, all CfD technology types from the AR7/AR7a Contract Allocation Framework, Schedule 3 (SRC-0122, PDF p.63). The 9 MEC-0031 rows move their technology out of `qualifier`. "solar" becomes `solar_pv`, the framework's type. "offshore wind, Scotland" becomes `offshore_wind` with qualifier "Scotland": the framework also has an "Offshore Wind Scotland" type, but the results page cites the region, so that code is not seeded. Capacity Market technology classes (R-067) are added as rows with their own source. The column stays optional: blank when a value is not specific to a technology. |
| **D3** | **Per-zone rates** (R-051 DUoS by licence area; R-052 TNUoS by generation and demand zone; the AR7 and RO England and Wales / Scotland splits) | (a) keep zones in `qualifier` text; (b) a `parameter_values.zone` column and `LK_ZONE` | **(b),** with `LK_ZONE` header only. The zone systems differ (TNUoS generation zones, TNUoS demand zones, the 14 DNO licence areas), so R-051 and R-052 add each zone with its source, naming the system in the code (`tnuos_gen_zone_01`, `dno_area_...`). Lets the lookup website filter rates by place. Tariff class and time band (red, amber, green) stay in `qualifier`. |
| **D4** | **DSO direction per sub-market** (R-068..R-073). Every DSO family is `both`, but FMR-SMD and NGED split DTU/GTD from DTD/GTU per sub-market. | (a) an optional `sub_market.direction`; (b) split each family by direction (new MECHANISM rows); (c) notes | **(a).** Blank means "as the family". Validator X26: it must equal the family's direction unless the family is `both` (error). Uses LK_DIRECTION as it is. |
| **D5** | **Two payment units** (R-015; R-074, R-075). SA+OU and VA+OU pay availability in GBP/MW/h and utilisation in GBP/MWh, as do Quick Reserve and others, but MARKET_INFO has a single `payment_unit`. | (a) rename it `availability_payment_unit` and add `utilisation_payment_unit`; (b) put payment units in PARAMETER_VALUES; (c) keep one column | **(a).** All 7 current values (MEC-0001..0006, 0009) are availability units on rows with `availability_payment = yes`, so the rename is lossless. No citation targets the column. Validator X27 warns if a unit is set without its payment flag. |
| **D6** | **Instrument lookups and the clearing house** (R-024, R-078, R-079) | Seed the three empty lookups now, or leave them to research | **Seed now.** `LK_INSTRUMENT_TYPE`: future (SRC-0125), option (SRC-0124), forward (SRC-0041 paras 2.13-2.17). `LK_LOAD_SHAPE`: baseload (23:00-22:59 every day, SRC-0010), peakload (07:00-19:00 Monday to Friday, SRC-0125). `LK_SETTLEMENT_TYPE`: physical (via ECVNs, SRC-0010), financial (no physical delivery, SRC-0041 para 2.13). LK_ORG_ROLE and LK_ORG_TYPE `clearing_house` (UK EMIR Article 2(1), SRC-0123). The view gains a Clearing Houses column. The per-contract values, ICE Clear Europe and European Commodity Clearing (ORGANISATIONS) and other load shapes (for example EEX "TB2") stay with the research items. |
| **D7** | **Option exercise style** (R-024: MEC-0035, MEC-0037) | (a) `instrument_info.exercise_style` with `LK_EXERCISE_STYLE`; (b) a note | **(a).** Codes `european` (SRC-0124: ICE UK base electricity options are European style) and `not_applicable` (futures and forwards). A note cannot be the only home of a sourced fact (MECHANISM notes rule). |
| **D8** | **UK ETS auctions and secondary market** (R-050) | (a) separate mechanisms: "UK ETS allowance auctions" in a new class `allowance_auction` (with MARKET_INFO) and the UKA futures as `exchange_derivative` (with INSTRUMENT_INFO), linked to MEC-0137; (b) SUB_MARKET rows on MEC-0137 (but `emissions_trading` has no MARKET_INFO, so the auction design would have no home); (c) give `emissions_trading` MARKET_INFO and keep one row (mixes a charge with a market) | **(a).** New class `allowance_auction` (has_market_info only), sourced to the Auctioning Regulations 2021 (SRC-0127: auctioneer, auction platform, auction clearing price, calendar). New relationship type `part_of` (auctions part_of MEC-0137). The futures use the existing `has_underlying` to MEC-0137. The auction reserve price, clearing prices and the cap go to PARAMETER_VALUES. R-050 creates the rows and sources them. |
| **D9** | **BSC imbalance cash-out** (R-054) | (a) its own mechanism in a new class `imbalance_settlement` (MARKET_INFO for the 30-minute period and single price, CHARGE_INFO for BSC Section T and the charged BSC parties); (b) a `system_charge` (CHARGE_INFO only: no home for period or pricing); (c) part of the Balancing Mechanism (MEC-0026), as a note | **(a).** Class sourced to Elexon's imbalance pricing page (SRC-0126). New relationship type `price_derived_from` (imbalance price takes its price from MEC-0026). It also fits a CfD reference price derived from day-ahead prices, and cash-settled futures on a spot index. R-054 creates the row. |
| **D10** | **Clearing algorithm** (R-026; MEC-0062..0065) | (a) add `market_info.clearing_algorithm` and `LK_CLEARING_ALGORITHM` now, empty; (b) as decided on 2026-11-23 (R-020 D9 amended): no column until a primary source confirms EUPHEMIA | **(a),** because structure now comes first. Seeded with `euphemia` (SRC-0054, the R-020 draft text). A code's definition says only what the algorithm is; whether a GB market uses it is a separate, cited MARKET_INFO value, so nothing is filled until R-026 finds a source. The EUPHEMIA notes on MEC-0064/0065 stay until then. **This reverses part of your earlier decision; please confirm.** |
| **D11** | **DSO instruction timing** (R-015 planned to note it on SUB_MARKET rows) | (a) no new column: for the standard variants the timing is a property of the variant (`LK_DSO_PRODUCT_VARIANT.utilisation_instruction_timing`, labelled by R-032) and `v_dso_variant` shows it; the 5 legacy and non-standard families depend on R-095; (b) a `technical.instruction_timing` column using R-032's `LK_UTILISATION_INSTRUCTION_TIMING` | **(a).** Copying a variant's fixed property into 25 rows would let them drift. R-015 should not write the timing into notes. Choose (b) only if you want the timing compared across NESO services too. That is a one-column change, and the drafts would then gain a validator check against the variant. |
| **D12** | **Drop `description.useful_references`** (R-040) | Drop it now, or wait for R-040 | **Drop now.** The two URLs are on MEC-0010..0013 only. The Quick Reserve page was read today, so it becomes SRC-0128, cited as `context` on MEC-0010 and MEC-0011. The page covers Slow Reserve only as a link, so it is not cited for MEC-0012/0013. The PDF (`/document/365006/download`) is password-protected and could not be read: it stays as a lead in R-040 and in the CHANGE_LOG old values. The 4 DESCRIPTION rows left with no value are dropped (`drop_record`), since a row exists only if it holds a value. |
| **D13** | **Capacity limits not in MW** (R-074, R-076, R-080: reactive power in MVAr, stability in MVA or MW.s) | (a) PARAMETER_VALUES rows with a size parameter and a unit such as `mvar` (no schema change); (b) `technical.min/max_capacity_mvar` columns | **(a).** Only 3 mechanisms (MEC-0021..0023, all planned) are affected. TECHNICAL keeps MW limits only, and the research run adds the unit and parameter codes with their sources (D14). |

Rules that keep research runs free of schema changes (please confirm):

| # | Rule | Recommendation |
|---|---|---|
| **D14** | **A new lookup code is data, not schema.** A research run may add a row to an existing lookup, with a definition in its own words and a source, without a structure item. A new table, column, key, validator rule or lookup table is schema. | **Yes.** Expected additions: units (`mvar`, `tco2e`), parameters (`auction_reserve_price`, `administrative_strike_price`, `derating_factor`), a `tender_round` sub-market type (NESO pathfinders, R-080), a market structure for obligation-based services (MFR, R-087/R-027), org types (environmental regulators, R-050), participant types (energy-intensive industries), CM technology classes (R-067), zones (R-051/R-052), and a relationship type such as `relief_from` for EII exemptions (R-052/R-053) once a source is read. |
| **D15** | **Out of scope for now:** (a) high-frequency market results (daily EAC clearing prices, half-hourly imbalance prices, BM volumes), which are not stored: the dataset is linked as a SOURCES row (`doc_type` dataset) and only administered values and per-round or per-year results go to PARAMETER_VALUES; (b) DSO locations (constraint management zones), which are not modelled. | **Confirm both.** If you want zones for the lookup website later, R-091 designs them. |
| **D16** | **Structural codes cite an internal design source**, SRC-0129 (this proposal), as R-001's codes cite SRC-0042. Domain codes always cite a primary source. | **Yes.** |

## Walk of Part B: where each item's facts go

"No schema change" means that every fact has an existing home, or one added above.

| Item | Facts it will collect | Home | Change needed |
|---|---|---|---|
| R-004 | Summaries | `description.summary_paragraph` | none |
| R-006 | Status, date checked; LCM replaced by DFS from 7 Oct 2026 | `mechanism.status`, `status_as_of`; `replaces` relationship with `valid_from`; a `closed` milestone | D1 |
| R-015 | DSO payment flags and units, response time, minimum utilisation time, instruction timing | market_info payment flags and **two units**; technical times; timing from the variant | D5, D11 |
| R-087, R-027 | MFR as an obligation with monthly holding payments; EFA-block trading period; gate closure; `co_optimised_with` | market_info (market structure code: data); relationships | D14 |
| R-074..R-077 | Citations; missing TECHNICAL and MARKET_INFO rows; supplier eligibility | existing tables; MVAr limits in PARAMETER_VALUES | D13 |
| R-080 | NESO windows, contract lengths, price caps, fees | SUB_MARKET (a `tender_round` code if needed), PARAMETER_VALUES | D14 |
| R-068..R-073 | Direction per sub-market, statuses, lengths, lead times, delivery dates, bands, platform roles, new 2026/27 products | `sub_market.direction` and existing columns; roles with `sub_market_id` | D4 |
| R-085 | Counterparty and delivery-body roles; first rates | MECHANISM_ORG_ROLE; PARAMETER_VALUES | none |
| R-067 | CM auction results per delivery year, by technology class; multi-year thresholds | PARAMETER_VALUES on SUB-000001/2 with `technology`; auction dates as `auction_held` milestones | D1, D2 |
| R-065, R-045 | CfD rounds AR1..AR8, strike prices by technology and base year, capacity, pots, window and results dates | SUB_MARKET `allocation_round`; PARAMETER_VALUES with `technology`, `price_base_year`; pots in `qualifier`; MILESTONE | D1, D2 |
| R-024, R-078, R-079 | Instrument type, load shape, contract code and size, tick, currency, settlement type, last trading rule, exercise style; tenors; clearing house | INSTRUMENT_INFO; SUB_MARKET `contract_tenor`; `clearing_house` role | D6, D7 |
| R-052, R-051 | TNUoS, DUoS, BSC, FiT and CfD levy rates by zone, class, band and quarter; connection charging as a new mechanism; charged parties | PARAMETER_VALUES with `zone`; CHARGE_INFO; ELIGIBILITY | D3 |
| R-050 | ETS auctions, secondary market, regulators, cap, free allocation, surrender date, prices | new mechanisms (D8); roles; PARAMETER_VALUES; the annual surrender deadline (a recurring rule, not a dated event) in a cited `charge_info.notes` | D8, D14 |
| R-054 | CPS removal; imbalance cash-out | MILESTONE (`closed`, planned); new class | D1, D9 |
| R-046, R-047 | Closed schemes (FIDeR, CM transitional arrangements, SBR/DSBR, offshore hybrid pilot); FID, indexation, thresholds | MECHANISM `closed` plus a `closed` milestone; SCHEME_INFO; PARAMETER_VALUES | D1 |
| R-053 | Other levies and taxes (EGL, VAT, WHD, SoLR, CCAs, EII relief) | `policy_levy` and `tax` classes, CHARGE_INFO, ELIGIBILITY, PARAMETER_VALUES; relief links as a relationship code | D14 |
| R-026 | Clearing algorithm, objective, pricing | `market_info.clearing_algorithm` | D10 |
| R-040 | URLs cited only in notes; `useful_references` | SOURCES and CITATIONS; column dropped | D12 |
| R-014, R-041, R-042, R-060, R-061 | Catalogue access; relationship confidence (CITATIONS on `mechanism_relationship` records); ORGANISATIONS notes; OBP platform (LK_PLATFORM row); time zones | existing | none |
| R-019 | Licence, README, CITATION.cff, releases | the datapackage `licenses` property (descriptor, not a table) | none |

## Changes

All rows are drafted in `research/drafts/R-089/` (UTF-8 with BOM, CRLF). New rows are `proposed`.

**Schema (datapackage.json; machine-readable in `schema_r089.json`)**

| Table | Before | After | Decision |
|---|---|---|---|
| (new) `milestone` / MILESTONE.csv | - | milestone_id (MIL-), mechanism_id, sub_market_id, milestone_type, milestone_date, date_precision, date_status, source_id, notes, record columns; 6 foreign keys plus record_status | D1 |
| parameter_values | ..., qualifier, value, ... | ..., qualifier, **technology** (FK lk_technology), **zone** (FK lk_zone), value, ... | D2, D3 |
| sub_market | ..., name, external_code, ... | ..., name, **direction** (FK lk_direction), external_code, ... | D4 |
| market_info | ..., market_objective, co_optimised, ..., utilisation_payment, payment_unit, notes | ..., market_objective, **clearing_algorithm**, co_optimised, ..., utilisation_payment, **availability_payment_unit** (renamed), **utilisation_payment_unit**, notes | D5, D10 |
| instrument_info | ..., instrument_type, load_shape, ... | ..., instrument_type, **exercise_style**, load_shape, ... | D7 |
| description | summary_paragraph, useful_references | summary_paragraph | D12 |
| 7 new lookups | - | LK_TECHNOLOGY (15), LK_ZONE (0, header only), LK_EXERCISE_STYLE (2), LK_CLEARING_ALGORITHM (1), LK_MILESTONE_TYPE (9), LK_DATE_PRECISION (3), LK_DATE_STATUS (3) | D1, D2, D3, D7, D10 |

**Rows**

| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| LK_INSTRUMENT_TYPE | future, option, forward | (row) | - (empty) | new | SRC-0125, SRC-0124, SRC-0041 |
| LK_LOAD_SHAPE | baseload, peakload | (row) | - (empty) | new | SRC-0010, SRC-0125 |
| LK_SETTLEMENT_TYPE | physical, financial | (row) | - (empty) | new | SRC-0010, SRC-0041 |
| LK_ORG_ROLE, LK_ORG_TYPE | clearing_house | (row) | - | new | SRC-0123 |
| LK_MECHANISM_CLASS | imbalance_settlement (market_info and charge_info), allowance_auction (market_info) | (row) | - | new | SRC-0126, SRC-0127 |
| LK_RELATIONSHIP_TYPE | part_of, price_derived_from | (row) | - | new | SRC-0129 |
| SOURCES | SRC-0122..SRC-0129 | (row) | - | new (8; reuse terms recorded; ICE and Elexon terms not checked) | each URL |
| MILESTONE | MIL-000001 | (row) | sentence in MEC-0114 notes | final_investment_decision 2025-07-22, day, actual | SRC-0085 |
| MILESTONE | MIL-000002 | (row) | sentence in MEC-0115 notes | first_contract_signed 2024-12-10, day, actual | SRC-0088 |
| PARAMETER_VALUES | PAR-000017..000025 | technology / qualifier | e.g. "offshore wind, Scotland" | offshore_wind / "Scotland" (9 rows; `PARAMETER_VALUES_technology_edits.csv`) | row sources (SRC-0063, SRC-0064) |
| MARKET_INFO | all | payment_unit | 7 values | same values under `availability_payment_unit` | (rename) |
| DESCRIPTION | MEC-0010..0013 | useful_references, (record) | 2 URLs | column dropped; the 4 rows with no other value dropped | (D12) |
| CITATIONS | CIT-000732, CIT-000733 | (row) | - | `mechanism` MEC-0010 / MEC-0011, `*`, SRC-0128, context | https://www.neso.energy/industry-information/balancing-services/reserve-services/quick-reserve |

The MEC-0114 and MEC-0115 notes keep their sentences until R-090 decides whether to trim them. The duplication is harmless, but notes should not be the only home of a fact.

**Validator (`validate_r089.patch`; runnable copy `validate_r089.py`)**
- X25 milestone: the mechanism is not deprecated; `sub_market_id` belongs to it; a month- or year-precision date falls on the first day of its period (error); an actual date in the future, or a planned or proposed date that has passed, is a warning.
- X26 sub-market direction (error).
- X27 payment unit without its payment flag (warning).
- X10 recognises `MIL-` IDs; the next free ID now includes `MIL-`.

**Build (`build_sqlite_r089.patch`; runnable copy `build_sqlite_r089.py`)**
- New view `v_milestone`.
- `milestone` added to `vh_record_mechanism`, so citations of milestones show their mechanism.
- "Clearing Houses" column in `v_mechanism`, `v_mechanism_all` and the role helper.
- The new columns appear in the existing views automatically.

**Files in `research/drafts/R-089/`**
- `build_r089.py` regenerates the draft CSVs and `schema_r089.json`.
- `lookups/`: 10 lookups and 4 `_additions` files.
- Draft rows: `SOURCES.csv`, `CITATIONS.csv`, `MILESTONE.csv`, `PARAMETER_VALUES_technology_edits.csv`.
- `apply_r089_test.py` applies the drafts to a scratch copy and writes the CHANGE_LOG rows; R-090 reuses it against `CSV/` with a backup.
- `make_patches.py` writes the two patches and the runnable copies.
- `test_r089.py` runs the mutation tests.

## Interaction with R-032 (drafted in parallel)

- R-032 makes SOURCES `publisher` a strict foreign key. Whichever item is applied second must set the publisher of SRC-0123 and SRC-0127 to R-032's ORG-0042 (The National Archives), and leave SRC-0129 (internal) blank.
- R-032's `LK_DOC_TYPE` and `LK_SOURCE_TYPE` already hold the codes used here (rulebook, statute, contract_spec, webpage, other; primary, internal).
- The ID ranges do not overlap: R-032 uses SRC-0140+, CIT-000800+ and ORG-0041..0045.
- If D11 changes to option (b), the column uses R-032's `LK_UTILISATION_INSTRUCTION_TIMING`.

## Confidence and caveats

- **Sources.** The lookup definitions are in my own words, and each is supported by the cited page at high confidence, except as noted below.
  - The `forward` definition rests on Ofgem's description of forward contracts and OTC trading (SRC-0041 paras 2.13-2.17), which does not define the term formally: medium.
  - `allowance_auction` rests on the Auctioning Regulations' table of contents only, because regulation 4 returned HTTP 502: medium.
  - `imbalance_settlement` rests on Elexon's summary page; BSC Section T and the Imbalance Pricing Guide v17.0 only showed their contents lists.
  - The CfD technology thresholds (above 5 MW and so on) belong to the CfD. Other schemes that use the same codes should say any size limit in `qualifier`.
- **AR7 offshore wind Scotland.** The framework has a separate "Offshore Wind Scotland" technology type. The two AR7 strike prices are mapped to `offshore_wind` plus a region in `qualifier`. If R-065 or R-045 finds results published by that technology type, add the code (D14) and re-map PAR-000018.
- **X25 depends on today's date** for its two warnings, so a planned milestone becomes a warning once its date passes. This is intended: it prompts a re-check.
- **The coverage report** does not yet profile MILESTONE. It also counts the new optional columns (`technology`, `zone`, `sub_market.direction`, `clearing_algorithm`, `exercise_style`, `utilisation_payment_unit`) as research gaps. R-090 should add them to `OPTIONAL` in `scripts/coverage_report.py` and add a milestone profile.
- **Instructions to update** when R-090 applies this: the "How to fill the database" note in the backlog (dated milestones go to MILESTONE, not notes; technology and zone columns; lookup codes are data, D14), and the researcher agent's Data section.
- **Not checked:** the reuse terms of ICE (SRC-0124, SRC-0125) and Elexon (SRC-0126) (R-019).

## Next free IDs after this draft
MIL-000003, SRC-0130 (R-089 range to SRC-0139), CIT-000734 (R-089 range to CIT-000799). No MEC-, SUB- or ORG- IDs were used.

## Sources consulted (2026-11-24)
- [AR7/AR7a Contract Allocation Framework (DESNZ, July 2025)](https://assets.publishing.service.gov.uk/media/6880ff3f9fab8e2e86160f7a/ar7-contract-allocation-framework.pdf)
- [UK EMIR Article 2 (legislation.gov.uk)](https://www.legislation.gov.uk/eur/2012/648/article/2)
- [ICE UK Base Electricity Options](https://www.ice.com/products/83049946/UK-Base-Electricity-Options)
- [ICE UK Peak Electricity Future (Gregorian)](https://www.ice.com/products/20799523/UK-Peak-Electricity-Future-Gregorian)
- [ICE UK Base Electricity Future (Gregorian)](https://www.ice.com/products/20788778/UK-Base-Electricity-Future-Gregorian) (SRC-0010, re-read)
- [Elexon Imbalance Pricing](https://elexon.co.uk/settlement/imbalance-pricing)
- [BSC Section T contents](https://bscdocs.elexon.co.uk/bsc/bsc-section-t-settlement-and-trading-charges) and [Imbalance Pricing Guide contents](https://bscdocs.elexon.co.uk/guidance-notes/imbalance-pricing-guidance) (contents only; not cited)
- [UK ETS Auctioning Regulations 2021, contents](https://www.legislation.gov.uk/uksi/2021/484/contents)
- [CfD (Definition of Eligible Generator) Regulations 2014, Schedule](https://www.legislation.gov.uk/uksi/2014/2010/schedule) (read; it does not split wind into onshore and offshore, so it is not used)
- [NESO Quick Reserve page](https://www.neso.energy/industry-information/balancing-services/reserve-services/quick-reserve)
- [Ofgem Call for Input: Power Market Liquidity](https://www.ofgem.gov.uk/sites/default/files/2023-12/Call%20for%20Input%20-%20Power%20Market%20Liquidity.pdf) (SRC-0041, re-read p.11)
- [ICE Clear Europe](https://www.ice.com/clear-europe) (read; it does not describe the CCP function, so UK EMIR is used instead)

## Applied

The human approved all recommendations (D1-D16) on 2026-11-24. Applied the same day by R-090 with `scripts/apply_r090.py` (backup `research/backups/2026-11-24-pre-r090/`), which runs `research/drafts/R-089/apply_r089_test.py` on a scratch copy of `CSV/` (after R-032), sets the publisher of SRC-0123 and SRC-0127 to ORG-0042 and leaves SRC-0129 blank. `validate_r089.patch` and `build_sqlite_r089.patch` applied to `scripts/`; the mutation tests are `scripts/test_validate_r089.py` (20 of 20 pass). 73 resources; CHANGE_LOG +111 (CHG-003814..003924). Validator 0 errors, 8 warnings; SQLite builds 73 tables and 20 views. A check against the backup confirmed no value was lost: the only edits are the 9 technology moves and the dropped `useful_references` column (4 empty DESCRIPTION rows dropped, their values in CHANGE_LOG).
