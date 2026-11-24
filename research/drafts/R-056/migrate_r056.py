#!/usr/bin/env python3
"""R-056 reference migration: R-001 Phases 3 and 4 (draft; not an apply script).

Standard library only. It never writes to CSV/ or scripts/.

Two stages:
  python research/drafts/R-056/migrate_r056.py maps
      Derive the mapping tables and new lookup rows from the current CSV/ and write them to
      research/drafts/R-056/ (ROW_MAP_MECHANISM.csv, SUB_MARKET_SEED.csv, ..., datapackage.json).
      These files are the machine-actionable spec. Re-running gives the same output.
  python research/drafts/R-056/migrate_r056.py build [--out build/scratch_r056]
      Read CSV/ plus ONLY the mapping files in research/drafts/R-056/ and write two packages:
      <out>/phase3/ (after R-057) and <out>/phase4/ (after R-058, the end state).
      Then run:  python scripts/validate.py --package build/scratch_r056/phase4/datapackage.json

R-057 / R-058 can reuse the build stage with the output pointed at CSV/ (after a backup), once the
main session has approved the spec. Every new row is logged in CHANGE_LOG (R-023 conventions).
"""
import copy
import csv
import io
import json
import os
import re
import sys
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CSV_DIR = os.path.join(ROOT, 'CSV')
SPEC_DIR = os.path.dirname(os.path.abspath(__file__))
PROPOSAL = 'research/proposals/2026-11-24-R-056-phase3-4-design-and-migration-spec.md'
APPLY_DATE = '2026-11-24'          # the scratch build's apply date; R-057/R-058 use their own
DECIDED = '2026-11-24'
REVIEWER = 'project owner'
DESIGN_SRC = 'SRC-0042'            # R-001 (internal design source) for structural lookup definitions
ORIGINAL_SRC = 'SRC-0061'          # the original six-file dataset


# --------------------------------------------------------------------------------------------
# CSV helpers (UTF-8 with BOM, CRLF)
# --------------------------------------------------------------------------------------------
def read_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f)
        rows = list(r)
    header = rows[0]
    return header, [OrderedDict(zip(header, row)) for row in rows[1:]]


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    for r in rows:
        w.writerow([r.get(h, '') if isinstance(r, dict) else r[i] for i, h in enumerate(header)])
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        f.write(buf.getvalue())


def cur(name):
    return read_csv(os.path.join(CSV_DIR, name))


def spec(name):
    return read_csv(os.path.join(SPEC_DIR, name))


# --------------------------------------------------------------------------------------------
# Fixed design decisions (the spec in code form; mirrored in the proposal)
# --------------------------------------------------------------------------------------------
# DSO family names: '<DNO short name> <variant name>'
VARIANT_NAME = {
    'su': 'Scheduled Utilisation (SU)',
    'pr': 'Peak Reduction (PR)',
    'ou_2': 'Operational Utilisation, 2 min (OU-2)',
    'ou_15': 'Operational Utilisation, 15 min (OU-15)',
    'sa_ou_15': 'Scheduled Availability + Operational Utilisation, 15 min (SA OU-15)',
    'sa_ou_da': 'Scheduled Availability + Operational Utilisation, day ahead (SA OU-DA)',
    'sa_ou_wa': 'Scheduled Availability + Operational Utilisation, week ahead (SA OU-WA)',
    'va_ou_2': 'Variable Availability + Operational Utilisation, 2 min (VA OU-2)',
    'va_ou_15': 'Variable Availability + Operational Utilisation, 15 min (VA OU-15)',
    'va_ou_wa': 'Variable Availability + Operational Utilisation, week ahead (VA OU-WA)',
    'legacy_dynamic': 'Dynamic (legacy ENA product)',
    'legacy_restore': 'Restore (legacy ENA product)',
    'legacy_secure': 'Secure (legacy ENA product)',
    'npg_flexadvance': 'FlexAdvance (non-standard)',
}
# MEC-0076 has no Standard Variant (R-008 Change 3 on hold). It is grouped as labelled (SA OU-WA).
HOLD_VARIANT = {'MEC-0076': 'sa_ou_wa'}
# Survivor override: never pick an anomalous row as the family row
NOT_SURVIVOR = {'MEC-0076', 'MEC-0083', 'MEC-0084'}

# Non-DSO families (Change 12): survivor -> (new name, sub_market_type, members with sub-market names)
OTHER_FAMILIES = [
    ('MEC-0029', 'Capacity Market', 'auction_window',
     [('MEC-0029', 'T-1 auction'), ('MEC-0030', 'T-4 auction')]),
    ('MEC-0040', 'EEX GB Power Base Futures', 'contract_tenor',
     [('MEC-0040', 'Day'), ('MEC-0041', 'Weekend'), ('MEC-0042', 'Week'), ('MEC-0043', 'Month'),
      ('MEC-0044', 'Quarter'), ('MEC-0045', 'Season'), ('MEC-0046', 'Year')]),
    ('MEC-0047', 'EEX GB Power Peak Futures', 'contract_tenor',
     [('MEC-0047', 'Day'), ('MEC-0048', 'Weekend'), ('MEC-0049', 'Week'), ('MEC-0050', 'Month'),
      ('MEC-0051', 'Quarter'), ('MEC-0052', 'Season'), ('MEC-0053', 'Year')]),
    ('MEC-0054', 'EEX GB TB2 Power Futures', 'contract_tenor',
     [('MEC-0054', 'Month'), ('MEC-0055', 'Quarter'), ('MEC-0056', 'Year')]),
]
TENOR_DURATION = {'Day': 'P1D', 'Weekend': 'P2D', 'Week': 'P7D', 'Month': 'P1M', 'Quarter': 'P3M',
                  'Season': 'P6M', 'Year': 'P1Y'}
# Renames of single rows that are already a family (Change 12 naming), no merge
RENAME_ONLY = {'MEC-0031': 'Contracts for Difference'}

SUB_NOTES = {
    'MEC-0076': 'R-008 Change 3 is on hold: this line may be NPg Sub-Market 2 (LV SU, month ahead). '
                'Grouped as labelled (SA OU-WA); move it to the NPg SU family if Change 3 is accepted.',
    'MEC-0083': 'R-008: NPg defines no Sub-Market 9. A further tender round of Sub-Market 8, or a duplicate.',
    'MEC-0084': 'R-008: NPg defines no Sub-Market 10. A further tender round of Sub-Market 8, or a duplicate.',
}

