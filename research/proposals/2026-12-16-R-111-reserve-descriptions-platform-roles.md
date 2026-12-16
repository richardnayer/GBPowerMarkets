# R-111 Reserve descriptions and platform roles (MEC-0010..0015, MEC-0024)
**Backlog item:** R-111
**Status:** pending review
**Date:** 2026-12-16

## Summary
Drafted the five missing DESCRIPTION rows (Positive and Negative Quick Reserve MEC-0010/0011, Positive and Negative Slow Reserve MEC-0012/0013, Restoration Services MEC-0024), rewrote the two Balancing Reserve summaries (MEC-0014/0015) and added `neso_eac` and `neso_smp` platform roles for MEC-0012..0015. Everything uses sources already in SOURCES (no new SRC rows, no new organisations). Drafts are in `research/drafts/R-111/approved/` (builder `research/drafts/R-111/build_r111.py`). Dry run (`python scripts/apply_research.py --item R-111 --tag r111 ... --dry-run`): validator 0 errors, 12 warnings, none new. `CSV/` is untouched. The dry run rebuilt `build/scratch_apply/` as the script always does; nothing was deleted by hand.

| Table | Rows |
|---|---|
| DESCRIPTION (new) | 5 (MEC-0010, 0011, 0012, 0013, 0024), all `proposed` |
| DESCRIPTION (edit) | 2 (MEC-0014, MEC-0015 `summary_paragraph`) |
| MECHANISM_ORG_ROLE (new) | 8 (MOR-000950..000957) |
| CITATIONS (new) | 39 (CIT-008500..008538): 37 supports (high), 2 context (medium, the BR web page claim); 0 contradicts |


## Summaries drafted (2-4 sentences, own words)
- **MEC-0010 / MEC-0011 Quick Reserve** (QR Service Summary v5.0, SRC-0300, PDF p.5-7): aim (pre-fault disturbances, frequency near 50 Hz, replaces Optional Fast Reserve), 1 MW minimum, one minute to full delivery, BM and non-BM, daily EAC auction in 30-minute windows, availability pay-as-clear and utilisation pay-as-bid, optional within-day utilisation-only service for non-BM, dispatch by BOA (BM) or an OBP instruction (non-BM).
- **MEC-0012 / MEC-0013 Slow Reserve** (Guidance v2, SRC-0292, PDF p.4, p.6, p.17-18; Go-Live Notice SRC-0288; Linking Notice SRC-0301): post-fault headroom/footroom dispatched manually for large imbalances (interconnector trips are the guidance's example), SOGL return to 0.2 Hz within 15 minutes, 1 MW, up to 15 minutes to full delivery, same 14:00 D-1 EAC auction, go-live 31 March 2026. MEC-0012 also describes the three linked windows (06:00-10:30, 10:30-15:00, 15:00-21:00) under the 24 February 2026 Linking Notice; MEC-0013 says the linking is positive-only (notice para 4(b)).
- **MEC-0024 Restoration Services** (NESO page, SRC-0172): restoration after total or partial shutdown, providers are power generating modules or HVDC systems able to restart without external supplies, power-island role, control room instruction under a site plan, regional tenders and the one-off wind tender (service starts December 2026 or December 2028), availability payment per settlement period, contribution sums, tests at least every three years.
- **MEC-0014 / MEC-0015 Balancing Reserve (rewrite).** The old summaries said BR is bought "ahead of the day-ahead energy market" (the NESO web page, SRC-0147, says this). The BR Procurement Rules v3 (SRC-0294) and Guidance v7 (SRC-0295, PDF p.17) put BR in the single co-optimised EAC auction held daily at 14:00 on D-1, together with DC, DM, DR, QR and SR. The new text drops the timing claim and the interconnector-rationale sentence that depended on it, and keeps the cited rest (firm day-ahead, GBP/MW/h, utilisation by BOA, BM Units of at least 1 MW). The unchanged parts stay supported by the existing CIT-000807/000808. I did not find a primary source that gives the day-ahead energy auction closing time, so I did not state that the claim is false; the page's own words are logged as a `context` citation (R-180).

## Platform roles
`market_platform` roles with `platform_code` `neso_eac` and `neso_smp`, operator NESO (ORG-0001), for MEC-0012..0015 (8 rows), matching MEC-0010/0011. Sources: Slow Reserve Guidance v2 (SRC-0292, PDF p.11 SMP pre-qualification, p.15 and p.17 EAC) and Balancing Reserve Guidance v7 (SRC-0295, PDF p.17-19: register on SMP first, then EAC). The backlog asked for `neso_eac` only; the SMP rows are the same two-platform pattern as MEC-0010/0011 and are equally sourced (see question 2).

## Not done, and why
- No existing DESCRIPTION rows for other mechanisms are changed; the coverage check shows these five were the only mechanisms without one.
- STOR (MEC-0016, closed) summary says Slow Reserve replaces it; the SR guidance says only that legacy reserve will "ultimately be replaced and phased out". Not touched (the NESO STOR page, SRC-0148, supports the statement).
- Restoration service-start dates and per-tender details are R-135 territory; the summary only reports the dates on the page.
- QR Phase 2 effective date and the BR first-auction date are R-113.

## Questions for the human (each with a recommendation)
1. **BR summary rewrite** (MEC-0014/0015). Recommendation: apply the neutral wording (14:00 D-1 EAC auction, no claim about the day-ahead energy market). Alternative: keep the old text, which is supported by NESO's web page but sits awkwardly with the Procurement Rules.
2. **SMP roles for MEC-0012..0015.** Recommendation: keep all 8 rows. Alternative: only the four `neso_eac` rows (delete the `neso_smp` rows MOR-000951, 953, 955, 957 and their citations).
3. **OBP wording.** The sources say "OBP dispatch instruction" and the SR guidance glossary expands OBP as "Open Balancing Programme", not the platform name; the summaries say "through NESO's OBP system" without expanding it. Recommendation: keep.
4. **MEC-0024 status.** The summary describes live tenders but I did not change `status` or add tender dates. Recommendation: leave to R-135.

## New backlog items suggested
- R-180: ask or check the NESO BR page claim "ahead of the day ahead energy market" against the Procurement Rules timeline and the GB day-ahead auction closing times (primary source needed).
- R-181: re-check QR, SR, BR summaries after the November 2026 Article 18 consultation outcome (closes 8 January 2027) and the end of the SR Linking Notice.
- R-182: Quick Reserve and Slow Reserve platform roles for OBP (dispatch platform) if the OBP is to be a platform code: needs a source naming OBP as a platform and its operator.

## Sources consulted
NESO documents 364336 (QR Service Summary v5.0), 365006 (QR Guidance v5; checked EAC, not used further), 375811 (SR Guidance v2), 377621 (Linking Notice), 303546 (BR Guidance v7), 378251 (BR Procurement Rules v3); pages: Restoration Services (https://www.neso.energy/industry-information/balancing-services/system-security-services/restoration-services), Balancing Reserve (https://www.neso.energy/industry-information/balancing-services/reserve-services/balancing-reserve), Enduring Auction Capability. All under https://www.neso.energy/document/<id>/download. `research/manual_sources/` had nothing relevant.

## Applied
Applied 2026-12-16 (tag `r111`; backup `research/backups/2026-12-16-pre-r111/`) from `research/drafts/R-111/approved/`. Questions decided per the recommendations above (autonomous build mode); see `research/review_queue.md`.
