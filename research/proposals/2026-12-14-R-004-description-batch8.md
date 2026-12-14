# R-004 batch 8: DESCRIPTION summaries for the DSO families MEC-0091..0111
**Backlog item:** R-004 (batch 8)
**Status:** pending review
**Date:** 2026-12-14

## Summary
Drafts 14 `proposed` DESCRIPTION rows, one per non-deprecated DSO family in MEC-0091..0111: SPEN MEC-0091 (SA OU-DA), 0092 (SU); SP Electricity North West ("SPENW") MEC-0094 (OU-15), 0096 (OU-2), 0098 (PR), 0100 (SU), 0102 (VA OU-15), 0103 (VA OU-2); SSEN MEC-0104 (OU-2), 0105 (SA OU-DA), 0107 (SU), 0109 (VA OU-WA); UKPN MEC-0110 (SA OU-DA), 0111 (SU). Skipped: the 7 deprecated rows (0093, 0095, 0097, 0099, 0101, 0106, 0108). None of the 14 had a DESCRIPTION row. Also 35 CITATIONS rows (CIT-002000..002034), all `description` / `summary_paragraph`. No new SOURCES or MILESTONE rows (SRC-0300+ and MIL-000060+ unused): every source was already in SOURCES (SRC-0013 SPEN, SRC-0014 ENWL, SRC-0015 SSEN, SRC-0016 UKPN, SRC-0026 FMR-PD). `CSV/` is not changed; no value edits.

Each summary is 2 to 4 sentences in my own words, tied to the DNO's own 2026/27 procurement statement (April 2026; SSEN and UKPN March 2026) and to the FMR-PD v4.2 Table 3 variant (read from https://rulebook.elexon.co.uk/flex-market/documents/fmr-pd-product-definitions). Plans are in the future tense; no summary says a family is live. Where a DNO does not name the FMR-PD variant or a response time, the summary says the link rests on timing or on the family's variant code.

Drafts: `research/drafts/R-004/batch8/` (`DESCRIPTION.csv`, `CITATIONS.csv`, generator `build_batch8.py`).

## Changes
| File | Key | Column | Current | Proposed | Source |
|------|-----|--------|---------|----------|--------|
| DESCRIPTION | MEC-0091 | summary_paragraph | no row | SPEN OU + SA: day ahead, weekly, month ahead; availability fixed at contract; pay as bid; ElectronConnect; no response time stated | SRC-0013, SRC-0026 |
| DESCRIPTION | MEC-0092 | summary_paragraph | no row | SPEN SU: utilisation only, month and day ahead; 149 MW (42 locations) SPD, 223 MW (40) SPM | SRC-0013, SRC-0026 |
| DESCRIPTION | MEC-0094 / 0096 | summary_paragraph | no row | ENWL OU: real-time amount, 2 or 15 min (default 15), 75.2 MW across both | SRC-0014, SRC-0026 |
| DESCRIPTION | MEC-0098 | summary_paragraph | no row | ENWL PR: peak reduction, energy-efficiency use case, 608.47 MW (footnote: also covers SU and VAOU) | SRC-0014, SRC-0026 |
| DESCRIPTION | MEC-0100 | summary_paragraph | no row | ENWL SU: pre-agreed time, LV requirements, 4.03 MW | SRC-0014, SRC-0026 |
| DESCRIPTION | MEC-0102 / 0103 | summary_paragraph | no row | ENWL VAOU: availability refined nearer the event, 604.44 MW across both response times | SRC-0014, SRC-0026 |
| DESCRIPTION | MEC-0104 | summary_paragraph | no row | SSEN OU 2 min: post-fault use; statement also says it is not procuring post-fault services | SRC-0015, SRC-0026 |
| DESCRIPTION | MEC-0105 / 0107 / 0109 | summary_paragraph | no row | SSEN SAOU day ahead, SU, VAOU week ahead: timescales, long-term product mix under review | SRC-0015, SRC-0026 |
| DESCRIPTION | MEC-0110 / 0111 | summary_paragraph | no row | UKPN SAOU (long-term availability, day-ahead utilisation), SU (long-term and day-ahead), Localflex, co-optimised clearing | SRC-0016, SRC-0026 |
| CITATIONS | CIT-002000..002034 | new | none | 35 rows | as above |

