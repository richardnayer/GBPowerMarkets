#!/usr/bin/env python3
"""R-056: map every R-002 / R-003 PHASE4_FACTS row onto the end-state schema (test cases only).

Writes research/drafts/R-056/PHASE4_FACTS_FIT.csv. Nothing is applied: R-059 converts the pending
R-002/R-003 drafts. The target names must exist in the end-state datapackage.json (checked here), and
proposed new lookup codes are listed for R-059.
"""
import csv
import io
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))

# attribute (prefix) -> (target table, column or parameter code, unit code, fit, note)
P = 'parameter_values'
RULES = [
    ('legal_basis', 'scheme_info|charge_info', 'legal_basis', '', 'yes', 'cite the statute as a SOURCES row on this field'),
    ('governing_code', 'charge_info', 'governing_code;governing_code_section', '', 'yes', 'new LK_INDUSTRY_CODE codes: cusc, dcusa, bsc, none'),
    ('charging_body', 'mechanism_org_role', 'role=operator', '', 'yes', 'R-003 D5: the charging body is the operator role'),
    ('counterparty', 'mechanism_org_role', 'role=counterparty', '', 'yes', 'already held as role rows for MEC-0029..0031'),
    ('regulators', 'mechanism_org_role', 'role=regulator', '', 'yes', 'one row per regulator once confirmed'),
    ('charged_party', 'eligibility', 'participation_role=charged_party', '', 'yes', 'one row per payer type; new LK_PARTICIPANT_TYPE codes (final_demand, bsc_party, business_consumer, installation_operator, ...)'),
    ('charging_basis', 'charge_info', 'charging_basis;charging_unit', '', 'yes', ''),
    ('tariff_period', 'charge_info', 'tariff_period', '', 'yes', 'new LK_TARIFF_PERIOD codes (charging_year_apr_mar, half_year, calendar_quarter, bsc_year, scheme_year)'),
    ('locational', 'charge_info', 'locational;zone_basis', '', 'yes', 'yes/no; the explanation goes to zone_basis'),
    ('zone_basis', 'charge_info', 'zone_basis', '', 'yes', ''),
    ('exemptions', 'charge_info', 'exemptions_summary', '', 'yes', ''),
    ('funds_scheme', 'mechanism_relationship', 'funded_by (from scheme to this levy)', '', 'yes', 'needs the scheme row (R-002) and the levy row (R-003) to exist'),
    ('funding_route', 'mechanism_relationship', 'funded_by', '', 'yes', 'scheme funded_by levy; "no levy" (SEG) goes to scheme_info.notes'),
    ('funding_support', P, 'government_funded_share', 'percent', 'yes', 'new LK_PARAMETER code; 75 percent, valid 2026-04-01..2029-03-31'),
    ('allocation_method', 'scheme_info', 'allocation_method', '', 'yes', 'new LK_ALLOCATION_METHOD codes (sealed_bid, descending_clock_auction, application_window, ministerial_direction, issued_on_application, allocation_then_negotiation)'),
    ('allocation_frequency', 'scheme_info', 'allocation_frequency', '', 'yes', 'LK_FREQUENCY annual / ad_hoc; dates of first rounds go to SUB_MARKET rows'),
    ('contract_length', 'scheme_info|sub_market', 'min_agreement_length;max_agreement_length | min_contract_length;max_contract_length', '', 'yes', 'R-022: per auction or round on SUB_MARKET (CM T-1 P1Y..P1Y, T-4 P1Y..P15Y; CfD AR7 P15Y..P20Y), scheme-wide on SCHEME_INFO (HPC P35Y, FIT P10Y..P25Y, DPA P10Y..P15Y, LDES P20Y..P25Y); LK_CONTRACT_LENGTH_BAND gt_year where only a band is known'),
    ('indexation', 'scheme_info', 'indexation', '', 'yes', 'new LK_INDEXATION codes (cpi, cpih, rpi); the AR8 base-year detail goes to notes'),
    ('price_basis', 'scheme_info', 'price_basis', '', 'yes', 'new LK_PRICE_BASIS code (supplier_set)'),
    ('strike_price', P, 'strike_price', 'gbp_per_mwh', 'yes', 'sub_market = the allocation round; qualifier = technology/zone; price_base_year from "(2024 prices)"; HPC: two rows, the 89.50 row qualified "if Sizewell C reaches FID"'),
    ('administrative_strike_price', P, 'administrative_strike_price', 'gbp_per_mwh', 'yes', 'split "113 / 271 / 75 / 92" into 4 rows by technology; sub_market AR8'),
    ('capacity_awarded', P, 'capacity_awarded', 'gw', 'yes', 'split "4.9 / 1.3 / 0.0209" into 3 rows by technology'),
    ('clean_industry_bonus_budget', P, 'clean_industry_bonus_budget', 'gbp_million', 'yes', 'sub_market AR8'),
    ('clearing_price', P, 'clearing_price', 'gbp_per_kw_year', 'yes', 'sub_market T-1/T-4; valid_from/valid_to = the delivery year (1 Oct to 30 Sep); as_of_date = auction date'),
    ('capacity_procured', P, 'capacity_procured', 'mw', 'yes', 'as clearing_price'),
    ('target_capacity', P, 'target_capacity', 'gw', 'yes', 'as clearing_price'),
    ('price_cap', P, 'price_cap', 'gbp_per_kw_year', 'yes', 'sub_market T-1 or T-4'),
    ('obligation_level', P, 'obligation_level', 'roc_per_mwh', 'yes', 'store once, on the RO supplier obligation (MEC-0148 draft), not on both scheme and levy'),
    ('buy_out_price', P, 'buy_out_price', 'gbp_per_roc', 'yes', 'as obligation_level'),
    ('capacity_limit', P, 'capacity_limit', 'mw', 'yes', '"5 (micro-CHP 0.05)": two rows with qualifiers'),
    ('projects_selected', P, 'projects_selected', 'count', 'yes', 'value_status proposed (minded-to)'),
    ('closure_to_new_capacity', 'mechanism', 'closed_to_new_entrants_from', '', 'yes', 'R-002 D1: status stays live'),
    ('closure_to_new_applicants', 'mechanism', 'closed_to_new_entrants_from', '', 'yes', 'R-002 D1'),
    ('final_investment_decision', 'mechanism', 'notes (or a future milestone table)', '', 'partial', 'a dated milestone, not a numeric value: kept as a cited note; see judgement J8'),
    ('first_contract', 'mechanism', 'notes (or a future milestone table)', '', 'partial', 'as final_investment_decision'),
    ('scheme_end', 'scheme_info', 'notes', '', 'partial', 'a date range for leaving the scheme; kept as a note'),
    ('proposed_reform', 'mechanism_relationship', 'replaces (from a planned reform row) or notes', '', 'partial', 'R-002 D7 decides whether the reform gets its own row'),
    ('review_frequency', 'scheme_info', 'notes', '', 'partial', 'not a procurement frequency'),
    ('reform_status', 'mechanism', 'notes', '', 'partial', 'a policy-status note'),
    ('removal', 'mechanism', 'status + status_as_of (when confirmed)', '', 'partial', 'R-003 D7: do not record until the statement is read'),
    ('rate_draft', P, 'rate', 'gbp_per_mwh', 'yes', 'value_status draft'),
    ('rate_forecast', P, 'rate', 'p_per_kwh', 'yes', 'value_status forecast'),
    ('rate_history', '(none)', '', '', 'no', 'a research gap note, not a fact: becomes a backlog item, not a row'),
    ('rate_ilr', P, 'interim_levy_rate', 'gbp_per_mwh', 'yes', 'open-ended dates: valid_from or valid_to blank'),
    ('rate_opcost_levy', P, 'operational_cost_levy_rate', 'gbp_per_mwh', 'yes', ''),
    ('rate_total_reserve_amount', P, 'total_reserve_amount', 'gbp', 'yes', ''),
    ('rate_budget', P, 'budget', 'gbp_million', 'yes', ''),
    ('rate_buyout_price', P, 'buy_out_price', 'gbp_per_roc', 'yes', ''),
    ('rate_obligation_level', P, 'obligation_level', 'roc_per_mwh', 'yes', ''),
    ('rate_mutualisation_threshold', P, 'mutualisation_threshold', 'gbp', 'yes', ''),
    ('rate_total_revenue', P, 'total_revenue', 'gbp_billion', 'yes', ''),
    ('rate_generation_average', P, 'average_tariff', 'gbp_per_kw', 'yes', 'qualifier "generation"'),
    ('rate_hh_demand_average', P, 'average_tariff', 'gbp_per_kw', 'yes', 'qualifier "half-hourly demand"'),
    ('rate_nhh_demand_average', P, 'average_tariff', 'p_per_kwh', 'yes', 'qualifier "non-half-hourly demand"'),
    ('rate_embedded_export_average', P, 'average_tariff', 'gbp_per_kw', 'yes', 'qualifier "embedded export"'),
    ('rate_demand_residual_domestic', P, 'demand_residual_tariff', 'gbp_per_site_day', 'yes', 'qualifier "domestic"'),
    ('rate_demand_residual_total', P, 'total_revenue', 'gbp_million', 'yes', 'qualifier "demand residual"'),
    ('rate_gas', P, 'rate', 'gbp_per_kwh', 'yes', 'qualifier "natural gas"'),
    ('rate_lpg', P, 'rate', 'gbp_per_kg', 'yes', 'qualifier "LPG"'),
    ('rate_coal', P, 'rate', 'gbp_per_gj', 'yes', 'qualifier "coal and other solid fuels"'),
    ('price', '(none)', '', '', 'no', 'not collected (gap note); UK ETS prices would be parameter_values rows'),
    ('rate', P, 'rate', '(per fact)', 'yes', ''),
]


