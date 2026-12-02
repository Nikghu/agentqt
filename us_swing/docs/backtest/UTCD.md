# Unit Test Case Document — Backtest Module (BKT)

**Document ID:** UTCD-BKT
**Version:** 1.4.0
**Traces To:** MD-BKT v1.3.0
**Status:** Draft
**Last Updated:** 2026-11-02
**Project:** US Swing Trading System

> v1.20.0: UT-BKT-002.104.M07.T01–T02, .104.M05.T01, .104.M01.T01 added; sector filter rows retired (moved to the screener).
> v1.19.0: UT-BKT-002.103.M16.T01–T02 and UT-BKT-002.103.M01.T01 added; .102.M01.T01 no longer checks old plans.
> v1.16.0: UT-BKT-002.101.M16.T01–T03 and UT-BKT-002.102.M01.T01 added; .093.M16.T02 and .094.M01.T01 retired (Top N rule replaced).
> v1.18.0: UT-BKT-001.021.M03.T01, .M04.T01 and UT-BKT-002.100.M07.T01–T02 added — no wrong floors; SPY start check (ISS-BKT-0006).
> v1.17.0: UT-BKT-001.020.M04.T01–T02 and .M02.T01 added — IBKR first trade date (ISS-BKT-0005).
> v1.16.0: UT-BKT-002.096–.097 added — fair benchmark and Edge.
> v1.15.0: UT-BKT-002.093–.095 added — Leading sectors.
> v1.14.0: UT-BKT-002.092.M12.T01–T02 and UT-BKT-002.092.M05.T01 added — skip entries before the Added date.
> v1.13.0: UT-BKT-002.091.M07.T01 added, UT-BKT-002.010.M07.T01 replaced — days from the stocks, not SPY.
> v1.12.0: UT-BKT-002.089.M15.T01–T02 added, UT-BKT-002.053.M15.T01 replaced; .083.M15.T01 and T09 now expect Entry and Exit rows with time (SRD-BKT-002.089).
> v1.11.0: UT-BKT-002.053.M12.T01, .M04.T01, .M15.T01 added — available capital per trade (SRD-BKT-002.053).
> v1.10.0: UT-BKT-001.015.M03.T02 input moved 100 days earlier; UT-BKT-001.018.M03.T01–T02 added — sector ETF daily data (SRD-BKT-001.018).
> v1.9.0: UT-BKT-001.005.M03.T01 changed and T05 added — one stock at a time (SRD-BKT-001.005 reopened by user 2026-11-04).
> v1.8.0: UT-BKT-001.006.M04.T03 changed, UT-BKT-001.017.M02.T01 and .M04.T01 added — ISS-BKT-0002.
> v1.7.0: UT-BKT-002.088.M05.T01–T02 added — common saved range.
> v1.6.0: UT-BKT-002.087.M10.T01–T02 added — BOSS_ST series.
> v1.5.0: UT-BKT-002.086.M01.T01, .M05.T01–T02 added — no-screener mode.
> v1.4.0: UT-BKT-001.016.M01.T01–T02 and UT-BKT-002.085.M10.T01, .M11.T01 added — 30m timeframe.
> v1.3.0: UT-BKT-002.083.M15.T01 updated and T04–T08 added — trade analysis layout (SRD-BKT-002.084); UT-BKT-002.037.M12.T02 — ISS-BKT-0001.
> v1.2.0: UT-BKT-002.083.M15.T01–T03 added — HTML report; UT-BKT-002.030.M12.T03 — candle loading progress.
> v1.1.0: UT-BKT-002.* added — engine Phase 0 and 1.
> v1.0.0: UT-BKT-001.* added — store, settings, planner, downloader (fake IB), schedule.

---

## FO-BKT-001 — Backtest Data Store and Downloader

