# GB Power Markets

An open, sourced database of the markets, mechanisms, charges and schemes through which electricity is bought, sold, balanced and paid for in Great Britain. It covers wholesale exchanges and OTC trading, the Balancing Mechanism, NESO ancillary services, DSO flexibility services, the Capacity Market and Contracts for Difference, network charges, levies and carbon taxes.

Every stored value is tied to the source that states it. Where the sources do not settle a value, it is left blank or marked `unknown` rather than guessed.

## What is here

| Path | What it is |
|---|---|
| `CSV/` | The database: one CSV per table (UTF-8 with BOM, CRLF), described by `CSV/datapackage.json` (Frictionless Data Package). This is the master copy. |
| `scripts/validate.py` | Checks the package: types, keys, foreign keys and the cross-table rules X1 to X30. |
| `scripts/build_sqlite.py` | Builds `build/gb_power_markets.sqlite` (tables plus readable `v_` views) from the CSVs. |
| `scripts/build_site.py` | Builds the website in `build/site/` from the SQLite file. |
| `scripts/apply_research.py` | Applies a reviewed research draft to `CSV/` with a backup, change log rows and validation. |
| `research/` | How the data was gathered: the backlog, the log of runs, proposals, drafts, backups and the review queue. |

## Build

```
python scripts/validate.py
python scripts/build_sqlite.py
python scripts/build_site.py
```

Then open `build/site/index.html`. Only the Python standard library is needed.

## The website

One page per market, written like an encyclopedia article:

- an infobox with the market's class, status, direction and organisations;
- a summary, then sections on technical requirements, how it is traded and paid, delivery windows, who can take part, products and rounds, prices and limits, history, related markets and organisations;
- a comparison with similar markets (the same standard product across network operators for DSO services);
- numbered citations on every value, coloured by confidence, with "[citation needed]" where no source is cited yet;
- a **Points of uncertainty** box listing contradicting sources, low-confidence support, values no source states, planned dates that have passed, and decisions awaiting human review.

There are also category comparison pages, a sources list, an organisations list, a site-wide uncertainty page and an About page with the citation key.

## Main tables

| Table | Holds |
|---|---|
| `MECHANISM` | One row per market or mechanism: class, category, status (with the date checked), direction. |
| `MARKET_INFO`, `TECHNICAL`, `SCHEME_INFO`, `CHARGE_INFO`, `INSTRUMENT_INFO` | One-to-one detail by kind of mechanism: gate closure (clock time or rolling lead), trading and settlement periods, pricing rule, response times, capacities, legal basis, contract terms. |
| `SUB_MARKET` | Products, rounds and auctions within a mechanism (for example CfD AR1 to AR7, Capacity Market T-1 and T-4). |
| `DELIVERY_WINDOW` | Fixed daily delivery or service windows where a market has several. |
| `PARAMETER_VALUES` | Dated values: prices, caps, rates, volumes, targets, with value status (final, draft, forecast, proposed). |
| `ELIGIBILITY`, `ORDER_TYPES` | Who can take part and which order types are supported. |
| `MILESTONE` | Dated events: launches, auctions, results, closures. |
| `MECHANISM_RELATIONSHIP`, `MECHANISM_ORG_ROLE`, `ORGANISATIONS` | How markets relate to each other, and which organisations operate, regulate, settle or clear them. |
| `SOURCES`, `CITATIONS` | Every source, and the field-level citations with locator, support and confidence. |
| `CHANGE_LOG` | Every change applied to the data, with its reason and the research item behind it. |
| `LK_*` | Lookup lists with definitions. |

## Status

The data is being built up item by item from `research/backlog.md`. Rows marked `proposed` are sourced but not yet confirmed by a human reviewer; `research/review_queue.md` lists the judgement calls made along the way.

## Licence

Code: MIT (see `LICENSE`). Data licence and source reuse terms: see backlog item R-019.