def target(attr, value):
    for key, table, col, unit, fit, note in RULES:
        if attr == key or attr.startswith(key + ' '):
            if attr == 'rate' and value.startswith('No single published'):
                return ('charge_info', 'single_published_rate = no', '', 'yes',
                        'the CM supplier charge has no single rate (R-003 D9 test case)')
            return table, col, unit, fit, note
    return ('?', '', '', 'no', 'no rule')


def main():
    pkg = json.load(open(os.path.join(HERE, 'datapackage.json'), encoding='utf-8'))
    cols = {r['name']: {f['name'] for f in r['schema']['fields']} for r in pkg['resources']}
    units = {r['code'] for r in csv.DictReader(open(os.path.join(HERE, 'lookups', 'LK_UNIT.csv'), encoding='utf-8-sig'))}
    out, new_params = [], Counter()
    for f in ('R-002', 'R-003'):
        for x in csv.DictReader(open(os.path.join(ROOT, 'research', 'drafts', f, 'PHASE4_FACTS.csv'), encoding='utf-8-sig')):
            table, col, unit, fit, note = target(x['attribute'], x['value'])
            for t in table.split('|'):
                if t not in cols and t not in ('(none)', '?'):
                    raise SystemExit(f'{x["fact_id"]}: table {t} is not in the end-state package')
            if table == P:
                new_params[col] += 1
                if unit not in units and unit != '(per fact)':
                    raise SystemExit(f'{x["fact_id"]}: unit {unit} not in LK_UNIT')
            out.append([f, x['fact_id'], x['mechanism_id'], x['attribute'], x['value'][:80], x['unit'],
                        x['valid_from'], x['valid_to'], table, col, unit, fit, note])
    hdr = ['draft', 'fact_id', 'mechanism_id', 'attribute', 'value (first 80 chars)', 'unit (as drafted)',
           'valid_from', 'valid_to', 'target_table', 'target_column_or_parameter', 'unit_code', 'fits', 'note']
    buf = io.StringIO()
    csv.writer(buf, lineterminator='\r\n').writerows([hdr] + out)
    with open(os.path.join(HERE, 'PHASE4_FACTS_FIT.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())
    c = Counter(r[11] for r in out)
    print(f'{len(out)} facts: ' + ', '.join(f'{k} {v}' for k, v in sorted(c.items())))
    print('by target:', dict(Counter(r[8] for r in out)))
    print('parameter codes for R-059 to add to LK_PARAMETER:', sorted(new_params))


if __name__ == '__main__':
    main()
