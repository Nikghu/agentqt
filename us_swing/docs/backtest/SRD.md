# Software Requirements Document — Backtest Module (BKT)

**Document ID:** SRD-BKT
**Version:** 1.31.0
**Traces To:** FO-BKT v1.1.0
**Status:** Draft
**Last Updated:** 2026-11-02
**Project:** US Swing Trading System


> v1.31.0: SRD-BKT-002.104 added (Approved by user 2026-12-02 (chat)) — sector rules moved to the screener; the backtest sector filter of SRD-BKT-002.093–.095 and .101–.103 is retired (old runs only show it in Report details).
> v1.30.0: SRD-BKT-002.103 added (Approved by user 2026-12-02 (chat)) — Top sectors brought back as a second way next to the map boxes; SRD-BKT-002.102 note: old Top N plans keep their values.
> v1.29.0: SRD-BKT-002.101–.102 added and approved by user 2026-12-01 (chat) — sector filter by Rotation Map box; replaces Top N, period and Must beat RSP of SRD-BKT-002.093–.094.
> v1.28.0: SRD-BKT-001.021 and SRD-BKT-002.100 added and approved by user 2026-11-30 (chat) — no wrong SPY/ETF floors; RS rule checks SPY covers the start (ISS-BKT-0006).
> v1.24.0: SRD-BKT-001.020 added and approved by user 2026-11-28 (chat) — IBKR first trade date stops pre-listing requests (ISS-BKT-0005).
> v1.27.0: SRD-BKT-002.098–.099 added and approved by user 2026-11-28 (chat) — Grow with P&L (closed trades only) in the backtest.
> v1.26.0: SRD-BKT-002.096–.097 added and approved by user 2026-11-27 (chat) — fair benchmark from the Added date, Edge numbers.
> v1.25.0: SRD-BKT-002.093–.095 added and approved by user 2026-11-27 (chat) — Leading sectors backtest option (T253).
> v1.24.0: SRD-BKT-002.092 added and approved by user 2026-11-27 (chat) — skip entries before a stock's S&P 500 Added date.
> v1.23.0: SRD-BKT-001.019 added and approved by user 2026-11-27 (chat) — SPY, RSP and sector ETFs download before the stocks.
> v1.22.0: SRD-BKT-002.091 added and approved by user 2026-11-27 (chat) — Step 1 days come from the run's stocks, not SPY; replaces the calendar part of SRD-BKT-002.010.
> v1.21.0: SRD-BKT-002.090 added and approved by user 2026-11-26 (chat) — HTML All trades shades Available light red above 80% of start capital.
> v1.20.0: SRD-BKT-002.089 added and approved by user 2026-11-26 (chat) — HTML All trades shows Entry and Exit rows in time order, Available after each row.
> v1.19.0: SRD-BKT-002.053 added and approved by user 2026-11-25 (chat) — each trade saves the capital free at entry; HTML All trades shows Allocated and Available.
> v1.18.0: SRD-BKT-001.018 added and approved by user 2026-11-25 (chat) — daily candles for RSP and the 11 sector ETFs, 100 days before the start date.
> v1.17.0: SRD-BKT-001.005 reopened by user 2026-11-04 (chat) — download one stock fully before the next.
> v1.16.0: SRD-BKT-001.017 added and approved by user 2026-11-04 (chat) — no floor from an empty 3m answer (ISS-BKT-0002).
> v1.15.0: SRD-BKT-002.088 added and approved by user 2026-11-03 — data check gives the common saved range.
> v1.14.0: SRD-BKT-002.087 added and approved by user 2026-11-02 — BOSS_ST series.
> v1.13.0: SRD-BKT-002.086 added and approved by user 2026-11-02 — no-screener mode.
> v1.12.0: SRD-BKT-001.016 and SRD-BKT-002.085 added and approved by user 2026-11-02 — 30m timeframe.
> v1.11.0: SRD-BKT-002.084 added and approved by user 2026-11-02 — trade analysis layout for the HTML report.
> v1.10.0: SRD-BKT-002.083 added and approved by user 2026-11-02 — saved run as one offline HTML report.
> v1.9.0: SRD-BKT-002.082 added 2026-10-31 — SWING Window arg in the backtest series (ISS-EXE-0014).
> v1.8.0: SRD-BKT-002.070–.073 (Phase 4b) and .080–.081 (Phase 5) added; approved by user 2026-10-30.
> v1.7.0: SRD-BKT-001.015 and SRD-BKT-002.052 added; approved by user 2026-10-30 — SPY for the RS rule.
> v1.6.0: SRD-BKT-002.060 added; approved by user 2026-10-30 — saved reports for the redesign.
> v1.1.0: SRD-BKT-002.001–.017 added — engine Phase 0 and 1; approved by user 2026-10-29.
> v1.0.0: SRD-BKT-001.001–.011 added — backtest data store and downloader (Draft, waiting for user approval).