| UT ID | MD | Type | Description | Input | Expected | Status |
|---|---|---|---|---|---|---|
| UT-BKT-001.001.M01.T01 | MD-BKT-001.001.M01 | Positive | 3m bars split by year | bars over 2024-12-31 and 2025-01-02 | files `3m/AAPL/2024` and `2025`; read returns all rows in order | Pass |
| UT-BKT-001.001.M01.T02 | MD-BKT-001.001.M01 | Negative | Unknown stock reads empty | no files for ZZZZ | empty frame; coverage None; no file created | Pass |
| UT-BKT-001.001.M01.T03 | MD-BKT-001.001.M01 | Positive | Gap days inside 3m range | 1d Jan 2–9; 3m Jan 3 and Jan 8 | Jan 4 and Jan 5 (Jan 2, 9 outside 3m range); unknown stock none (ISS-BKT-0003) | Pass |
| UT-BKT-001.001.M01.T04 | MD-BKT-001.001.M01 | Edge | Gap cache refresh | refresh, save the missing day, refresh | cached Jan 4; kept after save until refresh; then none | Pass |
| UT-BKT-001.002.M01.T01 | MD-BKT-001.001.M01 | Positive | Overlap merge keeps one row per timestamp | save, then save overlapping rows with new close | no duplicate ts; new close kept | Pass |
| UT-BKT-001.002.M01.T02 | MD-BKT-001.001.M01 | Negative | Failed write keeps old file | write raises mid-save | old file still readable; no `.tmp` left | Pass |
| UT-BKT-001.003.M01.T01 | MD-BKT-001.001.M01 | Negative | Unfinished day dropped | today's bars, now 14:00 ET | today's rows not saved | Pass |
| UT-BKT-001.003.M01.T02 | MD-BKT-001.001.M01 | Positive | Finished day kept | today's bars, now 16:20 ET | today's rows saved | Pass |
| UT-BKT-001.005.M01.T01 | MD-BKT-001.001.M01 | Negative | Bars before job start dropped | 1d and 3m bars from 2025, start 2026-01-01 | only 2026 rows saved; no `3m/AAPL/2025` file | Pass |
| UT-BKT-001.010.M01.T01 | MD-BKT-001.001.M01 | Positive | Clear keeps settings | store with data, settings and a `candles.db` beside it | data and state gone; `settings.json` and `candles.db` kept | Pass |
| UT-BKT-001.010.M01.T02 | MD-BKT-001.001.M01 | Negative | Clear on empty store is safe | empty root with `settings.json` only | no error; `settings.json` unchanged | Pass |
| UT-BKT-001.011.M01.T01 | MD-BKT-001.001.M01 | Positive | Stats from metadata | 2 stocks saved | stock count 2; bar counts, first/last date and size match | Pass |
| UT-BKT-001.011.M01.T02 | MD-BKT-001.001.M01 | Edge | 3m complete-from date | 3 stocks, one listed later with a floor | first_3m is the latest start of the other two | Pass |
| UT-BKT-001.012.M01.T01 | MD-BKT-001.001.M01 | Positive | 15m built on 3m save | one session of 130 3m bars | 26 15m bars 09:30–15:45 ET; first bar OHLCV from bars 1–5 | Pass |
| UT-BKT-001.012.M01.T02 | MD-BKT-001.001.M01 | Edge | Summer time and gaps | a winter and a summer session, 2 summer bars missing | 52 bars; buckets start 09:30 ET both; short bucket volume from 3 bars | Pass |
| UT-BKT-001.013.M01.T01 | MD-BKT-001.001.M01 | Positive | 1w built on 1d save | 2 weeks, Thanksgiving week has 4 days | weeks dated 11-17 and 11-24; days 5 and 4; close, high, volume match | Pass |
| UT-BKT-001.013.M01.T02 | MD-BKT-001.001.M01 | Edge | Unfinished week grows | Mon–Tue saved, then Wed | days 2, then 3; close from Wed | Pass |
| UT-BKT-001.014.M01.T01 | MD-BKT-001.001.M01 | Positive | Build for old data | 2 stocks with 15m/1w folders deleted | returns 2; files back; second call returns 0 | Pass |
| UT-BKT-001.014.M01.T02 | MD-BKT-001.001.M01 | Negative | Only stale files rebuilt | AAPL 15m older than its 3m file, MSFT current | returns 1; AAPL rebuilt; MSFT file untouched | Pass |
| UT-BKT-001.016.M01.T01 | MD-BKT-001.001.M01 | Positive | 30m built on 3m save | one winter and one summer session of 3m bars | 13 bars a day from 09:30 to 15:30 ET; first bar OHLCV from its 10 3m bars | Pass |
| UT-BKT-001.016.M01.T02 | MD-BKT-001.001.M01 | Edge | 30m for old data and clear | store saved before 30m existed | build_missing builds 30m once; clear removes the 30m folder | Pass |
| UT-BKT-001.004.M02.T01 | MD-BKT-001.004.M02 | Positive | Settings round trip | save custom settings, load | values equal | Pass |
| UT-BKT-001.004.M02.T02 | MD-BKT-001.004.M02 | Negative | Broken file loads defaults | `settings.json` with bad JSON | defaults 2016-01-01, latest, on, 17:30, Mon–Fri | Pass |
| UT-BKT-001.005.M03.T01 | MD-BKT-001.005.M03 | Positive | Empty store plan | 2 stocks, 2025-01-01 to 2025-12-31 | AAPL 1d then its 3m newest first, then MSFT the same (changed 2026-11-04) | Pass |
| UT-BKT-001.005.M03.T02 | MD-BKT-001.005.M03 | Negative | Fully saved store has no jobs | coverage equals range | empty plan | Pass |
| UT-BKT-001.005.M03.T03 | MD-BKT-001.005.M03 | Edge | Earlier start back-fills only older windows | saved 2024–2025, start moved to 2023 | 3m jobs only for 2023 windows; one 1d back-fill job | Pass |
| UT-BKT-001.005.M03.T04 | MD-BKT-001.005.M03 | Edge | Floor skips windows before first data | floor 2024-06-01 | no 3m job ending before the floor | Pass |
| UT-BKT-001.005.M03.T05 | MD-BKT-001.005.M03 | Edge | Stock with new and old 3m gaps finishes first | AAPL 3m saved Jul–Oct, MSFT full | only AAPL jobs, newest end first, last reaches start | Pass |
| UT-BKT-001.005.M03.T06 | MD-BKT-001.005.M03 | Positive | Missing 3m days asked again | gaps 2024-12-05, Mar 6, 7, 10, Jul 2 2025; start 2025-01-01 | Jul 2 "1 D"; Mar 6–10 "3 D"; none before start; none in delta (ISS-BKT-0003) | Pass |
| UT-BKT-001.015.M03.T01 | MD-BKT-001.005.M03 | Positive | SPY gets daily jobs | empty store, daily_only SPY | SPY 1d job; no SPY 3m job | Pass |
| UT-BKT-001.015.M03.T02 | MD-BKT-001.005.M03 | Negative | Saved SPY | SPY 1d saved from 100 days before start to end | no jobs | Pass |
| UT-BKT-001.018.M03.T01 | MD-BKT-001.005.M03 | Positive | Daily-only symbols start 100 days early | start 2025-01-01; SPY, XLK daily only | SPY and XLK from 2024-09-23; AAPL from 2025-01-01 | Pass |
| UT-BKT-001.018.M03.T02 | MD-BKT-001.005.M03 | Positive | RSP and 11 sector ETFs daily only | SPY + 12 sector symbols | each gets 1d jobs, no 3m | Pass |
| UT-BKT-001.019.M03.T01 | MD-BKT-001.005.M03 | Positive | SPY and sectors first | AAPL, MSFT + SPY, XLK; full and delta | SPY and XLK jobs come before every stock job | Pass |
| UT-BKT-001.008.M03.T01 | MD-BKT-001.005.M03 | Positive | Delta asks days since last bar | last saved 3 trading days ago, `delta_only` | one job per stock and tf, duration "4 D" | Pass |
| UT-BKT-001.008.M03.T02 | MD-BKT-001.005.M03 | Edge | Delta skips up-to-date stock | AAPL saved to last session, MSFT one day behind | no AAPL job; MSFT "2 D" for 1d and 3m | Pass |
| UT-BKT-001.008.M03.T03 | MD-BKT-001.005.M03 | Negative | No delta with fixed end date | end date 2025-12-31, `delta_only` | empty plan | Pass |
| UT-BKT-001.006.M04.T01 | MD-BKT-001.006.M04 | Positive | Jobs saved with progress | fake IB returns bars for 2 jobs | both saved; progress emitted 1/2, 2/2; returns ok | Pass |
| UT-BKT-001.006.M04.T02 | MD-BKT-001.006.M04 | Negative | Retry then mark failed | fake IB times out every time for AAPL | 3 tries; AAPL in failed; MSFT jobs still run | Pass |
| UT-BKT-001.006.M04.T03 | MD-BKT-001.006.M04 | Edge | Empty window sets no floor | 3m window returns no bars, newer data saved | no floor (changed by ISS-BKT-0002) | Pass |
| UT-BKT-001.017.M04.T01 | MD-BKT-001.017.M04 | Positive | Listed-late daily sets floor | 1d asked from 2024-01-01, bars from 2025-01-02 | floor 2025-01-02 | Pass |
| UT-BKT-001.017.M02.T01 | MD-BKT-001.017.M02 | Negative | Old 3m floors dropped | `state.json` with old `floors` key | floors empty | Pass |
| UT-BKT-001.020.M04.T01 | MD-BKT-001.020.M04 | Positive | First trade date skips old jobs | PLTR head 2020-09-30; 3m jobs ending 2020-12-31, 2020-09-29, 2020-06-30 | head asked once; only the first job sent; first_trade saved | Pass |
| UT-BKT-001.020.M04.T02 | MD-BKT-001.020.M04 | Negative | No head answer keeps jobs | AAPL no head answer; then a delta run | both jobs sent, nothing saved; delta asks no head | Pass |
| UT-BKT-001.020.M02.T01 | MD-BKT-001.020.M02 | Positive | First trade round trip | old state file; then PLTR 2020-09-30 | empty, then loads back equal | Pass |
| UT-BKT-001.021.M04.T01 | MD-BKT-001.021.M04 | Negative | Old stock sets no floor | ODFL head 1991-10-24; 1d answer starts after the asked start | no floor saved | Pass |
| UT-BKT-001.021.M03.T01 | MD-BKT-001.021.M03 | Positive | Daily-only ignores floor | SPY floor 2026-01-02, saved from 2025-09-22 | backfill job from 2024-09-23 | Pass |
| UT-BKT-001.006.M04.T04 | MD-BKT-001.006.M04 | Negative | Slow empty answer is a timeout | ib_insync times out and returns no bars | retried 3 times, marked failed, no floor | Pass |
| UT-BKT-001.007.M04.T01 | MD-BKT-001.006.M04 | Positive | Stop ends after current job | stop requested during job 1 of 3 | job 1 saved; jobs 2–3 not requested | Pass |
| UT-BKT-001.007.M04.T02 | MD-BKT-001.006.M04 | Negative | Stopped run is not reported complete | stop requested during job 1 of 3 | returns ok False with message "Stopped" | Pass |
| UT-BKT-001.009.M05.T01 | MD-BKT-001.009.M05 | Positive | Due after run time | Tue 17:31 ET, last delta Mon 17:35 | due | Pass |
| UT-BKT-001.009.M05.T02 | MD-BKT-001.009.M05 | Negative | Not due before run time | Tue 17:00 ET, last delta Mon 17:35 | not due | Pass |
| UT-BKT-001.009.M05.T03 | MD-BKT-001.009.M05 | Edge | Missed Friday caught up on Monday morning | Mon 09:00 ET, last delta Thu 17:35 | due | Pass |
| UT-BKT-001.009.M05.T04 | MD-BKT-001.009.M05 | Negative | Off when fixed end date | end date set, Tue 17:31 ET | not due | Pass |