## Contradictions and gaps (not changed; leads for the per-DNO runs)
1. **R-070 (SPEN, MEC-0091, 0092).** SPEN's statement (SRC-0013 PDF p.7-8) names only Scheduled Utilisation and "Operational Utilisation + Scheduled Availability" (procured day ahead, weekly and month ahead) and gives no response time, so `sa_ou_da` for MEC-0091 is an inference from timing. SUB-000044 (SA OU-DA, band `le_day`) and SUB-000045/046 (SU, `week_to_month` and `month_to_year`) against the statement's "month ahead and day ahead" SU timing: the day-ahead SU band is not on a sub-market. The 100 MW at six SP Manweb locations under OU + SA in the table sits under SP Manweb, but MEC-0091 has no zone. The statement says SPEN pays as bid and tenders monthly from April 2026 on ElectronConnect (it left Piclo at the end of Q1 2026).
2. **R-071 (ENWL).** (a) The 2026/27 statement (SRC-0014 PDF p.10-11) lists Peak Reduction, Scheduled Utilisation and Operational Utilisation for the monthly tenders (Variable Availability + Operational Utilisation is in the long-term tenders), and its Table 2 footnote says the 608.47 MW "Peak Reduction" figure includes SU and VAOU, so a PR requirement cannot be read as a separate volume. (b) ENWL does not state payment structures; for OU it says utilisation only is implied by dispatch on need, and for VAOU it says only utilisation is paid "based upon the actual needs", while FMR-PD VA variants pay availability and utilisation (MARKET_INFO has `availability_payment = yes`, consistent with FMR-PD, not with ENWL's wording). (c) The statement says a provider that does not confirm 2-minute capability is contracted at 15 minutes, so OU-2 and OU-15 (and VA OU-2 and VA OU-15) may be one tender with a contract-level response time: SUB-000047/049/055/056 would then need a check. The R-011 question is answered: the VA 2-minute name matches FMR-PD `VA OU-2`.
3. **R-072 (SSEN).** The statement (SRC-0015 PDF p.6) lists OU 2-minute as a 2026/27 standard product "procured where post-fault services are identified", then says the requirements it describes are pre-fault and that it is not currently procuring post-fault services. MEC-0104 `status live` should be re-checked. The statement says it is reviewing the use of VAOU and SAOU in long-term markets, and uses SAOU also for month-ahead (SUB-000058/059). Delivery and settlement are on Flexible Power, bidding on ElectronConnect (roles agree).
4. **R-073 (UKPN).** Long-term Scheduled Utilisation (LTSU) and the day-ahead SU are two separate named contracts in the statement (SRC-0016 PDF p.6), matching SUB-000064/065. The statement says day-ahead auctions also cover demand turn-up and generation turn-down where distributed generation would be curtailed (PDF p.3), so `direction` both is supported; check that a direction on sub-markets is not needed. No response time and no payment-unit statement appear in the main text (Appendix C was not read in this run).
5. **FMR-PD v4.2 dates.** The page gives a release date of 25/08/2026 and an effective date of 31/03/2027 alongside "May 2026" and "February 2026" statements of coming into force (read by summariser); no summary states an effective date. Also SRC-0026's URL in SOURCES is the old `bscdocs.elexon.co.uk` form (see batch 7 item 10).
6. **Extraction notes.** The SPEN PDF is a two-page-per-sheet layout, so PDF pages (7, 8, 9, 12) are cited; the SPEN requirements table read by layout text (149 / 223 / 100 MW) was checked against the total of 323 MW (46 locations). The ENWL "SP Electricity North West" brand (SRC-0014 note) is the operator of the "SPENW" rows; the family names use "SPENW".

## Confidence and caveats
- The DNO statements were read directly from the PDFs with `pdftotext` (SPEN and UKPN from the Ofgem ZIP, ENWL and SSEN from their sites). FMR-PD was read from the HTML page through a summariser, which reported that it does not state grace factors or multipliers; I cited only parameters it listed (payment structure, response time, instruction timing, availability refinement). A direct re-read of Table 3 is advisable before verification.
- Citations are `high` where the DNO statement states the point; one ENWL platform citation is `medium` because the statement describes ElectronConnect generally and not per product.
- Reuse terms: statements are `not checked` (R-019). Summaries are in my own words.

## Test
`python scripts/apply_research.py --item R-004 --tag r004-b8 --proposal research/proposals/2026-12-14-R-004-description-batch8.md --drafts research/drafts/R-004/batch8 --dry-run`
Result: all PASS; validator 0 errors, 12 warnings (none new); DESCRIPTION +14, CITATIONS +35, CHANGE_LOG +49.

## Questions for the human
1. **Accept the 14 summaries as drafted?** Recommend yes.
2. **Re-read FMR-PD Table 3 directly (PDF) before verifying?** The HTML was read through a summariser. Recommend yes at the verification step; low risk because only five parameters per variant are cited.
3. **Where should the contradictions go?** Recommend the leads above on R-070 to R-073, with no value change in this batch.

## Applied

Applied on 2026-12-14 from `research/drafts/R-004/batch8/approved/`. Backup: `research/backups/2026-12-14-pre-r004-b8/`. Human decisions:

1. **Q1:** the 14 summaries are accepted, with one fix. MEC-0109 now says "Variable Availability and Operational Utilisation (week ahead)", and that the FMR-PD VA OU-WA variant refines availability a month ahead, with utilisation confirmed the week before delivery. The draft had called the week-ahead part a "refinement".
2. **Q2:** the human downloaded the FMR-PD v4.2 PDF to `research/manual_sources/`. All 14 FMR-PD citations were checked against Table 3 (PDF p.7) and all statements agree. The locators now say "(v4.2 PDF p.7, read from a local copy)".
3. **Q3:** the contradictions stay as leads on R-070..R-073 (already in the backlog). No values were changed.
