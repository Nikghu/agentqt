# Module Decomposition — Backtest Module (BKT)

**Document ID:** MD-BKT
**Version:** 1.4.0
**Traces To:** SRD-BKT v1.12.0 / DD-BKT v1.4.0
**Status:** Draft
**Last Updated:** 2026-11-02
**Project:** US Swing Trading System

> v1.12.0: MD-BKT-002.093.M16 boxes from `core.market_breadth.quadrant()`; MD-BKT-002.001.M01 `SectorFilterSpec.longs/shorts` (SRD-BKT-002.101–.102).
> v1.11.0: MD-BKT-001.021.M03/.M04, MD-BKT-002.100.M07 — no wrong floors; SPY start check (SRD-BKT-001.021, SRD-BKT-002.100, ISS-BKT-0006).
> v1.10.0: MD-BKT-001.020.M04/.M02 — IBKR first trade date (SRD-BKT-001.020, ISS-BKT-0005).
> v1.9.0: MD-BKT-001.005.M03 `plan()` starts daily-only symbols `DAILY_ONLY_LEAD` (100 days) early; app adds RSP and sector ETFs (SRD-BKT-001.018).
> v1.8.0: MD-BKT-001.017.M02/.M04 — floors from listed-late daily data only (SRD-BKT-001.017, ISS-BKT-0002).
> v1.7.0: `service.py` (MD-BKT-002.008.M05) `_data_check()`, `_common_span()`, `Estimate.data_span` (SRD-BKT-002.088).
> v1.6.0: `core/expr/series.py` (MD-BKT-002.021.M10) reads BOSS_ST from `core.market_structure` on the LTF frame (SRD-BKT-002.087).
> v1.5.0: no-screener mode — `spec.ScreenerSpec.skip` (MD-BKT-002.001.M01); `service.py` (MD-BKT-002.008.M05) `_fixed_lists()`, `_estimate_fixed()`, `Estimate.fixed`, Screener fact (SRD-BKT-002.086).
> v1.4.0: 30m timeframe — `store.py` (MD-BKT-001.001.M01) `_to_30m()`, `_build_from_3m()`; `steps/signals.py` (MD-BKT-002.026.M11) and `core/expr/series.py` (MD-BKT-002.021.M10) accept 30m (SRD-BKT-001.016, .002.085).
> v1.3.0: MD-BKT-002.083.M15 takes SRD-BKT-002.084 (trade analysis layout); MD-BKT-002.030.M12 `finish()` fix (ISS-BKT-0001).
> v1.2.0: MD-BKT-002.083.M15 added — HTML report of a saved run.
> v1.1.0: MD-BKT-002.* added — engine Phase 0 and 1 (spec, universe, cache, results, service, cli, steps/stocks, core bridge).
> v1.0.0: MD-BKT-001.* added — new package `us_swing/src/us_swing/backtest/`.

---

## FO-BKT-001 — Backtest Data Store and Downloader

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-BKT-001.001.M01 | SRD-BKT-001.001 | `us_swing/src/us_swing/backtest/store.py` | Parquet read, merge-save, 15m/1w build, coverage, stats and clear | `BacktestStore`, `save()`, `build_missing()`, `read()`, `coverage()`, `stats()`, `clear()`, `StoredTf` | `pandas`, `pyarrow` | No |
| MD-BKT-001.004.M02 | SRD-BKT-001.004 | `us_swing/src/us_swing/backtest/settings.py` | Settings and download state files | `BacktestDataSettings`, `DownloadState`, `load()`, `save()` | — | No |
| MD-BKT-001.005.M03 | SRD-BKT-001.005 | `us_swing/src/us_swing/backtest/planner.py` | Build the request list from settings and saved ranges | `Job`, `plan()` | `settings`, `store.Timeframe` | No |
| MD-BKT-001.006.M04 | SRD-BKT-001.006 | `us_swing/src/us_swing/backtest/downloader.py` | Run jobs against TWS with pacing, retry and stop | `BacktestDownloader`, `request_stop()`, `progress`, `completed` | `store`, `planner`, `broker.pacing`, `ib_insync` | Yes (`QThread` + asyncio) |
| MD-BKT-001.017.M04 | SRD-BKT-001.017 | `us_swing/src/us_swing/backtest/downloader.py` | Floor only from listed-late daily data | `_update_floor()` | `store` | No |
| MD-BKT-001.017.M02 | SRD-BKT-001.017 | `us_swing/src/us_swing/backtest/settings.py` | Floors saved under `listed`; old `floors` key not read | `DownloadState.load()`, `save()` | — | No |
| MD-BKT-001.020.M04 | SRD-BKT-001.020 | `us_swing/src/us_swing/backtest/downloader.py` | Ask and save the first trade date; skip jobs before it | `_first_trade()`, `_below_floor()`, `run_jobs()` | `ib_insync` | No |
| MD-BKT-001.020.M02 | SRD-BKT-001.020 | `us_swing/src/us_swing/backtest/settings.py` | First trade dates saved under `first_trade` | `DownloadState.load()`, `save()` | — | No |
| MD-BKT-001.021.M04 | SRD-BKT-001.021 | `us_swing/src/us_swing/backtest/downloader.py` | No floor when the first trade date is on or before the job start | `_update_floor()` | — | No |
| MD-BKT-001.021.M03 | SRD-BKT-001.021 | `us_swing/src/us_swing/backtest/planner.py` | Daily-only symbols ignore saved floors | `plan()` | — | No |
| MD-BKT-002.100.M07 | SRD-BKT-002.100 | `us_swing/src/us_swing/backtest/steps/stocks.py` | Refuse the RS rule when SPY starts on or after the start date | `benchmark_start()`, `refusals()` | — | No |
| MD-BKT-001.009.M05 | SRD-BKT-001.009 | `us_swing/src/us_swing/backtest/schedule.py` | Decide when auto delta is due | `delta_due()` | `settings` | No |

