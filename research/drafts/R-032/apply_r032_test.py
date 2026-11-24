#!/usr/bin/env python3
"""R-032: apply the drafts in this folder to a SCRATCH copy of CSV/ (test only; never CSV/).

  python research/drafts/R-032/build_r032.py
  python research/drafts/R-032/apply_r032_test.py --scratch build/scratch_r032
  cd build/scratch_r032 && python scripts/validate.py --package datapackage.json            (draft validator)
  cd build/scratch_r032 && python scripts/build_sqlite.py --csv-dir . --out test.sqlite --no-export  (draft builder)

The draft validator and builder (validate_r032.py, build_sqlite_r032.py) are copied to build/scratch_r032/scripts/,
because they take the repository root from their own location. It also writes datapackage_fragment.json (the schema change
for review). CHANGE_LOG rows are NOT written here: the real apply step writes them with the next free CHG- IDs.
"""
import argparse
import copy
import csv
import io
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
CSVD = os.path.join(ROOT, 'CSV')

NEW_LOOKUPS = [  # (resource name, file, title, used by, description of the columns' meaning)
    ('lk_source_type', 'LK_SOURCE_TYPE.csv', 'Lookup: source type', 'sources source_type',
     'How close a source is to the fact it supports: primary, secondary or internal.'),
    ('lk_doc_type', 'LK_DOC_TYPE.csv', 'Lookup: document type', 'sources doc_type',
     'Kind of document a source is.'),
    ('lk_product_fit', 'LK_PRODUCT_FIT.csv', 'Lookup: DSO product fit', 'lk_dso_product_variant product_fit',
     'Whether a DSO product is an FMR-PD standard product, a legacy ENA product or a non-standard DNO product.'),
    ('lk_payment_structure', 'LK_PAYMENT_STRUCTURE.csv', 'Lookup: DSO payment structure',
     'lk_dso_product_variant payment_structure', 'What the DNO pays for under a DSO product (FMR-PD Table 2).'),
    ('lk_availability_refinement', 'LK_AVAILABILITY_REFINEMENT.csv', 'Lookup: DSO availability refinement',
     'lk_dso_product_variant availability_refinement',
     'Whether, and how far ahead, the DNO can refine the availability it bought (FMR-PD Table 3).'),
    ('lk_utilisation_instruction_timing', 'LK_UTILISATION_INSTRUCTION_TIMING.csv',
     'Lookup: DSO utilisation instruction timing', 'lk_dso_product_variant utilisation_instruction_timing',
     'When the DNO instructs or confirms utilisation (FMR-PD Table 3).'),
]
# (resource, field) -> (lookup resource, new description)
NEW_FKS = {
    ('sources', 'source_type'): ('lk_source_type', 'primary, secondary or internal (R-001 Change 5). Code from LK_SOURCE_TYPE.'),
    ('sources', 'doc_type'): ('lk_doc_type', 'Kind of document. Code from LK_DOC_TYPE.'),
    ('lk_dso_product_variant', 'product_fit'): ('lk_product_fit', 'standard, legacy or non_standard. Code from LK_PRODUCT_FIT.'),
    ('lk_dso_product_variant', 'payment_structure'): ('lk_payment_structure', 'What is paid for, e.g. utilisation_only or availability_and_utilisation. Code from LK_PAYMENT_STRUCTURE.'),
    ('lk_dso_product_variant', 'availability_refinement'): ('lk_availability_refinement', 'Whether, and how far ahead, the DNO can refine the availability it bought, e.g. week_ahead. Code from LK_AVAILABILITY_REFINEMENT.'),
    ('lk_dso_product_variant', 'utilisation_instruction_timing'): ('lk_utilisation_instruction_timing', 'When utilisation is instructed or confirmed, e.g. real_time. Code from LK_UTILISATION_INSTRUCTION_TIMING.'),
}
PUBLISHER_DESC = ('Publisher of the source: an ORG- ID in ORGANISATIONS (strict foreign key since R-032). '
                  'Blank only when source_type is internal (checked by scripts/validate.py).')


def rd(path):
    with open(path, encoding='utf-8-sig', newline='') as fh:
        rows = list(csv.reader(fh))
    return rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]