---

## FO-BKT-001 — Backtest Data Store and Downloader

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-001.001 | FO-BKT-001 | Must | 1d candles are stored as one Parquet file per stock and 3m candles as one file per stock per year under `~/.usswing/backtest/`. | bars | Parquet files | Never reads or writes `candles.db` | Implemented |
| SRD-BKT-001.002 | FO-BKT-001 | Must | Saving merges new bars with saved bars by timestamp, keeps one row per timestamp and replaces the file atomically. | bars | file | A crash mid-write leaves the old file intact | Implemented |
| SRD-BKT-001.003 | FO-BKT-001 | Must | Bars of the current US trading day are not saved before 16:15 US/Eastern. | bars, clock | filtered bars | Applies to 1d and 3m | Implemented |
| SRD-BKT-001.004 | FO-BKT-001 | Must | Settings hold start date, end date or latest, auto delta on/off, run time and run days, saved in `settings.json`. | settings | JSON file | Defaults 2016-01-01, latest, on, 17:30, Mon–Fri; bad file loads defaults | Implemented |
| SRD-BKT-001.005 | FO-BKT-001 | Must | The download plan finishes one stock before the next: its 1d in one request, then its 3m in 3-month chunks newest first, skipping ranges already saved. | settings, saved ranges | request list | Chunks before a stock's first available bar are skipped; reopened by user 2026-11-04 for per-stock order | Implemented |
| SRD-BKT-001.006 | FO-BKT-001 | Must | The downloader runs the plan in the background, waits and retries a failed request up to 3 times, then marks the stock failed and continues. | request list | bars, progress | Own TWS client ID; IBKR pacing limit respected | Implemented |
| SRD-BKT-001.007 | FO-BKT-001 | Must | A stop request ends the run after the current request; the next run continues from the saved files. | stop | stopped run | No saved month is downloaded twice | Implemented |
| SRD-BKT-001.008 | FO-BKT-001 | Must | Delta fill asks each stock for the days since its last saved bar, at least 2 days, and skips a stock whose last saved bar is the last session. | saved ranges | request list | Runs only when end date is latest; reopened by user 2026-10-29 | Implemented |
| SRD-BKT-001.009 | FO-BKT-001 | Must | Auto delta is due at the set US/Eastern time on set days, and a missed run is due at the next app start. | settings, last delta, clock | due yes/no | Off when auto delta is off or end date is fixed | Implemented |
| SRD-BKT-001.010 | FO-BKT-001 | Must | Clear deletes all saved candles and download state but keeps `settings.json`. | click | empty store | Refused while a download runs | Implemented |
| SRD-BKT-001.011 | FO-BKT-001 | Should | Stats give stock count, 1d and 3m bar counts, first and last date, disk size and last delta time. | store | stats | Read from Parquet metadata, not full files | Implemented |
| SRD-BKT-001.012 | FO-BKT-001 | Must | Every 3m save rebuilds that stock's 15m bars for each year touched, five 3m bars per 15m bar from 09:30 ET. | saved 3m year file | `15m/<SYM>/<YYYY>.parquet` | Approved by user 2026-10-29; not downloaded from TWS | Implemented |
| SRD-BKT-001.013 | FO-BKT-001 | Must | Every 1d save rebuilds that stock's 1w bars, Monday to Friday, dated by the Monday, with a day count. | saved 1d file | `1w/<SYM>.parquet` | Approved by user 2026-10-29; unfinished week kept with its day count | Implemented |
| SRD-BKT-001.014 | FO-BKT-001 | Must | 15m and 1w files that are missing or older than their source are built in the background at app start. | 3m and 1d files | built files, stock count logged | Approved by user 2026-10-29; Clear also removes them | Implemented |
| SRD-BKT-001.015 | FO-BKT-001 | Must | Download and delta also fetch SPY daily candles with the S&P 500 stocks. | S&P 500 list | SPY 1d in the store | Approved by user 2026-10-30 (RS rule needs SPY); no 3m for SPY | Implemented |
| SRD-BKT-001.016 | FO-BKT-001 | Must | The store keeps 30m candles built from the saved 3m candles, one file per stock and year, like 15m. | 3m year files | 30m year files, 13 bars a day from 09:30 ET | Built on save and by build_missing for data already saved; clear and stats include them | Implemented |
| SRD-BKT-001.017 | FO-BKT-001 | Must | A stock's floor is set only when its daily data starts after the start date; an empty 3m answer sets no floor and is asked again next run. | 1d and 3m answers | floor per listed-late stock | Approved by user 2026-11-04 (ISS-BKT-0002); old 3m floors dropped on load | Implemented |
| SRD-BKT-001.018 | FO-BKT-001 | Must | Download and delta also fetch daily candles for RSP and the 11 sector ETFs, and all daily-only symbols start 100 days before the start date. | S&P 500 list | RSP, sector ETF and SPY 1d in the store | Approved by user 2026-11-25 (chat); data for leading-sector ranking; no 3m | Implemented |
| SRD-BKT-001.019 | FO-BKT-001 | Must | Every download, delta and fill asks for SPY, RSP and the sector ETFs before any S&P 500 stock. | job list | daily-only jobs first | Approved by user 2026-11-27 (chat); a paused download still has the index data | Implemented |
| SRD-BKT-001.020 | FO-BKT-001 | Must | A full download asks IBKR once for each stock's first trade date, saves it, and never sends a request that ends before that date. | head timestamp per stock | `first_trade` in state.json; no pre-listing requests | Approved by user 2026-11-28 (chat, ISS-BKT-0005); delta runs do not ask; Fill selected keeps it | Implemented |
| SRD-BKT-001.021 | FO-BKT-001 | Must | SPY, RSP and the sector ETFs never get a floor, and no floor is kept for a stock whose IBKR first trade date is on or before the asked start. | floors, first trade dates | older daily days asked again | Approved by user 2026-11-30 (chat, ISS-BKT-0006) | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 0 · Foundation)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.001 | FO-BKT-002 | Must | A run plan is a frozen, versioned dataclass that saves to JSON and loads back equal. | plan / JSON | JSON / plan | `schema` 1; unknown keys ignored | Implemented |
| SRD-BKT-002.002 | FO-BKT-002 | Must | Validation returns a list of plain error messages for a bad plan. | plan | messages | Empty list = valid; unknown schema is an error | Implemented |
| SRD-BKT-002.003 | FO-BKT-002 | Must | List values of capital, allocation % and per-trade % expand into a grid of variants. | plan | variants | More than 64 variants is a validation error | Implemented |
| SRD-BKT-002.004 | FO-BKT-002 | Must | The universe resolves to a sorted list of stocks from S&P 500, sectors or names, then add, then remove. | spec, universe records | symbols | Records are passed in; no network call | Implemented |
| SRD-BKT-002.005 | FO-BKT-002 | Must | The step cache stores a frame under a sha256 key of step, step version and params, written atomically. | key parts, frame | Parquet file | A miss returns nothing; a crash never leaves a half file | Implemented |
| SRD-BKT-002.006 | FO-BKT-002 | Should | Cache cleanup deletes entries unused for 30 days, then the oldest until the size limit is met. | cache folder | freed bytes | Default limit 5 GB | Implemented |
| SRD-BKT-002.007 | FO-BKT-002 | Must | A results store in `results.db` keeps each run with its plan, status and start and end time. | run | rows | SQLite; one row per run | Implemented |
| SRD-BKT-002.008 | FO-BKT-002 | Must | The estimate gives the stock count, stocks missing 1d or 3m candles for the period, and the cached and to-run days of Step 1. | plan, store, cache | estimate | Reads metadata only | Implemented |
| SRD-BKT-002.009 | FO-BKT-002 | Should | A command line runs `estimate` and `run` on a plan JSON file. | plan file | printed summary | `python -m us_swing.backtest.cli` | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 1 · Step 1 Stocks)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.010 | FO-BKT-002 | Must | Step 1 days are the SPY 1d dates inside the period, or all stocks' dates when SPY is missing. | store, period | days | SPY is also passed to the screener as the benchmark | Implemented |
| SRD-BKT-002.011 | FO-BKT-002 | Must | For each day, each stock gets its last 600 1d bars up to that day and the preset's pre-filter, screeners and group or weight logic run without the AI stage. | preset, bars | passed, score per stock | Same code path as the live screener | Implemented |
| SRD-BKT-002.012 | FO-BKT-002 | Must | Each day's passing stocks with score are cached in one file per day, keyed by the preset rules, the stock list and the step version. | day result | cache file | Scores can depend on other stocks (RS rank), so the key holds the whole stock list | Implemented |
| SRD-BKT-002.013 | FO-BKT-002 | Must | Days already cached are not computed again; top N and the AI tick are not part of the key. | plan, cache | days to run | — | Implemented |
| SRD-BKT-002.014 | FO-BKT-002 | Must | The daily list joins all days as date, symbol, score and rank, and can keep only the top N per day. | day files, N | frame | Rank 1 = highest score, ties by symbol; N 0 = all | Implemented |
| SRD-BKT-002.015 | FO-BKT-002 | Must | Days are computed in a process pool with progress as days done of total, and cancel stops between days. | days | day results, progress | Finished days stay cached after cancel | Implemented |
| SRD-BKT-002.016 | FO-BKT-002 | Must | A weekly preset or a ticked AI ranking stops the run with a plain message. | plan | error | AI ranking (D4) is built in a later phase | Implemented |
| SRD-BKT-002.018 | FO-BKT-002 | Must | A preset with an enabled RS rule stops Step 1 and the data check with one plain sentence when SPY is not in the store. | preset, store | message | User 2026-10-29: backtest data is S&P 500 only, SPY is not downloaded | Implemented |
| SRD-BKT-002.019 | FO-BKT-002 | Must | An error inside a worker process reaches the user once, in plain text, with the day. | error | message | Fixes the doubled RS message | Implemented |
| SRD-BKT-002.017 | FO-BKT-002 | Must | `BacktestService` gives estimate and Step 1 run with progress and cancel, and records each run in the results store. | plan | estimate, daily list | Used by GUI and CLI | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 2 · Step 2 Signals)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.020 | FO-BKT-002 | Must | `core/expr` re-exports the live condition parser so the backtest uses the same parser. | — | `parse()` | Live code unchanged (user chose re-export 2026-10-29) | Implemented |
| SRD-BKT-002.021 | FO-BKT-002 | Must | Each of the 10 functions gives a series per timeframe whose value at a bar equals the live value on the closed bars up to that bar. | frames, args | series | Parity checked per function and timeframe | Implemented |
| SRD-BKT-002.022 | FO-BKT-002 | Must | Values are read at each 3m bar close: 3m and 15m bars once closed, 1d bars from the next session, 1w bars from the next week. | series | aligned values | No look-ahead | Implemented |
| SRD-BKT-002.023 | FO-BKT-002 | Must | Price reads candles like live: on 15m "current" is the forming bar built from 3m bars and any other candle is the bar before. | 3m bars | prices | 1d and 1w have no forming bar, as in live | Implemented |
| SRD-BKT-002.024 | FO-BKT-002 | Must | VWAP on 3m and 15m resets at the start of each session. | bars | VWAP | User chose reset 2026-10-29; live adds up 30 days (reported) | Implemented |
| SRD-BKT-002.025 | FO-BKT-002 | Must | A value that cannot be computed (NaN) makes its comparison false instead of stopping the run. | values | false | Live raises an error and skips the bar | Implemented |
| SRD-BKT-002.026 | FO-BKT-002 | Must | Entry and exit conditions give periods (start, end, close at start, values) per stock per strategy, only on bars inside the strategy's hours and days. | conditions, bars | periods | Hours as live: start ≤ bar close < end, US/Eastern | Implemented |
| SRD-BKT-002.027 | FO-BKT-002 | Must | A condition that uses PNL is flagged and PNL counts as unknown (false) in Step 2. | condition | flag | Step 3 re-checks per held bar; live PNL is always 0 (reported) | Implemented |
| SRD-BKT-002.028 | FO-BKT-002 | Must | Step 2 runs on the stocks in Step 1's top-N list that the strategy accepts, cached per strategy and stock, in a process pool with progress and cancel. | daily list, strategies | cache files | Key: condition text, hours, days, period, candle coverage, step version | Implemented |
| SRD-BKT-002.029 | FO-BKT-002 | Must | Strategies are read from the live strategy store by name, and `BacktestService.run_signals()` and the CLI give the signal periods. | plan | signal list | A missing strategy name is a plain error | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 3 · Step 3 Portfolio)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.030 | FO-BKT-002 | Must | Step 3 plays the picked strategies' signals on one 3m timeline per variant; a stock can be entered on day D only if it is in day D−1's top-N list. | daily list, signals, 3m bars | trades | Candidates on one bar go by first signal or highest score (D3) | Implemented |
| SRD-BKT-002.031 | FO-BKT-002 | Must | Shares are floor(capital × allocation % × per-trade % ÷ fill price); 0 shares is logged as too_expensive. | variant, price | quantity | Same formula as live `_size_entry` | Implemented |
| SRD-BKT-002.032 | FO-BKT-002 | Must | An entry is blocked when the strategy's open cost has reached capital × allocation % (strategy_limit), and cut to the margin left, which is capital minus the cost of all open trades (no_margin below 1 share). | positions | quantity or block | Same as live `can_allocate` and `margin_available` | Implemented |
| SRD-BKT-002.033 | FO-BKT-002 | Must | Orders fill at the next 3m bar's open with slippage against the trade, and each order pays the commission. | decision, bars | fill | Swing orders decided on the last bar fill at the next session's open | Implemented |
| SRD-BKT-002.034 | FO-BKT-002 | Must | A stock has at most one open position across strategies (already_held), and a strategy enters a stock at most 1 + Rex count times a day (rex_limit). | positions | block | User 2026-10-29: Rex resets each day; live never resets | Implemented |
| SRD-BKT-002.035 | FO-BKT-002 | Must | Each bar exits by stop, then target, then end time, then the exit condition; when stop and target are both in one bar the stop counts, and a gap through a level fills at the open. | bar, levels | exit | User 2026-10-29: stop first; live checks ticks, target first | Implemented |
| SRD-BKT-002.036 | FO-BKT-002 | Must | Fixed stop and target are a % of the fill price, mirrored for SHORT; trailing types, PNL conditions and Grow with P&L stop the run with a plain message. | strategy | levels or message | P&L = sign × (exit − entry) × shares − commissions | Implemented |
| SRD-BKT-002.037 | FO-BKT-002 | Must | Intraday positions close at the first open at or after the strategy's end time (or the day's last close); Swing positions stay open overnight; all close at the test's last close. | positions | exits | Reasons: end_time, end_of_test | Implemented |
| SRD-BKT-002.038 | FO-BKT-002 | Must | Once today's equity change reaches minus the daily loss stop % of day-start equity, no new entries are made that day (daily_loss_stop); exits continue. | equity | block | User 2026-10-29: block; live only warns; 0 % = off | Implemented |
| SRD-BKT-002.039 | FO-BKT-002 | Must | Each variant saves its trades, day log and money-by-day rows in `results.db` under the run. | results | tables | `variants`, `trades`, `day_log`, `money_daily` | Implemented |

