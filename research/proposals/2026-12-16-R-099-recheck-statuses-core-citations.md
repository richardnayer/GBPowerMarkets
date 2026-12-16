# R-099 Re-check the unconfirmed statuses and cite the core fields (R-006 remainder)
**Backlog item:** R-099 (with the R-006 remainder)
**Status:** pending review
**Date:** 2026-12-16

## Summary
Re-checked the status of the 13 mechanism rows that were still `draft` or had no `status_as_of` (MEC-0018, 0019, 0033, 0034, 0035, 0037, 0054, 0063, 0066, 0069, 0080, 0089, 0104) against sources read today, and cited the core fields (name, class, category, jurisdiction, commodity, direction) that had no `supports` citation. Four statuses are now settled from later primary sources (MW Dispatch live, LCM closed, EEX GB TB2 launched, Nord Pool GB Half Hour Auction live with a planned April 2027 replacement), three more got a first confirmation (OTC physical, NPg FlexAdvance, ICE options launch), and five are still unconfirmed and are left as they are (MEC-0034, 0066, 0069, 0089, 0104; see "Not confirmed"). Drafts are in `research/drafts/R-099/` (builder `build_r099.py`; alternatives in `optional/`; `approved/` = main drafts). `CSV/` is untouched.

Dry run: `python scripts/apply_research.py --item R-099 --tag r099 --proposal research/proposals/2026-12-16-R-099-recheck-statuses-core-citations.md --drafts research/drafts/R-099/approved --dry-run` gives **validator 0 errors, 11 warnings** (12 before; the planned-date warnings of MIL-000007 and MIL-000036 clear; none new). Each of the three option folders, overlaid on the main drafts, also dry-runs with 0 errors (11 or 12 warnings).

| Count | Value |
|---|---|
| New rows | SOURCES 12 (SRC-1000..1011), CITATIONS 87 (CIT-009000..009086: 72 supports, 15 context; 33 high, 45 medium, 9 low), MILESTONE 3 (MIL-000360..362) |
| Edits | MECHANISM 14 cells on 12 rows (status 2, status_as_of 7, record_status 5: the rows with no other edit), DESCRIPTION 7, MILESTONE 6 cells (MIL-000007, MIL-000036), MECHANISM_RELATIONSHIP 1 cell (REL-0043) |
| Not used | PAR, ELG, REL (new), SUB, ORG, ORD, MEC, DWN, MECHANISM_ORG_ROLE: nothing sourced to put there |
| CHANGE_LOG | +133 rows on apply |

Rows edited become `proposed` on apply; MEC-0034, 0066, 0069, 0089, 0104 move from `draft` to `proposed` by an explicit `record_status` edit because they have no other cell change (citations alone do not move a row).

## Status results
| Mechanism | Before | After | Evidence (primary) |
|---|---|---|---|
| MEC-0018 Megawatt Dispatch | blank | `live`, as of 2026-12-16 | NESO Technology Stakeholder Focus Group slides, 14 May 2026, p.5: MW Dispatch migrated to the Open Balancing Platform, "Service Live" (SRC-1000). NESO's own MW Dispatch page still says nothing about status (SRC-0167). |
| MEC-0019 Local Constraint Management | `live` | `closed`, as of 2026-12-16; MIL-000007 `planned` to `actual` (7 Oct 2026) | NESO summer-event Q&A, November 2026, p.3: "LCM has been merged into DFS from 7 October 26"; LCM activity transitioned into DFS (SRC-1001). The LCM web page is unchanged and still future tense (read raw today; context citation). Resolves the R-006 batch 1 point (MIL-000007, REL-0043 notes updated). |
| MEC-0033 OTC physical | `live`, no date | `live`, as of 2026-12-16 | DESNZ Statutory Security of Supply Report 2026 (9 Dec 2026), PDF p.31: Ofgem monitoring of total traded volumes "exchange and over the counter", 290 TWh in Q1 2026, 212 TWh in Q2 2026 (SRC-1009). Aggregate only: medium. |
| MEC-0035 / 0037 ICE UK Base Electricity options | `live` as of 2026-12-15 | `live`, as of 2026-12-16; launch milestones MIL-000361/362 (28 Sept 2026) | ICE Futures Europe Circular 26/138 (first trading date 28 September 2026), ICE Clear Europe C26/058, ICE release of 29 September 2026 (SRC-1006..1008). The product pages state no status; the circulars give the launch. |
| MEC-0054 EEX GB TB2 | `live`, as of 2026-12-16 (R-078) | unchanged; MIL-000036 `planned` to `actual` (21 Sept 2026) | EEX Group monthly volumes, September 2026 (7 Oct 2026): TBx futures launched in September, trading began in the first week, 1.8 GWh (SRC-1004); EEX webinar slide p.7 lists GB TB2 live from 21 Sept 2026 (SRC-1005); GB TB2 in the current specification (SRC-0228, R-078). Neither volume source names GB TB2 separately: medium. |
| MEC-0063 GB Half Hour Auction | `live`, no date | `live`, as of 2026-12-16; new planned `closed` milestone MIL-000360 (20 Apr 2027) | Nord Pool support article updated 23 Oct 2026 (SRC-1002): "the existing GB Half-Hourly Intraday Auction (GB HHA)" is replaced by N2EX IDA1 from 20 April 2027 (delivery 21 April), GB HHA codes kept only for history. Nord Pool June 2026 report: GB is 44 percent of intraday auction volume (SRC-1003, context). |
| MEC-0080 NPg FlexAdvance | `live`, no date | `live`, as of 2026-12-16 | NPg Procurement Report 2025-26 (May 2026) p.6, p.9 (SRC-1010): launched February 2026, "sought and have obtained a derogation", to be procured business-as-usual in 2026/27. Resolves the R-069 Q5 gap on the derogation; no tender result is reported, so the planned July 2026 tender (MIL-000161) is still unconfirmed. |

