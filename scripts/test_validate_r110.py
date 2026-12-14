#!/usr/bin/env python3
"""Mutation tests for validator rule X28 (R-110, delivery window crossing midnight), 2026-12-14.

  python scripts/test_validate_r110.py

Reuses the helpers of test_validate_r089.py with its own scratch folder (build/scratch_r110_mut). Each case
changes cells in a copy of CSV/ and checks that X28 fires (or, for controls, does not). Never touches CSV/.
"""
import os
import shutil
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import test_validate_r089 as T  # noqa: E402

T.MUT = os.path.join(T.ROOT, 'build', 'scratch_r110_mut')
T.REL = 'build/scratch_r110_mut/datapackage.json'
MI = 'MARKET_INFO.csv'
OFF = 'delivery_window_end_offset_days'

CASES = [
    ('offset 2 is not allowed', [(MI, 'MEC-0062', OFF, '2')], 'ERROR', 'X28'),
    ('offset without window times', [(MI, 'MEC-0010', 'delivery_window_start', ''),
                                     (MI, 'MEC-0010', 'delivery_window_end', ''), (MI, 'MEC-0010', OFF, '1')],
     'ERROR', 'X28'),
    ('midnight-crossing window without its offset', [(MI, 'MEC-0062', 'delivery_window_start', '23:00'),
                                                     (MI, 'MEC-0062', 'delivery_window_end', '23:00'),
                                                     (MI, 'MEC-0062', OFF, '')], 'ERROR', 'X28'),
    ('offset 1 making a window over 24 hours', [(MI, 'MEC-0062', 'delivery_window_start', '00:00'),
                                                (MI, 'MEC-0062', 'delivery_window_end', '24:00'),
                                                (MI, 'MEC-0062', OFF, '1')], 'ERROR', 'X28'),
]
CONTROLS = [
    ('23:00 to 23:00 next day', [(MI, 'MEC-0062', 'delivery_window_start', '23:00'),
                                 (MI, 'MEC-0062', 'delivery_window_end', '23:00'), (MI, 'MEC-0062', OFF, '1')], 'X28'),
    ('same-day window with offset 0', [(MI, 'MEC-0065', 'delivery_window_start', '12:00'),
                                       (MI, 'MEC-0065', 'delivery_window_end', '24:00'), (MI, 'MEC-0065', OFF, '0')],
     'X28'),
]


def main():
    T.CASES, T.CONTROLS = CASES, CONTROLS
    return T.main()


if __name__ == '__main__':
    sys.exit(main())