## FO-BKT-002 — Backtest Engine (Closed candles and session dates)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.050 | FO-BKT-002 | Must | Strategy PRICE reads only closed bars on every timeframe; "current" is the last closed bar. | bars | prices | User 2026-10-29: replaces SRD-BKT-002.023; live matches via SRD-EXE-006.014 | Implemented |
| SRD-BKT-002.051 | FO-BKT-002 | Must | Step 1 keys each list by session date, built from the previous trading day's close, for every session from From to To. | 1d bars | daily list | User 2026-10-29: matches the pre-market screener run | Implemented |
| SRD-BKT-002.052 | FO-BKT-002 | Must | When the screener uses RS and SPY daily candles are missing, the data check counts SPY as missing 1d and asks to download it. | preset, store | missing list, message | Approved by user 2026-10-30; replaces the "S&P 500 only" text of SRD-BKT-002.018 | Implemented |
| SRD-BKT-002.053 | FO-BKT-002 | Must | Each trade saves the capital free just before it opened (account capital minus open trades), and the HTML All trades table shows Allocated and Available. | entry fill | `avail` per trade | Approved by user 2026-11-25 (chat); exits give money back; older results files get the column on next save | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 4a · Step 4 Report)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.040 | FO-BKT-002 | Must | The report reads a saved run's results from `results.db` and computes stats per variant without running Steps 1–3 again. | run id | reports | Same stats from in-memory results | Implemented |
| SRD-BKT-002.041 | FO-BKT-002 | Must | Returns: net P&L, return %, CAGR, % of days with money deployed, and P&L by month. | money, trades | stats | — | Implemented |
| SRD-BKT-002.042 | FO-BKT-002 | Must | Risk: max drawdown ($ and %), longest drawdown in days, Sharpe, Sortino and Calmar from daily equity (risk-free 0), worst day and worst trade. | daily equity | stats | 252 days a year | Implemented |
| SRD-BKT-002.043 | FO-BKT-002 | Must | Trade quality: trade count, win rate, average win and loss, payoff, profit factor, expectancy ($), longest win and loss streak. | trades | stats | A 0 P&L trade counts as a loss | Implemented |
| SRD-BKT-002.044 | FO-BKT-002 | Must | Breakdowns: P&L, trades and win rate by strategy, stock, sector, exit reason, entry hour and weekday. | trades | tables | Hour and weekday in US/Eastern | Implemented |
| SRD-BKT-002.045 | FO-BKT-002 | Must | Capital use: entries taken vs each skip reason, counted from the day log. | day log | counts | — | Implemented |
| SRD-BKT-002.046 | FO-BKT-002 | Must | Benchmark line over the same days: capital grown by the equal-weight average daily return of the run's stocks. | 1d closes | line | User 2026-10-29: equal weight, no SPY (T64) | Implemented |
| SRD-BKT-002.047 | FO-BKT-002 | Must | Compare: one row of key stats per variant. | reports | table | — | Implemented |