### Not confirmed (left as they are, with a context citation saying why)
- **MEC-0034 OTC financial** (`live`): the only source is the December 2023 Ofgem call for input (financial OTC "negligible", growing). The 2026 report does not split OTC financial from physical. No `status_as_of`.
- **MEC-0066 Nord Pool GB continuous** (`live`): the June 2026 Nord Pool report shows intraday continuous volume as Continental 80 / Nordics 18 / Baltics 2 percent, with no GB share, and the October 2026 GB article never mentions a continuous market. Neither shows it closed (GB could sit inside a region), neither shows it running. No `status_as_of`.
- **MEC-0069 NGED Restore** (`live`): every Restore column in NGED's 2025/26 Table 1 is blank and the 2026/27 statement does not list it. Not confirmed.
- **MEC-0089 SPEN OU-15** (`live`): SPEN's 2025/26 report (read from the Ofgem ZIP; the SPEN URL returns 403) shows a combined "Operational Utilisation & Variable Availability" product contracted at 33 kV (53 MW, 28 MWh dispatched) but not plain OU; the 2026/27 statement lists no OU product on its own.
- **MEC-0104 SSEN OU-2** (`live`): re-read SSEN 2025/26 report: 0 MW contracted; the 2026/27 statement lists OU but says SSEN is not procuring post-fault services. Unchanged.

## Core-field citations
All 13 rows now have a `supports` citation for every non-blank value of name, class, category, jurisdiction and commodity, and for direction except the rows below. New `supports` citations were added only where a source states the thing (class OTC bilateral from the DESNZ definition of OTC trading; ICE and EEX specification pages for the options and TB2; the DNO statements and reports for the DSO rows). MEC-0054's core fields were already cited by R-078, so nothing is duplicated.

Direction left without a `supports` citation (no source states it; context or no citation): MEC-0035 and MEC-0037 (`not_applicable` options; same convention as R-024 Q3), MEC-0069, MEC-0089, MEC-0104 (`both`; no DNO source gives a direction), and MEC-0033 (blank). MEC-0069 `category` `thermal_constraint` has only a context citation (see question 5). `acronym`: all 13 are blank except MEC-0019 (LCM, already cited); NESO's MW Dispatch page uses "MW Dispatch" only, so no acronym is proposed for MEC-0018.

## Corrections and edits (old value recorded in the edit files)
| File | Key | Column | Current | Proposed | Source |
|---|---|---|---|---|---|
| MECHANISM | MEC-0018 | status, status_as_of | blank, blank | live, 2026-12-16 | SRC-1000 |
| MECHANISM | MEC-0019 | status, status_as_of | live, blank | closed, 2026-12-16 | SRC-1001 |
| MECHANISM | MEC-0033, 0035, 0037, 0063, 0080 | status_as_of | blank (0035/0037: 2026-12-15) | 2026-12-16 | as in the table above |
| MECHANISM | MEC-0034, 0066, 0069, 0089, 0104 | record_status | draft | proposed | citations only; statuses unchanged |
| MILESTONE | MIL-000007 | date_status, source_id, notes | planned, SRC-0160 | actual, SRC-1001 | SRC-1001 p.3 |
| MILESTONE | MIL-000036 | date_status, source_id, notes | planned, SRC-0216 | actual, SRC-1004 | SRC-1004, SRC-1005 |
| MECHANISM_RELATIONSHIP | REL-0043 | notes | future-tense note | states the merger happened | SRC-1001 |
| DESCRIPTION | MEC-0018, 0019, 0035, 0037, 0054, 0063, 0080 | summary_paragraph | present text | one added or revised sentence each (own words) | as cited |

New MILESTONE rows: MIL-000360 (MEC-0063 `closed`, 2027-04-20, `planned`), MIL-000361 (MEC-0035 `launched`, 2026-09-28, `actual`), MIL-000362 (MEC-0037 `launched`, 2026-09-28, `actual`).