## FO-BKT-002 — Backtest Engine (Phase 0 and 1)

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-BKT-002.001.M01 | SRD-BKT-002.001, .094, .102 | `us_swing/src/us_swing/backtest/spec.py` | Run plan, JSON, validation and variants | `RunPlan`, `Period`, `UniverseSpec`, `ScreenerSpec`, `StrategySpec`, `AccountSpec`, `CostSpec`, `Variant`, `validate()`, `variants()` | — | No |
| MD-BKT-002.004.M02 | SRD-BKT-002.004 | `us_swing/src/us_swing/backtest/universe.py` | Resolve the stock list | `resolve()` | `spec` | No |
| MD-BKT-002.005.M03 | SRD-BKT-002.005 | `us_swing/src/us_swing/backtest/cache.py` | Keyed step cache with atomic writes and cleanup | `StepCache`, `make_key()`, `read()`, `write()`, `names()`, `cleanup()` | `pandas`, `pyarrow` | No |
| MD-BKT-002.007.M04 | SRD-BKT-002.007 | `us_swing/src/us_swing/backtest/results.py` | Run rows in `results.db` | `ResultsStore`, `start_run()`, `finish_run()`, `list_runs()`, `get_run()` | `sqlite3` | No |
| MD-BKT-002.008.M05 | SRD-BKT-002.008, .096 | `us_swing/src/us_swing/backtest/service.py` | Estimate and Step 1 run for GUI and CLI | `BacktestService`, `Estimate`, `DailyList`, `estimate()`, `run_stocks()` | `store`, `cache`, `results`, `universe`, `steps.stocks` | No (called from a worker thread) |
| MD-BKT-002.009.M06 | SRD-BKT-002.009 | `us_swing/src/us_swing/backtest/cli.py` | Command line `estimate` and `run` | `main()` | `service`, `core.backtest_bridge` | No |
| MD-BKT-002.010.M07 | SRD-BKT-002.010 | `us_swing/src/us_swing/backtest/steps/stocks.py` | Step 1 screener replay, day cache, daily list | `trading_days()`, `rules_key()`, `run_stocks()`, `daily_list()`, `top_n()`, `StepCancelled`, `StepRefused` | `cache`, `store`, `core.backtest_bridge` | Process pool |
| MD-BKT-002.011.M08 | SRD-BKT-002.011 | `us_swing/src/us_swing/core/backtest_bridge.py` | Bridge to screener presets and the universe | `load_universe()`, `list_presets()`, `PresetInfo`, `load_preset_dict()`, `screen_day()` | `screener`, `universe` | No |

Cross-tool note: `screener/executor.py` gets a public `PresetExecutor.screen()` (pre-filter + Stage 2 + combine) that `run_preset()` now calls; live screener results are unchanged.

