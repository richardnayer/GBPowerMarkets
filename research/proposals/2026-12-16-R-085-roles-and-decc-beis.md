# R-085 operator roles for the R-064 schemes, with R-145 (DECC, BEIS, NGET)
**Backlog items:** R-085, R-145
**Status:** pending review
**Date:** 2026-12-16

## Summary
The R-066 coverage report listed seven mechanisms with no operator or delivery body. Primary sources name a body for five of them (MEC-0113, 0114, 0115, 0124, 0129); none names one for the two planned schemes (MEC-0121, 0122), so those stay open. R-145 is done at the same time: DECC, BEIS and National Grid Electricity Transmission plc are added as organisations, DESNZ gets its start date and predecessor, and 29 sources published by DECC or BEIS (R-065 and R-067) are repointed from DESNZ. First rates were not drafted: most of the "12 without values" are now covered by R-052 and others (9 mechanisms remain, see R-199), and the backlog item leaves rate histories to R-045/R-050/R-051. `research/manual_sources/` held nothing relevant; the LCCC website returns 403 (added to the manual-sources table, R-196). Drafts: `research/drafts/R-085/` (builder `build_r085.py`; `approved/` built with no options).

| Count | Value |
|---|---|
| New ORGANISATIONS | 3: ORG-0105 DECC, ORG-0106 BEIS, ORG-0107 National Grid Electricity Transmission plc |
| New LK_ORG_TYPE code | `transmission_licensee` (definition cites SRC-0003, the Ofgem licensee list) |
| Edits | ORGANISATIONS ORG-0007 (`valid_from` 2023-02-07, `predecessor_org_id` ORG-0106, notes); SOURCES `publisher` on 29 rows (8 to ORG-0105, 21 to ORG-0106) |
| New SOURCES | 10 (SRC-1150..1159), all primary, reuse terms recorded |
| New MECHANISM_ORG_ROLE | 11 (MOR-001150..001160): 3 for LCCC, 6 DNO groups, 1 ESC, 1 NGET (AR2) |
| New CITATIONS | 79 in the main drafts (CIT-010500..); 6 more in `optional/` |
| Dry run | `apply_research.py --dry-run` on `approved/`: validator 0 errors, 6 warnings (was 11: the five X13 warnings for MEC-0113, 0114, 0115, 0124 and 0129 are gone; none new). Each optional folder dry-run clean (0 errors, 6 warnings). |

No PAR, MIL, ELG, REL, SUB, ORD, MEC or DWN ids used.

## Organisations (R-145)
| Row | Dates | Basis |
|---|---|---|
| ORG-0105 DECC | `valid_to` 2016-07-13; `valid_from` blank | DECC's responsibilities were transferred to BEIS on 14 July 2016 (BEIS Consumer-Funded Policies Report, SRC-1152, footnote 1); GOV.UK DECC page (SRC-1150). Formation date not found in a primary source, so blank (R-198). |
| ORG-0106 BEIS | `valid_from` 2016-07-14, `valid_to` 2023-02-06, predecessor ORG-0105 | Same footnote; BEIS Annual Report 2022-23 (SRC-1153): on 7 February 2023 its responsibilities were split and it was placed in abeyance; GOV.UK page SRC-1151. |
| ORG-0107 NGET | no dates, `registry_id` GB-COH-02366977 | Companies House (SRC-1154) and the Ofgem licensee list (SRC-0003). Not the same company as NESO. |
| ORG-0007 DESNZ (edit) | `valid_from` 2023-02-07, predecessor ORG-0106 | SRC-1153. The predecessor link covers the energy functions only (BEIS also became DSIT and DBT). Validator X6 (predecessor ends before successor starts) passes. |

Dates follow the ORG-0002 convention: `valid_to` is the day before the successor's `valid_from`. The day-level dates come from the "transferred on 14 July 2016" footnote and the "announced on 7 February 2023" statement; both are `medium` confidence because the sources describe the transfer and announcement rather than quoting a legal commencement.

## Source publisher repoints
Only sources whose GOV.UK publication page lists the originating department, or whose own text names it, were moved.
- **ORG-0105 DECC (8):** SRC-0500 (the PDF says "DECC has today ... published", although GOV.UK has since re-tagged the page to DESNZ and BEIS; `medium`), 0506, 0507, 0513, 0519, 0650, 0651, 0668 (pages tagged DECC; `high`).
- **ORG-0106 BEIS (21):** the AR2 to AR4 results, round notices and agreements (SRC-0501..0503, 0508..0510, 0514..0516), the DPA business-model summary (SRC-0087, Nov 2022), and the auction monitor reports SRC-0652..0660, 0667, 0669. GOV.UK now tags most of these DESNZ as well as BEIS; the document dates fall within 14 July 2016 to 6 February 2023. Confidence `high` where the page lists BEIS and the date is clear, `medium` for the rest (reason in each citation).
- **Left alone:** SRC-0661 and 0662 (February 2023, after the split), SRC-0504, 0505, 0511, 0512, 0517, 0518 (DESNZ), and the live collections SRC-0022 (Capacity Market) and SRC-0086 (Hinkley Point C), which span departments (R-198).