## FO-BKT-002 — Backtest Engine (Phase 0 and 1)

| UT ID | MD | Type | Description | Input | Expected | Status |
|---|---|---|---|---|---|---|
| UT-BKT-002.001.M01.T01 | MD-BKT-002.001.M01 | Positive | Plan JSON round trip | Engine_plan §4 example | loaded plan equals saved; capital list kept, single values written as numbers | Pass |
| UT-BKT-002.001.M01.T02 | MD-BKT-002.001.M01 | Negative | Unknown keys and missing parts | JSON with extra key and no `costs` | loads; defaults used | Pass |
| UT-BKT-002.002.M01.T01 | MD-BKT-002.001.M01 | Positive | Good plan is valid | example plan | no messages | Pass |
| UT-BKT-002.002.M01.T02 | MD-BKT-002.001.M01 | Negative | Bad values listed | start after end, sector mode with no sectors, capital 0, schema 2 | 4 plain messages | Pass |
| UT-BKT-002.003.M01.T01 | MD-BKT-002.001.M01 | Positive | Variant grid | capital [2000, 5000], one strategy per-trade [50, 100] | 4 variants in order | Pass |
| UT-BKT-002.003.M01.T02 | MD-BKT-002.001.M01 | Negative | Over 64 variants | capital list of 65 values | validation message about 64 | Pass |
| UT-BKT-002.004.M02.T01 | MD-BKT-002.004.M02 | Positive | Each mode resolves | 4 records in 2 sectors; sp500, sector, names | 4; sector's 2; given names | Pass |
| UT-BKT-002.004.M02.T02 | MD-BKT-002.004.M02 | Negative | Add and remove | sector mode, add PLTR, remove one sector stock, duplicate add | sorted unique; removed stock absent | Pass |
| UT-BKT-002.005.M03.T01 | MD-BKT-002.005.M03 | Positive | Write then read | frame under a key | read equals frame; key stable for same params in other order | Pass |
| UT-BKT-002.005.M03.T02 | MD-BKT-002.005.M03 | Negative | Miss and failed write | unknown key; write raises mid-save | `None`; no file and no temp left | Pass |
| UT-BKT-002.006.M03.T01 | MD-BKT-002.005.M03 | Positive | Cleanup by age and size | one old file, three new files over the limit | old file gone, then oldest new file gone; bytes freed returned | Pass |
| UT-BKT-002.007.M04.T01 | MD-BKT-002.007.M04 | Positive | Run row life | start, finish done | row has plan, status done, both times | Pass |
| UT-BKT-002.007.M04.T02 | MD-BKT-002.007.M04 | Negative | Unknown run | `get_run("x")` | `None` | Pass |
| UT-BKT-002.053.M04.T01 | MD-BKT-002.007.M04 | Negative | Old results file gets the new column | trades table without avail; save a run with avail | new row keeps 750; old row reads empty | Pass |
| UT-BKT-002.008.M05.T01 | MD-BKT-002.008.M05 | Positive | Estimate on a fake store | 3 stocks, one with no 3m, SPY saved | symbols 3; missing_3m 1; benchmark ok; days counted | Pass |
| UT-BKT-002.008.M05.T02 | MD-BKT-002.008.M05 | Negative | Estimate with errors | plan with start after end | errors listed; day counts 0 | Pass |
| UT-BKT-002.009.M06.T01 | MD-BKT-002.009.M06 | Positive | CLI estimate | plan file, fake service | exit 0; stock count printed | Pass |
| UT-BKT-002.010.M07.T01 | MD-BKT-002.010.M07 | Positive | Days from SPY | SPY and AAPL saved, period inside | replaced by UT-BKT-002.091.M07.T01 | Replaced |
| UT-BKT-002.091.M07.T01 | MD-BKT-002.010.M07 | Edge | Short SPY does not cut days | stocks for 5 days; SPY for only 2 | all 5 stock days | Pass |
| UT-BKT-002.010.M07.T02 | MD-BKT-002.010.M07 | Negative | No SPY | only AAPL and MSFT saved | union of their dates | Pass |
| UT-BKT-002.011.M07.T01 | MD-BKT-002.010.M07 | Positive | Replay equals live screener | preset "close above EMA 20" over 3 stocks, one day | same passed and score as `PresetExecutor.screen()` on bars up to that day | Pass |
| UT-BKT-002.011.M07.T02 | MD-BKT-002.010.M07 | Negative | No look-ahead | stock jumps the day after D | D result uses no bar after D | Pass |
| UT-BKT-002.012.M07.T01 | MD-BKT-002.010.M07 | Positive | One file per day | 5-day run | 5 day files under one key | Pass |
| UT-BKT-002.012.M07.T02 | MD-BKT-002.010.M07 | Negative | Rules change gives new key | change rule period | different key; nothing reused | Pass |
| UT-BKT-002.013.M07.T01 | MD-BKT-002.010.M07 | Positive | Second run computes nothing | run twice; second with other top N | second run progress total 0 | Pass |
| UT-BKT-002.013.M07.T02 | MD-BKT-002.010.M07 | Edge | Longer period computes only new days | run 5 days, then 7 | 2 days computed | Pass |
| UT-BKT-002.014.M07.T01 | MD-BKT-002.010.M07 | Positive | Rank and top N | day with scores 0.9, 0.5, 0.9 | ranks 1, 2 (tie by symbol) and 3; top 1 keeps one row | Pass |
| UT-BKT-002.014.M07.T02 | MD-BKT-002.010.M07 | Negative | Top N 0 keeps all | N 0 | all rows | Pass |
| UT-BKT-002.015.M07.T01 | MD-BKT-002.010.M07 | Positive | Process pool run | 2 workers, 4 days | same frames as in-process; progress reaches 4 of 4 | Pass |
| UT-BKT-002.015.M07.T02 | MD-BKT-002.010.M07 | Negative | Cancel keeps finished days | cancel after first day, in process | `StepCancelled`; first day cached | Pass |
| UT-BKT-002.016.M07.T01 | MD-BKT-002.010.M07 | Negative | Weekly preset refused | preset timeframe 1w | `StepRefused` with plain message | Pass |
| UT-BKT-002.016.M07.T02 | MD-BKT-002.010.M07 | Negative | AI tick refused | `ai_ranking` true | `StepRefused`; zero screener calls | Pass |
| UT-BKT-002.018.M07.T01 | MD-BKT-002.010.M07 | Positive | RS rule detected | RS rule on, off, and no RS rule | true, false, false | Pass |
| UT-BKT-002.018.M07.T02 | MD-BKT-002.010.M07 | Negative | RS rule refused without SPY | preset with RS rule, no SPY | `StepRefused` starting "This screener uses the RS rule"; SPY named once | Pass |
| UT-BKT-002.018.M05.T01 | MD-BKT-002.008.M05 | Negative | Data check shows the RS message | estimate with RS preset | one error; 0 days | Pass |
| UT-BKT-002.052.M05.T01 | MD-BKT-002.008.M05 | Positive | RS asks for SPY | RS preset, no SPY | SPY in missing 1d; message says press Download | Pass |
| UT-BKT-002.052.M05.T02 | MD-BKT-002.008.M05 | Negative | No RS, no SPY needed | RSI preset | SPY not in missing 1d | Pass |
| UT-BKT-002.060.M04.T01 | MD-BKT-002.007.M04 | Positive | Rename and note | old file without note column | column added; name and note saved | Pass |
| UT-BKT-002.060.M04.T02 | MD-BKT-002.007.M04 | Negative | Delete | 2 runs, delete 1; empty file | run and its rows gone; other kept; no error | Pass |
| UT-BKT-002.060.M05.T01 | MD-BKT-002.008.M05 | Positive | Saved reports list | 1 run with Step 3, 1 Step 1 row | only the first; trades, net, max DD | Pass |
| UT-BKT-002.060.M05.T02 | MD-BKT-002.008.M05 | Positive | Open run | saved run; unknown id | daily, results, report; no new run row; ValueError | Pass |
| UT-BKT-002.070.M13.T01 | MD-BKT-002.040.M13 | Positive | Exit and hold stats | 4 trades with MAE / MFE | averages, given back, median and longest hold | Pass |
| UT-BKT-002.070.M13.T02 | MD-BKT-002.040.M13 | Negative | No trades | empty trades | NaN, no error | Pass |
| UT-BKT-002.071.M13.T01 | MD-BKT-002.040.M13 | Positive | New groups | ranks 1, 2, 1, 3 | hold, score and rank groups | Pass |
| UT-BKT-002.071.M13.T02 | MD-BKT-002.040.M13 | Edge | Score quartiles | 8 scores | 4 ranges | Pass |
| UT-BKT-002.072.M13.T01 | MD-BKT-002.040.M13 | Positive | Robustness repeats | same trades twice | same Monte Carlo; halves add up; top 5 removed | Pass |
| UT-BKT-002.072.M13.T02 | MD-BKT-002.040.M13 | Negative | No trades | empty trades | NaN drawdown; zero P&L | Pass |
| UT-BKT-002.073.M13.T01 | MD-BKT-002.040.M13 | Positive | Heat map | 2 capitals × 2 per-trade % | 2 × 2 grid | Pass |
| UT-BKT-002.073.M13.T02 | MD-BKT-002.040.M13 | Negative | One capital | 1 capital × 2 per-trade % | empty | Pass |
| UT-BKT-002.081.M14.T01 | MD-BKT-002.080.M14 | Positive | Trade day | 09:00 ET and 09:52 ET runs | same day; next day | Pass |
| UT-BKT-002.080.M14.T01 | MD-BKT-002.080.M14 | Positive | Load lists | 3 files, weekend, not passed, outside list | passed in list ranked by score; newer wins | Pass |
| UT-BKT-002.080.M14.T02 | MD-BKT-002.080.M14 | Negative | Bad and old files | broken JSON; list 2 months early; no folder | left out with a warning; empty | Pass |
| UT-BKT-002.081.M05.T01 | MD-BKT-002.008.M05 | Positive | Service uses saved lists | 1 saved list in 5 sessions | data check 1 of 5; Step 1 frame from the list | Pass |
| UT-BKT-002.081.M05.T02 | MD-BKT-002.008.M05 | Negative | No saved list | none in period | plain error | Pass |
| UT-BKT-002.082.M10.T01 | MD-BKT-002.021.M10 | Positive | SWING Previous and Current parity | random-walk frames, every timeframe | series[i] equals live on frame[:i+1] | Pass |
| UT-BKT-002.082.M10.T02 | MD-BKT-002.021.M10 | Negative | Candles 0 raises; legacy 6 args gives Current | Candles 0; 6-arg SWING | `EvaluatorError`; same series as Current | Pass |
| UT-BKT-002.087.M10.T01 | MD-BKT-002.021.M10 | Positive | BOSS_ST State and Fresh parity | random-walk 3m, 15m, 30m frames | value at each 3m close equals live on the frames cut at that time | Pass |
| UT-BKT-002.087.M10.T02 | MD-BKT-002.021.M10 | Negative | Bad BOSS_ST args raise | HTF = LTF; Signal `Maybe` | `EvaluatorError` | Pass |
| UT-BKT-002.083.M15.T01 | MD-BKT-002.083.M15 | Positive | Export a saved run | saved run with 4 trades | one HTML page with setup, equity and per-trade charts, edge boxes, best and worst, all trade rows | Pass |
| UT-BKT-002.083.M15.T02 | MD-BKT-002.083.M15 | Negative | Unknown run id | "nope" | `ValueError`; no file written | Pass |
| UT-BKT-002.083.M15.T03 | MD-BKT-002.083.M15 | Edge | Escaping and empty run | name with `<b>`, no variants | name escaped; "This run has no results"; NaN shows — | Pass |
| UT-BKT-002.083.M15.T04 | MD-BKT-002.083.M15 | Positive | Trade groups | 4 trades, 2 strategies, exits strategy and end_time | hold, exit and strategy tables with counts and P&L | Pass |
| UT-BKT-002.083.M15.T05 | MD-BKT-002.083.M15 | Positive | Stays offline | any report | one inline script; no src, href, link or web address | Pass |
| UT-BKT-002.083.M15.T06 | MD-BKT-002.083.M15 | Edge | Open at end and hold days | end_of_test trade held 2 days | "Open at end" tag; hold "2 d" | Pass |
| UT-BKT-002.083.M15.T07 | MD-BKT-002.083.M15 | Edge | No trades, no benchmark | empty trades, NaN benchmark | "No trades"; no benchmark line or legend | Pass |
| UT-BKT-002.083.M15.T08 | MD-BKT-002.083.M15 | Edge | Fewer than 5 winners | 2 wins, 2 losses | best lists 2 winners, worst lists 2 losers | Pass |
| UT-BKT-002.083.M15.T09 | MD-BKT-002.083.M15 | Positive | Day-first dates | 4 trades in March 2025 | trade times DD-MM-YYYY HH:MM, best and worst DD-MM; no ISO date left (SRD-GUI-031.083) | Pass |
| UT-BKT-002.053.M15.T01 | MD-BKT-002.083.M15 | Positive | All trades capital columns | trades with and without avail | replaced by UT-BKT-002.089.M15.T01 | Replaced |
| UT-BKT-002.089.M15.T01 | MD-BKT-002.083.M15 | Positive | Entry and Exit rows | 4 trades, $1,000 start | 8 rows; Entry then Exit with time; Available $900 → $1,000; exit cells blank on Entry | Pass |
| UT-BKT-002.089.M15.T02 | MD-BKT-002.083.M15 | Edge | Exit and entry at same time | next entry at the first exit time | Exit row first; Available $900, $1,000, $900, $1,000 | Pass |
| UT-BKT-002.090.M15.T01 | MD-BKT-002.083.M15 | Positive | Idle capital shaded red | $1,000 start; $500 and $200 trades | $500 and $800 (exactly 80%) plain; $1,000 rows shaded | Pass |
| UT-BKT-002.019.M07.T01 | MD-BKT-002.010.M07 | Negative | Worker error is plain | screener raises an error that formats its argument | `RuntimeError("2025-03-03: Data for 'SPY' is missing")`; same text after pickling | Pass |
| UT-BKT-002.017.M05.T01 | MD-BKT-002.008.M05 | Positive | Service run recorded | fake store, preset loader | daily list returned; run row done | Pass |
| UT-BKT-002.017.M05.T02 | MD-BKT-002.008.M05 | Negative | Service cancel recorded | cancel at once | run row cancelled | Pass |

