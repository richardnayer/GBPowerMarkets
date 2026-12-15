# R-131 · Rolling gate closure: `gate_closure_lead_minutes`

**Status:** applied 2026-12-15 by the main session (autonomous build mode); listed in `research/review_queue.md`.

## Problem
`gate_closure_offset_days` and `gate_closure_time` hold a daily clock time. Some markets close a rolling number of minutes before each delivery period: the Balancing Mechanism's Gate Closure is one hour before each Settlement Period (BSC definition, SRC-0312), and continuous intraday trading ends minutes before each product's delivery (EPEX SRC-0194; Nord Pool SRC-0403). These were held only in notes.

## Change
- New MARKET_INFO column `gate_closure_lead_minutes` (integer, minimum 1), after `gate_closure_time_zone`: minutes before the start of each delivery period at which gate closure falls. Where products have different leads, the shortest product's lead; others stay in `notes`.
- Validator X29: whole number >= 1; not combined with `gate_closure_time` or `gate_closure_offset_days` (error).
- Values: MEC-0026 BM 60 (high), MEC-0061 EPEX continuous 15 (medium: brochure read in R-004, not re-read), MEC-0066 Nord Pool continuous 15 (high; 16/17/19 minutes for longer products in the note). MEC-0026 and MEC-0066 notes reworded. CIT-003950..003952.
- Script: `scripts/apply_r131.py`; backup `research/backups/2026-12-15-pre-r131/`. Website and coverage report updated.

## Not done
- Rows with daily gate closures stay as they are. Markets where the lead differs by product could later get PARAMETER_VALUES rows per product.
- MEC-0028 DFS (each Service Requirement has its own submission time) has no fixed rule and stays in notes.

## Result
Validator 0 errors, 10 warnings.
