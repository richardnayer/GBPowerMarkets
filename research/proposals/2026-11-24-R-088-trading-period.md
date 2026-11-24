# R-088 · Rename market period to trading period

**Date:** 2026-11-24 · **Status:** decided by the human, applied the same day · **Raised by:** R-004 batch 1 (contradictions), R-087

## Question

`MARKET_INFO.min_market_period_minutes` and `max_market_period_minutes` were described as "the delivery period traded", but the values copied in for DC, DM, DR and Static FFR (30) match the settlement period, not the four-hour EFA blocks NESO trades them in. What should the column mean?

## Decision (human, 2026-11-24)

The column means **the traded block**: the length of the delivery block that is bid, offered and cleared as one product. Examples: 240 minutes for the NESO EAC services traded in four-hour EFA blocks, 30 for a half-hourly spot product. The settlement period keeps its own columns (`min/max_settlement_period_minutes`).

Caveat from the human: name the column **trading_period**.

## Change

| Table | Old column | New column |
|---|---|---|
| market_info | `min_market_period_minutes` | `min_trading_period_minutes` |
| market_info | `max_market_period_minutes` | `max_trading_period_minutes` |

- The column descriptions in `CSV/datapackage.json` now give the definition above.
- **Values are not changed here.** R-087 checks and corrects them from the service terms (DC/DM/DR and Static FFR show 30 today; the source says four-hour blocks).
- Applied with `scripts/apply_r088.py`: 2 `rename_column` rows and 1 `schema_change` row in `CSV/CHANGE_LOG.csv`. Backup `research/backups/2026-11-24-pre-r088/`.