## FO-BKT-002 — Backtest Engine (Phase 2)

| UT ID | MD | Type | Description | Input | Expected | Status |
|---|---|---|---|---|---|---|
| UT-BKT-002.020.M09.T01 | MD-BKT-002.020.M09 | Positive | Parser is the live parser | `parse("RSI('Spot', 14, '3m') > 50")` | same AST as live `_Parser` | Pass |
| UT-BKT-002.020.M09.T02 | MD-BKT-002.020.M09 | Negative | Bad text raises | `"RSI(("` | `EvaluatorError` | Pass |
| UT-BKT-002.021.M10.T01 | MD-BKT-002.021.M10 | Positive | Parity for every function and timeframe | random-walk 3m, 15m, 1d, 1w frames | series[i] equals live value on frame[:i+1] for RSI, ADX, EMA, MACD, SUPERTREND, SWING, VWAP (1d) | Pass |
| UT-BKT-002.021.M10.T02 | MD-BKT-002.021.M10 | Negative | Too few bars | 5 bars, RSI 14 | NaN where live raises | Pass |
| UT-BKT-002.022.M10.T01 | MD-BKT-002.021.M10 | Positive | Daily and 15m alignment | 3m timeline of 2 days | 1d value on day 2 is day 1's; 15m value changes only at bucket closes | Pass |
| UT-BKT-002.022.M10.T02 | MD-BKT-002.021.M10 | Negative | No look-ahead | change day 2's 1d bar | day 2 3m results unchanged | Pass |
| UT-BKT-002.050.M10.T01 | MD-BKT-002.021.M10 | Positive | Price current and Last on 15m read closed bars | 3m bar inside a 15m bucket | current = last closed 15m bar; Last = the one before | Pass |
| UT-BKT-002.050.M10.T02 | MD-BKT-002.021.M10 | Negative | 15m current price never moves inside a forming bar | 3 days of 3m bars | values change only at 15m closes | Pass |
| UT-BKT-002.085.M10.T01 | MD-BKT-002.021.M10 | Positive | 30m changes only at its close | Price current close on 30m over 3 sessions | value moves only at :00 / :30 closes; series equals live for every function | Pass |
| UT-BKT-002.024.M10.T01 | MD-BKT-002.021.M10 | Positive | VWAP resets per session | 2 sessions of 3m bars | first bar of day 2 VWAP = its typical price | Pass |
| UT-BKT-002.025.M10.T01 | MD-BKT-002.021.M10 | Negative | NaN comparison is false | RSI 14 on first 10 bars `!= 0` | false on those bars | Pass |
| UT-BKT-002.026.M11.T01 | MD-BKT-002.026.M11 | Positive | Periods from runs of true bars | fired F T T F T | 2 periods with start, end, close at start | Pass |
| UT-BKT-002.026.M11.T02 | MD-BKT-002.026.M11 | Negative | Hours and days | bars closing 09:36, 10:00 and 15:30 ET on a Monday and a Saturday, hours 09:40–15:30 Mon–Fri | only the Monday 10:00 bar kept | Pass |
| UT-BKT-002.085.M11.T01 | MD-BKT-002.026.M11 | Positive | 30m frame loaded | store with 3m bars | `load_frames()` has a 30m frame with intraday warm-up | Pass |
| UT-BKT-002.086.M01.T01 | MD-BKT-002.001.M01 | Positive | No-screener plan | screener skip, no preset; old JSON | valid; skip kept in JSON; old plan reads False; empty screener still asks for a preset | Pass |
| UT-BKT-002.086.M05.T01 | MD-BKT-002.008.M05 | Positive | Every stock every session | 3 stocks, 5 sessions, preset loader that fails | 15 rows; each session A to Z, rank 1–3, score 0; preset never loaded | Pass |
| UT-BKT-002.086.M05.T02 | MD-BKT-002.008.M05 | Positive | Data check and facts | no-screener plan | fixed=True, 5 of 5 sessions, no errors; Screener fact "None · every stock every day" | Pass |
| UT-BKT-002.088.M05.T01 | MD-BKT-002.008.M05 | Positive | Run range from Backtest Data start | Settings start 2024-06-03; 3m Mar 3–7 and Mar 4–10; none for NVDA; then end 2025-03-07 | span 2024-06-03 – last 1d day, then – 2025-03-07; NVDA missing 3m | Pass |
| UT-BKT-002.088.M05.T02 | MD-BKT-002.008.M05 | Negative | No saved data | one unknown stock | span None | Pass |
| UT-BKT-002.027.M10.T01 | MD-BKT-002.021.M10 | Positive | PNL flagged | `PNL('Spot') > 1 OR RSI(…) > 0` | `uses_pnl` true; result equals the RSI part | Pass |
| UT-BKT-002.028.M11.T01 | MD-BKT-002.026.M11 | Positive | Cache reuse | run twice | second run computes nothing | Pass |
| UT-BKT-002.028.M11.T02 | MD-BKT-002.026.M11 | Negative | Stocks follow top N and include list | include mode with 1 stock, top N 1 | only that stock computed | Pass |
| UT-BKT-002.028.M11.T03 | MD-BKT-002.026.M11 | Positive | Process pool equals in-process | 2 workers | same frames | Pass |
| UT-BKT-002.029.M05.T01 | MD-BKT-002.008.M05 | Negative | Missing strategy name | plan names "X" | `ValueError` "Strategy X is not in the strategy list" | Pass |
| UT-BKT-002.029.M05.T02 | MD-BKT-002.008.M05 | Positive | Service run of Step 2 | fake store and one strategy | signal list returned; run row done | Pass |