## FO-BKT-002 — Backtest Engine (Phase 2)

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-BKT-002.020.M09 | SRD-BKT-002.020 | `us_swing/src/us_swing/core/expr/__init__.py` | Re-export of the live condition parser | `parse()`, `ConditionEvaluator`, `EvaluatorError` | `execution.strategy_engine._evaluator` | No |
| MD-BKT-002.021.M10 | SRD-BKT-002.021, .082, .087 | `us_swing/src/us_swing/core/expr/series.py` | Series evaluator on the 3m timeline | `function_series()`, `evaluate()`, `Evaluation` | `core.expr`, `talib` | No |
| MD-BKT-002.026.M11 | SRD-BKT-002.026 | `us_swing/src/us_swing/backtest/steps/signals.py` | Step 2 periods per strategy and stock, cache, pool | `load_frames()`, `schedule_mask()`, `periods()`, `signal_key()`, `stocks_for()`, `run_signals()` | `core.expr.series`, `cache`, `store` | Process pool |

| MD-BKT-002.080.M14 | SRD-BKT-002.080 | `us_swing/src/us_swing/backtest/steps/recorded.py` | Step 1 from the screener lists the app saved | `load_lists()`, `saved_days()`, `trade_day()` | `pandas`, `json` | No |
| MD-BKT-002.083.M15 | SRD-BKT-002.083, .084, .089, .090 | `us_swing/src/us_swing/backtest/html_report.py` | One offline HTML page of a saved run in the trade analysis layout; called by `BacktestService.export_html()` with `run_facts()` | `render()`, `equity_svg()`, `trade_bars_svg()`, `fmt()` | `steps.report`, `pandas`, `html` | No |

Also changed (SRD-BKT-002.080–.081, Phase 5): `spec.ScreenerSpec.recorded`; `service.py` `Estimate.recorded`, `_estimate_recorded()`, `saved_days()`, `_saved_lists()`, `screener_results` argument.

Also changed (SRD-BKT-002.070–.073, Phase 4b): `steps/report.py` (MD-BKT-002.040.M13) adds `exit_hold_stats()`, `robustness_stats()` (Monte Carlo 1,000 runs, seed 7), `heat_map()`, groups `hold` / `score_bucket` / `rank`, and `Report.per_trade_pct` (set by `service.build_reports()`).

Also changed (SRD-BKT-002.060): `results.py` adds `note` column (added to old files), `list_reports()`, `rename_run()`, `set_note()`, `delete_run()`; `service.py` adds `SavedReport`, `OpenedRun`, `saved_reports()`, `open_run()` (Steps 1–2 with `record=False`), `rename_run()`, `set_note()`, `delete_run()`.

Also changed (SRD-BKT-001.015, .002.052): `planner.plan()` takes `daily_only` (SPY gets 1d jobs only); `service.estimate()` lists SPY as missing 1d for an RS screener; `service.bars()` reads bars for the Inspector chart.

Also changed: `core/backtest_bridge.py` (MD-BKT-002.011.M08) adds `load_strategies()`; `backtest/service.py` (MD-BKT-002.008.M05) adds `run_signals()`; `backtest/cli.py` (MD-BKT-002.009.M06) runs Step 2.

## FO-BKT-002 — Backtest Engine (Phase 3)

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-BKT-002.030.M12 | SRD-BKT-002.030, .092, .093, .098, .099 | `us_swing/src/us_swing/backtest/steps/portfolio.py` | Step 3 day loop, money rules, exits, logs | `run_portfolio()`, `refusals()`, `StrategyRules`, `VariantResult` | `store`, `spec` | No |
| MD-BKT-002.093.M16 | SRD-BKT-002.093, .095, .101 | `us_swing/src/us_swing/backtest/steps/sectors.py` | Leading sectors: open sectors per session for longs and shorts, missing ETF check | `sector_gates()`, `missing_symbols()`, `SectorGate` | `spec.py`, `core/stock_context` | No | Implemented |

Also changed: `backtest/results.py` (MD-BKT-002.007.M04) adds `save_variant()` and the four tables; `backtest/service.py` (MD-BKT-002.008.M05) adds `run_portfolio()`; `backtest/cli.py` (MD-BKT-002.009.M06) prints each variant's trades and net P&L.

## FO-BKT-002 — Backtest Engine (Phase 4a)

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-BKT-002.040.M13 | SRD-BKT-002.040, .096, .097 | `us_swing/src/us_swing/backtest/steps/report.py` | Step 4 stats, breakdowns, benchmark, compare | `build_report()`, `breakdown()`, `compare()`, `equal_weight_benchmark()`, `Report` | `pandas`, `numpy` | No |

Also changed: `backtest/results.py` (MD-BKT-002.007.M04) adds `list_variants()`; `backtest/service.py` (MD-BKT-002.008.M05) adds `build_reports()`, `report_for_run()` and `variant_label()`.
