# R-140 · Several delivery windows per market: `DELIVERY_WINDOW`

**Status:** applied 2026-12-15 by the main session (autonomous build mode); listed in `research/review_queue.md`.

## Problem
`market_info.delivery_window_start/end` hold one daily window. Several markets define several fixed windows a day (NGED SU four 4-hour windows; NGED OU_15 three 8-hour windows; NPg outage tenders their own windows; Positive Slow Reserve three linked blocks under the Linking Notice). These sat in notes only.

## Change
- New table `DELIVERY_WINDOW` (IDs `DWN-000001`...): mechanism, optional sub-market, window name, start and end (HH:MM UK time), `end_offset_days` (0/1, as R-110), `days_applicable` (free text, blank = every day), `valid_from`/`valid_to`, `source_id`, notes and record columns. Foreign keys to mechanism, sub_market, sources, lk_record_status.
- Validator X30: mechanism not deprecated; sub-market belongs to it; end after start unless offset 1 (then not over 24 hours); valid_to not before valid_from. `DWN-` added to the ID token pattern.
- SQLite build: delivery windows are included in `vh_record_mechanism` and `vh_all_citation_rows`. Website: a "Delivery windows" section.
- Back-fill: 12 windows (DWN-000001..012), each with a CITATIONS row (CIT-003960..003971) to the source and page already cited in notes: MEC-0072 (4), MEC-0068 (3), MEC-0082 (2, one tender, weekdays), MEC-0012 (3, valid from 2026-02-24). MEC-0072 and MEC-0082 notes updated.
- Script `scripts/apply_r140.py`; backup `research/backups/2026-12-15-pre-r140/`.

## Not back-filled
- EFA blocks of the NESO response and Static FFR services: the sources read name six 4-hour EFA blocks but the stored citations do not quote their times.
- LCM Service Window 1 (times not in the stored notes); NPg per-zone windows (set per zone in tenders).

## Result
Validator 0 errors, 12 warnings (unchanged).
