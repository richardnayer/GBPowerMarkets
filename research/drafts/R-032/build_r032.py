#!/usr/bin/env python3
"""R-032: write the draft CSV files in this folder (final column names). Draft only; never touches CSV/."""
import csv
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def wr(name, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    for r in rows:
        w.writerow(r)
    with open(os.path.join(HERE, name), 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


LK = ['code', 'label', 'definition', 'source_id']
S42, S26, S29, S12 = 'SRC-0042', 'SRC-0026', 'SRC-0029', 'SRC-0012'

wr('LK_SOURCE_TYPE.csv', LK, [
    ['primary', 'Primary', 'The document comes from the body that makes the rule, runs the scheme or publishes the data it describes (regulator, system operator, code administrator, exchange, government, legislation).', S42],
    ['secondary', 'Secondary', 'The document reports or interprets a primary source (law-firm note, press report, academic paper). Use only as supporting context; the standing preference is a primary source. No row uses it yet.', S42],
    ['internal', 'Internal', 'A project document, such as a design proposal or a backup of earlier data. Its url may be a path inside this repository, and its publisher may be blank.', S42],
])
wr('LK_DOC_TYPE.csv', LK, [
    ['webpage', 'Web page', 'An ordinary web page or HTML section of a site, not a stand-alone document.', S42],
    ['service_terms', 'Service terms', 'Contract terms a provider signs to deliver a service, such as a framework agreement or service specification.', S42],
    ['rulebook', 'Rulebook', 'Rules that bind participants in a market or code: a code, rule set or market rules.', S42],
    ['contract_spec', 'Contract specification', 'An exchange or clearing house specification of a tradable contract (size, tick, delivery, settlement).', S42],
    ['consultation', 'Consultation', 'A published consultation or call for evidence.', S42],
    ['decision', 'Decision', 'A published decision, designation, direction or response to a consultation by a regulator, department or other authority.', S42],
    ['dataset', 'Dataset', 'A data file, register or data portal page whose main content is data.', S42],
    ['statute', 'Statute', 'An Act, Statutory Instrument or other legislation.', S42],
    ['other', 'Other', 'A document that fits none of the other types, for example a report, guidance document, presentation, factsheet or notice.', S42],
])
wr('LK_PRODUCT_FIT.csv', LK, [
    ['standard', 'Standard', 'A product defined in the Elexon Flexibility Market Rules on product definitions (FMR-PD Table 3), which DNOs are expected to use.', S26],
    ['legacy', 'Legacy', 'A product from the earlier Energy Networks Association active power product set (Sustain, Secure, Dynamic, Restore), which the FMR-PD standard products replace.', S29],
    ['non_standard', 'Non-standard', 'A DNO-specific product outside the FMR-PD standard set, offered under a derogation from the market rules.', S12],
])
wr('LK_PAYMENT_STRUCTURE.csv', LK, [
    ['utilisation_only', 'Utilisation only', 'The provider is paid only for energy delivered when instructed; there is no availability payment (FMR-PD Table 2, payment structure).', S26],
    ['availability_and_utilisation', 'Availability and utilisation', 'The provider is paid both to be available in an agreed window and for energy delivered when instructed (FMR-PD Table 2, payment structure).', S26],
    ['not_applicable', 'Not applicable', 'FMR-PD defines no value for this product, because it is a legacy or non-standard product outside Table 3. The payment structure of such a product is in its definition text.', S26],
])
wr('LK_AVAILABILITY_REFINEMENT.csv', LK, [
    ['not_allowed', 'Not allowed', 'The DNO cannot refine the availability it bought after trade, so availability payments are fixed at trade (FMR-PD Table 3).', S26],
    ['week_ahead', 'Week ahead', 'The DNO can refine the availability it needs up to a week before delivery (FMR-PD Table 3, Variable Availability products with 2 min, 15 min and day-ahead utilisation).', S26],
    ['month_ahead', 'Month ahead', 'The DNO can refine the availability it needs up to a month before delivery (FMR-PD Table 3, Variable Availability + Operational Utilisation week-ahead variant).', S26],
    ['not_applicable', 'Not applicable', 'No availability is bought (utilisation-only standard products), or FMR-PD defines no value because the product is legacy or non-standard.', S26],
])
wr('LK_UTILISATION_INSTRUCTION_TIMING.csv', LK, [
    ['at_trade', 'At trade', 'The utilisation is fixed when the trade is agreed, so no later instruction is needed (FMR-PD Table 3: Scheduled Utilisation and Peak Reduction).', S26],
    ['real_time', 'Real time', 'The DNO instructs utilisation in real time, and the provider must respond within the variant maximum response time (FMR-PD Table 3).', S26],
    ['operational_day_ahead', 'Operational, day ahead', 'The DNO confirms utilisation operationally the day before delivery (FMR-PD Table 3, day-ahead variants).', S26],
    ['operational_week_ahead', 'Operational, week ahead', 'The DNO confirms utilisation operationally the week before delivery (FMR-PD Table 3, week-ahead variants).', S26],
    ['not_applicable', 'Not applicable', 'FMR-PD defines no value for this product, because it is a legacy or non-standard product outside Table 3.', S26],
])

wr('LK_ORG_TYPE_additions.csv', LK, [
    ['registry', 'Public registry', 'A public body that keeps an official register and makes it available to the public, for example the register of companies.', 'SRC-0140'],
    ['official_publisher', 'Official publisher', 'A government body that is the official archive or publisher of legislation and other state records.', 'SRC-0141'],
    ['contractual_body', 'Contractual body', 'A body formed by contract among member organisations to coordinate common tasks; it has no legal personality of its own.', 'SRC-0142'],
    ['code_company', 'Code company', 'The company that is named as a party to an industry code agreement and carries its legal framework. It is not necessarily the body that provides the code secretariat.', 'SRC-0143'],
    ['legislature', 'Legislature', 'A law-making assembly and its administration, which also publishes its proceedings and statements.', 'SRC-0145'],
])

ORG_H = ['org_id', 'name', 'short_name', 'org_type', 'parent_org_id', 'url', 'valid_from', 'valid_to', 'predecessor_org_id',
         'registry_id', 'source_id', 'notes', 'record_status', 'last_verified_date', 'last_verified_by']


def org(i, name, short, typ, url, reg, src, notes):
    return [i, name, short, typ, '', url, '', '', '', reg, src, notes, 'proposed', '', '']


wr('ORGANISATIONS_additions.csv', ORG_H, [
    org('ORG-0041', 'Companies House', '', 'registry', 'https://www.gov.uk/government/organisations/companies-house', '', 'SRC-0140',
        'Executive agency that incorporates and dissolves limited companies and keeps the public register (SRC-0140). Publisher of SRC-0002.'),
    org('ORG-0042', 'The National Archives', 'TNA', 'official_publisher', 'https://www.nationalarchives.gov.uk', '', 'SRC-0141',
        'Non-ministerial department and official government archive and publisher. Manages legislation.gov.uk on behalf of HM Government (SRC-0141). Publisher of the legislation.gov.uk sources.'),
    org('ORG-0043', 'All NEMO Committee', 'NEMO Committee', 'contractual_body', 'https://www.nemo-committee.eu', '', 'SRC-0142',
        'Contractual decision-making body without legal personality, formed by the appointed representatives of each nominated electricity market operator (NEMO); coordinates the common tasks of single day-ahead and intraday coupling (SRC-0142).'),
    org('ORG-0044', 'DCUSA Limited', 'DCUSA Ltd', 'code_company', '', 'GB-COH-05812381', 'SRC-0143',
        'Company incorporated in England and Wales, registered number 5812381, named in the Distribution Connection and Use of System Agreement as the party alongside the distributors and suppliers (SRC-0143; number and incorporation date 10 May 2006 in SRC-0144). Not the code secretariat: Ofgem names ElectraLink as DCUSA Secretariat (SRC-0146).'),
    org('ORG-0045', 'UK Parliament', '', 'legislature', 'https://www.parliament.uk', '', 'SRC-0145',
        'House of Commons, House of Lords and the monarch (SRC-0145; wording taken from a search-engine extract because parliament.uk returned HTTP 403 to automated fetches; a human should open the page). Publisher of Hansard written statements (SRC-0117).'),
])

SRC_H = ['source_id', 'title', 'publisher', 'url', 'source_type', 'doc_type', 'version_or_date', 'accessed_date', 'archive_url', 'notes', 'reuse_terms']
OGL = 'GOV.UK says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown copyright).'
OFG = 'terms not checked in this run (R-019); Ofgem website content is normally published under the Open Government Licence.'
wr('SOURCES_additions.csv', SRC_H, [
    ['SRC-0140', 'Companies House (GOV.UK organisation page)', 'ORG-0041', 'https://www.gov.uk/government/organisations/companies-house', 'primary', 'webpage', '', '2026-11-24', '', 'Page describes Companies House as an executive agency, sponsored by a government department, that incorporates and dissolves limited companies and registers and publishes company information. Read for R-032 (ORG-0041).', OGL],
    ['SRC-0141', 'legislation.gov.uk: About us', 'ORG-0042', 'https://www.legislation.gov.uk/about-us', 'primary', 'webpage', '', '2026-11-24', '', "Site is managed by The National Archives on behalf of HM Government; publishing UK legislation is part of the remit of the Keeper of Public Records as King's Printer; The National Archives is described as a non-ministerial department and the official archive and publisher for the UK government. Read for R-032 (ORG-0042).", 'legislation.gov.uk says all content is available under the Open Government Licence v3.0 except where otherwise stated (Crown and database right); https://www.legislation.gov.uk/help'],
    ['SRC-0142', 'All NEMO Committee: NEMOs and the NEMO Committee', 'ORG-0043', 'https://nemo-committee.eu/nemo_committee', 'primary', 'webpage', '', '2026-11-24', '', 'Page states that the All NEMO Committee is a contractual decision-making body without legal personality, formed by the appointed representatives of each NEMO, and that NEMOs cooperate on a contractual basis (no joint venture or formal business organisation). Read for R-032 (ORG-0043).', 'Site footer: "All rights reserved" (All NEMOs Committee). Facts only; paraphrased.'],
    ['SRC-0143', 'Ofgem consultation annex 4: draft Distribution Connection and Use of System Agreement (DCUSA)', 'ORG-0008', 'https://www.ofgem.gov.uk/sites/default/files/docs/2008/11/annex-4-dcusa_0.pdf', 'primary', 'other', '2008-11', '2026-11-24', '', 'Draft (2008) text of the agreement: parties (1) the distributors and suppliers and (2) DCUSA LIMITED; definition "DCUSA Ltd" means DCUSA Limited, a company incorporated in England and Wales with registered number 5812381; form of accession deed names DCUSA Ltd. Draft text, so the current agreement should be checked.', OFG],
    ['SRC-0144', 'Companies House register: search results for DCUSA LIMITED', 'ORG-0041', 'https://find-and-update.company-information.service.gov.uk/search/companies?q=DCUSA+LIMITED', 'primary', 'dataset', '', '2026-11-24', '', 'Search result lists DCUSA LIMITED, company number 05812381, incorporated on 10 May 2006. Company status not read.', 'terms not checked in this run (R-019).'],
    ['SRC-0145', 'UK Parliament: What is the role of Parliament?', 'ORG-0045', 'https://www.parliament.uk/about/how/role/', 'primary', 'webpage', '', '2026-11-24', '', 'NOT OPENED: the page returned HTTP 403 to automated fetches. The content summarised (Parliament is made up of the House of Commons, the House of Lords and the monarch, and makes law and scrutinises government) comes from a search-engine extract of parliament.uk pages. A human must open the page before ORG-0045 is accepted.', 'Open Parliament Licence expected; not checked (R-019).'],
    ['SRC-0146', 'Ofgem: decision to designate the DCUSA Secretariat (19 November 2024)', 'ORG-0008', 'https://www.ofgem.gov.uk/sites/default/files/2024-11/Authority_decision_to_designate_DCUSA_Secretariat.pdf', 'primary', 'decision', '2024-11-19', '2026-11-24', '', 'Letter to ElectraLink Limited: designates the DCUSA Secretariat (ElectraLink) to raise change proposals under DCUSA (DCP417). Shows that the secretariat is ElectraLink, not DCUSA Limited.', OFG],
])

# publisher edits to existing SOURCES rows (the apply step writes one set_value per row)
LEG = 'legislation.gov.uk (The National Archives)'
edits = [('SRC-0002', 'Companies House', 'ORG-0041')]
edits += [(s, LEG, 'ORG-0042') for s in ['SRC-0051', 'SRC-0052', 'SRC-0053', 'SRC-0073', 'SRC-0079', 'SRC-0081',
                                          'SRC-0083', 'SRC-0084', 'SRC-0095', 'SRC-0105', 'SRC-0106', 'SRC-0107']]
edits += [('SRC-0054', 'NEMO Committee', 'ORG-0043'), ('SRC-0055', 'NEMO Committee', 'ORG-0043'),
          ('SRC-0113', 'DCUSA', 'ORG-0044'), ('SRC-0117', 'UK Parliament', 'ORG-0045'),
          ('SRC-0042', 'This project', ''), ('SRC-0061', 'This project', '')]
wr('SOURCES_publisher_edits.csv', ['source_id', 'field_name', 'old_value', 'new_value', 'reason'],
   [[s, 'publisher', old, new, 'R-032 D1: publisher is a strict foreign key to ORGANISATIONS; blank only for internal sources']
    for s, old, new in edits])

CIT_H = ['citation_id', 'table_name', 'record_key', 'field_name', 'source_id', 'locator', 'support', 'confidence', 'quote_or_note']
n = [799]


def cit(t, k, f, s, loc, sup, conf, note):
    n[0] += 1
    return ['CIT-%06d' % n[0], t, k, f, s, loc, sup, conf, note]


wr('CITATIONS.csv', CIT_H, [
    cit('organisations', 'ORG-0041', 'org_type', 'SRC-0140', 'page text', 'supports', 'high', 'Companies House registers company information and makes it public; it is an executive agency.'),
    cit('organisations', 'ORG-0042', 'org_type', 'SRC-0141', 'About Us section', 'supports', 'high', 'The National Archives is the official archive and publisher for the UK government and manages legislation.gov.uk.'),
    cit('organisations', 'ORG-0043', 'org_type', 'SRC-0142', 'section on the All NEMO Committee', 'supports', 'high', 'Contractual decision-making body without legal personality, formed by NEMO representatives.'),
    cit('organisations', 'ORG-0044', 'org_type', 'SRC-0143', 'definitions list; parties page; accession deed form', 'supports', 'medium', 'DCUSA Ltd is a named party to the agreement, separate from the distributors and suppliers; the text is a 2008 draft.'),
    cit('organisations', 'ORG-0044', 'registry_id', 'SRC-0144', 'search result', 'supports', 'high', 'Company number 05812381, incorporated 10 May 2006.'),
    cit('organisations', 'ORG-0044', 'registry_id', 'SRC-0143', 'definitions list', 'supports', 'medium', 'Same registered number 5812381 in the 2008 draft agreement.'),
    cit('organisations', 'ORG-0044', 'notes', 'SRC-0146', 'whole letter', 'supports', 'high', 'ElectraLink is the DCUSA Secretariat designated by Ofgem in 2024.'),
    cit('organisations', 'ORG-0045', 'org_type', 'SRC-0145', 'page not opened (HTTP 403)', 'supports', 'low', 'Parliament is the Commons, the Lords and the monarch; wording from a search extract, so only partly verified.'),
])
print('drafts written to', HERE)