## Questions for the human, with recommendations
1. **MEC-0019 LCM `closed`?** Recommended: yes. NESO's November 2026 Q&A is a post-date primary statement that LCM has been merged into DFS from 7 October 2026, although the LCM and DFS web pages still use the future tense (stale pages). Alternative `optional/lcm_keep_live/` keeps `live`, sets `status_as_of` and leaves MIL-000007 and REL-0043 as they are.
2. **MEC-0063 planned `closed` milestone at 20 April 2027?** Recommended: yes, as `planned`. Nord Pool gives the go-live of N2EX IDA1 (which replaces the HHA), not the last HHA auction date. Alternative `optional/no_hha_closed_milestone/` drops MIL-000360.
3. **MEC-0035 (1xSeason option) launch as `actual`?** Recommended: yes. The circulars name UBS with the same first trading date and ICE's release announces "UK base electricity options" without naming the season option. Alternative `optional/ubs_launch_planned/` makes MIL-000361 `planned`.
4. **MEC-0033/0034 OTC statuses.** Recommended: accept `live` with a date for the physical row only (medium) and leave the financial row undated with its `live` unchanged. Follow-up in R-187.
5. **MEC-0069 category.** `thermal_constraint` is the project default for all DSO rows; Restore is a post-fault restoration product in the ENA definition. Recommended: leave, and decide a rule for all DSO families under R-186 rather than row by row.
6. **Unconfirmed `live` statuses (MEC-0066, 0069, 0089, 0104).** Recommended: keep `live` with no `status_as_of` (as the review queue already records) rather than blank them; they remain visibly unconfirmed. If you prefer the strict reading (store only what a source supports), blank the four statuses: that would be a follow-up edit, not drafted here.
7. **Description edits.** Seven one-sentence edits record the new facts; the MEC-0063 summary now says the auction is replaced in April 2027. Recommended: accept.

## Not drafted / follow-ups
- Search leads read only as summaries (not stored): NESO news (6 Aug 2026) said LCM is being transitioned into DFS; UKPN news pages on MW Dispatch going live returned HTTP 403 (added to `research/manual_sources/README.md`); the EEX press release for MEC-0054 does not name GB TB2 (R-179 covers the horizon).
- EPEX MEC-0057..0061 statuses (needs the July 2026 monthly results or a GB-IDA1 results page: manual sources README), the SEMOpx timings (settled in R-077) and MEC-0039 (already `closed`) are not part of this run's scope.
- New backlog items: R-184 (EPEX statuses), R-185 (N2EX IDA1/IDA2 rows and the April 2027 day-ahead 30-minute change), R-186 (DSO statuses MEC-0069/0089/0104 and the Restore category rule), R-187 (OTC rows: split, `pre_fault` `yes` on MEC-0033 looks wrong and is unsourced).

## Confidence and caveats
- MEC-0018 rests on a single slide deck; the slide is clear but the NESO page itself is silent. MEC-0019 rests on a Q&A answer; two NESO pages disagree in tense.
- The EEX volume release and ICE release do not name the exact contracts (TBx suite; "UK base electricity options"), which is why those citations are medium.
- The NPg, SPEN and NGED reports were read from the Ofgem SLC31E ZIP (22 June 2026); the SPEN URL in SRC-1011 returns 403 to automated clients.
- Summariser output was used only to find sources; every stored fact was read from the document itself (PDFs extracted locally, NESO and Nord Pool pages fetched raw).

## Sources
SRC-1000 https://www.neso.energy/document/381836/download; SRC-1001 https://www.neso.energy/document/389511/download; SRC-1002 https://support.nordpoolgroup.com/support/solutions/articles/8000130426-preparing-for-upcoming-changes-in-the-n2ex-market; SRC-1003 Nord Pool June 2026 market report PDF; SRC-1004 https://www.eex.com/en/newsroom/detail?tx_news_pi1%5Baction%5D=detail&tx_news_pi1%5Bcontroller%5D=News&tx_news_pi1%5Bnews%5D=15685&cHash=174cd5b4f5d4afa086a1f395c4e2778e; SRC-1005 https://www.eex.com/fileadmin/EEX/Markets/Power_Derivates_Market/Power_Renewables/20260917_EEX_-_TBx_Webinar.pdf; SRC-1006 https://www.ice.com/publicdocs/circulars/26138.pdf; SRC-1007 ICE news release 29 Sept 2026 (q4cdn PDF); SRC-1008 https://www.ice.com/publicdocs/clear_europe/circulars/C26058.pdf; SRC-1009 https://assets.publishing.service.gov.uk/media/6b181b6d8f1d95dc3c1041b8/SSSR_2026.pdf; SRC-1010 and SRC-1011 via https://www.ofgem.gov.uk/sites/default/files/2026-06/Procurement-reports-2025-2026.zip. Full URLs are in `research/drafts/R-099/SOURCES.csv`.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r099`, backup `research/backups/2026-12-16-pre-r099/`), main drafts only; Q1-Q7 decided by the main session as recommended (autonomous build mode). Validator 0 errors, 11 warnings.
