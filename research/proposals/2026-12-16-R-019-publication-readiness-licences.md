# Publication readiness: data licence, publisher reuse terms, wording check, notices
**Backlog item:** R-019 (licence, reuse terms and notices; the README, CITATION.cff, data dictionary and Zenodo release stay open as R-202)
**Status:** pending review
**Date:** 2026-12-16

## Summary
The dataset and static site are to be published openly. I read the terms of 17 publisher sites directly (a few more could not be read and are listed for manual download), checked the stored free text against the cited documents for copied wording, and drafted the licence, notices and `SOURCES.reuse_terms` text. Not legal advice; the points marked "risk" should get a quick human or legal look (R-200).

Dry run (`python scripts/apply_research.py --item R-019 --tag r019 --proposal <this file> --drafts research/drafts/R-019/approved --dry-run`): **validator 0 errors, 6 warnings (none new)**, CSV/ untouched. It would add 17 sources and 106 citations, make 105 `reuse_terms` edits (sources that said "not checked" or "no statement found" now carry the publisher's actual terms), and reword 25 records (19 citation notes, 2 descriptions, 3 milestone notes, 1 organisation note).

## 1. Recommended data licence
**Recommend CC BY 4.0 for the dataset (CSV, site text, documentation); keep MIT for code.** Attribution text is in `research/drafts/R-019/notices/ATTRIBUTION.txt`:
"GB Power Markets database, [version], [rights holder]. Licensed under CC BY 4.0. Contains public sector information licensed under the Open Government Licence v3.0."

| Option | For | Against | Verdict |
|---|---|---|---|
| CC BY 4.0 | Covers copyright and the EU/UK sui generis database right explicitly (v4.0). The OGL v3.0 says it is compatible with CC BY 4.0, so OGL-sourced facts mix in with no extra condition. Works with GitHub Pages, Zenodo DOIs and data catalogues. Attribution keeps the citations visible. | Not share-alike, so a re-user can close their derivative. | **Recommended** |
| ODbL 1.0 | Designed for databases; share-alike keeps derived databases open. | Share-alike on a database is a barrier to commercial and academic re-use and to merging into other datasets; needs a separate "contents" licence because the contents mix many sources; less familiar to site and Zenodo users. | Not recommended |
| CC0 | No friction. | No attribution, so provenance can be stripped; we cannot waive rights we do not hold in third-party material. | Not recommended |
| CC BY-NC | Would echo the non-commercial terms of Elexon, ENA and ICE. | Not open-definition compliant; blocks the open-data goal; does not bind anyone to the publishers' terms anyway. | Not recommended |

Reasons in one line: the dataset is our own selection, wording and structure over facts, so we can licence it; CC BY is the common open-data baseline, is compatible with the OGL material that makes up most of the sources, and keeps the "every value is cited" promise visible. The licence covers **our** rights only; it says so, and each publisher's documents stay under that publisher's terms.

Facts versus text: names, times, sizes, prices and dates are facts and carry no copyright; what a publisher can protect is its wording, layout and, for large systematic extractions, its database (the Companies House page cites the Database Regulations 1997, SI 1997/3032). We store individual facts with a citation, not whole tables, and the summaries are in our own words (see section 3). Short quotation with acknowledgement is a recognised exception in UK law (CDPA 1988 s.30), but I did not research it further.

## 2. Publisher reuse terms (read 2026-12-16 unless noted)
"Facts" = individual values with a citation. "Quotes" = quoted phrases. "Links" = the URL in SOURCES and on the site.

| Publisher (sources in SOURCES today) | What the terms say (own words) | Facts | Short quotes | Links | Page read |
|---|---|---|---|---|---|
| **DESNZ, DECC, BEIS, GOV.UK** (about 73) | Crown copyright, Open Government Licence v3.0 unless stated; OGL needs attribution ("Contains public sector information licensed under the Open Government Licence v3.0"), excludes logos, personal data and third-party rights; compatible with CC BY 4.0. | Yes | Yes | Yes | https://www.gov.uk/help/terms-conditions ; OGL text (new SRC-1216) |
| **Ofgem** (38) | Crown copyright, reusable under the OGL except logos and third-party material; embedding and hyperlinking are free. Third-party documents hosted on ofgem.gov.uk (e.g. DNO procurement statements, a DCUSA draft) are not covered. | Yes | Yes | Yes | https://www.ofgem.gov.uk/copyright (new SRC-1210) |
| **legislation.gov.uk / The National Archives** (16) | All content OGL v3.0 (plus EUR-Lex content under its own re-use decision). | Yes | Yes | Yes | https://www.legislation.gov.uk/help (footer, existing text) |
| **Companies House** (4) | Material it produces is Crown copyright under the OGL; no rules on use of public register information, but copyright in information a company filed stays with the company. | Yes | Yes | Yes | new SRC-1200 |
| **HMRC** (1, on GOV.UK) | As GOV.UK (OGL). | Yes | Yes | Yes | existing text |
| **NESO** (90) | Website terms: NESO owns the content; a personal print copy is allowed; no distribution or commercial exploitation beyond what law allows. **Data-portal datasets that name the NESO Open Data Licence v1.0 are OGL-based**: copy, adapt, exploit commercially, acknowledge "Supported by National Energy SO Open Data"; excludes third-party rights. | Yes | Short only | Yes | https://www.neso.energy/terms-and-conditions (new SRC-1209); https://www.neso.energy/data-portal/neso-open-licence (new SRC-1208) |
| **Elexon** (10) | Site notice: Elexon owns the copyright; materials may be browsed and downloaded "for the purpose only of the operation or participation" in the GB trading arrangements under the BSC, and **all commercial use is prohibited**. BSC documents carry an IPR notice (view, copy and use for participation or personal, academic or other non-commercial purposes; SRC-1062). **BMRS data has a separate open licence** allowing commercial use with the attribution "Contains BMRS data (c) Elexon Limited copyright and database right [year]" (we store no BMRS data). | Yes (risk, see Q2) | Phrases only | Yes | https://www.elexon.co.uk/disclaimer-and-reservation-of-rights/ (SRC-1205); BMRS licence (SRC-1206) |
| **EMR Settlement** (16) | Owner of the IP in its site; one copy and extracts for personal reference, unmodified, with authorship acknowledged; **links to the home page only, no framing**. (The LCCC site, lowcarboncontracts.uk/terms-of-use, is stricter: operational and internal business use only; not cited today.) | Yes | Phrases only | Home page only (risk, Q3) | https://www.emrsettlement.co.uk/terms-conditions/ (SRC-1211) |
| **Nord Pool** (14) | Owns the website content; use limited to trading on Nord Pool and analysis or research within the user's own firm; **republishing needs prior written consent**. Earlier text said "no statement found"; the terms page is now read. | Yes (risk) | Phrases only | Yes | https://www.nordpoolgroup.com/en/About-us/terms-and-conditions-for-useofwebsite/ (SRC-1207) |
| **ICE Futures Europe / ICE Clear Europe** (12) | Website terms: ICE owns the content including market data; personal non-commercial download only; no copying, compiling into databases or systematic retrieval without permission. | Yes (risk) | Phrases only | Yes | https://www.ice.com/terms-of-use (SRC-1202) |
| **EEX** (9) | Copyright in site content including databases is EEX AG's; no copying or distribution without prior written approval; one personal non-commercial copy allowed; commercial use needs express approval. | Yes (risk) | Phrases only | Yes | https://www.eex.com/en/disclaimer (SRC-1201) |
| **ECC (clearing)** (1) | Content may not be copied, linked, republished or distributed without written permission; one personal non-commercial copy allowed. | Yes (risk) | Phrases only | Yes | https://www.ecc.de/en/disclaimer (SRC-1215) |
| **EPEX SPOT** (5) | Legal notice **could not be read** (redirects to the home page; other pages reset connections). The market-results page footer (SRC-0401) says content is for internal use and commercial use needs EPEX approval. | Yes (risk) | Phrases only | Yes | not read; manual source row added (R-201) |
| **SEMOpx** (2) | Disclaimer page has no copyright or reuse clause. No licence found. | Yes | Phrases only | Yes | https://www.semopx.com/disclaimer/ (SRC-1214) |
| **NEMO Committee** (3) | "All rights reserved" (existing text). | Yes | Phrases only | Yes | existing |
| **ENA** (2) | Download and print for internal business, personal, network-innovation or non-commercial use; it expects CC BY NC for extracts; authorship acknowledged; commercial use needs a licence; deep links need attribution to ENA. | Yes | Phrases only | Yes with attribution | https://www.energynetworks.org/terms-and-conditions (SRC-1204) |
| **Northern Powergrid** (6) | Own personal non-commercial use only; not to be stored in another website or publication; **links need its consent**. | Yes | Phrases only | Consent (risk) | https://www.northernpowergrid.com/terms-and-conditions (SRC-1212) |
| **Electricity North West** (4) | Personal-reference copy and extracts; no commercial use without licence; **links to home page only**. | Yes | Phrases only | Home page only (risk) | https://www.enwl.co.uk/about-us/terms-and-conditions/ (SRC-1213) |
| **NGED (National Grid)** (5) | National Grid website terms: nothing reproduced or redistributed without written permission except one copy for own non-commercial offline viewing. The NGED DSO site footer links to these terms. | Yes | Phrases only | Yes | https://www.nationalgrid.co.uk/terms-and-conditions (SRC-1203) |
| **SSEN Distribution** (5) | Footer only: "All rights reserved". Terms page not found. | Yes | Phrases only | Yes | not found (R-201) |
| **SP Energy Networks** (2), **UK Power Networks** (3) | HTTP 403 to automated reads; **not established**. | Yes | Phrases only | Yes | manual rows added (R-201) |
| **DCUSA, Electron (Chaddenwych), UK Parliament** (1 each) | DCUSA footer "Copyright DCUSA"; Electron: no terms page found; Parliament pages unreachable. **Not established.** | Yes | Phrases only | Yes | manual rows added |
| **DNO PDF documents** | None of the DNO PDFs I could read carries its own licence notice; the site terms are the nearest statement. | | | | |

Not found or not read after this run: EPEX SPOT, SP Energy Networks, UK Power Networks, SSEN, DCUSA, UK Parliament, Electron. I did not guess for these. Fifteen sources still say "not established" in `reuse_terms` (SRC-0013, 0015, 0016, 0056, 0057, 0058, 0113, 0117, 0143, 0750, 0751, 0752, 0800, 0801, 1011); they are the R-201 list.

### What this means for the database
- **Facts:** keep storing facts with a citation. They are not protected as such, we take individual values, and OGL publishers explicitly allow reuse. The "participation only" and "internal use" wording of Elexon, Nord Pool, ICE, EEX, EPEX and ECC is a website-use term between the publisher and the reader; it does not by itself stop us stating a fact, but it is the reason for the cautions below.
- **Text:** keep summaries in our own words; no copying of passages from these publishers. Section 3 shows the stored text already is, apart from short runs.
- **Quotes:** keep to a few words in quotation marks, attributed to the source with a locator. The longest quoted string in `quote_or_note` today is 13 words (a EEX contract title); recommend a project cap of about 15 words and no quotation of whole sentences from the restricted publishers.
- **Links:** keep the URL as a citation reference but never frame, embed or hot-link a publisher's page, image or logo, and use `rel="noopener noreferrer"`. Publishers asking for home-page-only or consent-only links: EMR Settlement, Electricity North West, Northern Powergrid, ENA (Q3).
- **Data series:** keep to D15 (no high-frequency results). That also avoids the Elexon BMRS, NESO data portal and exchange data licences; if a series is ever stored, use the open licences (BMRS, NESO Open Data Licence) and carry their attribution statements.
- **Logos and trade marks:** the site uses none (the OGL and most terms exclude them).

## 3. Near-verbatim wording check
Method: all 3,688 free-text cells of 7 or more words (DESCRIPTION summaries, every `notes` column, CITATIONS `quote_or_note`) were compared word for word with the cited documents that returned readable text (249 of 303 cited sources, HTML and PDF; the other 54 were blocked, script-rendered or zip files and were not checked). Longest run of identical consecutive words found in any cell: **17**. 140 cell-and-document pairs share a run of 11 or more words, 156 share 10 or more.

Finding: the database is overwhelmingly in own words. The matches are short definitions, titles and statute phrases. Of those 140 pairs, I excluded those from OGL publishers (GOV.UK, TNA, legislation.gov.uk) as acceptable, and **reworded the 25 records in the 12-to-17-word range from restricted publishers** (drafts `*_edits.csv`):
- NESO TNUoS definition (SRC-0098, 17 and 16 words): CIT-002500 and description MEC-0123; also CIT-002508, CIT-001632, CIT-001637, and the response-auction notes CIT-008508, 008512, 008517, 008522 (SRC-0289/0295).
- Elexon BSC charges notes (SRC-0115): CIT-002511, CIT-002512.
- UK Power Networks participation guidance (SRC-0800): CIT-007057, 007064, 007073, 007082.
- NGED report (SRC-0043): MIL-000123..125 and CIT-003590..003592 (the 5-word quoted phrase "will cease in 2029" is kept, now with own wording around it).
- ENA definitions (SRC-0029): CIT-001350, CIT-001360.
- ICE UBS description MEC-0035 (12 words about the trading stop).
- NEMO Committee organisation note ORG-0043.
Not reworded: contract titles and product names (a EEX title is a name, not prose); 9-to-11-word runs; OGL-source matches. The 9-to-11 band (about 110 further pairs) and the 54 unreadable documents are a follow-up (R-203). Editing a row sets its `record_status` to `proposed` (all 8 touched description, milestone and organisation rows are already `proposed`).

## 4. Notices
Drafts in `research/drafts/R-019/notices/`:
- `ATTRIBUTION.txt`: short and long attribution, plus the conditional NESO and BMRS statements.
- `site_footer_and_licence_page.html`: footer for every page and a `licence.html` body (licence, source terms, OGL line, link policy, no-advice and no-endorsement notice, takedown contact).
- `README_licence_section.md`: licence table (CC BY 4.0 data, MIT code), credit line, what the data does and does not contain, unofficial notice, corrections route.
The current README has no licence section; `LICENSE` is MIT with the project owner as holder (placeholders `[version]`, `[rights holder]`, `[contact route]` are for the human). Do not apply these to the site or README until the licence decision (Q1) is made; building them in is R-202.

## 5. Drafts and changes (research/drafts/R-019/approved/)
| File | Content |
|---|---|
| `SOURCES.csv` | 17 new terms-page sources SRC-1200..1216 (primary, all read 2026-12-16), `reuse_terms` filled |
| `SOURCES_edits.csv` | 105 `reuse_terms` edits, grouped by publisher as in section 2 (largest: EMR Settlement 16, Nord Pool 14, ICE 11, Elexon 9, EEX 8); includes the 3 internal sources and SRC-1154/1250/1251 added by other runs since the survey began |
| `CITATIONS.csv` | 106 citations CIT-011000..011105 on `sources.reuse_terms`, each pointing at the terms page |
| `CITATIONS_edits.csv`, `DESCRIPTION_edits.csv`, `MILESTONE_edits.csv`, `ORGANISATIONS_edits.csv` | 25 rewordings (old text must match exactly; the dry run checks it) |
| `build_r019.py` | builder |
No new organisations (ORG-0110..0114 unused), no new codes, no structure change. The 15 "not established" statements are the correct stored answer until R-201 reads the pages; they are not guesses.

## 6. Questions (each with a recommendation)
1. **Licence.** CC BY 4.0 for data and text, MIT for code? **Recommend yes.**
2. **Elexon, ICE, Nord Pool, EEX, EPEX, ECC wording ("participation only", "internal use", "no republishing").** Proceed on the basis that we publish facts, own-word summaries and links, which these terms do not reach? **Recommend yes**, publish a takedown route (section 4), and send a short courtesy and permission note to Elexon, Nord Pool and ICE first (R-200). If any objects, remove the specific record text rather than the whole source.
3. **Deep links.** EMR Settlement and ENWL ask for home-page-only links, Northern Powergrid for consent, ENA for attribution. **Recommend keeping the deep-link URL in SOURCES and as a plain citation link** (a reference to a document is not framing or embedding; without it the claim is not checkable), noting this in `licence.html`, and asking those four for consent in the same R-200 note.
4. **Quote cap.** Adopt a cap of about 15 words per quotation and no whole-sentence quotes from restricted publishers? **Recommend yes**; a check can be added to the coverage release gate (R-203).
5. **`rights holder` name** in the attribution and licence: the `LICENSE` holder, or a project name? **Recommend a project name (e.g. "GB Power Markets project") with the LICENSE holder as legal owner;** the human decides.
6. **Apply** the drafts as written? **Recommend yes** (0 validator errors; the `*_edits` reword records already `proposed`).

## 7. Confidence and caveats
- Terms pages were read directly (HTML) except where stated; the Elexon notice and Nord Pool terms needed retries because the sites reset connections. Pages can change; `accessed_date`/"read" dates are 2026-12-16.
- I read only the clauses on copyright, use and linking, not every page of each terms document. Not legal advice.
- The wording check covers 249 of the 303 cited documents; the 54 that could not be read and any cell shorter than 7 words were not compared. A low threshold (7-word shingles) was used to find matches, so the 12-word line is a policy choice, not a legal test.
- The EPEX conclusion rests on a page footer, not the legal notice (confidence medium).
- Where an NGED/National Grid or Electron terms page applies to a given document was inferred from the site footer link only for NGED (stated in the text); the SSEN, SPEN, UKPN, DCUSA, Parliament and Electron entries are explicitly "not established".

## 8. New backlog items
R-200 (permissions and courtesy notes), R-201 (read blocked terms pages), R-202 (README, licence files, CITATION.cff, site notice, per-source reuse display, Zenodo), R-203 (wording sweep and release check).

## Applied

Data drafts applied 2026-12-16 with `scripts/apply_research.py` (tag `r019`, backup `research/backups/2026-12-16-pre-r019/`). Q4 and Q6 taken as recommended by the main session; Q1-Q3 and Q5 (licence choice, publisher contact, rights-holder name) left for the human: logged in research/review_queue.md. Notices not yet applied.