## FO-BKT-002 — Backtest Engine (Saved reports)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.060 | FO-BKT-002 | Must | The results store can rename a run, keep a note on it, and delete it with all its rows. | run id | updated or removed run | — | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 4b · Report extras)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.070 | FO-BKT-002 | Must | Exit and holding: average MAE, MFE and profit given back (MFE minus P&L), and hold time (median, longest). | trades | stats | — | Implemented |
| SRD-BKT-002.071 | FO-BKT-002 | Must | Breakdowns also by hold time (under 1 h, 1–3 h, 3 h–1 day, over 1 day), score bucket and rank. | trades | tables | Adds groups to SRD-BKT-002.044 | Implemented |
| SRD-BKT-002.072 | FO-BKT-002 | Must | Robustness: Monte Carlo of trade order (1,000 runs, fixed seed) gives 5th/50th/95th max drawdown; first vs second half P&L; P&L without the top 5 trades. | trades | stats | Same result every time | Implemented |
| SRD-BKT-002.073 | FO-BKT-002 | Should | Return heat map of capital × per-trade % when the variants differ in both. | reports | grid | — | Implemented |

## FO-BKT-002 — Backtest Engine (Phase 5 · Recorded screener lists)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-BKT-002.080 | FO-BKT-002 | Must | Step 1 can use the screener lists saved by the app for the preset instead of replaying it: passed stocks ranked by score. | `screener_results/preset_<id>/<date>.json` | daily list | Keeps the real lists, AI picks included | Implemented |
| SRD-BKT-002.081 | FO-BKT-002 | Must | A list run before 09:30 ET trades that day, a later run trades the next session; sessions with no saved list have no picks. | run time | session date | Data check shows how many sessions have a saved list | Implemented |
| SRD-BKT-002.082 | FO-BKT-002 | Must | The SWING series honours Window and both arg forms exactly as live SRD-EXE-011.026. | frames, args | series | Parity checked for Previous and Current; Candles < 1 raises (ISS-EXE-0014) | Implemented |
| SRD-BKT-002.083 | FO-BKT-002 | Should | A saved run can be written as one offline HTML report (setup, key stats, equity chart, P&L by strategy, monthly P&L, all measures, trades) from its saved Step 3 rows only. | run id, file path | HTML file | No scripts or outside links; unknown run raises | Implemented |
| SRD-BKT-002.084 | FO-BKT-002 | Should | The HTML report uses the trade analysis layout: result header, edge/luck/quality boxes, P&L per trade, equity vs benchmark, hold time and exit groups, best and worst 5, full trade table. | saved Step 3 rows | HTML file | Small inline script for hover only; no outside links; replaces the .083 layout | Implemented |
| SRD-BKT-002.085 | FO-BKT-002 | Must | Step 2 conditions can use the 30m timeframe; a 30m bar is visible only after it closes. | 30m bars | series on the 3m timeline | Same rule as 15m (SRD-BKT-002.050) | Implemented |
| SRD-BKT-002.086 | FO-BKT-002 | Must | With no screener, Step 1 is skipped and every universe stock is picked on every session, ranked A to Z with score 0. | plan with no screener | daily list | No preset needed; plans saved before this load as before | Implemented |
| SRD-BKT-002.087 | FO-BKT-002 | Must | The BOSS_ST series gives, at each 3m close, the live SRD-EXE-011.027 value of its LTF and HTF frames as seen then. | frames, args | series | Timeframe comes from the LTF arg, not the last arg | Implemented |
| SRD-BKT-002.088 | FO-BKT-002 | Should | The data check also returns the run range: Backtest Data start to the last saved day of the chosen stocks. | plan | first and last day, or none | A stock with later data does not narrow it; no saved data gives none (reopened 2026-11-22) | Implemented |
| SRD-BKT-002.089 | FO-BKT-002 | Should | The HTML All trades table shows an Entry row and an Exit row per trade in time order, numbered by entry, with Available as start capital less open trades after each row. | saved trades, start capital | event rows | Approved by user 2026-11-26 (chat); same as SRD-GUI-031.089; Held, Move, P&L and Exit on Exit rows only; replaces the HTML columns of SRD-BKT-002.053 | Implemented |
| SRD-BKT-002.090 | FO-BKT-002 | Should | The HTML All trades table shades the Available cell light red when it is above 80% of the start capital (money mostly idle). | event rows, start capital | cell shade | Approved by user 2026-11-26 (chat); same rule as SRD-GUI-031.090; exactly 80% stays plain | Implemented |
| SRD-BKT-002.091 | FO-BKT-002 | Must | Step 1 days are the run stocks' own 1d dates inside the period; SPY data never sets or cuts the days. | store, period, stocks | days | Approved by user 2026-11-27 (chat: only S&P 500 stocks are traded); SPY stays only for the RS rule; replaces the day source of SRD-BKT-002.010 | Implemented |
| SRD-BKT-002.092 | FO-BKT-002 | Must | In S&P 500 and sector runs, a stock's entry signal on a day before its S&P 500 Added date is skipped (not_in_index_yet). | Added dates, entry signals | skip row in the decision log | Approved by user 2026-11-27 (chat); always on; typed-names runs not filtered; empty Added date always allowed; saved runs unchanged | Implemented |
| SRD-BKT-002.093 | FO-BKT-002 | Should | With Leading sectors on, a long entry is skipped (sector_not_leading) unless the stock's sector is in the day's top N sectors against RSP, and a short entry is skipped (sector_not_weak) unless it is in the bottom N. | sector ETF and RSP daily closes, stock sectors | skip row in the decision log | Approved by user 2026-11-27 (chat, weak sectors for shorts added); ranking uses closes up to the previous trading day over the chosen range; Must beat RSP keeps longs to sectors above RSP and shorts to sectors below it; open trades untouched; all universe modes; unknown sector or a day with no ranking is allowed | Implemented |
| SRD-BKT-002.094 | FO-BKT-002 | Should | The run plan holds the Leading sectors setting: on or off, Top N (1–11), range 1W, 1M or 3M, and Must beat RSP. | setup values | plan JSON | Approved by user 2026-11-27 (chat); default off, Top 3, 1W (was 1M; user changed 2026-11-28), Must beat RSP on; one N and range for longs and shorts; plans saved before this load with it off | Implemented |
| SRD-BKT-002.095 | FO-BKT-002 | Should | With Leading sectors on, Estimate and Run refuse when RSP or any of the 11 sector ETFs has no saved daily data. | Backtest Data | plain error | Approved by user 2026-11-27 (chat); the message names the missing symbols | Implemented |
| SRD-BKT-002.096 | FO-BKT-002 | Must | In S&P 500 and sector runs, the equal-weight benchmark counts a stock's daily return only from its S&P 500 Added date. | Added dates, 1d closes | benchmark line | Approved by user 2026-11-27 (chat); same rule as SRD-BKT-002.092; empty Added date counts from the first day | Implemented |
| SRD-BKT-002.097 | FO-BKT-002 | Should | The report adds three stats: Same stocks return, Same stocks worst drop, and Edge (strategy return minus Same stocks return). | daily equity, benchmark | stats | Approved by user 2026-11-27 (chat); empty when there is no benchmark | Implemented |
| SRD-BKT-002.098 | FO-BKT-002 | Must | With Grow with P&L on (the run's switch or the strategy's own tick), a strategy's limit is start capital × allocation % plus the net P&L of its own closed trades, never below 0. | start capital, closed trades | strategy limit | Per trade = limit × per-trade %; a loss shrinks the limit; replaces the Grow with P&L part of SRD-BKT-002.036; Approved by user 2026-11-28 (chat) | Implemented |
| SRD-BKT-002.099 | FO-BKT-002 | Must | With Grow with P&L on for any strategy, free cash is start capital plus the net P&L of all closed trades minus the cost of open trades. | start capital, closed trades, open trades | free cash | Off keeps today's sizing exactly; Approved by user 2026-11-28 (chat) | Implemented |
| SRD-BKT-002.100 | FO-BKT-002 | Must | A preset with an enabled RS rule stops Step 1 and the data check with one plain sentence naming SPY's first date when SPY starts on or after the start date. | preset, SPY coverage | message | Approved by user 2026-11-30 (chat, ISS-BKT-0006) | Implemented |
| SRD-BKT-002.101 | FO-BKT-002 | Should | With the sector filter on, each session puts every sector in its Rotation Map box against RSP on the previous day's closes; a long or short enters only if its sector's box is ticked for that side. | sector ETF and RSP closes, boxes | open sectors per side | Same trend and momentum as the Dashboard map; replaces the Top N ranking of SRD-BKT-002.093; Approved by user 2026-12-01 (chat) | Implemented |
| SRD-BKT-002.102 | FO-BKT-002 | Should | The run plan holds the sector filter as on or off plus the boxes ticked for longs and for shorts. | setup values | plan JSON | Default longs Leading + Improving, shorts Lagging + Weakening; old Top N plans load as Top sectors with their values (SRD-BKT-002.103); at least one box needed; Approved by user 2026-12-01 (chat) | Implemented |
| SRD-BKT-002.103 | FO-BKT-002 | Should | The sector filter has two ways, Map boxes or Top sectors; Top sectors opens the top N sectors against RSP over 1W, 1M or 3M for longs and the bottom N for shorts. | sector ETF and RSP closes, Top N, period, Must beat RSP | open sectors per side | Same rule as SRD-BKT-002.093–.094 on the previous day's closes; default Top 3, 1W, Must beat RSP on; plan JSON keeps both ways; Approved by user 2026-12-02 (chat) | Implemented |
| SRD-BKT-002.104 | FO-BKT-002 | Should | Step 1 replays screener sector rules with saved RSP and sector ETF daily bars up to each day and each stock's sector; missing RSP or ETF data stops it with their names. | preset, Backtest Data, universe sectors | daily lists or message | Replaces the run-level sector filter (SRD-BKT-002.093–.095, .101–.103 retired); old plans keep the setting for display only; Approved by user 2026-12-02 (chat) | Implemented |
