#!/usr/bin/env python3
"""R-089: write the draft lookups, rows and schema fragment for the structure completeness check.

  python research/drafts/R-089/build_r089.py

Writes into research/drafts/R-089/ only (never CSV/). Every file is UTF-8 with a BOM and CRLF, like CSV/.
The content follows the recommended option of each decision in
research/proposals/2026-11-24-R-089-structure-completeness.md (D1-D16). apply_r089_test.py applies it to a
scratch copy of CSV/.

Sources: domain codes cite the primary source read on 2026-11-24 (SRC-0122..SRC-0128). Structural codes
(milestone types, date precision and status, the two new relationship types) cite SRC-0129, this run's
internal design decision, as R-001's structural codes cite SRC-0042.
"""
import csv
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LK = os.path.join(HERE, 'lookups')
LK_HEAD = ['code', 'label', 'definition', 'source_id']
TODAY = '2026-11-24'


def wr(path, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    for r in rows:
        w.writerow([r.get(h, '') for h in header] if isinstance(r, dict) else r)
    with open(path, 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


# ------------------------------------------------------------------------------------------------
# SOURCES (SRC-0122..SRC-0129; range reserved for R-089: SRC-0122..SRC-0139)
# ------------------------------------------------------------------------------------------------
SRC_HEAD = ['source_id', 'title', 'publisher', 'url', 'source_type', 'doc_type', 'version_or_date',
            'accessed_date', 'archive_url', 'notes', 'reuse_terms']
OGL_LEG = ('legislation.gov.uk says all content is available under the Open Government Licence v3.0 except '
           'where otherwise stated (Crown and database right); https://www.legislation.gov.uk/help')
ICE_TERMS = 'terms not checked in this run (R-019).'
NESO_TERMS = ('NESO website terms (https://www.neso.energy/terms-and-conditions) reserve the intellectual '
              'property in site content; copies for own use only. Facts and links only; definitions are '
              'paraphrased.')
SOURCES = [
    ['SRC-0122', 'Contracts for Difference Allocation Rounds 7 and 7a: Contract Allocation Framework, 2025',
     'ORG-0007', 'https://assets.publishing.service.gov.uk/media/6880ff3f9fab8e2e86160f7a/ar7-contract-allocation-framework.pdf',
     'primary', 'rulebook', '2025-07', TODAY, '',
     'Schedule 3 (PDF p.63) lists the CfD Technology Types: ACT, Anaerobic Digestion (>5 MW), Dedicated Biomass '
     'with CHP, Energy from Waste with CHP, Floating Offshore Wind, Geothermal, Hydro (>5 MW and <50 MW), Landfill '
     'Gas, Offshore Wind, Onshore Wind (>5 MW), Remote Island Wind (>5 MW), Sewage Gas, Solar PV (>5 MW), Tidal '
     'Stream, Wave. PDF p.53 defines Technology Type (the unit\'s Facility Generation Technology, or Offshore Wind '
     'Scotland where specified). PDF p.48: Floating Offshore Wind CFD Unit has the meaning in Regulation 27ZA(2). '
     'Used for LK_TECHNOLOGY (R-089).',
     'Crown copyright 2025; licensed under the Open Government Licence v3.0 except where otherwise stated '
     '(PDF p.2).'],
    ['SRC-0123', 'Regulation (EU) No 648/2012 (UK EMIR, as retained), Article 2: definitions',
     'legislation.gov.uk (The National Archives)', 'https://www.legislation.gov.uk/eur/2012/648/article/2',
     'primary', 'statute', '2026-11-24 (revised text as viewed)', TODAY, '',
     'Point (1): a CCP interposes itself between the counterparties to contracts traded on one or more '
     'financial markets, becoming the buyer to every seller and the seller to every buyer. Point (3): clearing '
     'establishes positions and makes sure that collateral is available to secure the exposures. Used for the '
     'clearing_house role and org type (R-089).', OGL_LEG],
    ['SRC-0124', 'UK Base Electricity Options, product 83049946', 'ORG-0013',
     'https://www.ice.com/products/83049946/UK-Base-Electricity-Options', 'primary', 'contract_spec', '',
     TODAY, '',
     'ICE Futures Europe contract UBL: European-style option; at expiry one lot exercises into one lot of UK Base '
     'Electricity Futures (Gregorian); options one tick or more in the money are exercised automatically unless '
     'abandoned, the rest expire worthless; trading ceases five calendar days before the contract month; clearing '
     'venue ICEU. Used for LK_INSTRUMENT_TYPE option and LK_EXERCISE_STYLE european (R-089).', ICE_TERMS],
    ['SRC-0125', 'UK Peak Electricity Future (Gregorian), product 20799523', 'ORG-0013',
     'https://www.ice.com/products/20799523/UK-Peak-Electricity-Future-Gregorian', 'primary', 'contract_spec',
     '', TODAY, '',
     'ICE Futures Europe contract UPL: physical delivery on a continuous peakload basis, 07:00 to 19:00 London '
     'local time, Monday to Friday; physical settlement; clearing venue ICEU; open contracts marked to market '
     'daily with variation margin under the ICE Clear Europe Clearing Rules. Used for LK_LOAD_SHAPE peakload and '
     'LK_INSTRUMENT_TYPE future (R-089).', ICE_TERMS],
    ['SRC-0126', 'Imbalance Pricing (Elexon)', 'ORG-0003', 'https://elexon.co.uk/settlement/imbalance-pricing',
     'primary', 'webpage', '', TODAY, '',
     'A party whose contracted volume differs from its metered volume is in imbalance and pays or receives '
     'imbalance charges; System Sell Price and System Buy Price are the cash-out (energy imbalance) prices, set '
     'for each half-hour settlement period; there is now a single price calculation (SBP = SSP); the prices '
     'reflect the Balancing Mechanism bids and offers the system operator accepts, and reserve scarcity. Used for '
     'the imbalance_settlement class (R-089).',
     'Elexon terms page did not load in earlier runs; not checked (R-019).'],
    ['SRC-0127', 'The Greenhouse Gas Emissions Trading Scheme Auctioning Regulations 2021 (SI 2021/484), contents',
     'legislation.gov.uk (The National Archives)', 'https://www.legislation.gov.uk/uksi/2021/484/contents',
     'primary', 'statute', '2021', TODAY, '',
     'Contents page only (regulation 4 returned HTTP 502): bids and the auction clearing price (regs 5-7), the '
     'auction calendar and annual volumes (regs 8-10), the auctioneer (regs 20-21) and the auction platform '
     '(regs 22-23); reg 3: the UK ETS authority is all the national authorities. Used for the allowance_auction '
     'class (R-089).', OGL_LEG],
    ['SRC-0128', 'Quick Reserve (NESO web page)', 'ORG-0001',
     'https://www.neso.energy/industry-information/balancing-services/reserve-services/quick-reserve', 'primary',
     'webpage', '', TODAY, '',
     'NESO page for Positive and Negative Quick Reserve: what the service is for, participation, service '
     'parameters, IT integration (OBP), current Quick Reserve Procurement Rules v4 and Service Terms. Slow '
     'Reserve appears only as a link. Was a description.useful_references URL for MEC-0010..0013 (R-040, '
     'moved by R-089).', NESO_TERMS],
    ['SRC-0129', 'R-089 Structure completeness check before research (internal design decision)', 'This project',
     'research/proposals/2026-11-24-R-089-structure-completeness.md', 'internal', 'other', '2026-11-24', TODAY,
     '', 'Internal vocabulary decisions for structural codes added by R-089 (milestone types, date precision, '
     'date status, relationship types part_of and price_derived_from). Path is relative to the repository root.',
     ''],
]

# ------------------------------------------------------------------------------------------------
# Lookups
# ------------------------------------------------------------------------------------------------
LOOKUPS = {}
LOOKUPS['LK_TECHNOLOGY'] = [  # D2; all from the AR7/AR7a Contract Allocation Framework, Schedule 3
    ['act', 'Advanced conversion technology (ACT)', 'Generation from gas or liquid made by gasifying or pyrolysing biomass or waste. A CfD technology type.', 'SRC-0122'],
    ['anaerobic_digestion', 'Anaerobic digestion', 'Generation from gas made by the anaerobic digestion of material, other than landfill or sewage gas. The CfD framework lists it for stations above 5 MW.', 'SRC-0122'],
    ['dedicated_biomass_chp', 'Dedicated biomass with CHP', 'A biomass-fuelled station that also supplies useful heat (combined heat and power). A CfD technology type.', 'SRC-0122'],
    ['energy_from_waste_chp', 'Energy from waste with CHP', 'A station generating from waste that also supplies useful heat (combined heat and power). A CfD technology type.', 'SRC-0122'],
    ['floating_offshore_wind', 'Floating offshore wind', 'Offshore wind that qualifies as a floating offshore wind unit under the CfD Allocation Regulations. The CfD treats it as a technology type separate from fixed-bottom offshore wind.', 'SRC-0122'],
    ['geothermal', 'Geothermal', 'Generation from naturally occurring heat below ground. A CfD technology type.', 'SRC-0122'],
    ['hydro', 'Hydro', 'Hydroelectric generation. The CfD framework lists it for stations above 5 MW and below 50 MW.', 'SRC-0122'],
    ['landfill_gas', 'Landfill gas', 'Generation from gas given off by landfill sites. A CfD technology type.', 'SRC-0122'],
    ['offshore_wind', 'Offshore wind', 'Wind generation at sea on fixed-bottom foundations. In the CfD this technology type also covers units notified as Offshore Wind Scotland for most allocation rules.', 'SRC-0122'],
    ['onshore_wind', 'Onshore wind', 'Wind generation on land. The CfD framework lists it for stations above 5 MW.', 'SRC-0122'],
    ['remote_island_wind', 'Remote island wind', 'Onshore wind on remote islands, which the CfD treats as a separate technology type (stations above 5 MW).', 'SRC-0122'],
    ['sewage_gas', 'Sewage gas', 'Generation from gas given off by sewage treatment. A CfD technology type.', 'SRC-0122'],
    ['solar_pv', 'Solar photovoltaic', 'Generation from solar radiation captured by photovoltaic panels. The CfD framework lists it for stations above 5 MW.', 'SRC-0122'],
    ['tidal_stream', 'Tidal stream', 'Generation from tidal stream currents. A CfD technology type.', 'SRC-0122'],
    ['wave', 'Wave', 'Generation from waves. A CfD technology type.', 'SRC-0122'],
]
LOOKUPS['LK_ZONE'] = []  # D3: header only; research adds each zone with its source
LOOKUPS['LK_INSTRUMENT_TYPE'] = [  # D6
    ['future', 'Futures contract', 'A standard contract listed on an exchange to buy or sell electricity over a stated later delivery period at the traded price. It is cleared by a clearing house, and open positions are marked to market every day.', 'SRC-0125'],
    ['option', 'Option', 'A contract that its holder may exercise at expiry into an underlying contract (for ICE UK base electricity options, one lot of the matching futures contract). Options in the money are exercised automatically unless abandoned; the rest expire worthless.', 'SRC-0124'],
    ['forward', 'Forward contract', 'A contract agreed now to deliver electricity over a later period, such as a month or a quarter, traded directly between two parties or through a broker rather than on an exchange.', 'SRC-0041'],
]
LOOKUPS['LK_LOAD_SHAPE'] = [
    ['baseload', 'Baseload', 'Delivery at the same rate in every hour of the delivery period. For the ICE UK contracts, every day from 23:00 to 22:59 UK local time.', 'SRC-0010'],
    ['peakload', 'Peakload', 'Delivery at the same rate in each hour from 07:00 to 19:00 UK local time, Monday to Friday, as in the ICE UK peak contracts.', 'SRC-0125'],
]
LOOKUPS['LK_SETTLEMENT_TYPE'] = [
    ['physical', 'Physical delivery', 'Settled by delivering the electricity. In GB the traded volume is moved between the two parties\' energy accounts by Energy Contract Volume Notifications to central settlement.', 'SRC-0010'],
    ['financial', 'Financial (cash) settlement', 'Settled in money with no physical delivery; the contract works as a hedge against spot prices.', 'SRC-0041'],
]
LOOKUPS['LK_EXERCISE_STYLE'] = [  # D7
    ['european', 'European', 'The option can be exercised only at its expiry.', 'SRC-0124'],
    ['not_applicable', 'Not applicable', 'Researched: the instrument is not an option (for example a futures or forward contract), so it has no exercise style.', 'SRC-0129'],
]
LOOKUPS['LK_CLEARING_ALGORITHM'] = [  # D10; text as drafted in R-020 (research/drafts/R-020/LK_CLEARING_ALGORITHM.csv)
    ['euphemia', 'EUPHEMIA', 'The price-coupling algorithm that European power exchanges built under the Price Coupling of Regions project. It is used for EU day-ahead market coupling and EU intraday auctions, matching orders across bidding zones within network limits so as to maximise overall economic surplus. It is an algorithm, not a platform or an organisation.', 'SRC-0054'],
]
LOOKUPS['LK_MILESTONE_TYPE'] = [  # D1
    ['launched', 'Launched', 'The mechanism or sub-market first opened to participants, for example its first auction, first application window or go-live date.', 'SRC-0129'],
    ['first_delivery', 'First delivery', 'The first day on which providers delivered, or were paid, under the mechanism or sub-market.', 'SRC-0129'],
    ['closed', 'Closed', 'The mechanism or sub-market ended for all participants. A closure to new entrants only is mechanism.closed_to_new_entrants_from, not a milestone.', 'SRC-0129'],
    ['final_investment_decision', 'Final investment decision', 'A project supported by the mechanism reached its final investment decision.', 'SRC-0129'],
    ['first_contract_signed', 'First contract signed', 'The first contract under the mechanism was signed.', 'SRC-0129'],
    ['application_window_opened', 'Application window opened', 'An application or qualification window of the mechanism or sub-market opened.', 'SRC-0129'],
    ['application_window_closed', 'Application window closed', 'An application or qualification window of the mechanism or sub-market closed.', 'SRC-0129'],
    ['auction_held', 'Auction held', 'An auction or sealed-bid window of the mechanism or sub-market took place (the bidding date).', 'SRC-0129'],
    ['results_published', 'Results published', 'The results of a round, auction or application window were published.', 'SRC-0129'],
]
LOOKUPS['LK_DATE_PRECISION'] = [
    ['day', 'Day', 'The source gives the exact day.', 'SRC-0129'],
    ['month', 'Month', 'The source gives only the month; the date is stored as the first day of that month.', 'SRC-0129'],
    ['year', 'Year', 'The source gives only the year (for example "late 2027"); the date is stored as 1 January of that year.', 'SRC-0129'],
]
LOOKUPS['LK_DATE_STATUS'] = [
    ['actual', 'Actual', 'The event happened on this date, according to the source.', 'SRC-0129'],
    ['planned', 'Planned', 'The source gives this date for a future event that has been decided or announced.', 'SRC-0129'],
    ['proposed', 'Proposed', 'The date is in a consultation or minded-to proposal and has not been decided.', 'SRC-0129'],
]
# additions to existing lookups (appended rows; header as in CSV/)
ADD = {}
ADD['LK_ORG_ROLE'] = (LK_HEAD, [  # D6
    ['clearing_house', 'Clearing house', 'Acts as central counterparty for trades in the contract: it stands between the two parties, becoming buyer to every seller and seller to every buyer, and works out the positions and the collateral needed to cover them.', 'SRC-0123'],
])
ADD['LK_ORG_TYPE'] = (LK_HEAD, [
    ['clearing_house', 'Clearing house (CCP)', 'A company that acts as a central counterparty: it interposes itself between the parties to contracts traded on one or more markets, becoming buyer to every seller and seller to every buyer.', 'SRC-0123'],
])
ADD['LK_MECHANISM_CLASS'] = (LK_HEAD + ['has_market_info', 'has_technical', 'has_instrument_info', 'has_scheme_info', 'has_charge_info'], [
    ['imbalance_settlement', 'Imbalance settlement (cash-out)', 'Settles each party\'s imbalance: the difference between its contracted volume and its metered production or consumption in each half-hour settlement period is paid or charged at a single imbalance (cash-out) price, which reflects the prices of the balancing actions the system operator accepts.', 'SRC-0126', 'yes', 'no', 'no', 'no', 'yes'],  # D9
    ['allowance_auction', 'Allowance auction', 'The primary sale of new emissions allowances by a scheme\'s authority: an appointed auctioneer sells allowances on an auction platform, to a published calendar, at an auction clearing price set by the bids.', 'SRC-0127', 'yes', 'no', 'no', 'no', 'no'],  # D8
])
ADD['LK_RELATIONSHIP_TYPE'] = (LK_HEAD + ['inverse_label', 'symmetric'], [
    ['part_of', 'is part of', 'The first mechanism is one component of the second, wider scheme, with its own rules or venue; for example the allowance auctions of an emissions trading scheme.', 'SRC-0129', 'has part', 'no'],  # D8
    ['price_derived_from', 'takes its price from', 'The price of the first mechanism is calculated from prices or accepted actions in the second; for example an imbalance price from Balancing Mechanism bids and offers, or a contract\'s reference price from day-ahead auction prices.', 'SRC-0129', 'sets the price of', 'no'],  # D9
])

# ------------------------------------------------------------------------------------------------
# Rows
# ------------------------------------------------------------------------------------------------
MIL_HEAD = ['milestone_id', 'mechanism_id', 'sub_market_id', 'milestone_type', 'milestone_date', 'date_precision',
            'date_status', 'source_id', 'notes', 'record_status', 'last_verified_date', 'last_verified_by']
MILESTONES = [  # D1 seed: the two day-precise milestones R-059 kept as cited notes (CIT-000307, CIT-000308)
    ['MIL-000001', 'MEC-0114', '', 'final_investment_decision', '2025-07-22', 'day', 'actual', 'SRC-0085',
     'Sizewell C, the first project under the nuclear RAB model. Was a sentence in mechanism.notes (CIT-000307).',
     'proposed', '', ''],
    ['MIL-000002', 'MEC-0115', '', 'first_contract_signed', '2024-12-10', 'day', 'actual', 'SRC-0088',
     'Net Zero Teesside Power. Was a sentence in mechanism.notes (CIT-000259, CIT-000308).', 'proposed', '', ''],
]
CIT_HEAD = ['citation_id', 'table_name', 'record_key', 'field_name', 'source_id', 'locator', 'support',
            'confidence', 'quote_or_note']
CITATIONS = [  # D12: the readable useful_references URL becomes a source, cited as context on the mechanism
    ['CIT-000732', 'mechanism', 'MEC-0010', '*', 'SRC-0128', 'page text', 'context', 'high',
     'NESO Quick Reserve page: describes Positive Quick Reserve and lists its current rules and terms. Moved from description.useful_references (R-089).'],
    ['CIT-000733', 'mechanism', 'MEC-0011', '*', 'SRC-0128', 'page text', 'context', 'high',
     'NESO Quick Reserve page: describes Negative Quick Reserve and lists its current rules and terms. Moved from description.useful_references (R-089).'],
]
# D2: technology moved out of the free-text qualifier (PARAMETER_VALUES of MEC-0031). qualifier keeps the rest.
PAR_EDITS = [  # parameter_value_id, old qualifier, technology, new qualifier
    ['PAR-000017', 'offshore wind, England and Wales', 'offshore_wind', 'England and Wales'],
    ['PAR-000018', 'offshore wind, Scotland', 'offshore_wind', 'Scotland'],
    ['PAR-000019', 'floating offshore wind', 'floating_offshore_wind', ''],
    ['PAR-000020', 'onshore wind', 'onshore_wind', ''],
    ['PAR-000021', 'solar', 'solar_pv', ''],
    ['PAR-000022', 'offshore wind', 'offshore_wind', ''],
    ['PAR-000023', 'solar', 'solar_pv', ''],
    ['PAR-000024', 'onshore wind', 'onshore_wind', ''],
    ['PAR-000025', 'tidal stream', 'tidal_stream', ''],
]


# ------------------------------------------------------------------------------------------------
# Schema fragment (applied by apply_r089_test.py to a copy of CSV/datapackage.json)
# ------------------------------------------------------------------------------------------------
def code_field(name, desc, required=False):
    c = {'pattern': '[a-z][a-z0-9_]*'}
    if required:
        c = {'required': True, 'pattern': '[a-z][a-z0-9_]*'}
    return {'name': name, 'type': 'string', 'description': desc, 'constraints': c}


def fk(field, resource, ref='code'):
    return {'fields': [field], 'reference': {'resource': resource, 'fields': [ref]}}


LOOKUP_DESC = {
    'LK_TECHNOLOGY': ('Lookup: technology', 'Generating or storage technologies that qualify a PARAMETER_VALUES row (R-063, R-089 D2), e.g. a CfD strike price per technology type. Seeded from the CfD allocation framework technology types; other vocabularies (for example Capacity Market technology classes) are added as rows with their own source.'),
    'LK_ZONE': ('Lookup: zone', 'Geographic zones that qualify a PARAMETER_VALUES row (R-089 D3): for example TNUoS generation and demand zones, DNO licence areas, or the nations of GB. Header only: research adds each zone with its source, naming the zone system in the code (e.g. tnuos_gen_zone_01).'),
    'LK_EXERCISE_STYLE': ('Lookup: option exercise style', 'When an option can be exercised (INSTRUMENT_INFO exercise_style; R-089 D7).'),
    'LK_CLEARING_ALGORITHM': ('Lookup: clearing algorithm', 'Named algorithms that clear an auction market (MARKET_INFO clearing_algorithm; R-026, R-089 D10). A code\'s definition says what the algorithm is; whether a GB market uses it is a cited MARKET_INFO value.'),
    'LK_MILESTONE_TYPE': ('Lookup: milestone type', 'Kinds of dated event in the life of a mechanism or sub-market (MILESTONE; R-062, R-089 D1).'),
    'LK_DATE_PRECISION': ('Lookup: date precision', 'How precisely a source gives a MILESTONE date (R-089 D1).'),
    'LK_DATE_STATUS': ('Lookup: date status', 'Whether a MILESTONE date is an event that happened, a decided future date, or a proposal (R-089 D1).'),
}

MILESTONE_RESOURCE = {
    'name': 'milestone', 'path': 'MILESTONE.csv', 'type': 'table', 'title': 'Milestones',
    'description': 'Dated events in the life of a mechanism or one of its sub-markets (R-062, R-089 D1): launch, '
                   'first delivery, closure, final investment decision, first contract, application windows, '
                   'auctions and results. One row per event, with its own source. Lifecycle state stays in '
                   'mechanism.status (with status_as_of) and closure to new entrants in '
                   'mechanism.closed_to_new_entrants_from; delivery periods stay on SUB_MARKET.',
    'format': 'csv', 'mediatype': 'text/csv', 'encoding': 'utf-8',
    'dialect': {'delimiter': ',', 'lineTerminator': '\r\n', 'quoteChar': '"', 'doubleQuote': True, 'header': True},
    'schema': {
        'fieldsMatch': 'exact', 'missingValues': [''],
        'fields': [
            {'name': 'milestone_id', 'type': 'string', 'description': 'Permanent ID (R-001 Change 1a): MIL- plus 6 digits.',
             'constraints': {'required': True, 'unique': True, 'pattern': 'MIL-[0-9]{6}'}},
            {'name': 'mechanism_id', 'type': 'string', 'description': 'The mechanism (MEC- ID); never a deprecated one.',
             'constraints': {'required': True, 'pattern': 'MEC-[0-9]{4}'}},
            {'name': 'sub_market_id', 'type': 'string', 'description': 'If the event belongs to one sub-market (e.g. the application window of CfD AR7): that SUB_MARKET row, which must belong to mechanism_id. Blank = the whole mechanism.',
             'constraints': {'pattern': 'SUB-[0-9]{6}'}},
            code_field('milestone_type', 'What happened. Code from LK_MILESTONE_TYPE.', True),
            {'name': 'milestone_date', 'type': 'date', 'description': 'Date of the event. With date_precision month or year, the first day of the month or year (validator X25).',
             'constraints': {'required': True}},
            code_field('date_precision', 'How precisely the source gives the date: day, month or year. Code from LK_DATE_PRECISION.', True),
            code_field('date_status', 'actual (happened), planned (a decided future date) or proposed (in a consultation). Code from LK_DATE_STATUS.', True),
            {'name': 'source_id', 'type': 'string', 'description': 'Source for the event and its date (SRC- ID). Further sources are CITATIONS rows.',
             'constraints': {'required': True, 'pattern': 'SRC-[0-9]{4}'}},
            {'name': 'notes', 'type': 'string', 'description': 'Free text. Never the only home of a sourced fact.'},
        ],
        'primaryKey': ['milestone_id'],
        'foreignKeys': [fk('mechanism_id', 'mechanism', 'mechanism_id'), fk('sub_market_id', 'sub_market', 'sub_market_id'),
                        fk('milestone_type', 'lk_milestone_type'), fk('date_precision', 'lk_date_precision'),
                        fk('date_status', 'lk_date_status'), fk('source_id', 'sources', 'source_id')],
    },
}

SCHEMA = {
    'new_lookups': ['LK_TECHNOLOGY', 'LK_ZONE', 'LK_EXERCISE_STYLE', 'LK_CLEARING_ALGORITHM', 'LK_MILESTONE_TYPE',
                    'LK_DATE_PRECISION', 'LK_DATE_STATUS'],
    'lookup_desc': LOOKUP_DESC,
    'new_tables': [MILESTONE_RESOURCE],
    # add a column after an existing one; with its foreign key
    'add_fields': [
        {'resource': 'parameter_values', 'after': 'qualifier',
         'field': code_field('technology', 'Technology the value is for (R-063, R-089 D2), e.g. a CfD strike price per technology type. Blank when the value is not specific to a technology. Code from LK_TECHNOLOGY. qualifier keeps any other scope in words.'),
         'fk': fk('technology', 'lk_technology')},
        {'resource': 'parameter_values', 'after': 'technology',
         'field': code_field('zone', 'Zone the value is for (R-089 D3), e.g. a TNUoS generation zone or a DNO licence area. Blank when the value is not specific to a zone. Code from LK_ZONE.'),
         'fk': fk('zone', 'lk_zone')},
        {'resource': 'sub_market', 'after': 'name',
         'field': code_field('direction', 'Direction of this sub-market where it differs within the family (R-089 D4), e.g. a DSO sub-market for demand turn-up only. Blank = as the family row. Must equal the family direction unless that is both (validator X26). Code from LK_DIRECTION.'),
         'fk': fk('direction', 'lk_direction')},
        {'resource': 'market_info', 'after': 'payment_unit',
         'field': code_field('utilisation_payment_unit', 'Unit of the utilisation price (R-089 D5), e.g. gbp_per_mwh. Filled only when utilisation_payment is yes (validator X27). Code from LK_UNIT.'),
         'fk': fk('utilisation_payment_unit', 'lk_unit')},
        {'resource': 'market_info', 'after': 'market_objective',
         'field': code_field('clearing_algorithm', 'Named algorithm that clears the market, where a primary source names it (R-026, R-089 D10). Blank = not researched. Code from LK_CLEARING_ALGORITHM.'),
         'fk': fk('clearing_algorithm', 'lk_clearing_algorithm')},
        {'resource': 'instrument_info', 'after': 'instrument_type',
         'field': code_field('exercise_style', 'For an option: when it can be exercised (R-089 D7); not_applicable for a futures or forward contract. Code from LK_EXERCISE_STYLE.'),
         'fk': fk('exercise_style', 'lk_exercise_style')},
    ],
    'rename_fields': [
        {'resource': 'market_info', 'old': 'payment_unit', 'new': 'availability_payment_unit',
         'description': 'Unit of the availability price (R-089 D5; was payment_unit, whose values were all availability units), e.g. gbp_per_mw_h. Filled only when availability_payment is yes (validator X27). Code from LK_UNIT.'},
    ],
    'drop_fields': [
        {'resource': 'description', 'field': 'useful_references'},
    ],
    'resource_descriptions': {
        'description': 'Optional 1:1 table of summaries (R-004). A row exists only if it holds a value. Reference URLs are SOURCES rows cited in CITATIONS (useful_references dropped by R-089 D12).',
    },
}


def main():
    os.makedirs(LK, exist_ok=True)
    wr(os.path.join(HERE, 'SOURCES.csv'), SRC_HEAD, SOURCES)
    for name, rows in LOOKUPS.items():
        wr(os.path.join(LK, name + '.csv'), LK_HEAD, rows)
    for name, (head, rows) in ADD.items():
        wr(os.path.join(LK, name + '_additions.csv'), head, rows)
    wr(os.path.join(HERE, 'MILESTONE.csv'), MIL_HEAD, MILESTONES)
    wr(os.path.join(HERE, 'CITATIONS.csv'), CIT_HEAD, CITATIONS)
    wr(os.path.join(HERE, 'PARAMETER_VALUES_technology_edits.csv'),
       ['parameter_value_id', 'old_qualifier', 'technology', 'new_qualifier'], PAR_EDITS)
    with open(os.path.join(HERE, 'schema_r089.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(SCHEMA, fh, indent=1, ensure_ascii=False)
        fh.write('\n')
    n = sum(len(v) for v in LOOKUPS.values()) + sum(len(v[1]) for v in ADD.values())
    print(f'written: {len(SOURCES)} sources, {len(LOOKUPS)} new lookups and {len(ADD)} additions ({n} codes), '
          f'{len(MILESTONES)} milestones, {len(CITATIONS)} citations, {len(PAR_EDITS)} parameter edits, schema_r089.json')


if __name__ == '__main__':
    main()