## Roles (R-085)
| Role row | Mechanism | Holder | Source and basis |
|---|---|---|---|
| MOR-001150 operator | MEC-0113 HPC CfD | LCCC | HPC CfD (SRC-1155): LCCC is the CfD Counterparty and the Counterparty or its appointed provider carries out settlement (calculation, invoicing, payment, collateral). `medium` (the "operator" label is ours). |
| MOR-001151 operator | MEC-0114 Sizewell C RAB | LCCC | GOV.UK Sizewell C RAB page (SRC-1156): revenues are collected from suppliers by LCCC. `high`. Same treatment as MEC-0133. |
| MOR-001152 operator | MEC-0115 DPA | LCCC | DPA standard terms (SRC-1157): settlement activities sit with the DPA Counterparty or its appointed provider; LCCC is the Counterparty (SRC-0087). `medium`. |
| MOR-001153..1158 operator | MEC-0124 DUoS | NGED, Northern Powergrid, SPEN, SPENW, SSEN, UKPN (ORG-0014, 0016, 0017, 0018, 0020, 0021) | Ofgem guidance OFG1164 (SRC-1158): DUoS charges are levied by DNOs; annual charging statements under DCUSA 19.1A. `high`. |
| MOR-001159 operator | MEC-0129 CM supplier charge | ESC (ORG-0006) | SI 2014/3354 reg 6 (SRC-1159): the charge and monthly payments go to the Settlement Body; EMR Settlement says ESC is the Settlement Body (SRC-0020). `high`. |
| MOR-001160 delivery_body | MEC-0031, SUB-000201 (AR2) | NGET (ORG-0107) | AR2 round notice (SRC-0508) was given to NGET and LCCC. `medium`: the notice does not use the title "delivery body". |

Not drafted: MEC-0121 (factsheet says only "a counterparty will be appointed") and MEC-0122 (consultation names NESO and LCCC only for the existing CfD) have no named holder (R-197). No settlement-agent roles were added for HPC or the DPA because the settlement provider is not named in the text read (R-196).

## Questions for the human (recommendations in bold)
1. **Q1. "Operator" for LCCC on MEC-0113, 0114 and 0115.** The sources describe LCCC as counterparty that settles or collects; "operator" is the label already used for LCCC on the levies MEC-0127 and MEC-0133. **Apply** (clears X13). Alternative: leave these three without an operator and accept the X13 warnings.
2. **Q2. DUoS operator at group or licence level.** Drafted at group level (6 rows), matching the DSO product roles. **Keep group level.** The licensee level would be 14 rows (ORG-0022..0035); say if you want it.
3. **Q3. New org type `transmission_licensee`.** Needed for NGET; no existing type fits. **Apply** (definition sourced to SRC-0003). Alternative: type NGET `system_operator`, but it is a transmission owner today.
4. **Q4. AR3 to AR6 delivery-body roles (previously held from R-065 Q5).** They are redundant: the family row MOR-000059 already names NESO as delivery body for the whole scheme and ORG-0001 is the same company as ORG-0002. **Do not apply** (`optional/ar3_ar6_eso_roles/`, dated to the end of the ORG-0002 name, dry-run clean, if you want the sub-market detail anyway).
5. **Q5. AR1 delivery body.** The AR1 budget notice says only "National Grid, EMR Delivery Body" and the outcome says "National Grid"; NGET is an inference from AR2. **Do not apply** (`optional/ar1_nget_role/`, confidence `low`). Standing preference is to store only what a source supports.
6. **Q6. DESNZ predecessor link.** BEIS has three successors; the link is recorded on DESNZ only and says so in the notes. **Apply.**
7. **Q7. Source repoints with `medium` confidence (SRC-0500 and the BEIS-era documents re-tagged to DESNZ on GOV.UK).** **Apply all 29**; each citation states the basis. If you want only the `high` rows, drop the `medium` edits from `SOURCES_edits.csv`.

## Confidence and caveats
- Nothing is `verified`; all new rows are `proposed`. No `low` citation in the main drafts.
- The LCCC site could not be read, so LCCC's own description of its role and the executed DPA are not used.
- DECC `valid_from` is blank (no primary source read). The day-level dates for the DECC/BEIS transfer and the DESNZ start are from a transfer footnote and an announcement statement.
- The GOV.UK content API (organisation tags) was used to see which departments a publication page lists; it is a view of current tagging, so the document date was also checked.

## Applied

Applied 2026-12-16 with `scripts/apply_research.py` (tag `r085`, backup `research/backups/2026-12-16-pre-r085/`), main drafts only; Q1-Q7 decided by the main session as recommended (autonomous build mode). Validator 0 errors, 6 warnings.