## FO-BKT-002 — Backtest Engine (Phase 3)

| UT ID | MD | Type | Description | Input | Expected | Status |
|---|---|---|---|---|---|---|
| UT-BKT-002.030.M12.T01 | MD-BKT-002.030.M12 | Positive | Entry only from yesterday's list | entry window on day 2 for a stock picked on day 1 and one not picked | one trade, for the picked stock | Pass |
| UT-BKT-002.030.M12.T02 | MD-BKT-002.030.M12 | Positive | First signal vs highest score | 2 stocks, money for one; earlier window has the lower score | first_signal takes the earlier; highest_score takes the higher score | Pass |
| UT-BKT-002.030.M12.T03 | MD-BKT-002.030.M12 | Positive | Candle loading progress | 2 picked stocks | `loading` gets (1, 2) then (2, 2) | Pass |
| UT-BKT-002.031.M12.T01 | MD-BKT-002.030.M12 | Positive | Per-trade sizing | capital 10,000, alloc 50 %, per-trade 50 %, fill 100 | 25 shares | Pass |
| UT-BKT-002.031.M12.T02 | MD-BKT-002.030.M12 | Negative | Too expensive | per-trade $50, fill 100 | no trade; day log too_expensive | Pass |
| UT-BKT-002.032.M12.T01 | MD-BKT-002.030.M12 | Negative | Strategy limit | alloc 50 %, per-trade 100 %, 2 stocks signal | 1 trade; strategy_limit for the second | Pass |
| UT-BKT-002.032.M12.T02 | MD-BKT-002.030.M12 | Negative | Margin across 2 strategies | 2 strategies 60 % each, per-trade 100 % | second cut to the margin left | Pass |
| UT-BKT-002.053.M12.T01 | MD-BKT-002.030.M12 | Positive | Available capital saved per trade | capital 1000; S1 buys AAPL then S2 buys MSFT | AAPL avail 1000; MSFT avail 1000 minus AAPL cost | Pass |
| UT-BKT-002.033.M12.T01 | MD-BKT-002.030.M12 | Positive | Next-open fill with costs | signal at 10:00 close, slippage 10 bps, commission 1 | entry at 10:00 bar's next open × 1.001; 2 commissions in net P&L | Pass |
| UT-BKT-002.034.M12.T01 | MD-BKT-002.030.M12 | Negative | Already held and Rex per day | 2 entry windows same day, Rex 0; then next day | 1 trade day 1 (rex_limit logged); a new trade day 2 | Pass |
| UT-BKT-002.035.M12.T01 | MD-BKT-002.030.M12 | Negative | Stop and target in one bar | bar low under stop and high over target | exit reason stop at stop price | Pass |
| UT-BKT-002.035.M12.T02 | MD-BKT-002.030.M12 | Edge | Gap through stop | swing LONG, next day opens below stop | exit at that open | Pass |
| UT-BKT-002.036.M12.T01 | MD-BKT-002.030.M12 | Positive | SHORT levels and P&L | SHORT fill 100, stop 1 %, price falls to target 2 % | exit target at 98; P&L positive | Pass |
| UT-BKT-002.036.M12.T02 | MD-BKT-002.030.M12 | Negative | Trailing stop refused | strategy with trailing stop on | `StepRefused` plain message | Pass |
| UT-BKT-002.037.M12.T01 | MD-BKT-002.030.M12 | Positive | Intraday end time and swing overnight | Intraday end 15:30; Swing same signals | intraday exits at 15:30 open; swing still open next day | Pass |
| UT-BKT-002.037.M12.T02 | MD-BKT-002.030.M12 | Edge | Test-end close in last equity | swing trade open at test end, $1 orders, 10 bps | last equity = capital + trades' net P&L; nothing deployed (ISS-BKT-0001) | Pass |
| UT-BKT-002.038.M12.T01 | MD-BKT-002.030.M12 | Negative | Daily loss stop | 1 % stop, loss 2 % after first trade | later entries that day blocked; daily_loss_stop logged once | Pass |
| UT-BKT-002.092.M12.T01 | MD-BKT-002.030.M12 | Negative | No entry before Added date | AAPL added the next day, MSFT earlier | only MSFT traded; AAPL not_in_index_yet logged | Pass |
| UT-BKT-002.092.M12.T02 | MD-BKT-002.030.M12 | Edge | Added today or unknown | AAPL added that day, MSFT no date | both traded; no skip logged | Pass |
| UT-BKT-002.092.M05.T01 | MD-BKT-002.008.M05 | Positive | Added dates by universe mode | S&P 500, sector, names runs | dates for S&P 500 and sector; none for names; empty or bad dates left out | Pass |
| UT-BKT-002.093.M12.T01 | MD-BKT-002.030.M12 | Negative | Longs only in leading sectors | Tech leading; AAPL (Tech), XOM (Energy), ZZZ (no sector) | AAPL and ZZZ traded; XOM sector_not_leading | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.093.M12.T02 | MD-BKT-002.030.M12 | Negative | Shorts only in weak sectors | Energy weak; short strategy | XOM and ZZZ traded; AAPL sector_not_weak | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.093.M12.T03 | MD-BKT-002.030.M12 | Edge | Open trade kept | no ranking on entry day; Energy not leading next day | trade entered and held to end of test | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.093.M16.T01 | MD-BKT-002.093.M16 | Positive | Box uses previous closes | XLK halves on the day itself | Tech still Leading | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.093.M16.T02 | MD-BKT-002.093.M16 | Positive | Must beat RSP | only XLK above, XLE below RSP | on: longs Tech, shorts Energy; off: top 3 | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.093.M16.T03 | MD-BKT-002.093.M16 | Edge | Too little history | day 21 | no boxes | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.094.M01.T01 | MD-BKT-002.001.M01 | Positive | Plan setting | on plan, old plan, bad values | round trip equal; old plan off and no block; two errors | Retired (UT-BKT-002.102.M01.T01) |
| UT-BKT-002.095.M16.T01 | MD-BKT-002.093.M16 | Negative | Missing ETFs named | RSP and XLC missing | [RSP, XLC] | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.095.M05.T01 | MD-BKT-002.008.M05 | Negative | Estimate refuses without ETF data | filter on, no ETF files | error names RSP, XLK…; none with filter off | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.101.M16.T01 | MD-BKT-002.093.M16 | Positive | Boxes open sectors | XLK, XLU, XLF, XLE in the 4 boxes; default ticks | longs Tech + Utilities, shorts Energy + Financials | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.101.M16.T02 | MD-BKT-002.093.M16 | Negative | Side with no boxes | shorts none | no short sectors | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.101.M16.T03 | MD-BKT-002.093.M16 | Positive | Same box as Dashboard map | same closes through `rotation_trails` | 4 boxes match; all ticked opens 11 | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.102.M01.T01 | MD-BKT-002.001.M01 | Positive | Plan setting | boxes round trip; no box; unknown box | equal; 2 plain errors | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.103.M16.T01 | MD-BKT-002.093.M16 | Positive | Top sectors ranking | XLK +2, XLF +1, XLE −2, XLU −1 a day; Top 2, 1W | longs Tech + Financials; shorts Energy + Utilities | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.103.M16.T02 | MD-BKT-002.093.M16 | Positive | Must beat RSP | XLK +2, XLE −2; on and off; day 4 | on: Tech / Energy only; off: 3 longs; too little history: no gate | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.103.M01.T01 | MD-BKT-002.001.M01 | Positive | Top sectors in plan | round trip; old Top 3 3M plan; Top 0, 2Y | equal; loads as Top sectors 3, 3M; 2 plain errors | Retired (SRD-BKT-002.104, sector rules in the screener) |
| UT-BKT-002.104.M07.T01 | MD-BKT-002.010.M07 | Positive | Sector rule replay | XLK rising, XLF falling; rank ≤ 1 | only AAPL passes; needs_sectors true | Pass |
| UT-BKT-002.104.M07.T02 | MD-BKT-002.010.M07 | Negative | ETF data missing | empty store; sector preset; RSI preset | message names RSP, XLK…; none for RSI | Pass |
| UT-BKT-002.104.M05.T01 | MD-BKT-002.008.M05 | Negative | Estimate refuses | sector preset, no ETF data | "This screener uses sector rules…" error; plain preset none | Pass |
| UT-BKT-002.104.M01.T01 | MD-BKT-002.001.M01 | Positive | Old setting read only | old Top N and box plans | load and round trip; no validation errors | Pass |
| UT-BKT-002.039.M04.T01 | MD-BKT-002.007.M04 | Positive | Variant rows saved | one variant result | rows in variants, trades, day_log, money_daily | Pass |
| UT-BKT-002.051.M07.T01 | MD-BKT-002.010.M07 | Positive | Sessions use the previous close | 5 sessions from Mon 2025-03-03 | each session maps to the trading day before; first maps to Fri 02-28; no list from the last close | Pass |
| UT-BKT-002.051.M12.T01 | MD-BKT-002.030.M12 | Edge | First session trades its own list | list for session D1, days D1 and D2 | D1 has the stock; D2 has none | Pass |
| UT-BKT-002.040.M13.T01 | MD-BKT-002.040.M13 | Positive | Report from a saved run | variant saved in results.db | same stats as in-memory; label and benchmark filled | Pass |
| UT-BKT-002.040.M13.T02 | MD-BKT-002.040.M13 | Negative | Unknown run | run id not saved | ValueError | Pass |
| UT-BKT-002.041.M13.T01 | MD-BKT-002.040.M13 | Positive | Returns on known days | 4 days, equity 1010/990/1020/1000 | P&L 0, return 0, CAGR 0, invested 100%, March P&L 0 | Pass |
| UT-BKT-002.041.M13.T02 | MD-BKT-002.040.M13 | Edge | No trades | flat equity, no trades | P&L 0, invested 0, win rate NaN | Pass |
| UT-BKT-002.042.M13.T01 | MD-BKT-002.040.M13 | Positive | Risk on known days | same 4 days | max DD 990/1010−1, $ −20, longest 1 day, worst day/trade −20, Sharpe by formula | Pass |
| UT-BKT-002.042.M13.T02 | MD-BKT-002.040.M13 | Edge | Equity only rises | rising equity | no drawdown; Sortino and Calmar NaN | Pass |
| UT-BKT-002.043.M13.T01 | MD-BKT-002.040.M13 | Positive | Trade quality | P&L 10, −20, 30, −20 | win 50%, avg ±20, payoff 1, PF 1, streaks 1/1 | Pass |
| UT-BKT-002.043.M13.T02 | MD-BKT-002.040.M13 | Edge | Only winners | 4 trades of +5 | PF and payoff NaN, win streak 4 | Pass |
| UT-BKT-002.044.M13.T01 | MD-BKT-002.040.M13 | Positive | Breakdowns | 2 strategies, 2 sectors | best group first; unknown sector named; weekday and hour groups | Pass |
| UT-BKT-002.044.M13.T02 | MD-BKT-002.040.M13 | Negative | Unknown group | group 'colour' | ValueError | Pass |
| UT-BKT-002.045.M13.T01 | MD-BKT-002.040.M13 | Positive | Skip counts | 4 entered, 2 no_margin | counts per decision | Pass |
| UT-BKT-002.046.M13.T01 | MD-BKT-002.040.M13 | Positive | Equal-weight benchmark | 2 stocks, 2 days | 1050, 1050 | Pass |
| UT-BKT-002.046.M13.T02 | MD-BKT-002.040.M13 | Negative | Benchmark without stocks | no closes | all NaN | Pass |
| UT-BKT-002.096.M13.T01 | MD-BKT-002.040.M13 | Positive | Benchmark from Added date | A added on day 2; no dates | 1000, 1050; without dates 1050, 1102.5 | Pass |
| UT-BKT-002.097.M13.T01 | MD-BKT-002.040.M13 | Positive | Same stocks and Edge | benchmark 1100, 990, 1200; three equity ends | +20%, −10% drop; Edge −10%, −5%, +10% | Pass |
| UT-BKT-002.097.M13.T02 | MD-BKT-002.040.M13 | Negative | No benchmark | NaN line | three NaN stats | Pass |
| UT-BKT-002.098.M12.T01 | MD-BKT-002.030.M12 | Positive | A win grows the next trade | $4,000, 50%/50%, win $500 | 100 then 125 shares at $10 | Pass |
| UT-BKT-002.098.M12.T02 | MD-BKT-002.030.M12 | Negative | Off keeps the size | same win, growth off | 100 then 100 shares; pool $4,000 | Pass |
| UT-BKT-002.098.M12.T03 | MD-BKT-002.030.M12 | Edge | A loss shrinks, never below 0 | closed −$1,000; then −$5,000 | 50 shares; then no entry | Pass |
| UT-BKT-002.098.M12.T04 | MD-BKT-002.030.M12 | Negative | Only own P&L counts | other strategy +$2,000 | 100 shares | Pass |
| UT-BKT-002.098.M12.T05 | MD-BKT-002.030.M12 | Positive | Run switch or strategy tick | from_live off; grow_all; cfg tick | off, on, on | Pass |
| UT-BKT-002.099.M12.T01 | MD-BKT-002.030.M12 | Positive | Free cash adds closed P&L | $4,000, realized $500 | pool $4,500 | Pass |
| UT-BKT-002.100.M07.T01 | MD-BKT-002.100.M07 | Negative | SPY starts too late | RS preset, SPY from the start date | one refusal naming 03-03-2025 | Pass |
| UT-BKT-002.100.M07.T02 | MD-BKT-002.100.M07 | Positive | SPY starts earlier | RS preset, SPY from before the start; preset without RS | no refusal | Pass |
| UT-BKT-002.047.M13.T01 | MD-BKT-002.040.M13 | Positive | Compare rows | 2 reports | one row each with key stats | Pass |