# Column maps: (old table, old column) -> (new table, new column, rule)
# rule: rename | move | convert:<name> | split:<name> | drop_empty | drop_copy | to_sub_market |
#       to_order_types | to_parameter_values | to_eligibility | to_citations_later
COLUMN_MAP = [
    # KEY_DATA -> MECHANISM
    ('key_data', 'ID', 'mechanism', 'mechanism_id', 'rename', ''),
    ('key_data', 'Market Name', 'mechanism', 'name', 'rename', 'family rows renamed per ROW_MAP_MECHANISM'),
    ('key_data', 'Mechanism Class', 'mechanism', 'mechanism_class', 'rename', ''),
    ('key_data', 'Category', 'mechanism', 'category', 'rename', ''),
    ('key_data', 'Acronym', 'mechanism', 'acronym', 'rename', ''),
    ('key_data', 'Status', 'mechanism', 'status', 'rename', ''),
    ('key_data', 'Commodity', 'mechanism', 'commodity', 'rename', ''),
    ('key_data', 'Direction', 'mechanism', 'direction', 'rename', ''),
    ('key_data', 'Contract Length Band', 'sub_market', 'contract_length_band', 'to_sub_market',
     'each filled value is a DSO row, so it moves to that row\'s SUB_MARKET row (SUB_MARKET_SEED)'),
    ('key_data', 'Standard Variant', 'mechanism', 'standard_variant', 'rename', ''),
    ('key_data', 'Notes', 'mechanism', 'notes', 'rename', ''),
    ('key_data', 'record_status', 'mechanism', 'record_status', 'rename', 'deprecated for merged rows'),
    ('key_data', 'last_verified_date', 'mechanism', 'last_verified_date', 'rename', ''),
    ('key_data', 'last_verified_by', 'mechanism', 'last_verified_by', 'rename', ''),
    # MARKET_INFO
    ('market_info', 'ID', 'market_info', 'mechanism_id', 'rename', ''),
    ('market_info', 'Market Name', '', '', 'drop_copy', 'copy of the mechanism name (R-001 Change 1)'),
    ('market_info', 'Market Structure', 'market_info', 'market_structure', 'rename', ''),
    ('market_info', 'Market Timing', 'market_info',
     'gate_closure_offset_days;gate_closure_time;gate_closure_time_zone', 'split:market_timing',
     'D-1 @ 14:00 -> -1, 14:00, blank; "GMT" kept as the IANA name GMT (R-005 to check Europe/London)'),
    ('market_info', 'Market Period [mins]', 'market_info',
     'min_market_period_minutes;max_market_period_minutes', 'split:range', '30 -> 30, 30; 30 / 60 -> 30, 60'),
    ('market_info', 'Period Coverage', 'market_info', 'delivery_window_start;delivery_window_end',
     'split:period_coverage', '00:00 to 24:00 -> 00:00, 24:00'),
    ('market_info', 'Settlement Period [mins]', 'market_info',
     'min_settlement_period_minutes;max_settlement_period_minutes', 'split:range', 'as Market Period'),
    ('market_info', 'Auction Type', 'market_info', 'auction_type', 'rename', ''),
    ('market_info', 'Pricing Structure', 'market_info', 'pricing_rule', 'rename', ''),
    ('market_info', 'Market Objective', 'market_info', 'market_objective', 'rename', ''),
    ('market_info', 'Market Co-Optimisation', 'market_info', 'co_optimised', 'rename', ''),
    ('market_info', 'Overholding', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Availability Payment', 'market_info', 'availability_payment', 'rename', ''),
    ('market_info', 'Utilisation Payment', 'market_info', 'utilisation_payment', 'rename', ''),
    ('market_info', 'Payment Unit', 'market_info', 'payment_unit', 'convert:unit', 'GBP/MW/h -> gbp_per_mw_h (LK_UNIT)'),
    ('market_info', 'Parent-Child Orders', 'order_types', 'supported', 'to_order_types', 'order_type = parent_child'),
    ('market_info', 'Max Parent-Child Generations', 'parameter_values', 'value', 'to_parameter_values',
     'parameter = max_parent_child_generations, unit count, scoped to the parent_child order type'),
    ('market_info', 'Max Children per Parent', 'parameter_values', 'value', 'to_parameter_values',
     'parameter = max_children_per_parent, unit count'),
    ('market_info', 'Max Parents per Child', 'parameter_values', 'value', 'to_parameter_values',
     'parameter = max_parents_per_child, unit count'),
    ('market_info', 'Curve Orders', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Block Orders', 'order_types', 'supported', 'to_order_types', 'order_type = block'),
    ('market_info', 'Maximum Block Size', 'parameter_values', 'value', 'to_parameter_values',
     'parameter = max_block_size, "500 MW" -> 500 with unit mw, scoped to the block order type'),
    ('market_info', 'Loop Blocks', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Curtailable Blocks', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Linked Blocks', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Exclusive Blocks', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Exclusive Links', '', '', 'drop_empty', '100% blank (Change 9)'),
    ('market_info', 'Notes', 'market_info', 'notes', 'rename', 'co-optimisation and BM text cleared in Phase 4 (R-041)'),
    ('market_info', 'record_status', 'market_info', 'record_status', 'rename', ''),
    ('market_info', 'last_verified_date', 'market_info', 'last_verified_date', 'rename', ''),
    ('market_info', 'last_verified_by', 'market_info', 'last_verified_by', 'rename', ''),
    # TECHNICAL
    ('technical', 'ID', 'technical', 'mechanism_id', 'rename', ''),
    ('technical', 'Market Name', '', '', 'drop_copy', ''),
    ('technical', 'Max. Initiation Time [s]', 'technical', 'max_initiation_time_s', 'convert:na', 'N/A -> not_applicable'),
    ('technical', 'Max Time to Full Delivery [s]', 'technical', 'max_time_to_full_delivery_s', 'rename', ''),
    ('technical', 'Lag Upper Bound Tolerance [s]', 'technical', 'lag_upper_bound_tolerance_s', 'convert:na', 'N/A -> not_applicable'),
    ('technical', 'Ramp Time Upper Bound [s]', 'technical', 'ramp_time_upper_bound_s', 'convert:na', 'N/A -> not_applicable'),
    ('technical', 'Ramp Rate Lower Bound [pu/s]', 'technical', 'ramp_rate_lower_bound_pu_per_s', 'convert:na', 'N/A -> not_applicable'),
    ('technical', 'Delivery Duration [min]', 'technical', 'delivery_duration_minutes', 'rename', ''),
    ('technical', 'Minimum Capacity [MW]', 'technical', 'min_capacity_mw', 'rename', ''),
    ('technical', 'Maximum Capacity [MW]', 'technical', 'max_capacity_mw', 'convert:na', 'N/A -> not_applicable'),
    ('technical', 'Notes', 'technical', 'notes', 'rename', ''),
    ('technical', 'record_status', 'technical', 'record_status', 'rename', 'merged with dispatch/participants: lowest status wins'),
    ('technical', 'last_verified_date', 'technical', 'last_verified_date', 'rename', ''),
    ('technical', 'last_verified_by', 'technical', 'last_verified_by', 'rename', ''),
    # DISPATCH -> TECHNICAL (Change 10)
    ('dispatch', 'ID', 'technical', 'mechanism_id', 'move', ''),
    ('dispatch', 'Market Name', '', '', 'drop_copy', ''),
    ('dispatch', 'Dispatcher', 'technical', 'dispatcher', 'move', ''),
    ('dispatch', 'Dispatch Type', 'technical', 'dispatch_method', 'convert:dispatch_method',
     'Auto -> automatic_frequency; BOA/OBP -> operator_instruction (+ technical.notes); Self -> self_dispatch; N/A -> not_applicable'),
    ('dispatch', 'Pre-Fault', 'technical', 'pre_fault', 'move', ''),
    ('dispatch', 'Post-Fault', 'technical', 'post_fault', 'move', ''),
    ('dispatch', 'record_status', 'technical', 'record_status', 'move', 'lowest status wins'),
    ('dispatch', 'last_verified_date', 'technical', 'last_verified_date', 'move', ''),
    ('dispatch', 'last_verified_by', 'technical', 'last_verified_by', 'move', ''),
    # PARTICIPANTS -> ELIGIBILITY (long) + TECHNICAL.aggregation_level (Change 10)
    ('participants', 'ID', 'eligibility', 'mechanism_id', 'to_eligibility', ''),
    ('participants', 'Market Name', '', '', 'drop_copy', ''),
    ('participants', 'BMUs', 'eligibility', 'applies', 'to_eligibility', 'participant_type bmu, role provider'),
    ('participants', 'Non-BMUs', 'eligibility', 'applies', 'to_eligibility', 'participant_type non_bmu'),
    ('participants', 'Generation', 'eligibility', 'applies', 'to_eligibility', 'participant_type generation'),
    ('participants', 'Demand', 'eligibility', 'applies', 'to_eligibility', 'participant_type demand'),
    ('participants', 'Storage', 'eligibility', 'applies', 'to_eligibility', 'participant_type storage'),
    ('participants', 'Suppliers', 'eligibility', 'applies', 'to_eligibility', 'participant_type supplier'),
    ('participants', 'Aggregation', 'technical', 'aggregation_level', 'move', ''),
    ('participants', 'Notes', 'eligibility', 'notes', 'to_eligibility', 'all blank since R-055'),
    ('participants', 'record_status', 'eligibility', 'record_status', 'to_eligibility', 'each new row inherits it'),
    ('participants', 'last_verified_date', 'eligibility', 'last_verified_date', 'to_eligibility', ''),
    ('participants', 'last_verified_by', 'eligibility', 'last_verified_by', 'to_eligibility', ''),
    # DESCRIPTION
    ('description', 'ID', 'description', 'mechanism_id', 'rename', ''),
    ('description', 'Market Name', '', '', 'drop_copy', ''),
    ('description', 'Summary Paragraph', 'description', 'summary_paragraph', 'rename', ''),
    ('description', 'Useful References', 'description', 'useful_references', 'rename',
     'kept until the URLs are read and added to SOURCES/CITATIONS (R-040)'),
    ('description', 'record_status', 'description', 'record_status', 'rename', ''),
    ('description', 'last_verified_date', 'description', 'last_verified_date', 'rename', ''),
    ('description', 'last_verified_by', 'description', 'last_verified_by', 'rename', ''),
]
PARTICIPANT_COLS = [('BMUs', 'bmu'), ('Non-BMUs', 'non_bmu'), ('Generation', 'generation'),
                    ('Demand', 'demand'), ('Storage', 'storage'), ('Suppliers', 'supplier')]
DISPATCH_METHOD = {'Auto': 'automatic_frequency', 'BOA/OBP': 'operator_instruction',
                   'Self': 'self_dispatch', 'N/A': 'not_applicable', '': ''}
UNIT_CODE = {'GBP/MW/h': 'gbp_per_mw_h'}
STATUS_RANK = {'draft': 0, 'proposed': 1, 'verified': 2, 'deprecated': 3}


# --------------------------------------------------------------------------------------------
# New lookups (rows). Structural codes take their definition from R-001 (SRC-0042).
# --------------------------------------------------------------------------------------------
LK_HDR = ['code', 'label', 'definition', 'source_id']
NEW_LOOKUPS_P3 = OrderedDict([
    ('LK_SUB_MARKET_TYPE', [
        ('dso_sub_market', 'DSO sub-market', 'One distribution system operator procuring one product in one time period, as Elexon defines a sub-market in the Flexibility Market Rules (FMR-SMD). Usually one line of a DNO procurement statement.', 'SRC-0027'),
        ('auction_window', 'Auction window', 'A recurring auction of a scheme with its own lead time and rules, held on a regular cycle, for example the Capacity Market T-1 and T-4 auctions.', DESIGN_SRC),
        ('allocation_round', 'Allocation round', 'One numbered allocation round of a scheme, with its own budget, rules and results, for example CfD Allocation Round 7.', DESIGN_SRC),
        ('contract_tenor', 'Contract tenor', 'One delivery-period length listed for an exchange product family, for example the month, quarter or year contracts of a futures product.', DESIGN_SRC),
    ]),
    ('LK_FREQUENCY', [
        ('continuous', 'Continuous', 'Trading or procurement is open at any time.', DESIGN_SRC),
        ('daily', 'Daily', 'Held once per day.', DESIGN_SRC),
        ('weekly', 'Weekly', 'Held once per week.', DESIGN_SRC),
        ('monthly', 'Monthly', 'Held once per month.', DESIGN_SRC),
        ('quarterly', 'Quarterly', 'Held once per quarter.', DESIGN_SRC),
        ('seasonal', 'Seasonal', 'Held once or twice per year, ahead of a season.', DESIGN_SRC),
        ('annual', 'Annual', 'Held once per year.', DESIGN_SRC),
        ('ad_hoc', 'Ad hoc', 'Held when the operator identifies a need, with no fixed cycle.', DESIGN_SRC),
    ]),
    ('LK_ORDER_TYPE', [
        ('parent_child', 'Parent-child orders', 'Orders linked so that a child order can only be accepted if its parent order is accepted.', DESIGN_SRC),
        ('block', 'Block orders', 'An order for the same quantity over several consecutive delivery periods, accepted or rejected as a whole (or to a minimum share).', DESIGN_SRC),
    ]),
    ('LK_PARTICIPANT_TYPE', [
        ('bmu', 'BM Unit', 'A participant registered as a Balancing Mechanism Unit.', DESIGN_SRC),
        ('non_bmu', 'Non-BM Unit', 'A participant or asset that is not registered as a Balancing Mechanism Unit.', DESIGN_SRC),
        ('generation', 'Generation', 'Assets that export electricity to the system.', DESIGN_SRC),
        ('demand', 'Demand', 'Assets or sites that import electricity from the system, including demand-side response.', DESIGN_SRC),
        ('storage', 'Storage', 'Assets that import, store and later export electricity, such as batteries.', DESIGN_SRC),
        ('supplier', 'Supplier', 'A licensed electricity supplier.', DESIGN_SRC),
    ]),
    ('LK_PARTICIPATION_ROLE', [
        ('provider', 'Provider or trader', 'Takes part in the mechanism by offering a service, trading or holding a contract.', DESIGN_SRC),
        ('charged_party', 'Charged party', 'Must pay the charge, levy or tax, or meet the obligation.', DESIGN_SRC),
    ]),
    ('LK_DISPATCH_METHOD', [
        ('automatic_frequency', 'Automatic (frequency-sensitive)', 'The provider responds automatically to measured system frequency; no instruction is sent.', DESIGN_SRC),
        ('operator_instruction', 'Operator instruction', 'The operator sends an instruction to deliver, for example a Bid-Offer Acceptance or an instruction through a dispatch platform.', DESIGN_SRC),
        ('self_dispatch', 'Self-dispatch', 'The participant sets its own output to meet the position it has traded.', DESIGN_SRC),
        ('not_applicable', 'Not applicable', 'Nothing is physically dispatched, for example a cash-settled contract.', DESIGN_SRC),
    ]),
    ('LK_UNIT', [
        ('gbp_per_mw_h', 'GBP/MW/h', 'Pounds sterling per MW of availability per hour.', DESIGN_SRC),
        ('gbp_per_mwh', 'GBP/MWh', 'Pounds sterling per megawatt-hour of energy.', DESIGN_SRC),
        ('gbp_per_kw_year', 'GBP/kW/yr', 'Pounds sterling per kilowatt per year.', DESIGN_SRC),
        ('gbp_per_kw', 'GBP/kW', 'Pounds sterling per kilowatt.', DESIGN_SRC),
        ('gbp_per_kwh', 'GBP/kWh', 'Pounds sterling per kilowatt-hour.', DESIGN_SRC),
        ('p_per_kwh', 'p/kWh', 'Pence per kilowatt-hour.', DESIGN_SRC),
        ('gbp_per_site_day', 'GBP/site/day', 'Pounds sterling per site per day.', DESIGN_SRC),
        ('gbp_per_roc', 'GBP/ROC', 'Pounds sterling per Renewables Obligation Certificate.', DESIGN_SRC),
        ('roc_per_mwh', 'ROCs/MWh', 'Renewables Obligation Certificates per megawatt-hour supplied.', DESIGN_SRC),
        ('gbp_per_kg', 'GBP/kg', 'Pounds sterling per kilogram.', DESIGN_SRC),
        ('gbp_per_gj', 'GBP/GJ', 'Pounds sterling per gigajoule.', DESIGN_SRC),
        ('gbp_per_tco2e', 'GBP/tCO2e', 'Pounds sterling per tonne of carbon dioxide equivalent.', DESIGN_SRC),
        ('gbp', 'GBP', 'Pounds sterling.', DESIGN_SRC),
        ('gbp_million', 'GBP million', 'Millions of pounds sterling.', DESIGN_SRC),
        ('gbp_billion', 'GBP billion', 'Billions of pounds sterling.', DESIGN_SRC),
        ('mw', 'MW', 'Megawatts.', DESIGN_SRC),
        ('gw', 'GW', 'Gigawatts.', DESIGN_SRC),
        ('mwh', 'MWh', 'Megawatt-hours.', DESIGN_SRC),
        ('percent', '%', 'Per cent.', DESIGN_SRC),
        ('count', 'count', 'A number of items (orders, projects, generations and so on).', DESIGN_SRC),
    ]),
    ('LK_PARAMETER', [
        ('max_block_size', 'Maximum block order size', 'The largest quantity one block order may have.', DESIGN_SRC),
        ('max_parent_child_generations', 'Maximum parent-child generations', 'The most levels a chain of linked parent and child orders may have.', DESIGN_SRC),
        ('max_children_per_parent', 'Maximum children per parent', 'The most child orders one parent order may have.', DESIGN_SRC),
        ('max_parents_per_child', 'Maximum parents per child', 'The most parent orders one child order may have.', DESIGN_SRC),
    ]),
    ('LK_VALUE_STATUS', [
        ('final', 'Final', 'Published as the value that applies.', DESIGN_SRC),
        ('draft', 'Draft', 'Published as a draft or indicative value that may change before it applies.', DESIGN_SRC),
        ('forecast', 'Forecast', 'A forecast published by the operator or another body.', DESIGN_SRC),
        ('proposed', 'Proposed', 'Proposed in a consultation or minded-to decision, not yet decided.', DESIGN_SRC),
    ]),
])
NEW_LOOKUPS_P4 = OrderedDict([
    ('LK_JURISDICTION', [
        ('gb', 'Great Britain', 'Applies in Great Britain (England, Scotland and Wales).', DESIGN_SRC),
        ('gb_sem', 'Great Britain and the Single Electricity Market', 'Trading that couples Great Britain with the Single Electricity Market of Ireland and Northern Ireland.', 'SRC-0060'),
        ('uk', 'United Kingdom', 'Applies across the United Kingdom, including Northern Ireland.', DESIGN_SRC),
    ]),
    ('LK_RELATIONSHIP_TYPE', [
        ('variant_of', 'is a variant of', 'The first mechanism is a version of the second, differing in one parameter such as direction or lead time.', DESIGN_SRC, 'has variant', 'no'),
        ('has_underlying', 'has underlying', 'The first mechanism (for example an option) is written on the second (for example a futures contract).', DESIGN_SRC, 'is the underlying of', 'no'),
        ('funded_by', 'is funded by', 'The costs of the first mechanism are recovered through the second, for example a scheme funded by a supplier levy.', DESIGN_SRC, 'funds', 'no'),
        ('settles_via', 'settles via', 'Delivery or payment under the first mechanism is instructed or settled through the second, for example a service utilised through the Balancing Mechanism.', DESIGN_SRC, 'settles', 'no'),
        ('co_optimised_with', 'is co-optimised with', 'The two mechanisms are cleared together in one optimisation, so that the result of each depends on the other.', DESIGN_SRC, 'is co-optimised with', 'yes'),
        ('replaces', 'replaces', 'The first mechanism took over the role of the second.', DESIGN_SRC, 'is replaced by', 'no'),
        ('coupled_with', 'is coupled with', 'The two markets are cleared jointly across a border or between platforms.', DESIGN_SRC, 'is coupled with', 'yes'),
    ]),
    # Domain vocabularies: header only; R-059 adds codes with sources from the R-002/R-003 drafts
    ('LK_INSTRUMENT_TYPE', []), ('LK_LOAD_SHAPE', []), ('LK_SETTLEMENT_TYPE', []),
    ('LK_ALLOCATION_METHOD', []), ('LK_PRICE_BASIS', []), ('LK_INDEXATION', []),
    ('LK_INDUSTRY_CODE', []), ('LK_TARIFF_PERIOD', []),
])
LK_EXTRA_HDR = {'LK_RELATIONSHIP_TYPE': ['inverse_label', 'symmetric']}
CHANGE_TYPE_ADD = [
    ('rename_table', 'Rename table', 'A table (resource) was renamed. old_value and new_value hold the resource names; later rows use the new name.', DESIGN_SRC),
    ('drop_table', 'Drop table', 'A table was removed after its values moved to other tables (see the move_value rows).', DESIGN_SRC),
    ('move_value', 'Move values', 'The values of a column moved unchanged to another table or column, for every record. old_value and new_value give table.column.', DESIGN_SRC),
    ('merge_record', 'Merge record', 'A record was merged into another and marked deprecated; new_value is the record it was merged into. The record is kept.', DESIGN_SRC),
    ('drop_record', 'Drop record', 'A row of an optional 1:1 table that held no values was not carried over. Nothing is lost: a blank cell meant not yet researched.', DESIGN_SRC),
]
BAND_ADD = ('gt_year', 'More than 1 year', 'The provider\'s contract lasts more than a year, with no upper limit set by the band (multi-year agreements such as Capacity Market or CfD contracts).', DESIGN_SRC, 'P1Y', '')
# Phase 4: which subtype tables each mechanism class uses (yes/no columns on LK_MECHANISM_CLASS)
SUBTYPE_COLS = ['has_market_info', 'has_technical', 'has_instrument_info', 'has_scheme_info', 'has_charge_info']
CLASS_SUBTYPES = {
    'exchange_auction': 'yes yes no no no', 'exchange_continuous': 'yes yes no no no',
    'exchange_derivative': 'no yes yes no no', 'otc_bilateral': 'no yes yes no no',
    'so_ancillary_service': 'yes yes no no no', 'balancing_mechanism': 'yes yes no no no',
    'dso_flexibility': 'yes yes no no no', 'capacity_mechanism': 'no no no yes no',
    'revenue_support_scheme': 'no no no yes no',
    # reserved classes (rows added by R-002/R-003): certificate_scheme no no no yes no;
    # network_charge, system_charge, policy_levy, tax, emissions_trading: no no no no yes
}
CO_OPT = ['MEC-0001', 'MEC-0002', 'MEC-0003', 'MEC-0004', 'MEC-0005', 'MEC-0006', 'MEC-0010', 'MEC-0011']


# --------------------------------------------------------------------------------------------
# Stage A: derive mapping files
# --------------------------------------------------------------------------------------------
def stage_maps():
    _, kd = cur('KEY_DATA.csv')
    _, roles = cur('MECHANISM_ORG_ROLE.csv')
    _, orgs = cur('ORGANISATIONS.csv')
    short = {o['org_id']: o['short_name'] or o['name'] for o in orgs}
    op = {}
    for r in roles:
        if r['role'] == 'operator':
            op.setdefault(r['mechanism_id'], r['org_id'])
    kdi = {r['ID']: r for r in kd}

    # DSO families
    groups = OrderedDict()
    for r in kd:
        if r['Mechanism Class'] != 'dso_flexibility':
            continue
        var = r['Standard Variant'] or HOLD_VARIANT[r['ID']]
        groups.setdefault((op[r['ID']], var), []).append(r['ID'])
    families = []          # (survivor, new_name, sub_type, [(member, sub_name)])
    for (org, var), ids in groups.items():
        surv = next(i for i in ids if i not in NOT_SURVIVOR)
        families.append((surv, f'{short[org]} {VARIANT_NAME[var]}', 'dso_sub_market',
                         [(i, kdi[i]['Market Name']) for i in ids]))
    families.sort(key=lambda f: f[0])
    families += OTHER_FAMILIES
    assert sum(1 for f in families if f[2] == 'dso_sub_market') == 25, 'R-008: 46 DSO rows -> 25 families'

    # ROW_MAP_MECHANISM
    fam_of = {}
    for surv, name, st, members in families:
        for m, sub in members:
            fam_of[m] = (surv, name, st, sub)
    rowmap = []
    for r in kd:
        i = r['ID']
        if i in fam_of:
            surv, name, st, sub = fam_of[i]
            if i == surv:
                act, new_name, status, merged = 'family_row', name, r['record_status'], ''
            else:
                act, new_name, status, merged = 'merge', r['Market Name'], 'deprecated', surv
        elif i in RENAME_ONLY:
            act, new_name, status, merged = 'rename', RENAME_ONLY[i], r['record_status'], ''
        else:
            act, new_name, status, merged = 'keep', r['Market Name'], r['record_status'], ''
        rowmap.append(OrderedDict([
            ('old_id', i), ('old_name', r['Market Name']), ('mechanism_class', r['Mechanism Class']),
            ('operator_org_id', op.get(i, '')), ('standard_variant', r['Standard Variant']),
            ('phase3_action', act), ('new_name', new_name),
            ('merged_into_mechanism_id', merged), ('new_record_status', status),
            ('sub_market_type', fam_of[i][2] if i in fam_of else ''),
            ('sub_market_name', fam_of[i][3] if i in fam_of else ''),
        ]))
    write_csv(os.path.join(SPEC_DIR, 'ROW_MAP_MECHANISM.csv'), list(rowmap[0].keys()), rowmap)

    # SUB_MARKET_SEED: one row per family member, IDs in family order then member order
    seed, n = [], 0
    for surv, name, st, members in sorted(families, key=lambda f: f[0]):
        for m, sub in sorted(members, key=lambda x: x[0]):
            n += 1
            dur = TENOR_DURATION.get(sub, '') if st == 'contract_tenor' else ''
            seed.append(OrderedDict([
                ('sub_market_id', f'SUB-{n:06d}'), ('mechanism_id', surv), ('sub_market_type', st),
                ('name', sub), ('external_code', ''), ('legacy_mechanism_id', m),
                ('contract_length_band', kdi[m]['Contract Length Band']),
                ('min_contract_length', dur), ('max_contract_length', dur),
                ('procurement_lead_time', ''), ('procurement_frequency', ''),
                ('delivery_start_date', ''), ('delivery_end_date', ''),
                ('status', kdi[m]['Status']), ('status_as_of', ''),
                ('notes', SUB_NOTES.get(m, '') or (f'Was {m} "{kdi[m]["Market Name"]}".'
                                                   if st == 'contract_tenor' else '')),
                ('record_status', 'draft'), ('last_verified_date', ''), ('last_verified_by', ''),
            ]))
    write_csv(os.path.join(SPEC_DIR, 'SUB_MARKET_SEED.csv'), list(seed[0].keys()), seed)

    # COLUMN_MAP
    write_csv(os.path.join(SPEC_DIR, 'COLUMN_MAP.csv'),
              ['old_table', 'old_column', 'new_table', 'new_column', 'rule', 'note'],
              [dict(zip(['old_table', 'old_column', 'new_table', 'new_column', 'rule', 'note'], c))
               for c in COLUMN_MAP])

    # VALUE_MAP (every conversion of a value, not just a rename)
    vm = []
    for k, v in DISPATCH_METHOD.items():
        if k:
            vm.append(('dispatch', 'Dispatch Type', k, 'technical', 'dispatch_method', v,
                       'technical.notes += "Instructed by Bid-Offer Acceptance or through the Open Balancing Platform (was Dispatch Type BOA/OBP)."' if k == 'BOA/OBP' else ''))
    for k, v in UNIT_CODE.items():
        vm.append(('market_info', 'Payment Unit', k, 'market_info', 'payment_unit', v, ''))
    vm.append(('technical', '(5 numeric columns)', 'N/A', 'technical', '(same, snake_case)', 'not_applicable',
               'declared as a labelled missing value of the numeric field (R-056 section 3.4)'))
    _, mi = cur('MARKET_INFO.csv')
    for t in sorted({r['Market Timing'] for r in mi if r['Market Timing']}):
        vm.append(('market_info', 'Market Timing', t, 'market_info',
                   'gate_closure_offset_days;gate_closure_time;gate_closure_time_zone', ';'.join(parse_timing(t)), ''))
    for t in sorted({r['Period Coverage'] for r in mi if r['Period Coverage']}):
        vm.append(('market_info', 'Period Coverage', t, 'market_info', 'delivery_window_start;delivery_window_end',
                   ';'.join(parse_coverage(t)), ''))
    for col in ('Market Period [mins]', 'Settlement Period [mins]'):
        for t in sorted({r[col] for r in mi if r[col]}):
            vm.append(('market_info', col, t, 'market_info', 'min;max', ';'.join(parse_range(t)), ''))
    for t in sorted({r['Maximum Block Size'] for r in mi if r['Maximum Block Size']}):
        vm.append(('market_info', 'Maximum Block Size', t, 'parameter_values', 'value;unit',
                   t.split()[0] + ';mw', ''))
    write_csv(os.path.join(SPEC_DIR, 'VALUE_MAP.csv'),
              ['old_table', 'old_column', 'old_value', 'new_table', 'new_column', 'new_value', 'note'],
              [dict(zip(['old_table', 'old_column', 'old_value', 'new_table', 'new_column', 'new_value', 'note'], v))
               for v in vm])

    # Lookups
    for name, rows in list(NEW_LOOKUPS_P3.items()) + list(NEW_LOOKUPS_P4.items()):
        hdr = LK_HDR + LK_EXTRA_HDR.get(name, [])
        write_csv(os.path.join(SPEC_DIR, 'lookups', name + '.csv'), hdr,
                  [dict(zip(hdr, r)) for r in rows])
    write_csv(os.path.join(SPEC_DIR, 'lookups', 'LK_CHANGE_TYPE_additions.csv'), LK_HDR,
              [dict(zip(LK_HDR, r)) for r in CHANGE_TYPE_ADD])
    hdr = LK_HDR + ['min_duration_exclusive', 'max_duration_inclusive']
    write_csv(os.path.join(SPEC_DIR, 'lookups', 'LK_CONTRACT_LENGTH_BAND_additions.csv'), hdr,
              [dict(zip(hdr, BAND_ADD))])
    write_csv(os.path.join(SPEC_DIR, 'lookups', 'LK_MECHANISM_CLASS_subtype_columns.csv'),
              ['code'] + SUBTYPE_COLS,
              [dict(zip(['code'] + SUBTYPE_COLS, [c] + v.split())) for c, v in CLASS_SUBTYPES.items()])

    # RELATIONSHIP_SEED (Phase 4)
    rel, n = [], 0
    for i, a in enumerate(CO_OPT):
        for b in CO_OPT[i + 1:]:
            n += 1
            rel.append((f'REL-{n:04d}', a, b, 'co_optimised_with', 'SRC-0039',
                        'From market_info notes "Co-optimised with Response & Reserve" (R-041). Both are '
                        'cleared in NESO\'s Enduring Auction Capability; SRC-0039 cited at medium confidence '
                        '(CIT-000186..000193).'))
    for a in ('MEC-0010', 'MEC-0011'):
        n += 1
        rel.append((f'REL-{n:04d}', a, 'MEC-0026', 'settles_via', 'SRC-0049',
                    'From market_info notes "Utilisation is paid via the Balancing Mechanism" (was "Yes (via. BM)"; '
                    'R-041). SRC-0049 (PDF p.5, p.13) says NESO instructs QR through the Balancing Mechanism; '
                    'medium confidence until R-041 re-reads the payment clauses.'))
    n += 1
    rel.append((f'REL-{n:04d}', 'MEC-0035', 'MEC-0036', 'has_underlying', ORIGINAL_SRC,
                'The original dataset describes MEC-0035 as a single expiry option on the UK Base Electricity '
                'Futures (Gregorian) contract (description, MEC-0035). Medium confidence until R-024 reads the ICE page.'))
    n += 1
    rel.append((f'REL-{n:04d}', 'MEC-0037', 'MEC-0036', 'has_underlying', ORIGINAL_SRC,
                'Inferred from the product names only (low confidence); R-024 to confirm on the ICE product page.'))
    hdr = ['relationship_id', 'from_mechanism_id', 'to_mechanism_id', 'relationship_type', 'source_id', 'notes']
    write_csv(os.path.join(SPEC_DIR, 'RELATIONSHIP_SEED.csv'), hdr, [dict(zip(hdr, r)) for r in rel])

    # Datapackage (end state) and the Phase 3 subset
    pkg4 = build_descriptor(4)
    with open(os.path.join(SPEC_DIR, 'datapackage.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(pkg4, f, indent=1, ensure_ascii=False)
        f.write('\n')
    with open(os.path.join(SPEC_DIR, 'datapackage_phase3.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(build_descriptor(3), f, indent=1, ensure_ascii=False)
        f.write('\n')
    print('maps written to', SPEC_DIR)


def parse_timing(t):
    m = re.fullmatch(r'D([+-]?[0-9]+) @ ([0-9]{2}:[0-9]{2})(?: ([A-Za-z/_]+))?', t.strip())
    if not m:
        raise ValueError(f'unparsed Market Timing {t!r}')
    off = int(m.group(1).replace('+', '')) if m.group(1) not in ('-0', '+0') else 0
    return str(off), m.group(2), m.group(3) or ''


def parse_coverage(t):
    m = re.fullmatch(r'([0-9]{2}:[0-9]{2}) to ([0-9]{2}:[0-9]{2})', t.strip())
    if not m:
        raise ValueError(f'unparsed Period Coverage {t!r}')
    return m.group(1), m.group(2)


def parse_range(t):
    parts = [p.strip() for p in t.split('/')]
    nums = sorted(int(p) for p in parts)
    return str(nums[0]), str(nums[-1])


# --------------------------------------------------------------------------------------------
# Descriptor (data dictionary)
# --------------------------------------------------------------------------------------------
DIALECT = {'delimiter': ',', 'lineTerminator': '\r\n', 'quoteChar': '"', 'doubleQuote': True, 'header': True}
CODE = '[a-z][a-z0-9_]*'
NUM_MISSING = [{'value': '', 'label': 'not yet researched'},
               {'value': 'not_applicable', 'label': 'researched: the attribute does not apply'},
               {'value': 'unknown', 'label': 'researched: no authoritative source found'}]


def F(name, desc, type_='string', required=False, unique=False, pattern=None, missing=None, **extra):
    f = OrderedDict([('name', name), ('type', type_), ('description', desc)])
    f.update({k: v for k, v in extra.items() if k not in ('minimum',)})
    if missing:
        f['missingValues'] = missing
    cons = OrderedDict()
    if required:
        cons['required'] = True
    if unique:
        cons['unique'] = True
    if pattern:
        cons['pattern'] = pattern
    if 'minimum' in extra:
        cons['minimum'] = extra['minimum']
    if cons:
        f['constraints'] = cons
    return f


def C(name, lookup, desc, required=False):
    return F(name, f'{desc} Code from {lookup.upper()}.', required=required, pattern=CODE)


def ID(name, prefix, digits, desc, required=True, unique=False):
    return F(name, desc, required=required, unique=unique, pattern=f'{prefix}-[0-9]{{{digits}}}')


def NUM(name, desc, integer=False):
    return F(name, desc + ' A number only. Also accepts the codes not_applicable and unknown, declared '
             'as labelled missing values of this field (R-001 Change 7; R-056 section 3.4).',
             type_='integer' if integer else 'number', missing=NUM_MISSING, minimum=0)


def record_cols():
    return [
        C('record_status', 'lk_record_status', 'Review state of this record: draft (not yet researched '
          'against sources), proposed (sourced, waiting for a human reviewer), verified (accepted by a human '
          'reviewer), deprecated (retired or merged; ID kept).', required=True),
        F('last_verified_date', 'Date a human reviewer last checked this record. Filled only when '
          'record_status is verified.', type_='date'),
        F('last_verified_by', 'Who verified the record (published as a role label, e.g. project owner). '
          'Filled only when record_status is verified.'),
    ]


def resource(name, path, title, desc, fields, pk, fks):
    return OrderedDict([
        ('name', name), ('path', path), ('type', 'table'), ('title', title), ('description', desc),
        ('format', 'csv'), ('mediatype', 'text/csv'), ('encoding', 'utf-8'), ('dialect', dict(DIALECT)),
        ('schema', OrderedDict([('fieldsMatch', 'exact'), ('missingValues', ['']), ('fields', fields),
                                ('primaryKey', [pk] if isinstance(pk, str) else pk),
                                ('foreignKeys', [{'fields': [a], 'reference': {'resource': b, 'fields': [c]}}
                                                 for a, b, c in fks])])),
    ])


def lk_fk(fields):
    """Foreign keys for every field described as 'Code from LK_X.'"""
    out = []
    for f in fields:
        m = re.search(r'Code from (LK_[A-Z_]+)\.', f['description'])
        if m:
            out.append((f['name'], m.group(1).lower(), 'code'))
    return out


def build_descriptor(phase):
    """The full descriptor for the package after Phase 3 (phase=3) or Phase 4 (phase=4)."""
    with open(os.path.join(CSV_DIR, 'datapackage.json'), encoding='utf-8-sig') as f:
        old = json.load(f)
    oldres = {r['name']: r for r in old['resources']}
    P4 = phase >= 4
    res = []

    mech_id = lambda d='The mechanism (MEC- ID).': ID('mechanism_id', 'MEC', 4, d)
    # --- mechanism
    fields = [
        ID('mechanism_id', 'MEC', 4, 'Permanent mechanism ID: MEC- plus 4 digits (R-001 Change 1a). Never '
           'renumbered or reused; a merged record keeps its ID with record_status deprecated.', unique=True),
        F('name', 'Name of the mechanism. For a product family it names the family; its procurement windows, '
          'rounds or tenors are SUB_MARKET rows.', required=True),
        F('acronym', 'Common abbreviation, if there is one.'),
        C('mechanism_class', 'lk_mechanism_class', 'What kind of mechanism this is. It decides which subtype '
          'tables apply (LK_MECHANISM_CLASS has_* columns, Phase 4).', required=True),
        C('category', 'lk_category', 'The system need or purpose the mechanism serves.', required=True),
    ]
    if P4:
        fields.append(C('jurisdiction', 'lk_jurisdiction', 'Where the mechanism applies (R-001 Question 7).',
                        required=True))
    fields.append(C('status', 'lk_status', 'Lifecycle status.'))
    if P4:
        fields += [F('status_as_of', 'Date on which the status was last checked against a source (R-006).',
                     type_='date'),
                   F('closed_to_new_entrants_from', 'Date from which no new participants or projects are '
                     'admitted, while existing ones continue (e.g. the Renewables Obligation from 2017-04-01). '
                     'Status stays live while existing contracts run (R-002 D1).', type_='date')]
    fields += [
        C('commodity', 'lk_commodity', 'The physical quantity traded or procured.'),
        C('direction', 'lk_direction', 'Direction of the action, relative to net export to the system. '
          'not_applicable is a real code, not a missing value.'),
        C('standard_variant', 'lk_dso_product_variant', 'DSO product variant (Elexon FMR-PD), or a legacy '
          'or non-standard product. Filled only when mechanism_class is dso_flexibility.'),
        ID('merged_into_mechanism_id', 'MEC', 4, 'For a deprecated record merged into a product family: '
           'the family row that replaces it (R-001 Change 12). Blank otherwise.', required=False),
        F('notes', 'Free text. Never the only home of a sourced fact.'),
    ] + record_cols()
    res.append(resource('mechanism', 'MECHANISM.csv', 'Mechanisms',
                        'One row per mechanism: a market, product family, service, scheme, charge or tax (R-001 '
                        'Change 13, Question 2). Holds only attributes common to all classes. Class-specific '
                        'attributes are in the optional 1:1 subtype tables (market_info, technical, '
                        'instrument_info, scheme_info, charge_info), allowed by LK_MECHANISM_CLASS. Procurement '
                        'windows, rounds and tenors are SUB_MARKET rows (Question 4). Was KEY_DATA (Phase 3).',
                        fields, 'mechanism_id', lk_fk(fields) + [('merged_into_mechanism_id', 'mechanism', 'mechanism_id')]))

    # --- market_info
    fields = [
        mech_id('The mechanism (MEC- ID); one row at most per mechanism.'),
        C('market_structure', 'lk_market_structure', 'Who trades with whom.'),
        F('gate_closure_offset_days', 'Day of gate closure relative to the delivery day: -1 = the day '
          'before (D-1), 0 = the delivery day.', type_='integer'),
        F('gate_closure_time', 'Local time of gate closure, HH:MM, in gate_closure_time_zone.',
          pattern='([01][0-9]|2[0-3]):[0-5][0-9]'),
        F('gate_closure_time_zone', 'IANA time zone of gate_closure_time, e.g. Europe/London. GMT is kept '
          'where the source said GMT (R-005 to check). Blank if the source gave none.',
          pattern='[A-Za-z_]+(/[A-Za-z0-9_+\\-]+)*'),
        F('min_market_period_minutes', 'Shortest delivery period traded, in minutes. Equal to the maximum '
          'when the market has one period length.', type_='integer', minimum=0),
        F('max_market_period_minutes', 'Longest delivery period traded, in minutes.', type_='integer', minimum=0),
        F('min_settlement_period_minutes', 'Shortest settlement period, in minutes.', type_='integer', minimum=0),
        F('max_settlement_period_minutes', 'Longest settlement period, in minutes.', type_='integer', minimum=0),
        F('delivery_window_start', 'Start of the daily delivery window covered, HH:MM local time.',
          pattern='([01][0-9]|2[0-3]):[0-5][0-9]'),
        F('delivery_window_end', 'End of the daily delivery window covered, HH:MM local time (24:00 = end of day).',
          pattern='([01][0-9]|2[0-3]):[0-5][0-9]|24:00'),
        C('auction_type', 'lk_auction_type', 'Auction design.'),
        C('pricing_rule', 'lk_pricing_rule', 'How the price paid is set (was Pricing Structure).'),
        C('market_objective', 'lk_market_objective', 'What the clearing optimises.'),
        C('co_optimised', 'lk_yesno', 'Whether the market is cleared jointly with other mechanisms. The '
          'partners are MECHANISM_RELATIONSHIP co_optimised_with rows (Phase 4).'),
        C('availability_payment', 'lk_yesno', 'Whether providers are paid for availability.'),
        C('utilisation_payment', 'lk_yesno', 'Whether providers are paid for utilisation.'),
        C('payment_unit', 'lk_unit', 'Unit of the availability or utilisation price.'),
        F('notes', 'Free text.'),
    ] + record_cols()
    res.append(resource('market_info', 'MARKET_INFO.csv', 'Market information (subtype)',
                        'Optional 1:1 subtype for traded and procured markets (R-001 Change 9): structure, gate '
                        'closure, periods, auction and pricing. A row exists only if it holds a value. Order types '
                        'are in ORDER_TYPES; their limits in PARAMETER_VALUES.', fields, 'mechanism_id',
                        [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    # --- technical (incl. dispatch)
    fields = [
        mech_id('The mechanism (MEC- ID); one row at most per mechanism.'),
        NUM('max_initiation_time_s', 'Maximum time from the trigger to the start of the response, seconds.'),
        NUM('max_time_to_full_delivery_s', 'Maximum time from the trigger to full delivery, seconds.'),
        NUM('lag_upper_bound_tolerance_s', 'Upper bound of the allowed response lag, seconds.'),
        NUM('ramp_time_upper_bound_s', 'Upper bound of the ramp time, seconds.'),
        NUM('ramp_rate_lower_bound_pu_per_s', 'Lower bound of the ramp rate, as a fraction of contracted MW '
            'per second (2 = 100% in 0.5 s). Unit to be confirmed against NESO service terms (R-001 Change 2).'),
        NUM('delivery_duration_minutes', 'Duration for which delivery must be sustained, minutes.'),
        NUM('min_capacity_mw', 'Minimum capacity a provider must offer, MW.'),
        NUM('max_capacity_mw', 'Maximum capacity one provider may offer, MW.'),
        C('aggregation_level', 'lk_aggregation_level', 'The level at which assets may be aggregated (was '
          'PARTICIPANTS Aggregation; Change 10).'),
        C('dispatcher', 'lk_dispatcher', 'Who decides when the provider delivers (was DISPATCH Dispatcher).'),
        C('dispatch_method', 'lk_dispatch_method', 'How delivery is triggered (was DISPATCH Dispatch Type).'),
        C('pre_fault', 'lk_yesno', 'Whether the service is used before a fault.'),
        C('post_fault', 'lk_yesno', 'Whether the service is used after a fault.'),
        F('notes', 'Free text.'),
    ] + record_cols()
    res.append(resource('technical', 'TECHNICAL.csv', 'Technical and dispatch requirements (subtype)',
                        'Optional 1:1 subtype (R-001 Changes 10-11): response times, ramp, duration, capacity '
                        'limits, aggregation and dispatch. DISPATCH was merged into it in Phase 3. Numeric columns '
                        'hold numbers in the unit of their suffix, or the codes not_applicable / unknown.',
                        fields, 'mechanism_id', [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    # --- description
    fields = [
        mech_id('The mechanism (MEC- ID); one row at most per mechanism.'),
        F('summary_paragraph', 'A short summary in the project\'s own words.'),
        F('useful_references', 'Legacy reference URLs from the original dataset, "; "-separated. To be '
          'replaced by SOURCES and CITATIONS rows once read (R-040), then dropped.'),
    ] + record_cols()
    res.append(resource('description', 'DESCRIPTION.csv', 'Descriptions',
                        'Optional 1:1 table of summaries (R-004). A row exists only if it holds a value.',
                        fields, 'mechanism_id', [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    if P4:
        fields = [
            mech_id(),
            C('instrument_type', 'lk_instrument_type', 'Futures, option, forward and so on.'),
            C('load_shape', 'lk_load_shape', 'Delivery shape, e.g. base or peak.'),
            F('contract_code', 'The venue\'s own product code.'),
            F('contract_size', 'Size of one contract, in contract_size_unit.', type_='number', minimum=0),
            C('contract_size_unit', 'lk_unit', 'Unit of contract_size (e.g. mw, mwh).'),
            F('tick_size', 'Minimum price step, in tick_size_unit.', type_='number', minimum=0),
            C('tick_size_unit', 'lk_unit', 'Unit of tick_size (e.g. gbp_per_mwh).'),
            F('currency', 'ISO 4217 currency code of the price.', pattern='[A-Z]{3}'),
            C('settlement_type', 'lk_settlement_type', 'Physical (and how) or cash settlement (R-024).'),
            F('last_trading_rule', 'When trading in a contract stops, in words.'),
            F('notes', 'Free text. Venue = operator role; clearing house = clearing_house role (MECHANISM_ORG_ROLE); '
              'underlying = has_underlying relationship.'),
        ] + record_cols()
        res.append(resource('instrument_info', 'INSTRUMENT_INFO.csv', 'Instrument information (subtype)',
                            'Optional 1:1 subtype for exchange_derivative and otc_bilateral mechanisms (R-001 '
                            'Change 13). Tenors are SUB_MARKET contract_tenor rows.', fields, 'mechanism_id',
                            [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))
        fields = [
            mech_id(),
            F('legal_basis', 'The statute, regulations or licence conditions that create the scheme, in words. '
              'The documents themselves are SOURCES rows cited on this field.'),
            C('allocation_method', 'lk_allocation_method', 'How contracts or support are awarded.'),
            C('allocation_frequency', 'lk_frequency', 'How often allocation happens.'),
            F('min_agreement_length', 'Shortest agreement length offered under the scheme, ISO 8601 duration '
              '(e.g. P1Y). Per-round or per-auction lengths are on SUB_MARKET (R-022).', type_='duration'),
            F('max_agreement_length', 'Longest agreement length offered, ISO 8601 duration (e.g. P15Y).',
              type_='duration'),
            C('price_basis', 'lk_price_basis', 'What the price or payment is based on.'),
            C('indexation', 'lk_indexation', 'Index used to uprate prices or payments.'),
            F('eligibility_summary', 'Who may apply, in words. Participant types are ELIGIBILITY rows.'),
            F('notes', 'Free text. Policy owner, counterparty and delivery body are MECHANISM_ORG_ROLE rows; '
              'funding is a funded_by relationship; dated values are PARAMETER_VALUES rows.'),
        ] + record_cols()
        res.append(resource('scheme_info', 'SCHEME_INFO.csv', 'Scheme information (subtype)',
                            'Optional 1:1 subtype for capacity_mechanism, revenue_support_scheme and '
                            'certificate_scheme mechanisms (R-001 Change 13).', fields, 'mechanism_id',
                            [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))
        fields = [
            mech_id(),
            F('legal_basis', 'The statute, regulations or licence conditions behind the charge, in words.'),
            C('governing_code', 'lk_industry_code', 'Industry code holding the charging methodology '
              '(e.g. CUSC, DCUSA, BSC), or none.'),
            F('governing_code_section', 'Section or schedule of the governing code, e.g. "Section 14".'),
            F('charging_basis', 'What the charge is levied on, in words (e.g. supplier demand 4pm-7pm on '
              'winter working days).'),
            C('charging_unit', 'lk_unit', 'Main unit in which rates are published.'),
            C('tariff_period', 'lk_tariff_period', 'Period for which a rate is set.'),
            C('locational', 'lk_yesno', 'Whether rates vary by location.'),
            F('zone_basis', 'If locational: the zones used, in words.'),
            C('single_published_rate', 'lk_yesno', 'yes: one rate per tariff period applies to all payers and '
              'is recorded in PARAMETER_VALUES; no: the amount is set per payer (e.g. the Capacity Market '
              'supplier charge), so PARAMETER_VALUES holds only budgets or totals.'),
            F('exemptions_summary', 'Main exemptions and reliefs, in words.'),
            F('notes', 'Free text. The charging body is the operator role (R-003 D5); payers are ELIGIBILITY '
              'charged_party rows; what the charge funds is a funded_by relationship.'),
        ] + record_cols()
        res.append(resource('charge_info', 'CHARGE_INFO.csv', 'Charge information (subtype)',
                            'Optional 1:1 subtype for network_charge, system_charge, policy_levy, tax and '
                            'emissions_trading mechanisms (R-001 Change 13).', fields, 'mechanism_id',
                            [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    # --- sub_market
    fields = [
        ID('sub_market_id', 'SUB', 6, 'Permanent sub-market ID: SUB- plus 6 digits (R-001 Change 1a).', unique=True),
        mech_id('The product family (MEC- ID) this sub-market belongs to.'),
        C('sub_market_type', 'lk_sub_market_type', 'DSO sub-market, auction window, allocation round or '
          'contract tenor.', required=True),
        F('name', 'Name of the sub-market as its operator uses it (e.g. "Sub-Market 3", "T-4 auction", '
          '"AR7", "Month").', required=True),
        F('external_code', 'The operator\'s own code for the sub-market, if any.'),
        ID('legacy_mechanism_id', 'MEC', 4, 'The mechanism row this sub-market was created from in Phase 3 '
           '(deprecated unless it is the family row itself). Blank for later rows.', required=False),
        C('contract_length_band', 'lk_contract_length_band', 'FMR-SMD auction contract length band, where a '
          'source gives only the band (was KEY_DATA Contract Length Band).'),
        F('min_contract_length', 'Shortest contract length offered, ISO 8601 duration (R-022). For a '
          'futures tenor, min = max = the tenor.', type_='duration'),
        F('max_contract_length', 'Longest contract length offered, ISO 8601 duration. The day / week / month '
          '/ year / multi-year flags are derived from min and max in a view, not stored (R-022).', type_='duration'),
        F('procurement_lead_time', 'Time from procurement to the start of delivery, ISO 8601 duration '
          '(e.g. P4Y for a T-4 auction).', type_='duration'),
        C('procurement_frequency', 'lk_frequency', 'How often the sub-market procures or trades.'),
        F('delivery_start_date', 'First delivery date covered (e.g. a regulatory or delivery year).', type_='date'),
        F('delivery_end_date', 'Last delivery date covered.', type_='date'),
        C('status', 'lk_status', 'Lifecycle status of this sub-market.'),
        F('status_as_of', 'Date the status was last checked.', type_='date'),
        F('notes', 'Free text.'),
    ] + record_cols()
    res.append(resource('sub_market', 'SUB_MARKET.csv', 'Sub-markets, rounds and tenors',
                        'One row per procurement window, allocation round, auction window or contract tenor of a '
                        'product family (R-001 Change 12, Question 4). The term follows Elexon FMR-SMD: one '
                        'operator procuring one product in one time period.', fields, 'sub_market_id',
                        [('mechanism_id', 'mechanism', 'mechanism_id'),
                         ('legacy_mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    # --- order_types
    fields = [
        ID('order_type_id', 'ORD', 6, 'Permanent order-type row ID: ORD- plus 6 digits (new prefix, R-056).', unique=True),
        mech_id(),
        C('order_type', 'lk_order_type', 'The order type.', required=True),
        C('supported', 'lk_yesno', 'Whether the market accepts this order type.', required=True),
        F('notes', 'Free text. Limits (e.g. maximum block size) are PARAMETER_VALUES rows with this order_type_id.'),
    ] + record_cols()
    res.append(resource('order_types', 'ORDER_TYPES.csv', 'Order types',
                        'One row per mechanism and order type (R-001 Change 9). Replaces the MARKET_INFO order '
                        'columns; an order type is added only when sourced.', fields, 'order_type_id',
                        [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    # --- eligibility
    fields = [
        ID('eligibility_id', 'ELG', 6, 'Permanent eligibility row ID: ELG- plus 6 digits (new prefix, R-056).', unique=True),
        mech_id(),
        C('participant_type', 'lk_participant_type', 'The kind of participant.', required=True),
        C('participation_role', 'lk_participation_role', 'provider (may take part) or charged_party (must '
          'pay or comply).', required=True),
        C('applies', 'lk_yesno', 'yes: this participant type has this role; no: it does not.', required=True),
        F('conditions', 'Conditions or limits, in words (e.g. minimum size).'),
        F('notes', 'Free text.'),
    ] + record_cols()
    res.append(resource('eligibility', 'ELIGIBILITY.csv', 'Eligibility and charged parties',
                        'Long-format table of who may take part in, or must pay, each mechanism (R-001 Change 10; '
                        'was PARTICIPANTS). A new participant type is a new row and lookup code, not a column.',
                        fields, 'eligibility_id', [('mechanism_id', 'mechanism', 'mechanism_id')] + lk_fk(fields)))

    # --- parameter_values
    fields = [
        ID('parameter_value_id', 'PAR', 6, 'Permanent parameter value ID: PAR- plus 6 digits (R-001 Change 1a).', unique=True),
        mech_id(),
        ID('sub_market_id', 'SUB', 6, 'The sub-market, round or tenor the value belongs to, if any.', required=False),
        ID('order_type_id', 'ORD', 6, 'The order type the value belongs to, if any.', required=False),
        C('parameter', 'lk_parameter', 'What the value measures.', required=True),
        F('qualifier', 'What the value is for within the parameter, in words (e.g. "offshore wind, England '
          'and Wales", "half-hourly demand").'),
        F('value', 'The value: a number only, in unit.', type_='number', required=True),
        C('unit', 'lk_unit', 'Unit of value, as published (not rescaled).', required=True),
        F('price_base_year', 'For real-terms prices: the price base year (e.g. 2024 for "2024 prices").', type_='year'),
        F('valid_from', 'First day the value applies. Blank if the source gives no start date.', type_='date'),
        F('valid_to', 'Last day the value applies. Blank if open-ended (no end date published).', type_='date'),
        F('as_of_date', 'Date the value was published or decided.', type_='date'),
        C('value_status', 'lk_value_status', 'final, draft, forecast or proposed. Blank = not stated.'),
        ID('source_id', 'SRC', 4, 'The main source of the value. Further sources are CITATIONS rows.'),
        F('notes', 'Free text.'),
    ] + record_cols()
    res.append(resource('parameter_values', 'PARAMETER_VALUES.csv', 'Parameter values (dated)',
                        'Dated numeric values of a mechanism, sub-market or order type: rates, prices, limits, '
                        'targets (R-001 Change 13). Values that change over time are new rows, never overwrites. '
                        'Created in Phase 3 to hold the MARKET_INFO order limits.', fields, 'parameter_value_id',
                        [('mechanism_id', 'mechanism', 'mechanism_id'), ('sub_market_id', 'sub_market', 'sub_market_id'),
                         ('order_type_id', 'order_types', 'order_type_id'), ('source_id', 'sources', 'source_id')]
                        + lk_fk(fields)))

    if P4:
        fields = [
            ID('relationship_id', 'REL', 4, 'Permanent relationship ID: REL- plus 4 digits (R-001 Change 1a).', unique=True),
            ID('from_mechanism_id', 'MEC', 4, 'The subject mechanism (read: from relationship_type to).'),
            ID('to_mechanism_id', 'MEC', 4, 'The object mechanism.'),
            C('relationship_type', 'lk_relationship_type', 'The link. For a symmetric type the row is stored '
              'once, with from_mechanism_id < to_mechanism_id.', required=True),
            F('valid_from', 'First day the link holds, if known.', type_='date'),
            F('valid_to', 'Last day the link holds, if it has ended.', type_='date'),
            ID('source_id', 'SRC', 4, 'The main source of the link. Further sources are CITATIONS rows.'),
            F('notes', 'Free text: the basis of the link and any doubt.'),
        ] + record_cols()
        res.append(resource('mechanism_relationship', 'MECHANISM_RELATIONSHIP.csv', 'Relationships between mechanisms',
                            'How mechanisms link: variant, underlying, funding, settlement, co-optimisation, '
                            'replacement and coupling (R-001 Change 13).', fields, 'relationship_id',
                            [('from_mechanism_id', 'mechanism', 'mechanism_id'), ('to_mechanism_id', 'mechanism', 'mechanism_id'),
                             ('source_id', 'sources', 'source_id')] + lk_fk(fields)))

    # --- mechanism_org_role (+ sub_market_id)
    mor = copy.deepcopy(oldres['mechanism_org_role'])
    fl = mor['schema']['fields']
    idx = [f['name'] for f in fl].index('mechanism_id')
    fl.insert(idx + 1, ID('sub_market_id', 'SUB', 6, 'If the role applies to one sub-market only (e.g. a '
                          'platform used for one window): that SUB_MARKET row, which must belong to mechanism_id. '
                          'Blank = the whole mechanism.', required=False))
    for f in fl:
        if f['name'] == 'mechanism_id':
            f['description'] = 'The mechanism (MEC- ID).'
    for fk in mor['schema']['foreignKeys']:
        if fk['reference']['resource'] == 'key_data':
            fk['reference'] = {'resource': 'mechanism', 'fields': ['mechanism_id']}
    mor['schema']['foreignKeys'].insert(1, {'fields': ['sub_market_id'],
                                            'reference': {'resource': 'sub_market', 'fields': ['sub_market_id']}})

    keep_order = ['organisations', 'sources']
    res.append(mor)
    for n in keep_order:
        res.append(copy.deepcopy(oldres[n]))
    cit = copy.deepcopy(oldres['citations'])
    cit['description'] = cit['description'].replace(
        'When Phase 3 renames headers, the migration rewrites this column.', '')
    for f in cit['schema']['fields']:
        if f['name'] == 'field_name':
            f['description'] = ('Column of the cited table, as in its current header (snake_case since Phase 3; '
                                'the Phase 3 apply rewrote older names), or * for the whole record (R-001 Question 5).')
        if f['name'] == 'table_name':
            f['description'] = 'Resource name of the cited table, as in datapackage.json (e.g. mechanism, technical, sub_market, lk_platform).'
    res.append(cit)
    chg = copy.deepcopy(oldres['change_log'])
    for f in chg['schema']['fields']:
        if f['name'] == 'table_name':
            f['description'] = ('Resource name as it was when the change was made (key_data, dispatch and '
                                'participants survive only here). A rename_table row maps an old name to the new one.')
    res.append(chg)

    # --- lookups: existing (modified where needed) + new
    lks = [r for r in old['resources'] if r['name'].startswith('lk_')]
    new_lk = list(NEW_LOOKUPS_P3) + (list(NEW_LOOKUPS_P4) if P4 else [])
    template = oldres['lk_yesno']
    for name in new_lk:
        r = copy.deepcopy(template)
        r['name'], r['path'] = name.lower(), name + '.csv'
        r['title'] = 'Lookup: ' + name[3:].lower().replace('_', ' ')
        r['description'] = (LOOKUP_DESC[name] + ' Lookup table (R-001 Change 6): columns code, label, '
                            'definition, source_id. To add a value, add a row with a sourced definition.')
        for extra in LK_EXTRA_HDR.get(name, []):
            if extra == 'inverse_label':
                r['schema']['fields'].append(F('inverse_label', 'Label read from the to-mechanism\'s side.', required=True))
            if extra == 'symmetric':
                r['schema']['fields'].append(C('symmetric', 'lk_yesno', 'yes: the link means the same in both '
                                               'directions and is stored once.', required=True))
                r['schema']['foreignKeys'].append({'fields': ['symmetric'], 'reference': {'resource': 'lk_yesno', 'fields': ['code']}})
        lks.append(r)
    for r in lks:
        if r['name'] == 'lk_contract_length_band':
            for f in r['schema']['fields']:
                if f['name'] == 'max_duration_inclusive':
                    f.setdefault('constraints', {}).pop('required', None)
                    if not f['constraints']:
                        del f['constraints']
                    f['description'] = (f.get('description', '') + ' Blank for the open-ended top band (gt_year).').strip()
            r['description'] = r['description'].replace('KEY_DATA', 'SUB_MARKET')
        if r['name'] == 'lk_mechanism_class' and P4:
            for c in SUBTYPE_COLS:
                r['schema']['fields'].append(C(c, 'lk_yesno', f'yes if mechanisms of this class may have a '
                                               f'{c[4:].upper()} row (R-001 Change 13).', required=True))
                r['schema']['foreignKeys'].append({'fields': [c], 'reference': {'resource': 'lk_yesno', 'fields': ['code']}})
    res += lks

    pkg = OrderedDict((k, v) for k, v in old.items() if k != 'resources')
    pkg['description'] = (old['description'].replace(
        'Some columns are still plain text while their lookups are drafted (R-020); their descriptions name the target.',
        'Headers are snake_case with the unit as a suffix (_s seconds, _minutes, _days, _mw, _pu_per_s; R-001 '
        'Question 3); ISO 8601 durations carry their own unit. Numeric columns may also hold not_applicable or '
        'unknown, declared as labelled missing values of that field.')
        + f' Structure: R-001 Phases 1-{phase} (design R-056).')
    pkg['resources'] = res
    return pkg


LOOKUP_DESC = {
    'LK_SUB_MARKET_TYPE': 'Kinds of SUB_MARKET row.',
    'LK_FREQUENCY': 'How often procurement, allocation or trading happens.',
    'LK_ORDER_TYPE': 'Order types accepted by exchange auctions and procurement platforms (ORDER_TYPES).',
    'LK_PARTICIPANT_TYPE': 'Kinds of participant (ELIGIBILITY).',
    'LK_PARTICIPATION_ROLE': 'Whether an ELIGIBILITY row says who may take part or who must pay.',
    'LK_DISPATCH_METHOD': 'How delivery is triggered (TECHNICAL dispatch_method).',
    'LK_UNIT': 'Units of measure for values and prices, written ASCII-safe (GBP, not the pound sign).',
    'LK_PARAMETER': 'What a PARAMETER_VALUES row measures.',
    'LK_VALUE_STATUS': 'Publication status of a PARAMETER_VALUES row.',
    'LK_JURISDICTION': 'Where a mechanism applies (R-001 Question 7).',
    'LK_RELATIONSHIP_TYPE': 'Types of MECHANISM_RELATIONSHIP link, with the label read from the other side '
                            'and whether the link is symmetric.',
    'LK_INSTRUMENT_TYPE': 'Kinds of traded instrument (INSTRUMENT_INFO). Codes to be added by R-059/R-024.',
    'LK_LOAD_SHAPE': 'Delivery shapes of traded contracts (INSTRUMENT_INFO). Codes to be added by R-059/R-024.',
    'LK_SETTLEMENT_TYPE': 'Physical or cash settlement of instruments (R-001 Change 6). Codes to be added by R-024.',
    'LK_ALLOCATION_METHOD': 'How a scheme awards contracts or support (SCHEME_INFO). Codes to be added by R-059.',
    'LK_PRICE_BASIS': 'What a scheme price or payment is based on (SCHEME_INFO). Codes to be added by R-059.',
    'LK_INDEXATION': 'Price indices used to uprate payments (SCHEME_INFO). Codes to be added by R-059.',
    'LK_INDUSTRY_CODE': 'GB industry codes holding charging methodologies (CHARGE_INFO). Codes to be added by R-059.',
    'LK_TARIFF_PERIOD': 'Periods for which a charge rate is set (CHARGE_INFO). Codes to be added by R-059.',
}


# --------------------------------------------------------------------------------------------
# Stage B: build the scratch packages from CSV/ + the mapping files
# --------------------------------------------------------------------------------------------
class Log:
    def __init__(self, start, item):
        self.n, self.item, self.rows = start, item, []

    def add(self, table, key, field, ctype, old, new, reason, source=''):
        self.rows.append(OrderedDict([
            ('change_id', f'CHG-{self.n:06d}'), ('backlog_item', self.item), ('proposal_file', PROPOSAL),
            ('table_name', table), ('record_key', key), ('field_name', field), ('change_type', ctype),
            ('old_value', old), ('new_value', new), ('source_id', source), ('reason', reason),
            ('status', 'applied'), ('reviewer', REVIEWER), ('decided_date', DECIDED),
            ('applied_date', APPLY_DATE), ('legacy_log_row', '')]))
        self.n += 1


def lowest(*statuses):
    s = [x for x in statuses if x]
    if 'deprecated' in s:
        return 'deprecated'
    return min(s, key=lambda x: STATUS_RANK[x]) if s else 'draft'


def stage_build(out):
    out3, out4 = os.path.join(ROOT, out, 'phase3'), os.path.join(ROOT, out, 'phase4')
    pkg3 = json.load(open(os.path.join(SPEC_DIR, 'datapackage_phase3.json'), encoding='utf-8'))
    pkg4 = json.load(open(os.path.join(SPEC_DIR, 'datapackage.json'), encoding='utf-8'))
    T = {}          # resource name -> (header, rows)
    _, chg = cur('CHANGE_LOG.csv')
    log = Log(int(chg[-1]['change_id'][4:]) + 1, 'R-057')
    R3 = 'R-001 Phase 3 per R-056 (main-session approval under the human\'s delegation)'

    # unchanged tables
    for fn, rn in [('ORGANISATIONS.csv', 'organisations'), ('SOURCES.csv', 'sources')]:
        T[rn] = cur(fn)
    for r in pkg3['resources']:
        if r['name'].startswith('lk_'):
            p = os.path.join(CSV_DIR, r['path'])
            if os.path.exists(p):
                T[r['name']] = cur(r['path'])
    # lookups: additions and new
    h, rows = T['lk_change_type']
    rows += spec('lookups/LK_CHANGE_TYPE_additions.csv')[1]
    h, rows = T['lk_contract_length_band']
    rows += spec('lookups/LK_CONTRACT_LENGTH_BAND_additions.csv')[1]
    for name in NEW_LOOKUPS_P3:
        T[name.lower()] = spec(f'lookups/{name}.csv')
        log.add(name.lower(), '', '', 'add_table', '', name + '.csv', R3)
    for code in ('rename_table', 'drop_table', 'move_value', 'merge_record', 'drop_record'):
        log.add('lk_change_type', code, '*', 'add_record', '', code, R3)
    log.add('lk_contract_length_band', 'gt_year', '*', 'add_record', '', 'gt_year', R3 + ' (R-022, R-002 D3)')

    # --- mechanism
    _, kd = cur('KEY_DATA.csv')
    rowmap = {r['old_id']: r for r in spec('ROW_MAP_MECHANISM.csv')[1]}
    log.add('key_data', '', '', 'rename_table', 'key_data', 'mechanism', R3 + ' (Question 2)')
    for c in COLUMN_MAP:
        if c[0] == 'key_data' and c[4] == 'rename' and c[1] != c[3]:
            log.add('mechanism', '', c[3], 'rename_column', c[1], c[3], R3 + ' (Question 3)')
    log.add('mechanism', '', 'merged_into_mechanism_id', 'add_column', '', 'merged_into_mechanism_id', R3 + ' (Change 12)')
    mech = []
    for r in kd:
        m = rowmap[r['ID']]
        new = OrderedDict([('mechanism_id', r['ID']), ('name', m['new_name']), ('acronym', r['Acronym']),
                           ('mechanism_class', r['Mechanism Class']), ('category', r['Category']),
                           ('status', r['Status']), ('commodity', r['Commodity']), ('direction', r['Direction']),
                           ('standard_variant', r['Standard Variant']),
                           ('merged_into_mechanism_id', m['merged_into_mechanism_id']), ('notes', r['Notes']),
                           ('record_status', m['new_record_status']), ('last_verified_date', r['last_verified_date']),
                           ('last_verified_by', r['last_verified_by'])])
        if new['name'] != r['Market Name']:
            log.add('mechanism', r['ID'], 'name', 'set_value', r['Market Name'], new['name'],
                    R3 + ': product family row (Change 12, Question 4)')
        if m['phase3_action'] == 'merge':
            log.add('mechanism', r['ID'], 'merged_into_mechanism_id', 'merge_record', '', m['merged_into_mechanism_id'],
                    R3 + f': merged into the family row; kept as a {m["sub_market_type"]} SUB_MARKET row')
            log.add('mechanism', r['ID'], 'record_status', 'set_value', r['record_status'], 'deprecated', R3)
        mech.append(new)
    T['mechanism'] = (list(mech[0].keys()), mech)
    deprecated = {r['mechanism_id'] for r in mech if r['record_status'] == 'deprecated'}
    log.add('key_data', '', 'Contract Length Band', 'move_value', 'key_data.Contract Length Band',
            'sub_market.contract_length_band', R3 + ': every filled value is a DSO row (SUB_MARKET_SEED legacy_mechanism_id)')
    log.add('mechanism', '', 'Contract Length Band', 'drop_column', 'Contract Length Band', '', R3)

    # --- sub_market
    T['sub_market'] = spec('SUB_MARKET_SEED.csv')
    log.add('sub_market', '', '', 'add_table', '', 'SUB_MARKET.csv', R3 + ' (Change 12)')
    for r in T['sub_market'][1]:
        log.add('sub_market', r['sub_market_id'], '*', 'add_record', '', f'{r["mechanism_id"]} / {r["name"]}',
                R3 + f': from {r["legacy_mechanism_id"]}')

    # --- market_info, order_types, parameter_values
    _, mi = cur('MARKET_INFO.csv')
    mi_rows, ord_rows, par_rows = [], [], []
    for c in COLUMN_MAP:
        if c[0] == 'market_info' and c[4] in ('drop_empty', 'drop_copy'):
            log.add('market_info', '', c[1], 'drop_column', c[1], '', R3 + ' (Change 9): ' + (c[5] or c[4]))
        elif c[0] == 'market_info' and c[4] == 'rename' and c[1] != c[3]:
            log.add('market_info', '', c[3], 'rename_column', c[1], c[3], R3 + ' (Question 3)')
        elif c[0] == 'market_info' and c[4].startswith(('split', 'convert')):
            log.add('market_info', '', c[1], 'drop_column', c[1], c[3], R3 + ': ' + c[5])
        elif c[0] == 'market_info' and c[4].startswith('to_'):
            log.add('market_info', '', c[1], 'move_value', 'market_info.' + c[1], f'{c[2]}.{c[3]}', R3 + ': ' + c[5])
    vals_cols = [c[1] for c in COLUMN_MAP if c[0] == 'market_info' and c[1] not in
                 ('ID', 'Market Name', 'record_status', 'last_verified_date', 'last_verified_by')]
    for r in mi:
        i = r['ID']
        if not any(r[c] for c in vals_cols):
            log.add('market_info', i, '*', 'drop_record', '(blank row)', '', R3 + ': optional 1:1 subtype; no values')
            continue
        gco, gct, gtz = parse_timing(r['Market Timing']) if r['Market Timing'] else ('', '', '')
        ws, we = parse_coverage(r['Period Coverage']) if r['Period Coverage'] else ('', '')
        mp = parse_range(r['Market Period [mins]']) if r['Market Period [mins]'] else ('', '')
        sp = parse_range(r['Settlement Period [mins]']) if r['Settlement Period [mins]'] else ('', '')
        new = OrderedDict([
            ('mechanism_id', i), ('market_structure', r['Market Structure']),
            ('gate_closure_offset_days', gco), ('gate_closure_time', gct), ('gate_closure_time_zone', gtz),
            ('min_market_period_minutes', mp[0]), ('max_market_period_minutes', mp[1]),
            ('min_settlement_period_minutes', sp[0]), ('max_settlement_period_minutes', sp[1]),
            ('delivery_window_start', ws), ('delivery_window_end', we),
            ('auction_type', r['Auction Type']), ('pricing_rule', r['Pricing Structure']),
            ('market_objective', r['Market Objective']), ('co_optimised', r['Market Co-Optimisation']),
            ('availability_payment', r['Availability Payment']), ('utilisation_payment', r['Utilisation Payment']),
            ('payment_unit', UNIT_CODE.get(r['Payment Unit'], r['Payment Unit'])),
            ('notes', r['Notes']),
            ('record_status', 'deprecated' if i in deprecated else r['record_status']),
            ('last_verified_date', r['last_verified_date']), ('last_verified_by', r['last_verified_by'])])
        for old_col, new_cols in [('Market Timing', 'gate_closure_offset_days;gate_closure_time;gate_closure_time_zone'),
                                  ('Period Coverage', 'delivery_window_start;delivery_window_end'),
                                  ('Market Period [mins]', 'min_market_period_minutes;max_market_period_minutes'),
                                  ('Settlement Period [mins]', 'min_settlement_period_minutes;max_settlement_period_minutes'),
                                  ('Payment Unit', 'payment_unit')]:
            if r[old_col]:
                log.add('market_info', i, new_cols, 'set_value', r[old_col],
                        ';'.join(new[c] for c in new_cols.split(';')), R3 + f': {old_col} converted (VALUE_MAP)')
        mi_rows.append(new)
        # order types
        for col, ot in (('Parent-Child Orders', 'parent_child'), ('Block Orders', 'block')):
            if r[col]:
                oid = f'ORD-{len(ord_rows) + 1:06d}'
                ord_rows.append(OrderedDict([('order_type_id', oid), ('mechanism_id', i), ('order_type', ot),
                                             ('supported', r[col]), ('notes', ''),
                                             ('record_status', r['record_status']), ('last_verified_date', ''),
                                             ('last_verified_by', '')]))
                log.add('order_types', oid, '*', 'add_record', f'market_info {i} {col} = {r[col]}', f'{i} / {ot} / {r[col]}', R3 + ' (Change 9)')
                params = ([('Max Parent-Child Generations', 'max_parent_child_generations'),
                           ('Max Children per Parent', 'max_children_per_parent'),
                           ('Max Parents per Child', 'max_parents_per_child')] if ot == 'parent_child'
                          else [('Maximum Block Size', 'max_block_size')])
                for pcol, pcode in params:
                    if r[pcol]:
                        pid = f'PAR-{len(par_rows) + 1:06d}'
                        val = r[pcol].split()[0]
                        par_rows.append(OrderedDict([
                            ('parameter_value_id', pid), ('mechanism_id', i), ('sub_market_id', ''),
                            ('order_type_id', oid), ('parameter', pcode), ('qualifier', ''), ('value', val),
                            ('unit', 'mw' if pcode == 'max_block_size' else 'count'), ('price_base_year', ''),
                            ('valid_from', ''), ('valid_to', ''), ('as_of_date', ''), ('value_status', ''),
                            ('source_id', ORIGINAL_SRC),
                            ('notes', 'From the original dataset. The EPEX block-parameter document is to be added '
                                      'as a source (R-040).' if i in ('MEC-0057', 'MEC-0058', 'MEC-0059', 'MEC-0060') else ''),
                            ('record_status', r['record_status']), ('last_verified_date', ''), ('last_verified_by', '')]))
                        log.add('parameter_values', pid, '*', 'add_record', f'market_info {i} {pcol} = {r[pcol]}',
                                f'{pcode} = {val}', R3 + ' (Change 9)', ORIGINAL_SRC)
    for c in ('gate_closure_offset_days', 'gate_closure_time', 'gate_closure_time_zone', 'min_market_period_minutes',
              'max_market_period_minutes', 'min_settlement_period_minutes', 'max_settlement_period_minutes',
              'delivery_window_start', 'delivery_window_end', 'payment_unit'):
        log.add('market_info', '', c, 'add_column', '', c, R3 + ' (Change 9: split or converted column)')
    T['market_info'] = (list(mi_rows[0].keys()), mi_rows)
    T['order_types'] = (list(ord_rows[0].keys()), ord_rows)
    T['parameter_values'] = (list(par_rows[0].keys()), par_rows)
    log.add('order_types', '', '', 'add_table', '', 'ORDER_TYPES.csv', R3 + ' (Change 9)')
    log.add('parameter_values', '', '', 'add_table', '', 'PARAMETER_VALUES.csv', R3 + ' (Change 9; Change 13 table created early)')

    # --- technical (+ dispatch, participants.Aggregation)
    _, te = cur('TECHNICAL.csv')
    _, di = cur('DISPATCH.csv')
    _, pa = cur('PARTICIPANTS.csv')
    dmap, pmap = {r['ID']: r for r in di}, {r['ID']: r for r in pa}
    tcols = [c for c in COLUMN_MAP if c[0] == 'technical' and c[1] not in
             ('ID', 'Market Name', 'record_status', 'last_verified_date', 'last_verified_by', 'Notes')]
    log.add('dispatch', '', '', 'drop_table', 'dispatch', 'technical', R3 + ' (Change 10): merged into technical')
    for c in COLUMN_MAP:
        if c[0] == 'technical' and c[1] != c[3] and c[3]:
            log.add('technical', '', c[3], 'rename_column', c[1], c[3], R3 + ' (Question 3, Change 11)')
        if c[0] == 'dispatch' and c[3] and c[1] not in ('ID',):
            log.add('dispatch', '', c[1], 'move_value', 'dispatch.' + c[1], 'technical.' + c[3], R3 + ' (Change 10)')
    log.add('participants', '', 'Aggregation', 'move_value', 'participants.Aggregation', 'technical.aggregation_level', R3 + ' (Change 10)')
    te_rows = []
    for r in te:
        i = r['ID']
        d, p = dmap[i], pmap[i]
        new = OrderedDict([('mechanism_id', i)])
        for c in tcols:
            v = r[c[1]]
            if v == 'N/A':
                log.add('technical', i, c[3], 'set_value', 'N/A', 'not_applicable', R3 + ' (Change 7, Change 11)')
                v = 'not_applicable'
            new[c[3]] = v
        dm = DISPATCH_METHOD[d['Dispatch Type']]
        note = r['Notes']
        if d['Dispatch Type'] == 'BOA/OBP':
            note = (note + ' ' if note else '') + ('Instructed by Bid-Offer Acceptance or through the Open Balancing '
                                                   'Platform (was Dispatch Type "BOA/OBP").')
        if d['Dispatch Type']:
            log.add('technical', i, 'dispatch_method', 'set_value', d['Dispatch Type'], dm, R3 + ' (Change 10; VALUE_MAP)')
        new.update([('aggregation_level', p['Aggregation']), ('dispatcher', d['Dispatcher']), ('dispatch_method', dm),
                    ('pre_fault', d['Pre-Fault']), ('post_fault', d['Post-Fault']), ('notes', note)])
        has = any(new[k] for k in new if k != 'mechanism_id')
        if not has:
            for t in ('technical', 'dispatch'):
                log.add(t, i, '*', 'drop_record', '(blank row)', '', R3 + ': optional 1:1 subtype; no values')
            continue
        st = lowest(r['record_status'], d['record_status'], p['record_status'] if p['Aggregation'] else '')
        new.update([('record_status', 'deprecated' if i in deprecated else st),
                    ('last_verified_date', ''), ('last_verified_by', '')])
        te_rows.append(new)
    T['technical'] = (list(te_rows[0].keys()), te_rows)
    for name in ('aggregation_level', 'dispatcher', 'dispatch_method', 'pre_fault', 'post_fault'):
        log.add('technical', '', name, 'add_column', '', name, R3 + ' (Change 10)')

    # --- eligibility
    el = []
    log.add('participants', '', '', 'drop_table', 'participants', 'eligibility; technical',
            R3 + ' (Change 10): yes/no columns became ELIGIBILITY rows; Aggregation moved to technical')
    for r in pa:
        any_val = False
        for col, ptype in PARTICIPANT_COLS:
            if r[col]:
                any_val = True
                eid = f'ELG-{len(el) + 1:06d}'
                el.append(OrderedDict([('eligibility_id', eid), ('mechanism_id', r['ID']), ('participant_type', ptype),
                                       ('participation_role', 'provider'), ('applies', r[col]), ('conditions', ''),
                                       ('notes', ''), ('record_status', 'deprecated' if r['ID'] in deprecated else r['record_status']),
                                       ('last_verified_date', ''), ('last_verified_by', '')]))
                log.add('eligibility', eid, '*', 'add_record', f'participants {r["ID"]} {col} = {r[col]}',
                        f'{r["ID"]} / {ptype} / provider / {r[col]}', R3 + ' (Change 10)')
        if not any_val and not r['Aggregation'] and not r['Notes']:
            log.add('participants', r['ID'], '*', 'drop_record', '(blank row)', '', R3 + ': no values')
    T['eligibility'] = (list(el[0].keys()), el)
    log.add('eligibility', '', '', 'add_table', '', 'ELIGIBILITY.csv', R3 + ' (Change 10)')

    # --- description
    _, de = cur('DESCRIPTION.csv')
    de_rows = []
    for c in COLUMN_MAP:
        if c[0] == 'description' and c[3] and c[1] != c[3]:
            log.add('description', '', c[3], 'rename_column', c[1], c[3], R3 + ' (Question 3)')
    for r in de:
        if not (r['Summary Paragraph'] or r['Useful References']):
            log.add('description', r['ID'], '*', 'drop_record', '(blank row)', '', R3 + ': optional 1:1 table; no values')
            continue
        de_rows.append(OrderedDict([('mechanism_id', r['ID']), ('summary_paragraph', r['Summary Paragraph']),
                                    ('useful_references', r['Useful References']),
                                    ('record_status', 'deprecated' if r['ID'] in deprecated else r['record_status']),
                                    ('last_verified_date', ''), ('last_verified_by', '')]))
    T['description'] = (list(de_rows[0].keys()), de_rows)

    # --- mechanism_org_role: + sub_market_id; duplicate roles of merged rows -> deprecated
    h, mor = cur('MECHANISM_ORG_ROLE.csv')
    h = h[:2] + ['sub_market_id'] + h[2:]
    log.add('mechanism_org_role', '', 'sub_market_id', 'add_column', '', 'sub_market_id', R3 + ' (Change 12)')
    sig = lambda r: (r['org_id'], r['role'], r['platform_code'], r['valid_from'], r['valid_to'])
    surv_roles = defaultdict(dict)
    for r in mor:
        surv_roles[r['mechanism_id']][sig(r)] = r['role_id']
    rows = []
    for r in mor:
        r = OrderedDict((k, r.get(k, '')) for k in h)
        m = rowmap[r['mechanism_id']]
        if m['phase3_action'] == 'merge':
            target = surv_roles[m['merged_into_mechanism_id']].get(sig(r))
            if target:
                note = (f'Duplicate of {target} after {r["mechanism_id"]} was merged into '
                        f'{m["merged_into_mechanism_id"]} (R-056).')
                log.add('mechanism_org_role', r['role_id'], 'record_status', 'set_value', r['record_status'],
                        'deprecated', R3 + ': ' + note)
                r['notes'] = (r['notes'] + ' ' if r['notes'] else '') + note
                r['record_status'] = 'deprecated'
            else:
                # not a duplicate: keep it live, scoped to the sub-market made from the old row
                sub = next(s['sub_market_id'] for s in T['sub_market'][1] if s['legacy_mechanism_id'] == r['mechanism_id'])
                log.add('mechanism_org_role', r['role_id'], 'mechanism_id', 'set_value', r['mechanism_id'],
                        m['merged_into_mechanism_id'], R3 + f': role scoped to {sub}')
                r['mechanism_id'], r['sub_market_id'] = m['merged_into_mechanism_id'], sub
        rows.append(r)
    T['mechanism_org_role'] = (h, rows)

    # --- citations: rewrite targets
    h, cits = cur('CITATIONS.csv')
    rename = {(c[0], c[1]): (c[2], c[3]) for c in COLUMN_MAP if c[2] and ';' not in c[3]}
    rename[('key_data', 'Market Name')] = ('mechanism', 'name')
    elg_key = {(r['mechanism_id'], r['participant_type']): r['eligibility_id'] for r in el}
    for r in cits:
        t, k, f = r['table_name'], r['record_key'], r['field_name']
        nt, nf, nk = t, f, k
        if (t, f) == ('key_data', 'Contract Length Band'):
            raise SystemExit(f'{r["citation_id"]}: a Contract Length Band citation needs the SUB_MARKET key')
        if (t, f) in rename:
            nt, nf = rename[(t, f)]
        elif t == 'key_data' and f == '*':
            nt = 'mechanism'
        if t == 'participants' and nt == 'eligibility':
            ptype = dict(PARTICIPANT_COLS)[f]
            nk = elg_key[(k, ptype)]
        for col, a, b in (('table_name', t, nt), ('record_key', k, nk), ('field_name', f, nf)):
            if a != b:
                log.add('citations', r['citation_id'], col, 'set_value', a, b, R3 + ': citation target re-pointed (COLUMN_MAP)')
        r['table_name'], r['record_key'], r['field_name'] = nt, nk, nf
    T['citations'] = (h, cits)

    log.add('datapackage', '', '', 'schema_change', '34 resources',
            f'{len(pkg3["resources"])} resources (R-001 Phase 3 per R-056)', R3)
    _, chg = cur('CHANGE_LOG.csv')
    T['change_log'] = (list(chg[0].keys()), chg + log.rows)
    p3_log = len(log.rows)
    write_package(out3, pkg3, T)

    # ======================= Phase 4 =======================
    log4 = Log(log.n, 'R-058')
    R4 = 'R-001 Phase 4 per R-056 (main-session approval under the human\'s delegation)'
    for name in NEW_LOOKUPS_P4:
        T[name.lower()] = spec(f'lookups/{name}.csv')
        log4.add(name.lower(), '', '', 'add_table', '', name + '.csv', R4)
    # LK_MECHANISM_CLASS subtype columns
    h, rows = T['lk_mechanism_class']
    sub = {r['code']: r for r in spec('lookups/LK_MECHANISM_CLASS_subtype_columns.csv')[1]}
    h = h + SUBTYPE_COLS
    for r in rows:
        for c in SUBTYPE_COLS:
            r[c] = sub[r['code']][c]
    T['lk_mechanism_class'] = (h, rows)
    for c in SUBTYPE_COLS:
        log4.add('lk_mechanism_class', '', c, 'add_column', '', c, R4 + ' (Change 13: the class decides the subtype)')
    # mechanism: jurisdiction, status_as_of, closed_to_new_entrants_from
    h, mech = T['mechanism']
    h4 = [f['name'] for f in next(r for r in pkg4['resources'] if r['name'] == 'mechanism')['schema']['fields']]
    for r in mech:
        r['jurisdiction'] = 'gb_sem' if r['mechanism_id'] in ('MEC-0064', 'MEC-0065') else 'gb'
        r['status_as_of'] = ''
        r['closed_to_new_entrants_from'] = ''
        log4.add('mechanism', r['mechanism_id'], 'jurisdiction', 'set_value', '', r['jurisdiction'], R4 + ' (Question 7)')
    for c in ('jurisdiction', 'status_as_of', 'closed_to_new_entrants_from'):
        log4.add('mechanism', '', c, 'add_column', '', c, R4)
    T['mechanism'] = (h4, [OrderedDict((k, r[k]) for k in h4) for r in mech])
    # citations for gb_sem
    h, cits = T['citations']
    n = int(cits[-1]['citation_id'][4:])
    for mid in ('MEC-0064', 'MEC-0065'):
        n += 1
        cid = f'CIT-{n:06d}'
        cits.append(OrderedDict([('citation_id', cid), ('table_name', 'mechanism'), ('record_key', mid),
                                 ('field_name', 'jurisdiction'), ('source_id', 'SRC-0060'), ('locator', ''),
                                 ('support', 'supports'), ('confidence', 'high'),
                                 ('quote_or_note', 'Nord Pool describes the SEM-GB intraday auctions as coupling the GB '
                                                   'and Irish (SEM) markets.')]))
        log4.add('citations', cid, '*', 'add_record', '', f'mechanism {mid} jurisdiction', R4, 'SRC-0060')
    # subtype tables (header only) and relationships
    for rn in ('instrument_info', 'scheme_info', 'charge_info'):
        r = next(x for x in pkg4['resources'] if x['name'] == rn)
        T[rn] = ([f['name'] for f in r['schema']['fields']], [])
        log4.add(rn, '', '', 'add_table', '', r['path'], R4 + ' (Change 13; rows from R-059/R-024)')
    hdr = [f['name'] for f in next(x for x in pkg4['resources'] if x['name'] == 'mechanism_relationship')['schema']['fields']]
    rel = []
    for s in spec('RELATIONSHIP_SEED.csv')[1]:
        row = OrderedDict((k, '') for k in hdr)
        row.update({k: s[k] for k in s})
        row['record_status'] = 'proposed'
        rel.append(row)
        log4.add('mechanism_relationship', s['relationship_id'], '*', 'add_record', '',
                 f'{s["from_mechanism_id"]} {s["relationship_type"]} {s["to_mechanism_id"]}', R4 + ' (R-041)', s['source_id'])
    T['mechanism_relationship'] = (hdr, rel)
    log4.add('mechanism_relationship', '', '', 'add_table', '', 'MECHANISM_RELATIONSHIP.csv', R4 + ' (Change 13)')
    # clear the notes now held as relationships (R-023 section 5)
    for r in T['market_info'][1]:
        if r['mechanism_id'] in CO_OPT and r['notes']:
            log4.add('market_info', r['mechanism_id'], 'notes', 'set_value', r['notes'], '',
                     R4 + ': the qualifier is now MECHANISM_RELATIONSHIP rows (R-041)')
            r['notes'] = ''
    log4.add('datapackage', '', '', 'schema_change', f'{len(pkg3["resources"])} resources',
             f'{len(pkg4["resources"])} resources (R-001 Phase 4 per R-056)', R4)
    h, chg = T['change_log']
    T['change_log'] = (h, chg + log4.rows)
    write_package(out4, pkg4, T)
    print(f'Phase 3: {p3_log} change-log rows; Phase 4: {len(log4.rows)} change-log rows')
    for name in ('mechanism', 'market_info', 'technical', 'description', 'sub_market', 'order_types',
                 'eligibility', 'parameter_values', 'mechanism_org_role', 'citations', 'change_log',
                 'mechanism_relationship'):
        rows = T[name][1]
        dep = sum(1 for r in rows if r.get('record_status') == 'deprecated')
        print(f'  {name:24s} {len(rows):5d} rows' + (f' ({dep} deprecated)' if dep else ''))


def write_package(out, pkg, T):
    if os.path.isdir(out):
        for f in os.listdir(out):
            if f.endswith('.csv') or f == 'datapackage.json':
                os.remove(os.path.join(out, f))
    os.makedirs(out, exist_ok=True)
    for r in pkg['resources']:
        hdr = [f['name'] for f in r['schema']['fields']]
        h, rows = T[r['name']]
        if h != hdr:
            raise SystemExit(f'{r["name"]}: header {h} != descriptor {hdr}')
        write_csv(os.path.join(out, r['path']), hdr, rows)
    with open(os.path.join(out, 'datapackage.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(pkg, f, indent=1, ensure_ascii=False)
        f.write('\n')


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('maps', 'build'):
        print(__doc__)
        sys.exit(2)
    if sys.argv[1] == 'maps':
        stage_maps()
    else:
        out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'build/scratch_r056'
        stage_build(out)