def wr(path, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\r\n')
    w.writerow(header)
    for r in rows:
        w.writerow([r.get(h, '') for h in header])
    with open(path, 'w', encoding='utf-8-sig', newline='') as fh:
        fh.write(buf.getvalue())


def patch_package(pkg):
    """Returns the new package and the fragment of changes for review."""
    res = {r['name']: r for r in pkg['resources']}
    template = copy.deepcopy(res['lk_unit'])
    fragment = {'new_resources': [], 'changed_fields': [], 'new_foreign_keys': []}
    for name, fn, title, used_by, what in NEW_LOOKUPS:
        r = copy.deepcopy(template)
        r['name'], r['path'], r['title'] = name, fn, title
        r['description'] = (f'{what} Used by {used_by}. Lookup table (R-001 Change 6, R-032): columns code, '
                            'label, definition, source_id. To add a value, add a row with a sourced definition.')
        pkg['resources'].append(r)
        fragment['new_resources'].append(r)
    for (rn, fname), (lk, desc) in NEW_FKS.items():
        r = res[rn]
        f = next(x for x in r['schema']['fields'] if x['name'] == fname)
        f['description'] = desc
        fragment['changed_fields'].append({'resource': rn, 'field': fname, 'description': desc})
        fk = {'fields': [fname], 'reference': {'resource': lk, 'fields': ['code']}}
        r['schema'].setdefault('foreignKeys', []).append(fk)
        fragment['new_foreign_keys'].append({'resource': rn, **fk})
    pub = next(x for x in res['sources']['schema']['fields'] if x['name'] == 'publisher')
    pub['description'] = PUBLISHER_DESC
    pub['constraints'] = {'pattern': 'ORG-[0-9]{4}'}          # no longer required: internal sources may be blank
    fk = {'fields': ['publisher'], 'reference': {'resource': 'organisations', 'fields': ['org_id']}}
    res['sources']['schema'].setdefault('foreignKeys', []).append(fk)
    fragment['changed_fields'].append({'resource': 'sources', 'field': 'publisher', 'description': PUBLISHER_DESC,
                                       'constraints': pub['constraints']})
    fragment['new_foreign_keys'].append({'resource': 'sources', **fk})
    return pkg, fragment


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scratch', required=True, help='scratch folder under build/, relative to the repository root')
    a = ap.parse_args()
    scratch = os.path.normpath(os.path.join(ROOT, a.scratch))
    if os.path.normcase(scratch) == os.path.normcase(CSVD) or not scratch.startswith(os.path.join(ROOT, 'build')):
        sys.exit('refusing: the scratch folder must be under build/ and not CSV/')
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    shutil.copytree(CSVD, scratch)

    # new lookup files
    for _, fn, *_ in NEW_LOOKUPS:
        shutil.copyfile(os.path.join(HERE, fn), os.path.join(scratch, fn))

    def append(table, draft):
        header, rows = rd(os.path.join(scratch, table + '.csv'))
        _, new = rd(os.path.join(HERE, draft))
        wr(os.path.join(scratch, table + '.csv'), header, rows + new)
        return len(new)

    print('LK_ORG_TYPE +', append('LK_ORG_TYPE', 'LK_ORG_TYPE_additions.csv'))
    print('SOURCES +', append('SOURCES', 'SOURCES_additions.csv'))
    print('ORGANISATIONS +', append('ORGANISATIONS', 'ORGANISATIONS_additions.csv'))
    print('CITATIONS +', append('CITATIONS', 'CITATIONS.csv'))

    # publisher edits
    header, rows = rd(os.path.join(scratch, 'SOURCES.csv'))
    byid = {r['source_id']: r for r in rows}
    _, edits = rd(os.path.join(HERE, 'SOURCES_publisher_edits.csv'))
    for e in edits:
        row = byid[e['source_id']]
        assert row['publisher'] == e['old_value'], (e['source_id'], row['publisher'])
        row['publisher'] = e['new_value']
    wr(os.path.join(scratch, 'SOURCES.csv'), header, rows)
    print('SOURCES publisher edits', len(edits))

    # datapackage
    p = os.path.join(scratch, 'datapackage.json')
    pkg = json.load(open(p, encoding='utf-8'))
    pkg, fragment = patch_package(pkg)
    with open(p, 'w', encoding='utf-8', newline='') as fh:
        json.dump(pkg, fh, indent=2, ensure_ascii=False)
        fh.write('\n')
    with open(os.path.join(HERE, 'datapackage_fragment.json'), 'w', encoding='utf-8', newline='') as fh:
        json.dump(fragment, fh, indent=2, ensure_ascii=False)
        fh.write('\n')

    # draft validator: placed so that its own location gives the scratch folder as the repository root
    os.makedirs(os.path.join(scratch, 'scripts'), exist_ok=True)
    shutil.copyfile(os.path.join(HERE, 'validate_r032.py'), os.path.join(scratch, 'scripts', 'validate.py'))
    shutil.copyfile(os.path.join(HERE, 'build_sqlite_r032.py'), os.path.join(scratch, 'scripts', 'build_sqlite.py'))
    print('scratch ready:', scratch)


if __name__ == '__main__':
    main()
