# Review queue

Decisions the main session took **without the human**, from 2026-12-15 (autonomous build mode). Each entry is applied in `CSV/` and can be reversed from the named backup. Review at the end of the build.

Format: one bullet per decision, naming every affected market ID (MEC-xxxx; ranges as MEC-0001..0005 or MEC-0001/0002) so the website can show it on those pages. Rows the decision touched stay `record_status = proposed` until reviewed.

Legend: **[judgement]** a call between reasonable options; **[gap]** the source is silent or unclear, so a value stays unknown/blank or a status may be out of date; **[structure]** a schema or lookup change.

---

## R-076 · NESO constraint, voltage, stability, restoration, BM, trading and DFS rows (MEC-0019..0028)
Applied 2026-12-15, tag `r076`, backup `research/backups/2026-12-15-pre-r076/`. Q1 (LCM stays `live`) was decided by the human.

- **Q2 [judgement]** Directions filled: MEC-0019 LCM and MEC-0020 DfC `down`; MEC-0026 BM, MEC-0027 NESO trading and MEC-0028 DFS `both`. All cited at high confidence. NESO's DFS "Upwards/Downwards Flexibility" is named by demand change, the reverse of our up/down; noted on the citation.
- **Q3 [judgement]** Renamed MEC-0020 to Demand for Constraints (DfC), MEC-0024 to Restoration Services (acronym blank), MEC-0026 to Balancing Mechanism (BM). These are the names NESO uses on its pages.
- **Q4 [judgement]** MEC-0019 LCM utilisation price unit `gbp_per_mwh`, from the payment formula; the same document also says "GBP/MW/h" loosely.
- **Q5 [judgement]** MEC-0022 Y-1 stability summary refreshed for Round 3 award and Round 4 EOI (CIT-002215). Re-read under R-135.
- **Q6 [judgement]** MEC-0025 (Distributed ReStart, a finished innovation project) kept as `so_ancillary_service`, `closed`. Open point: do you want a `project` class in LK_MECHANISM_CLASS?
- **Q7 [judgement]** Duplicate milestone MIL-000026 deprecated; MIL-000017 keeps the event (MEC-0025).
- **Q8 [gap]** MEC-0028 DFS `category` stays `energy` although NESO says DFS also buys constraint actions from 7 October 2026; no source yet documents the live constraint product. Re-check under R-132.
- **Q9a [structure]** MEC-0024/0027/0028 New lookup codes: LK_UNIT `gbp_per_settlement_period`, LK_AGGREGATION_LEVEL `dfs_zone`, LK_PARAMETER `max_interconnector_reversal_total` and `max_interconnector_reversal_per_link` (PAR-000100/101: 1,500 MW total and 300 MW per link, valid to 2026-12-31 as NESO's stated intention).
- **Q9b [structure, deferred]** MEC-0026 Relative gate closure ("one hour before each Settlement Period") has no column; kept in the BM note until R-131 adds `gate_closure_lead_minutes`.
- **Q10 [judgement]** MEC-0028 DFS eligibility: BM units `no`, with the "except a Supplier Base BM Unit" condition in the text; suppliers `yes`.

## R-068 · NGED flexibility services (MEC-0067..0072)
Applied 2026-12-15, tag `r068`, backup `research/backups/2026-12-15-pre-r068/`. Main drafts only; none of the optional folders.

- **Q1 [judgement]** MEC-0067..0072 Drafts accepted as a whole: 107 citations, 2 new DTU/GTD sub-markets, 15 parameter values, 6 eligibility rows, 6 milestones, 2 relationships.
- **Q2 [judgement]** MEC-0070 OU_15 direction kept `both` (the 2026 statement adds a demand-turn-up use to the 2025 deck's DTD/GTU listing). Alternative was `up`.
- **Q3 [gap]** MEC-0067/0069/0071 Legacy Dynamic and Secure stay `live` (existing contracts); Restore stays `live` with `status_as_of` blank because no source shows a contract. Settle under R-141.
- **Q4 [judgement]** MEC-0067/0069/0071 Planned `closed` milestones for 2029 ("non-standard legacy products will cease in 2029"), medium confidence: the report does not name the products.
- **Q5 [judgement]** MEC-0072 SU week-ahead sub-market set `closed` (day-ahead launched March 2026); FlexUp kept as a note on SUB-000151, not a row.
- **Q6 [gap]** MEC-0072 SU `dispatcher` and `dispatch_method` left blank: an accepted trade is utilised by default without instruction, which no code fits.
- **Q7 [structure]** MEC-0068/0070/0072 New lookup codes `fixed_price` (pricing rule), `multiplier` (unit), `utilisation_grace_factor` and `performance_multiplier` (parameters), cited to SRC-0011; definitions may be refined after FMR-VSM is read (R-143).
- **Q8 [judgement, structure]** MEC-0068/0070 OU_15 "attached to the main product in each zone" stored as `coupled_with`, a loose fit (its definition is about cross-border or cross-platform clearing). Consider a `procured_with` relationship type.
- **Q9 [judgement]** MEC-0068/0070/0072 "No contractual minimum capacity" stored as `min_capacity_mw` 0 with a note.
- **Q10 [structure, deferred]** MEC-0072 SU's four non-contiguous 4-hour delivery windows are in the MARKET_INFO note; a `delivery_window` table is proposed (R-140).
- **Q11 [gap]** MEC-0067..0072 DSO sub-market contract lengths left blank; no per-sub-market source.

## R-077 · Power exchange auctions and continuous trading (MEC-0057..0066)
Applied 2026-12-15, tag `r077`, backup `research/backups/2026-12-15-pre-r077/`. Main drafts plus `optional/TECHNICAL_edits.csv`.

- **Q1 [judgement]** MEC-0062..0065 Time zone GMT changed to Europe/London where the source says GMT/BST or UK time; MEC-0059/0060 keep GMT because EPEX says only GMT (R-061).
- **Q2 [judgement]** MEC-0060 gate closure corrected 09:20 to 15:30 and acronym "GB DAA 1 (30')" to "GB DAA 2 (30')". Re-check against EPEX's live page (R-137).
- **Q3 [judgement]** MEC-0062..0065 Delivery windows corrected to UK time from Nord Pool's specification (23:00 to 23:00; IDA2 11:00 to 23:00), replacing CET-based text.
- **Q4 [judgement]** MEC-0057..0066 `pre_fault`/`post_fault` blanked on all ten exchange rows: no source, and the fields do not describe exchange trading.
- **Q5 [gap]** MEC-0062 `price_cap` kept at GBP 4000 (April 2023 specification) with a contradicts citation to the May 2024 rulebook ("currently 3000"). Resolve under R-139.
- **Q6 [structure]** MEC-0057..0061 New LK_PARAMETER codes `max_blocks_per_portfolio`, `max_exclusive_groups_per_portfolio`, `max_blocks_per_exclusive_group`, `price_floor`.
- **Q7 [judgement]** MEC-0064/0065 New organisation SEMOpx (ORG-0045) with a second `operator` role for the SEM side; Nord Pool stays the GB-side operator.
- **Q8 [judgement]** MEC-0066 `max_trading_period_minutes` 1440 (the day base product), convention stated in the note; revisit under R-139.
- **Q9 [gap]** MEC-0057..0061 EPEX values still without a citation (market structure, auction type, pricing rule, direction; all of MEC-0061) left as stored until the EPEX brochure is read from a local copy (R-137).
- **[gap]** MEC-0063/0066 Nord Pool GB status rests on 2024/2025 rulebooks only: cited `low`, `status_as_of` blank (R-099).

## R-131 · Rolling gate closure column
Applied 2026-12-15 by `scripts/apply_r131.py`, backup `research/backups/2026-12-15-pre-r131/`.

- **[structure]** MEC-0026/0061/0066 New MARKET_INFO column `gate_closure_lead_minutes` (minutes before each delivery period; not combined with a clock-time gate closure, validator X29). Values: BM 60, EPEX continuous 15 (medium), Nord Pool continuous 15 (half-hour product; longer products in the note).

## R-065 · CfD allocation rounds AR1 to AR6 (MEC-0031)
Applied 2026-12-15, tag `r065`, backup `research/backups/2026-12-15-pre-r065/`. Main drafts plus the optional AR1/AR2 and administrative strike price rows (renumbered PAR-000500..000551, CIT-004200..004297), the new lookup code and the indexation edit. Delivery-body roles held back. Spot-checked AR4 offshore 37.35, AR5 onshore 52.29 and AR6 offshore 58.87 GBP/MWh (2012 prices) against the published results.

- **Q1 [judgement]** MEC-0031 AR1 and AR2 strike prices and capacities, and administrative strike prices, applied from the optional folder.
- **Q2 [structure]** MEC-0031 New LK_PARAMETER code `administrative_strike_price` (ceiling price per technology per round), 29 rows for AR2 to AR6; AR1's ceilings left to R-144.
- **Q3 [judgement]** MEC-0031 AR1 capacity totals per technology are sums of the project rows (AR1 results list projects only), medium confidence, each row says how it was built.
- **Q4 [gap]** MEC-0031 Publisher of the AR1 to AR4 sources is set to DESNZ (ORG-0007), although DECC and BEIS published them; those departments are not yet in ORGANISATIONS. Fix under R-145.
- **Q5 [gap]** MEC-0031 National Grid ESO delivery-body roles for AR3 to AR6 not applied (no source dates the role; former-name warnings). Under R-145.
- **Q6 [judgement]** MEC-0031 `closed` milestones kept for the AR2 and AR3 round ends (MIL-000157/158), dates sourced.
- **Q7 [judgement]** MEC-0031 SCHEME_INFO `indexation` set to `cpi` (medium); allocation method and price basis stay blank (R-146).
- **Q8 [judgement]** MEC-0031 notes updated to list the rounds held.
- **[gap]** MEC-0031 AR1 has no round-closed milestone (date not found); AR1 round notice of 29 August 2014 not found on GOV.UK, the date is cited from the budget notice.

## R-070 · SP Energy Networks flexibility services (MEC-0089..0092)
Applied 2026-12-15, tag `r070`, backup `research/backups/2026-12-15-pre-r070/`. Main drafts only. SPEN's website returns 403; the April 2026 statement was read from the Ofgem ZIP.

- **Q1 [judgement]** MEC-0089..0092 Drafts accepted: 58 citations, market and technical fields on all three families, 3 target capacities, 6 eligibility rows, 1 milestone.
- **Q2 [gap]** MEC-0089 OU alone is not listed in the 2026/27 statement; status left `live` with no `status_as_of` (R-153).
- **Q3 [gap]** MEC-0091 The B6 boundary day-ahead Demand Turn Up product has no row yet; a new family row is proposed (R-152).
- **Q4 [judgement]** MEC-0089/0091/0092 `min_capacity_mw` 0 (no contractual minimum) and operator-instruction dispatch (medium confidence).
- **Q5 [gap]** MEC-0091 Contract-length bands on SUB-000042..044 and SUB-000046 come from older tender names the statement does not support; values kept with notes and low-confidence citations.
- **Q6 [judgement]** MEC-0089/0091 2026/27 target capacities (149 MW, 223 MW, 100 MW) stored as `forecast`, as for NGED.
- **Q7 [judgement]** MEC-0089 `pay_as_bid` from a general pricing sentence, medium confidence.
- **Q8 [judgement]** MEC-0091 Month-ahead launch milestone (June 2024) recorded on SU only.

## R-069 · Northern Powergrid flexibility services (MEC-0075..0082)
Applied 2026-12-15, tag `r069`, backup `research/backups/2026-12-15-pre-r069/`. Main drafts only.

- **Q1 [judgement]** MEC-0075..0082 Drafts accepted: 136 citations, 12 eligibility rows, 15 parameter values, 2 milestones, 2 relationships, 43 sub-market edits.
- **Q2 [judgement]** MEC-0075/0077/0078/0080 Family `direction` changed from `both` to `up`: every NPg source shows demand turn down / generation turn up only, and `both` was never sourced.
- **Q3 [judgement]** MEC-0075/0077 SUB-000032 (Sub-market 2, LV SU month ahead) moved from MEC-0077 to MEC-0075 and renamed; `legacy_mechanism_id` cleared (lineage in notes and change log).
- **Q4 [gap]** MEC-0075/0077 Legacy catalogue-name sub-markets SUB-000029/030/031/036/040/041 kept `live` with overlap notes; NPg's 2026/27 statement lists only 8 sub-markets. Settle with the Elexon catalogue (R-014).
- **Q5 [gap]** MEC-0080 FlexAdvance left `live` with no `status_as_of`: no source shows the derogation approved or a tender held (R-149).
- **Q6 [judgement]** MEC-0080 `min_capacity_mw` 0.01 from the 10 kW minimum bid.
- **Q7 [structure]** MEC-0075/0080 New LK_PARAMETER codes `upfront_payment_share`, `fixed_availability_price`, `anticipated_dispatch_rate`.
- **Q8 [judgement]** MEC-0075 "Probability Based Spend" (GBP 10,223.98, June 2026 outage tender) stored as `budget`, medium confidence.
- **Q9 [gap]** MEC-0075/0080 Planned milestones whose dates have passed (April 2026 outage tender, July 2026 FlexAdvance tender; MIL-000160/161) kept; the validator warns until R-149 confirms them.
- **Q10 [judgement, structure]** MEC-0077/0080 Parallel SAOU_WA and FlexAdvance competitions stored as `coupled_with` (loose fit, as R-068 Q8).
- **Q11 [structure, deferred]** MEC-0075..0082 Service windows per zone not stored; need the `delivery_window` table (R-140).

## R-140 · Delivery window table
Applied 2026-12-15 by `scripts/apply_r140.py`, backup `research/backups/2026-12-15-pre-r140/`.

- **[structure]** MEC-0012/0068/0072/0082 New table DELIVERY_WINDOW (validator X30), back-filled with 12 windows already cited in notes: NGED SU four windows, NGED OU_15 three windows, NPg June 2026 outage tender two weekday windows, Positive SR three linked blocks (from 24 February 2026). EFA block times not back-filled (times not quoted in stored citations).

## R-067 · Capacity Market auction history (MEC-0029)
Applied 2026-12-15, tag `r067`, backup `research/backups/2026-12-15-pre-r067/`. Approved drafts plus the two Transitional Arrangements milestones, renumbered MIL-000260/261 and CIT-005623/5624. All 22 clearing prices agree with Ofgem's 2025/26 history tables (checked by the agent).

- **Q1 [judgement]** MEC-0029 The two TA auction milestones applied with renumbered IDs.
- **Q2 [judgement]** MEC-0029 New closed sub-markets for the one-off T-3 (SUB-000350), Early Auction (SUB-000351) and Transitional Arrangements (SUB-000352), rather than qualifiers on T-1/T-4.
- **Q3 [gap]** MEC-0029 The February 2022 auctions' volumes are Ofgem's rounded figures (42.4 GW, 4.996 GW), medium confidence; exact MW under R-156.
- **Q4 [judgement]** MEC-0029 Auction milestone date = the day the clearing round closed (as MIL-000040/41); opening day in the note. Ofgem's table 1 date for the first T-4 (2 Jan 2015) is the report date; 18 Dec 2014 used.
- **Q5 [gap]** MEC-0029 Pre-2023 Auction Monitor reports (DECC/BEIS) stored with publisher DESNZ (ORG-0007); repoint under R-145.
- **Q6 [judgement]** MEC-0029 The three one-off sub-markets set `closed` (medium confidence, Ofgem history tables).

## R-071 · SP Energy Networks North West (formerly Electricity North West) flexibility services (MEC-0094..0103)
Applied 2026-12-15, tag `r071`, backup `research/backups/2026-12-15-pre-r071/`. Main drafts plus `optional/blank_long_term_bands`.

- **Q1 [judgement]** MEC-0094..0103 Drafts accepted: 3 new sources (May 2026 procurement report, 2026 monthly tender technical specification, process note), 281 citations, 18 eligibility rows, 47 parameter values, 4 milestones, 68 edits.
- **Q2 [judgement, structure]** MEC-0094..0103 Six families kept, split by declared response time (2 or 15 minutes) although SP ENW runs one OU and one VAOU tender; shared volumes sit on the 15-minute family with a qualifier. A parent-product grouping is proposed (R-160, opus).
- **Q3 [judgement]** MEC-0094..0103 Direction changed from `both` to `up` on the six families (statement describes only demand reduction or export increase; `both` was unsourced).
- **Q4 [gap]** MEC-0094..0103 Long-term sub-market contract-length bands blanked: the stored `month_to_year` conflicts with 2025 contracts running October 2025 to March 2028.
- **Q5 [gap]** MEC-0094..0103 Summer 2026 round milestones (15 June open, 21 October awards) not added: dates passed and unconfirmed.
- **Q6 [judgement]** MEC-0094..0103 Long-term `procurement_frequency` `seasonal`, medium confidence.
- **Q7 [structure]** MEC-0094..0103 New LK_PARAMETER codes `availability_grace_factor`, `energy_dispatched`.
- **Q8 [judgement]** MEC-0094..0103 Peak Reduction minimum capacity 0.005 MW (the lower of two thresholds), medium confidence.
- **Q9 [judgement]** MEC-0094..0103 Peak Reduction and SU dispatch `self`/`self_dispatch` (SP ENW says the provider self-dispatches).
- **Q10 [judgement]** MEC-0094..0103 Grace factors and multipliers from the 2026 monthly tender specification stored without validity dates.
- **Q11 [judgement]** MEC-0094..0103 Peak Reduction requirement 608.47 MW kept with qualifier "not additive"; its tendered volumes not stored (they duplicate SU and VAOU).
- **Q12 [judgement]** MEC-0094..0103 `aggregation_level` not filled (optional new code `constraint_management_zone` not applied).

## R-072 · SSEN Distribution flexibility services (MEC-0104..0109, new MEC-0140..0144)
Applied 2026-12-15, tag `r072`, backup `research/backups/2026-12-15-pre-r072/`. Main drafts plus `optional/legacy_dynamic_restore` and `optional/emergency_flex` (merged with `scripts/merge_options.py`).

- **Q1 [judgement]** MEC-0104..0109 Drafts accepted: 3 new sources, 184+ citations, 15 eligibility rows, 26 parameter values, 1 milestone, 3 roles.
- **Q2 [gap]** MEC-0104 OU-2 kept `live` with no `status_as_of`: listed in the statement, but SSEN says it is not procuring post-fault services and the September 2025 tender contracted 0 MW (stored). Revisit after R-165.
- **Q3 [gap]** MEC-0104..0109 Family direction left `both`: no source gives one (only a scheduling example suggests `up`).
- **Q4 [judgement]** MEC-0107 Day-ahead SU sub-market left `live` although the statement calls it a pilot (regular rounds planned for 2026/27).
- **Q5 [judgement, structure]** MEC-0140/0141 New rows: LMA Interim Payment (non-standard) and Secure (the statement's "Legacy-Secure"). Validator X4 forces a nearest standard product on the LMA variant, so `su` is recorded as a weak, inferred match (said in the definition). Consider relaxing X4.
- **Q6 [judgement]** MEC-0142/0143/0144 New rows for legacy Dynamic and Restore (same 2025/26 evidence as Secure) and SSEN's opt-in Emergency Flex service (new variant code `ssen_emergency_flex`).
- **Q7 [structure]** MEC-0140 New codes LK_UNIT `gbp_per_household` and LK_DSO_PRODUCT_VARIANT `ssen_lma_interim_payment`; GBP 120 per household stored as `rate` (medium: unclear whether all three bids were accepted at that price).
- **Q8 [gap]** MEC-0104..0109 `pricing_rule`, `min_capacity_mw` and contract-length bands left blank (R-165).
- **Q9 [judgement]** MEC-0107 SU contracted MW mapped to the season-ahead and day-ahead sub-markets, medium confidence.
- **Q10 [judgement]** MEC-0104..0109 Settlement parameters dated `as_of_date` 2026-07-01 from the service terms' file name (the PDF has no issue date).
- **[gap]** MEC-0105 SAOU: the text puts it in long-term rounds, Figure 6 only in monthly short-term rounds; recorded in notes, no value changed.

## R-073 · UK Power Networks flexibility services (MEC-0110..0111)
Applied 2026-12-16, tag `r073`, backup `research/backups/2026-12-16-pre-r073/`. Main drafts only.

- **Q1 [judgement]** MEC-0110/0111 Drafts accepted: 2 new sources, 106 citations, 18 sub-market edits, 13 market and 10 technical edits, 6 eligibility rows, 5 parameter values, 2 milestones, 1 relationship.
- **Q2 [gap]** MEC-0111 Day-ahead gate closure 12:00 D-1 and `pay_as_bid` from the May 2025 guidance and 2024 webinar; the 2026 statement confirms only other times. Medium confidence; recheck under R-169.
- **Q3 [structure]** MEC-0111 Family `pricing_rule` `pay_as_bid` (day ahead) although long-term LV tenders use a fixed price (~GBP 70/kW/year, new LK_PARAMETER code `fixed_price`); a sub-market-level pricing rule would need a structure change.
- **Q4 [structure]** MEC-0110/0111 New codes `minimise_procurement_cost` (market objective) and `fixed_price` (parameter).
- **Q5 [judgement]** MEC-0110 Family direction stays `both` (guidance allows generation-constrained zones); sub-markets SAOU and LTSU `up`, day-ahead SU `both`.
- **Q6 [judgement]** MEC-0111 Day-ahead SU band `le_day`, max P1D, medium confidence; long-term contract lengths blank ("multi-year" only).
- **Q7 [gap]** MEC-0110/0111 TR14/TR15 planned round milestones not added (dates passed, unconfirmed; R-168).
- **Q8 [judgement]** MEC-0111 Worked-example service window 07:00-20:30 not stored as a delivery window.
- **Q9 [judgement]** MEC-0110/0111 `min_capacity_mw` 0.01 and `delivery_duration_minutes` 30 from minimum bid values.
- **Q10 [judgement]** MEC-0110/0111 Grace factor 5% and performance multiplier 3 (multiplier medium: guidance says "3% Penalisation Multiplier"; settlement agreement not read).
- **[gap]** MEC-0110 Availability unit kept GBP/MW/h (guidance, FMR-PD) with a low-confidence contradicting citation to the statement's Appendix C (GBP/MWh).

## R-024 · ICE UK electricity contracts: instrument details and clearing house (MEC-0035..0039)
Applied 2026-12-16, tag `r024`, backup `research/backups/2026-12-16-pre-r024/`. Main drafts only. First INSTRUMENT_INFO rows in the database.

- **Q1 [structure]** MEC-0039 New LK_INSTRUMENT_TYPE code `spread` for the spark spread.
- **Q2 [structure]** MEC-0035..0039 New LK_PARAMETER code `min_trade_size` (unit MW); UBL/UPL minimum 3 lots until 29 January 2026, 1 lot from 30 January 2026 (circular 25/144).
- **Q3 [judgement]** MEC-0036/0038 Direction kept `not_applicable` for the physically delivered futures (traded both ways; `both` was the alternative).
- **Q4 [judgement]** MEC-0035..0039 `dispatcher` and `dispatch_method` kept `not_applicable`.
- **Q5 [judgement]** MEC-0035..0039 ICE Clear Europe added as ORG-0075 with five clearing-house roles; Bank of England (its supervisor) not added as an organisation yet.
- **Q6 [gap]** MEC-0035/0037/0039 Clearing-house role cited at medium: ICE's pages name the venue "ICEU" without naming the clearer (R-174).
- **Q7 [gap]** MEC-0035/0037/0039 `settlement_type` blank for the options and the spread (not stated); spark spread contract size and tick blank (ICE's page is inconsistent).
- **Q8 [judgement]** MEC-0035/0037 `status_as_of` set to 2026-12-15.

## R-111 · Reserve and restoration summaries, reserve platform roles (MEC-0010..0015, 0024)
Applied 2026-12-16, tag `r111`, backup `research/backups/2026-12-16-pre-r111/`. Every live market now has a summary.

- **Q1 [judgement]** MEC-0014/0015 Balancing Reserve summaries rewritten: BR is cleared in the single EAC auction at 14:00 D-1 (Procurement Rules, Guidance p.17); the NESO page's "ahead of the day-ahead energy market" claim dropped and kept as a `context` citation (R-180).
- **Q2 [judgement]** MEC-0012..0015 Eight `market_platform` roles: NESO EAC and NESO SMP for Slow Reserve and Balancing Reserve (the backlog asked for EAC only; SMP follows the Quick Reserve pattern).
- **Q3 [judgement]** MEC-0010..0015 Summaries say "NESO's OBP system" without expanding the acronym (R-182).
- **Q4 [gap]** MEC-0024 Restoration Services status and tender dates unchanged (R-135).

## R-078 · EEX GB power futures: instrument details and clearing house (MEC-0040, 0047, 0054)
Applied 2026-12-16, tag `r078`, backup `research/backups/2026-12-16-pre-r078/`. Main drafts plus `optional/venue_neutral_load_shapes`.

- **Q1 [judgement]** MEC-0047 Peak Day and Peak Weekend sub-markets (SUB-000010/011) deprecated: not in the EEX GB peak list or ISIN table (contradicts citations).
- **Q2 [judgement]** MEC-0040/0047/0054 `settlement_type` `financial` from the contract specification; EEX's web page says "cash/physical" (kept as a contradicts citation).
- **Q3 [gap]** MEC-0054 TB2 `load_shape` left blank (no `not_applicable` code added: a TB2 contract has a shape, just not base or peak).
- **Q4 [structure]** MEC-0035..0040/0047/0054 `baseload` and `peakload` definitions made venue-neutral (ICE peak 07:00-19:00, EEX peak 08:00-20:00).
- **Q5 [structure]** MEC-0040/0047/0054 New LK_PARAMETER code `listed_maturities` with 15 values (one per tenor).
- **Q6 [judgement]** MEC-0040/0047/0054 European Commodity Clearing AG added as ORG-0080 with 3 clearing-house roles.
- **[gap]** MEC-0054 TB2 year horizon: specification says 10 years, an earlier note cites 6 from a webinar (R-179); MIL-000036 launch stays `planned`.

## R-080 · NESO contract lengths, EFA blocks and clearing prices (MEC-0001..0016)
Applied 2026-12-16, tag `r080`, backup `research/backups/2026-12-16-pre-r080/`.

- **Q1 [judgement]** MEC-0001..0006 Monthly average clearing prices (August and September 2026) stored on both the High and Low rows of DC, DM and DR, with a qualifier: NESO's report does not split them.
- **Q2 [gap]** MEC-0001..0006 Unit GBP/MW/h (Response Procurement Rules para 7.2.5), although the Monthly Balancing Cost Report prints "GBP/MWh"; medium confidence, noted on each row.
- **Q3 [structure, deferred]** MEC-0001..0015 Only monthly averages stated in report text stored; a design for clearing-price time series is R-192, back-fill R-193.
- **Q4 [judgement]** MEC-0001..0006/0009 EFA blocks 2 to 6 derived from the stated rule (six consecutive four-hour windows from 23:00); EFA 1 (23:00-03:00) is stated directly. EFA 2..6 citations are medium.
- **Q5 [judgement]** MEC-0016 STOR auction-window sub-market added with status `closed` (last auction 30 March 2026).
- **[judgement]** MEC-0001..0016 One `auction_window` sub-market per service: 4-hour contracts for response and Static FFR, 30-minute contracts for QR, SR and BR, daily contracts for STOR.

## R-052 · Rate histories for charges and levies (MEC-0123..0134)
Applied 2026-12-16, tag `r052`, backup `research/backups/2026-12-16-pre-r052/`. Main drafts only (77 values, 17 sources).

- **Q1 [structure]** MEC-0129/0132 New LK_PARAMETER codes `levelisation_fund`, `electricity_supplied`, `eii_exempt_supply`, `total_capacity_payments`, `high_demand_gross_demand`; LK_UNIT `gbp_per_month`, `gbp_per_item_month`.
- **Q2 [gap]** MEC-0126 BSC Specified Charges dated 1 April 2026 to 31 March 2027 (column says "2026/27 Charge", intro text says "2025/26 BSC Year"); medium confidence until the BSC year definition is read.
- **Q3 [gap]** MEC-0127 Q3 2026 original CfD interim levy rate 10.599 GBP/MWh (EMRS, twice); a search snippet of the LCCC site showed 10.559 but the page could not be opened (R-188).
- **Q4 [gap]** MEC-0123 2025/26 average half-hourly TNUoS tariff (8.49) not stored: may not be comparable with the 2026/27 row (R-189).
- **Q5 [structure, open]** MEC-0123/0124/0125 Zonal and banded tariffs (TNUoS zones, residual bands, DUoS) not stored. Decide whether zonal data is in scope; if so, zones via PARAMETER_VALUES.zone plus LK_ZONE, residual bands in a small band table.
- **[judgement]** MEC-0129 2025/26 capacity payment total and high-demand gross demand stored `draft` (revised at the January 2027 reconciliation).
- **[gap]** MEC-0126/0127/0132 Reuse terms: Elexon's IPR notice allows participation and non-commercial use only; EMRS terms unchecked (R-019).


## R-099 · Status re-check and core-field citations (MEC-0018..0104)
Applied 2026-12-16, tag `r099`, backup `research/backups/2026-12-16-pre-r099/`. Main drafts only.

- **Q1 [judgement]** MEC-0019 LCM set `closed`, MIL-000007 `actual`: NESO's November 2026 Q&A says LCM merged into DFS from 7 October 2026, though NESO's LCM and DFS pages still use the future tense.
- **Q2 [judgement]** MEC-0063 GB Half Hour Auction: planned `closed` milestone MIL-000360 at 20 April 2027, which is the N2EX IDA1 go-live date, not a confirmed last-auction date.
- **Q3 [judgement]** MEC-0035 ICE UBS options launch MIL-000361 `actual` (28 September 2026): the circulars name it, ICE's press release does not.
- **Q4 [judgement]** MEC-0033 OTC physical `live` dated 2026-12-16 at medium confidence (DESNZ aggregate volumes to June 2026); MEC-0034 OTC financial left undated.
- **Q5 [gap]** MEC-0069 NGED Restore `category` `thermal_constraint` kept, though Restore is post-fault; category rule for DSO families in R-186.
- **Q6 [gap]** MEC-0034/0066/0069/0089/0104 keep `live` with no `status_as_of`: no current source confirms or contradicts (R-184, R-186, R-187).
- **[gap]** MEC-0035/0037/0069/0089/0104 `direction` has no citation: no source states it.

## R-085 · Scheme roles, DECC and BEIS (MEC-0113..0129)
Applied 2026-12-16, tag `r085`, backup `research/backups/2026-12-16-pre-r085/`. Main drafts only.

- **Q1 [judgement]** MEC-0113/0114/0115 LCCC recorded as `operator` (sources call it the counterparty that settles or collects), matching MEC-0127/0133.
- **Q2 [judgement]** MEC-0124 DUoS operators recorded per DNO group (6 rows), not per licensee (14).
- **Q3 [structure]** New LK_ORG_TYPE `transmission_licensee` for NGET (ORG-0107); NGET is the AR2 delivery body.
- **Q4 [judgement]** AR3..AR6 ESO delivery-body roles not applied: MOR-000059 already names NESO for the scheme.
- **Q5 [gap]** AR1 delivery body not recorded: the budget notice says only "National Grid, EMR Delivery Body".
- **Q6 [judgement]** DESNZ predecessor set to BEIS (energy functions only; BEIS also split into DSIT and DBT); DECC and BEIS added as ORG-0105/0106, DECC with no formation date.
- **Q7 [judgement]** 29 source publishers repointed to DECC (8) or BEIS (21), some at medium confidence where GOV.UK now also tags DESNZ.
- **[gap]** MEC-0121/0122 still have no operator in any source (R-197).

## R-184 · EPEX and Nord Pool GB re-check (MEC-0057..0066)
Applied 2026-12-16, tag `r184`, backup `research/backups/2026-12-16-pre-r184/`. Main drafts plus options `bump_status_as_of` and `continuous_trading_period`.

- **Q1 [judgement]** MEC-0057/0058/0060/0061 `status_as_of` set to 2026-12-16 on the strength of EPEX's February 2026 brochure (current edition, nothing newer readable).
- **Q2 [judgement]** MEC-0061 continuous trading period 30 to 60 minutes stored at medium confidence; the brochure mentions block contracts without saying whether GB has them.
- **Q3 [gap]** MEC-0066 Nord Pool GB continuous kept `live` with no `status_as_of`: in the 2025 rulebook, but no source shows trading (R-205).
- **[gap]** MEC-0057..0061 `pricing_rule`, `auction_type` and `market_structure` have no GB primary source (R-204).

## R-019 · Publication readiness: licences and reuse terms (all sources)
Applied 2026-12-16, tag `r019`, backup `research/backups/2026-12-16-pre-r019/`. Data edits only (105 `reuse_terms`, 25 rewordings); notices drafted in `research/drafts/R-019/notices/`, not yet applied.

- **Q1 [structure, open — your decision]** Licence: recommended CC BY 4.0 for data and text, MIT for code. Not adopted yet; the site carries a placeholder notice until you decide. The attribution needs a rights-holder name.
- **Q2 [judgement, open — your decision]** Publish facts, own-word summaries and links despite restrictive terms from Elexon, ICE, Nord Pool, EEX, EPEX and ECC; the researcher recommends a takedown route and courtesy notes to Elexon, Nord Pool and ICE before going public (R-200). I have not contacted anyone.
- **Q3 [judgement, open — your decision]** Deep links kept as citation links despite link terms from EMR Settlement, Electricity North West, Northern Powergrid and ENA.
- **Q4 [judgement]** Quotation cap of about 15 words, no whole-sentence quotes from restricted publishers (longest stored quote today 13 words). 25 near-verbatim cells (12-17 words) reworded; the 9-11 word pairs are left for R-203.
- **[gap]** 15 sources' terms not established (pages blocked): EPEX legal notice, SPEN, UKPN, SSEN, DCUSA, UK Parliament, Electron (R-201).

## R-050 · UK ETS auctions, UKA futures and CPS history (MEC-0136..0137, MEC-0190..0193)
Applied 2026-12-16, tag `r050`, backup `research/backups/2026-12-16-pre-r050/`.

- **Q1 [structure]** MEC-0190..0193 New mechanisms: UK ETS allowance auctions (MEC-0190, `part_of` MEC-0137), ICE UKA Futures, UKA Daily Futures and UKA Options (MEC-0191..0193).
- **Q2 [judgement]** MEC-0190 DESNZ recorded as `delivery_body` (it is the auctioneer, appointed by HM Treasury); no new `auctioneer` role code. ICE Futures Europe is the auction platform.
- **Q3 [judgement]** MEC-0190 HM Treasury kept as `policy_owner` at medium confidence (SI 2026/214 regs 6 and 20).
- **Q4 [judgement]** MEC-0190 Cost containment periods keyed to the legislation's years (2021, 2022, 2023+), not GOV.UK's month-based wording.
- **Q5 [gap]** MEC-0190 Cap figures stored per allocation period as stated; the source does not say whether period total or yearly (R-209).
- **Q6 [judgement]** MEC-0190 Annual auction volumes 2025-2027 are sums computed from the per-auction calendars (GOV.UK's rounded totals agree); notes say so. A departure from "only what a source states" — reverse if you prefer.
- **Q7 [gap]** MEC-0137 Northern Ireland Environment Agency not yet added as the fifth regulator (R-208).
- **[structure]** MEC-0190..0193 New lookup codes: org types `environmental_regulator`, `financial_regulator`; role `registry_administrator`; auction type `sealed_single_sided`; market structure `single_seller`; milestone types `announced`, `scope_extended`; units `tco2e`, `gbp_per_litre`, `month`; 10 parameters.
- **[gap]** MEC-0190 First-auction clearing price (GBP 43.99 in press reports) not stored: no primary source. Per-auction calendar and results not stored (R-208).

## R-046 · Closed and legacy support schemes (MEC-0131, MEC-0195..0198)
Applied 2026-12-16, tag `r046`, backup `research/backups/2026-12-16-pre-r046/`.

- **[structure]** MEC-0195..0198 New mechanisms: FIDeR investment contracts (MEC-0195, `live`, closed to new entrants 2014-04-23), Supplemental and Demand Side Balancing Reserve (MEC-0196/0197, `closed`), Offshore Hybrid Asset pilot (MEC-0198, `planned`). New codes: technology `biomass_conversion`, parameter `total_cost`.
- **Q1 [judgement]** MEC-0131 Renewables Obligation and Feed-in Tariff closures to new entrants recorded as `application_window_closed` milestones (the `closed` milestone means the scheme itself ends).
- **Q2 [gap]** MEC-0195 FIDeR has no `status_as_of`: no source after October 2015 (R-214).
- **Q3 [judgement]** MEC-0195 `funded_by` MEC-0127 (supplier obligation levy) at medium confidence, inferred from the contracts' transfer to LCCC.
- **Q4 [judgement]** MEC-0196/0197 SBR and DSBR `launched` milestone is Ofgem's December 2013 approval, not first delivery.
- **Q5 [gap]** Feed-in Tariff generation tariffs (about 900 rows) not stored; needs a storage shape first (R-212).
- **[judgement]** MEC-0195 DECC policy-owner and counterparty roles end 2016-07-13 (when DECC ceased); no current operator is sourced, so X13 warns.

## R-053 · Policy costs, levies and taxes (MEC-0200..0204)
Applied 2026-12-16, tag `r053`, backup `research/backups/2026-12-16-pre-r053/`. Main drafts plus option `whd_spending_caps`.

- **[structure]** MEC-0200..0204 New mechanisms: ECO4 (MEC-0200), Great British Insulation Scheme (MEC-0201, closed 31 March 2026), Warm Home Discount (MEC-0202), Electricity Generator Levy (MEC-0203), VAT on electricity (MEC-0204).
- **Q1 [judgement]** MEC-0200/0201/0202 Supplier obligations classed `policy_levy` (nearest existing class; they are not rate-based levies).
- **Q2 [structure]** MEC-0200..0204 New lookup codes: parameters `rebate_amount`, `spending_target`, `spending_estimate`, `customer_threshold`, `volume_threshold`, `benchmark_price`, `revenue_allowance`, `spending_cap`; categories `consumer_support`, `public_revenue`; milestone types `rate_changed`, `funding_changed`.
- **Q3 [judgement]** MEC-0204 VAT zero rate ends 30 June 2027 (HMRC Notice 701/19, October 2026) over 31 March 2027 (SI 2026/987 as made); the amending instrument was not read (R-216).
- **Q4 [judgement]** MEC-0200 ECO4 kept `live` until its 31 December 2026 end, with a planned closure milestone.
- **Q5 [judgement]** MEC-0202 WHD planned `closed` milestone 31 March 2031 marks the end of the current scheme period, not necessarily of the scheme.
- **Q6 [gap]** MEC-0201 GBIS legal basis and participant threshold left blank (no source read states them).
- **[judgement]** MEC-0202 WHD spending caps (boiler replacement, debt write-off, financial assistance) stored from the optional folder: sourced data.
- **[gap]** MEC-0131 Five R-053 items still have no row (SoLR levy, licence fees, DCC charges, CCAs, network charging compensation) and the RO-to-Exchequer funding change is not yet on MEC-0131 (R-217..R-219).

## R-045 · CfD Allocation Round 8 framework (MEC-0031)
Applied 2026-12-16, tag `r045`, backup `research/backups/2026-12-16-pre-r045/`. Main drafts only.

- **Q1 [judgement]** MEC-0031 AR8 sub-market (SUB-000068) set `live` as of 2026-12-16: the application window has closed, but no auction or results have been reported.
- **Q2 [judgement]** MEC-0031 Clean Industry Bonus window milestones (13 to 21 May 2026) kept `planned`: no source read shows the window ran.
- **Q3 [judgement]** MEC-0031 Notional initial pot budgets of GBP 1 (pots 1 to 4) stored as stated, with a note that they are placeholders.
- **Q4 [structure, deferred]** MEC-0031 Scheme-wide `allocation_method` `sealed_bid_auction` not applied until R-146 confirms AR1 to AR7 used the same rule.
- **Q5 [structure, deferred]** MEC-0031 Round-specific rules (pot structure, bid visibility, Gate 1 exclusion) kept in SUB_MARKET notes pending a design (R-222).
- **[gap]** MEC-0031 AR8 sealed-bid window, auction and results dates not found: the round timeline site returns 403 (R-220).

## R-051 · Connection charging and DUoS (MEC-0123/0124, MEC-0210/0211)
Applied 2026-12-16, tag `r051`, backup `research/backups/2026-12-16-pre-r051/`. Main drafts only; zonal tariff design left in `research/drafts/R-051/optional/`.

- **Q1 [structure]** MEC-0210/0211 Two connection-charge mechanisms: transmission (CUSC Section 14) and distribution (DCUSA CCCM after the Access SCR), each `coupled_with` its use-of-system charge.
- **Q2 [judgement]** MEC-0124/0211 DNO operator roles kept per DNO group (6), not per licensee (14).
- **Q3 [judgement]** MEC-0210 CMP434/435 connections-reform milestones (MIL-000567/568) kept, against the researcher's advice to drop them: they are sourced and concern the connection process. Revisit if a connections-reform mechanism is created (R-226).
- **Q4 [structure, open — your decision]** MEC-0123/0124 Zonal and banded tariffs: not stored. Worked example (ENWL 2026/27, 167 rates) and a TARIFF_RATE table proposal are in the optional folder; researcher recommends zone codes plus links, and a headline set only if the site needs it. ENWL's terms allow facts and links only.
- **Q5 [structure]** MEC-0210/0211 New milestone type `rules_changed`; parameters `high_cost_project_threshold`, `rate_of_return`, `depreciation_period`; units `gbp_per_kva`, `year`.
- **Q6 [gap]** MEC-0211 GBP 200/kW generation high-cost threshold dated from 2023-04-01, although it applied earlier; earlier start not found (R-224).
- **[judgement]** MEC-0210 6% rate of return at medium confidence: explicit in CUSC 14.4.4 but illustrative in 14.11.
- **[gap]** MEC-0124 No non-zonal DUoS headline rate in any primary source read; only ENWL's statement could be read (R-225).

## R-217/R-218 · SoLR levy, Ofgem licence fee, DCC charges (MEC-0215..0217)
Applied 2026-12-16, tag `r217`, backup `research/backups/2026-12-16-pre-r217/`. Main drafts plus options `solr_levy_duos_link` and `dcc_gas_groups`.

- **[structure]** MEC-0215..0217 New mechanisms: Supplier of Last Resort levy (MEC-0215), Ofgem licence fee (MEC-0216), Smart DCC Service Charges (MEC-0217); organisations Smart DCC Ltd, DCC 2 Ltd and SECCo.
- **Q1 [judgement]** MEC-0215/0216 Classed `policy_levy` although neither is charged on suppliers; payer shown as new participant type `network_licensee`.
- **Q2 [structure]** MEC-0215..0217 Ten new lookup codes (categories, milestone type, participant type, industry code, org type, parameters).
- **Q3 [judgement]** MEC-0217 DCC charges classed `system_charge`.
- **Q4 [gap, open — your decision]** MEC-0217 DCC publishes no reuse licence; documents are marked "DCC Public". Only facts and figures stored. Researcher recommends asking DCC before publishing (R-228). I have not contacted DCC.
- **Q5 [judgement]** MEC-0217 RY2027/28 indicative charges from Issue 3.0 only, stored `draft`; they differ a lot from Issue 2.0 (R-229).
- **Q6 [judgement]** MEC-0215 SoLR levy `funded_by` DUoS (REL-0500), inferred from "recovered through network charges".
- **Q7 [judgement]** MEC-0217 Gas charging-group values stored too, so the DCC statement table is complete.
- **Q8 [judgement]** MEC-0217 SECCo given org type `code_company` at medium confidence (no source states it).
- **Q9 [gap]** MEC-0216 2026-27 licence fee total not found; the GBP 177.2m figure is Ofgem's whole resource limit and is qualified as such (R-230).

## R-134/R-135 · NESO stability, DfC and restoration tenders (MEC-0020, MEC-0022..0025)
Applied 2026-12-16, tag `r134`, backup `research/backups/2026-12-16-pre-r134/`. Main drafts plus the duplicate-source citation re-point.

- **Q1 [judgement]** MEC-0022/0023/0024 Twelve tender rounds stored as sub-market type `allocation_round` (Y-1 rounds 1-4, Y-4 2029, DfC, six restoration tenders and events).
- **Q2 [judgement]** MEC-0022 Y-1 Round 3 contract length stored as offered (P1Y to P2Y), although every award was one year.
- **Q3 [judgement]** MEC-0023 Y-4 delivery end 31 March 2040 (ITT V5 p.6) over 2039 in the same document's p.8 table (kept as contradicts).
- **Q4 [structure]** MEC-0025 Class changed to new `innovation_project` (was `so_ancillary_service`).
- **Q5 [structure]** MEC-0020..0024 New codes: unit `gva_s`, milestone type `compliance_deadline`, eight parameters; two `stable_import_limit` codes work around a range (one value per row).
- **Q6 [structure]** MEC-0024 Citations moved from duplicate sources SRC-0191/0190 to SRC-0171/0172; duplicate rows kept with a note until a merge design exists (R-232).
- **Q7 [gap]** MEC-0024 Northern, South East and South West and Midlands restoration tender outcomes unpublished; status blank (R-233).
- **Q8 [judgement]** MEC-0023 DfC "procurement initiated October 2026" milestone not stored: the date passed with no source saying it happened.
- **[judgement]** MEC-0024 Nationwide wind restoration tender closed without award (NESO letter, 27 March 2024); summary corrected.

## R-219 · Industry relief schemes and RO to Exchequer (MEC-0127/0131/0132, MEC-0225..0229)
Applied 2026-12-16, tag `r219`, backup `research/backups/2026-12-16-pre-r219/`.

- **Q1 [structure]** MEC-0225..0229 New class `relief_scheme` for schemes that remove cost: RO to Exchequer (MEC-0225), Climate Change Agreements (MEC-0226), EII exemption (MEC-0227), Network Charging Compensation (MEC-0228), British Industrial Competitiveness Scheme (MEC-0229).
- **Q2 [structure]** MEC-0225..0229 New codes: relationship `relieves`, participation role `beneficiary`, category `industry_support`, six parameters.
- **Q3 [judgement]** MEC-0131/0225 RO to Exchequer is its own row that `relieves` the RO; the 75% government-funded share stays on MEC-0131 only.
- **Q4 [gap]** MEC-0229 Department named "Department for Business and Trade" (ORG-0150); later GOV.UK pages show a different name, rename unconfirmed (R-237).
- **Q5 [judgement]** MEC-0229 BICS `planned`: amending legislation not confirmed as made.
- **Q6 [judgement]** MEC-0227/0229 EII 100% exemption dated 1 April 2024 (GOV.UK says 3 April, kept as contradicts); BICS year-one window 14 December 2026 (December guidance) over 8 January 2027 (July response).
- **Q7 [judgement]** MEC-0229 BICS bands stored as three `exemption_level` rows, using the guidance wording for the 25% boundary.
- **Q8 [gap]** MEC-0228 EII Support Levy has no row or rate; `relieves` links to DUoS and BSUoS deferred (R-236).

## R-144/R-220 · CfD round budgets, applications and dates (MEC-0031)
Applied 2026-12-16, tag `r144`, backup `research/backups/2026-12-16-pre-r144/`. Main drafts plus the 165 overflow rows (renumbered PAR-002050..002214).

- **Q1 [judgement]** MEC-0031 Overflow rows applied: AR1 to AR5 results sections B to D, AR1 budget and revision, AR6 notional, 2012-price duplicates, overall budgets.
- **Q2 [judgement]** MEC-0031 AR7 floating offshore wind strike price changed from 216.46 to 216.49 GBP/MWh (2024 prices), per the AR7 results document; the GOV.UK news item's 216.46 kept as contradicts.
- **Q3 [judgement]** MEC-0031 AR8 qualification outcome, notice of auction, sealed-bid window and results dates stored `planned` at medium confidence from the delivery body's indicative timetable (longest of five scenarios, the only one matching the 19 November budget notice); three have passed unconfirmed, so X25 warns (R-240).
- **Q4 [judgement]** MEC-0031 Sealed-bid window recorded as milestone type `auction_held`.
- **Q5 [gap]** MEC-0031 AR8 timetable PDF names no publisher and carries no licence; NESO recorded as publisher by inference.
- **[structure]** MEC-0031 New parameters `estimated_budget_impact`, `estimated_notional_budget_impact`, `applications_value_at_asp`, `budget_minimum`, `budget_maximum`; `pot_budget` unit widened to GBP or GBP million. An `allocation_pot` table is proposed (R-243).
- **[gap]** MEC-0031 AR8 final pot budgets not yet published (R-240).

## R-156 · Capacity Market targets, price caps and exact volumes (MEC-0029)
Applied 2026-12-16, tag `r156`, backup `research/backups/2026-12-16-pre-r156/`. Main drafts plus option `target_history`.

- **Q1 [judgement]** MEC-0029 T-1 2019/20 target changed from 3,684 MW (Ofgem) to 2,700 MW: the Secretary of State letter of 9 May 2019 and the NESO register agree; Ofgem's figure kept as contradicts (R-244).
- **Q2 [judgement]** MEC-0029 February 2022 auction volumes replaced with the NESO register's exact figures (42,364.314 MW and 4,996.224 MW).
- **Q3 [structure]** MEC-0029 Eleven superseded earlier targets stored with new value status `superseded`.
- **Q4 [judgement]** MEC-0029 New targets in MW; letters' publisher DECC or BEIS by date.
- **[gap]** MEC-0029 T-4 2021/22 target 49.2 GW (Ofgem) left unchanged although the register says 49,500 MW; awarded volumes for T-4 2021/22 and T-1 2018/19 differ slightly between the Auction Monitor and the register (R-244).
- **[structure, open]** MEC-0029 Whether to store the register's termination fees, penalty caps, base period and per-delivery-year volumes (R-246).
