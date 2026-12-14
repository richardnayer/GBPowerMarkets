# R-110: delivery window that ends on the next day

- **Item:** R-110 (structure; raised while reviewing R-074)
- **Decided:** 2026-12-14 by the project owner ("Yes, add the offset column")
- **Status:** approved

## Problem

MARKET_INFO stores the daily delivery window as `delivery_window_start` and `delivery_window_end` (HH:MM, local
time). A window that crosses midnight cannot be stored. The NESO Response Service Terms (SRC-0047) define the
DC, DM and DR service day as 23:00 to 23:00 the next day (six EFA blocks). Leaving the field blank would drop
sourced data to fit the schema. The project owner's guidance: "It is important to record the delivery window,
and not to neglect this data to fit into our schema."

## Decision

Add one MARKET_INFO column, `delivery_window_end_offset_days` (integer, 0 or 1), placed after
`delivery_window_end`:

- It gives the number of days after the start day on which the window ends.
- 0 or blank means the window ends on the same day; 1 means it ends on the next day.
- A full 24-hour window starting at 23:00 is stored as start 23:00, end 23:00, offset 1.
- The existing `24:00` (end of day) convention stays for same-day windows.

The same pattern as `gate_closure_offset_days` (days relative to delivery).

## Validator rule X28

- The offset is 0 or 1 (error otherwise).
- It needs both window times (error if set without them).
- With offset 0 or blank, the end must be after the start (error). This catches a midnight-crossing window
  stored without its offset.
- With offset 1, the end must not be after the start, so the window is at most 24 hours (error).

## Data

The DC, DM and DR values (MEC-0001..0006: 23:00, 23:00, offset 1) are entered and cited in the R-074 apply.

## Applied

Applied on 2026-12-14 by `scripts/apply_r110.py`:

- column and datapackage field added;
- CHANGE_LOG rows written (add_column, schema_change);
- validator X28 added, with tests in `scripts/test_validate_r110.py`.
