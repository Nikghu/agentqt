# Module Decomposition — GUI Module (GUI)

**Document ID:** MD-GUI
**Version:** 1.67.8
**Traces To:** SRD-GUI v2.16.0 / DD-GUI v1.7.0
**Status:** Draft
**Last Updated:** 2026-11-23
**Project:** US Swing Trading System

> v1.69.1: MD-GUI-031.002.M02 sector box grid (SRD-GUI-031.098); MD-GUI-031.055.M09 `box_names()` and MD-GUI-031.040.M04 chip names (SRD-GUI-031.099).
> v1.69.0: MD-GUI-048.001.M01, MD-GUI-048.002.M02–.M03 added — Dashboard Market page.
> v1.68.0: MD-GUI-026.005.M03 `key_levels()` finds major levels (SRD-GUI-026.014).
> v1.67.9: MD-GUI-030.014.M02 added — first trade date in Universe status and plan (ISS-BKT-0005).
> v1.67.8: MD-GUI-046.003.M02 Check reads Backtest Data for S&P 500 stocks.
> v1.67.7: MD-GUI-046.007.M03 functions lose the user part (user decision 2026-11-23: one shared folder, no user part).
> v1.67.6: MD-GUI-046.007.M03 adds `import_start_folder`.
> v1.67.5: MD-GUI-046.007.M03 adds `gui/guide_html.py`; Help opens the web page.
> v1.67.4: MD-GUI-046.007.M03 adds guides, extensions and ensure_project_files; MD-GUI-046.013.M04 added (Python setup).
> v1.67.3: MD-GUI-046.007.M03 writes CLAUDE.md and lists projects; MD-GUI-046.003.M02 `ProjectDialog`.
> v1.67.2: MD-GUI-046.003.M02 adds `CheckDialog`; MD-GUI-046.007.M03 adds tasks.json and .env.
> v1.67.1: MD-GUI-046.003.M02 uses AppService.stop_strategies() and .indicator_probe().
> v1.67.0: MD-GUI-046.001.M01, .003.M02, .007.M03 added — Custom Indicators screen (SRD-GUI-046.001–.007).
> v1.66.0: MD-GUI-019.012.M01 position trade actions + MD-GUI-019.013.M02 Dashboard routing (SRD-GUI-019.012–.017).
> v1.65.0: MD-GUI-045.007.M03 Inspector Shares row and Edit shares box; MD-GUI-045.001.M01/.M02 pass a fixed share count (SRD-GUI-045.007–.008).
> v1.64.0: MD-GUI-045.001.M01 chart plan strategy builder; AppService chart plan methods (SRD-GUI-045.001–.005).
> v1.63.0: MD-GUI-022.001.M01 — Stock data / Top picks only tick groups with 5 new ticks; company tags, Fundamentals line, Analyst changes list, Bull vs bear box (SRD-GUI-022.020–.021).
> v1.62.0: MD-GUI-022.001.M01 — News tone / Web research ticks; news chip, News list, Web research box (SRD-GUI-022.018–.019).
> v1.61.0: MD-GUI-022.001.M01 — context tick boxes in Edit Preset; `ResultRow.context` / `flags`, context chips, Red flags section, ⚑ count (SRD-GUI-022.016–.017).
> v1.60.0: MD-GUI-022.001.M01 — editable Model dropdown `_ai_model_combo`, `_ai_model_choices()`, `_fill_ai_models()` (SRD-GUI-022.015).
> v1.59.0: MD-GUI-022.001.M01 — `_PresetBuilderDialog` AI Provider combo, Query row, provider-aware Validate worker (SRD-GUI-022.014).
> v1.58.0: MD-GUI-022.001.M01 — `RuleCheck.tip`, `_DETAIL_NAMES` (RallyVol / DropVol / UD shown names), `ResultRow.rule_count` and `rules_text`; heading "DETAILS" when no pass/fail rules (SRD-GUI-022.013).
> v1.57.0: MD-GUI-004.001.M01 extended — `notify_screener_results_updated(send_message)`; manual run sends no message (SRD-GUI-004.014, ISS-GUI-0021).
> v1.55.1: MD-GUI-018.012.M05 note: no screen uses the sub-menu yet.
> v1.55.0: AI Desk and Market Floor removed (user, 2026-11-17; docs/audit/DESK_REMOVAL_2026-11-17.md): FO-GUI-034 to FO-GUI-041 modules and MD-GUI-019.011.M04 removed.
> v1.39.0: M01 (Tools) and M15 (settings) changed (AI Desk v3 M7b, 2026-11-15).
> v1.38.0: M32 (feed), M31 (feed cards), M21 (hiring) and M15 (settings) changed (AI Desk v3 M7a, 2026-11-15).
> v1.37.0: MD-GUI-041.001.M01 added — AI Desk Tools; M08 (workspace), M26 (chat) and M15 (settings) changed (AI Desk v3 M6, 2026-11-14).
> v1.36.0: MD-GUI-034.078.M40 and MD-GUI-035.018.M06 added; M15 (settings) and MD-GUI-035.001.M01 (team) changed (AI Desk v3 M5, 2026-11-13).
> v1.35.0: M26, M15 changed (AI Desk v3 M4, 2026-11-13).
> v1.34.0: M01, M15 changed (AI Desk v3 M3, 2026-11-13).
> v1.33.0: M15, M05, M01 changed (AI Desk v3 M2, 2026-11-13).
> v1.32.0: MD-GUI-035.016.M05 added; M15, M02, M03, M01 changed (AI Desk v3 M1, 2026-11-13).
> v1.31.0: MD-GUI-040.001.M01 added — AI Desk strategy cards; M08 changed (2026-11-12).
> v1.30.1: M01 and M02 gain the books list (SRD-GUI-039.008).
> v1.30.0: MD-GUI-039.006.M02 added; M01 gains Add book (2026-11-12).
> v1.29.0: MD-GUI-039.001.M01 added — AI Desk Research (step E).
> v1.28.0: MD-GUI-038.001.M01 added — app feeds for the desk (step D).
> v1.27.0: MD-GUI-037.001.M01 added — AI Desk Memory (step C).
> v1.26.0: Autonomous desk step A (2026-11-11): M02 (desk_control) start/stop with the app, M34 next morning run, 029.004.M02 start tasks before open; also changed `main_window.py`, `core/desk_team.py`, `ai_desk.py`, `ai_desk_team.py`, `ai_desk_sections3.py`, `ai_desk_pages.py`, `ai_desk_results.py`, `ai_desk_team_pane.py` (labels, SRD-GUI-034.069).
> v1.25.0: MD-GUI-036.001.M01 added (AI Desk Team setup).
> v1.24.1: MD-GUI-018.012.M05 no longer used by AI Desk (SRD-GUI-034.067).
> v1.24.0: MD-GUI-034.065.M39 added (AI Desk console look, design phase 4).
> v1.23.0: MD-GUI-034.042.M37 and .043.M38 added (MKT P10 ask the desk for new data).
> v1.22.0: MD-GUI-034.059.M33, .060.M34, .061.M35, .062.M36 added (AI Desk design phase 3).
> v1.21.0: MD-GUI-034.053.M31 and .054.M32 added (AI feed cards).
> v1.20.0: MD-GUI-034.045.M28, .047.M27, .047.M29, .052.M30 added (Floor design phase 1).
> v1.19.0: MD-GUI-034.039.M26 added (MKT P9).
> v1.18.0: MD-GUI-034.037.M25 added (MKT P8).
> v1.17.0: MD-GUI-034.034.M24 added (MKT P7).
> v1.16.0: MD-GUI-034.027.M21, .032.M22 and .033.M23 added (DSK P6).
> v1.15.0: MD-GUI-034.022.M19 and .024.M20 added (MKT P5d).
> v1.14.0: MD-GUI-034.018.M17 and .021.M18 added (MKT P5c).
> v1.13.0: MD-GUI-034.015.M14–.017.M16 added (P5a).
> v1.12.0: MD-GUI-034.014.M13 added (MKT P4).
> v1.11.0: MD-GUI-034.013.M12 added (MKT P3).
> v1.10.0: MD-GUI-034.012.M11 added (MKT P2).
> v1.9.0: MD-GUI-034.011.M10 added (MKT P1).
> v1.8.0: MD-GUI-034.* Market Floor and AI Desk frames added 2026-11-05.
> v1.54.0: MD-GUI-000.009.M01 `popups.py` and M02 call sites added (SRD-GUI-000.009).
> v1.53.0: MD-GUI-022.001.M01 adds `plan_start_index()`, `plan_outcome()`; `ListDetailView.load()` takes the run time; `CandleChartPanel.set_plan()` takes an optional start time (SRD-GUI-022.011).
> v1.52.0: MD-GUI-032.001.M01–.003.M03 added — Strategies grouped and table views (SRD-GUI-032).
> v1.51.0: MD-GUI-031.002.M02 `set_data_range()`, `_on_date()`; MD-GUI-031.003.M03 passes `Estimate.data_span` after each data check (SRD-GUI-031.087).
> v1.50.0: MD-GUI-031.002.M02 `set_account_defaults(capital)` — loss stop starts at 10 %, commission at $0 (SRD-GUI-031.086).
> v1.49.0: MD-GUI-013.001.M01 adds BOSS_ST to the indicator catalogue and checks HTF above LTF (SRD-GUI-013.024).
> v1.48.0: MD-GUI-031.003.M03 — builder Source gets No screener (`_on_source()`), data check warns above 50 stocks; Saved runs details show "All (no screener)" (SRD-GUI-031.085).
> v1.47.0: MD-GUI-013.001.M01 uses one `TIMEFRAMES` list with 30m (SRD-GUI-013.023); MD-GUI-031.003.M03 Inspector offers 30m (SRD-GUI-031.084).
> v1.46.0: MD-GUI-031.083.M14 added — shared DD-MM-YYYY date text (SRD-GUI-031.083).
> v1.45.0: MD-GUI-031.055.M09 adds the Download HTML button and worker (SRD-GUI-031.082).
> v1.44.0: MD-GUI-031.080.M13 added — Backtest report chart with left $ axis, month ticks, markers and hover line (SRD-GUI-031.080–.081).
> v1.43.0: MD-GUI-031.062.M12 added — Backtest breakdown chips, ordered rows, bars and Trade list filter (SRD-GUI-031.062–.066).
> v1.42.0: MD-GUI-031.075.M11 added — Backtest header stepper and field grid (SRD-GUI-031.075).
> v1.41.0: MD-GUI-031.071.M10 added — Backtest setup window; builder (M02) now gives five card pages, `summaries()` and `load_plan()` (SRD-GUI-031.070–.074).
> v1.40.0: Phase 5 — `backtest_builder.py` (M02) saved-lists tick, `set_saved_days()`, `quick_test()`; `backtest_workspace.py` (M03) `quick_test()` and saved-list data check; `screener_panel.py` Quick test button and `main_window.py` wiring (SRD-GUI-031.060–.061).
> v1.39.0: MD-GUI-031.040.M04 adds `RiskFacts`, new Group by names, the heat map table and the `hours` format (SRD-GUI-031.046–.048).
> v1.38.0: MD-GUI-031.055.M09 added — Backtest saved reports.
> v1.37.0: MD-GUI-031.053.M07 and MD-GUI-031.054.M08 added — Trade list, screener and margin use.
> v1.36.0: MD-GUI-031.050.M05 and MD-GUI-031.052.M06 added — Backtest dock panels and trade chart.
> v1.35.0: MD-GUI-031.* added — Backtest workspace (new `backtest_builder.py`, `backtest_workspace.py`).
> v1.34.0: MD-GUI-030.* added — Backtest data section (new `backtest_data_panel.py`).
> v1.33.0: MD-GUI-019.009.M03 added (SRD-GUI-019.009) — `main_window.py` shrinks the sidebar on the right panel click.
> v1.32.0: MD-GUI-000.008.M01–M03 added (SRD-GUI-000.008) — theme id cached, hidden source list, tick refresh batching.
> v1.31.0: MD-GUI-000.007.M01 (quiet_platform.py) added (SRD-GUI-000.007).
> v1.30.0: MD-GUI-026.002.M02 adds `pick_default()`, `user_chose`, drops the remembered tab; MD-GUI-026.001.M01 auto-opens on show (SRD-GUI-026.013).
> v1.29.0: MD-GUI-025.019.M05 extended for the Market Watch tile list; AppService and `_WatchlistTab` extended (SRD-GUI-025.020).
> v1.28.0: MD-GUI-025.019.M05 (watchlist_store.py) added; AppService extended (SRD-GUI-025.019).
> v1.27.0: MD-GUI-029.* added — Scheduler task table (new `scheduler_table.py`).
> v1.26.0: MD-GUI-028.001.M01 added — Candle data panel redesign.
> v1.25.0: MD-GUI-027.* added — Settings dialog (new `settings_dialog.py`; sidebar, main window, settings panel, icon strip and Execution header changes).
> v1.24.0: MD-GUI-026.001.M01–.012.M04 added — Charts workspace Focus + Inspector; MD-GUI-020.001.M01 superseded.
> v1.23.0: MD-GUI-025.016.M04 (position_table_model.py Side column and unset stop/target) added.
> v1.22.0: MD-GUI-025.013.M03 (performance_band.py) added.
> v1.21.0: MD-GUI-025.003.M01 (dashboard_tiles.py) added; MD-GUI-002.001.M01 hosts the tiled layout.
> v1.20.0: MD-GUI-023.001.M01 (cards.py) added — card layout.
> v1.19.0: MD-GUI-022.001.M01 adds `RunStepper`, `SideDrawer` and the header text helpers (SRD-GUI-022.008–.012).
> v1.18.0: MD-GUI-022.001.M01 (screener_views.py) added; MD-GUI-003.001.M01 hosts the views.
> v1.17.0: MD-GUI-018.008.M04 (sidebar.py Connections panel) added; MD-GUI-018.005.M03 drops the title bar feed toggle.
> v1.16.0: MD-GUI-021.001.M01 (settings_panel.py section list) added.
> v1.15.0: MD-GUI-020.001.M01 (chart_workspace.py) added.
> v1.14.0: MD-GUI-019.001.M01 (side_panels.py) added; MD-GUI-019.006.M02 (dashboard exit drawer) and MD-GUI-019.002.M03 (main_window panels) extend existing files.
> v1.13.0: MD-GUI-018.001.M01 (sidebar.py), MD-GUI-018.006.M02 (reveal.py) added; MD-GUI-018.005.M03 covers main_window.py shell changes.
> v1.12.0: MD-GUI-017.001.M02 (theme.py Carbon extension) and MD-GUI-017.003.M01 (icons.py) added for the Carbon theme (SRD-GUI-017.001, .002, .005).
> v1.11.0: MD-GUI-004.001.M03 (intraday_cleanup.py) added; MD-GUI-004.001.M01 extended for startup cleanup (SRD-GUI-004.013).
> v1.10.0: MD-GUI-004.001.M02 (manual_picks_store.py) added; MD-GUI-004.001.M01 extended for manual picks (SRD-GUI-004.010–.012).
> v1.9.0: MD-GUI-004.001.M01 extended — Execution feed skips unassigned or missing presets (SRD-GUI-004.009, ISS-GUI-0004).
> MD-GUI-006.001.M01 extended — `_oldest_last_candle_date()` in `app_service.py` drives candle status and Update now; fix-mode download keeps the checkpoint (SRD-GUI-006.020–.021, ISS-GUI-0014).
> v1.8.0: MD-GUI-006.001.M01 extended — weekly candles built from daily in `app_service.py` (SRD-GUI-006.019, ISS-GUI-0003).
> v1.7.0: Cross-module rows added for SRD-GUI-013.016–.019 and SRD-GUI-014.016–.018 — Short Trade Direction (FO-EXE-018) GUI surfaces.

> v1.6.0: MD-GUI-004.001.M01 extended — live tick worker watchdog in AppService (SRD-GUI-012.008–009).

> v1.5.0: Cross-module rows added for SRD-GUI-014.014 (AppService event_stream + ActiveCyclesPanel wired into _ExecutionPanel as "Active Trades" tab).
> v1.4.0: Cross-module rows added for SRD-GUI-013.015 (Reset Strategy action) and SRD-GUI-014.013 (Rex column).
> v1.3.0: MD-GUI-013.* (Strategy Builder Dialog, 1 module) and MD-GUI-014.* (Active Cycles Panel, 3 modules) added.

---

## GUI Modules

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP | Status |
|---|---|---|---|---|---|---|---|
| MD-GUI-001.001.M01 | SRD-GUI-001.001–004 | `src/us_swing/gui/main_window.py` | `MainWindow(QMainWindow)` — application shell, tab layout, status bar, geometry persistence, connection/circuit-breaker state | `set_active_user(user_id)`, `update_connection_status(connected)`, `on_circuit_breaker(active)` | All panel modules, `user/manager.py`, `config/settings.py`, PyQt6 | No | Implemented |
| MD-GUI-002.001.M01 | SRD-GUI-002.001–005 | `src/us_swing/gui/dashboard_panel.py` | `DashboardPanel(QWidget)` — position table, P&L summary, capital utilisation bar, trade history | `refresh()` | `execution/position_tracker.py`, `execution/circuit_breaker.py`, `db/manager.py`, PyQt6 | No | Implemented |
| MD-GUI-002.001.M02 | SRD-GUI-002.001–002 | `src/us_swing/gui/position_table_model.py` | `PositionTableModel(QAbstractTableModel)` — data model for position table with colour-coded P&L and state | `refresh()`, `data()`, `rowCount()`, `columnCount()` | `execution/position_tracker.py`, PyQt6 | No | Implemented |
| MD-GUI-003.001.M01 | SRD-GUI-003.001–005 | `src/us_swing/gui/screener_panel.py` | `ScreenerPanel(QWidget)` — filter toggles, parameter controls, run button, results table, add-to-watchlist | — (event-driven) | `screener/engine.py`, `screener/config.py`, `user/manager.py`, PyQt6 | No | Approved |
| MD-GUI-004.001.M01 | SRD-GUI-004.001–006 | `src/us_swing/gui/execution_panel.py` | `ExecutionPanel(QWidget)` — entry rows with override qty, execute button, paper/live toggle, exit controls, circuit breaker banner | — (event-driven) | `execution/execution_router.py`, `execution/risk_manager.py`, `execution/position_tracker.py`, `user/manager.py`, PyQt6 | No | Implemented |
| MD-GUI-005.001.M01 | SRD-GUI-005.001–004 | `src/us_swing/gui/position_monitor_panel.py` | `PositionMonitorPanel(QWidget)` — carry-over positions, state colour coding, capital indicator, can-enter badge | `refresh()` | `execution/position_tracker.py`, `execution/risk_manager.py`, PyQt6 | No | Implemented |
| MD-GUI-006.001.M01 | SRD-GUI-006.001–005 | `src/us_swing/gui/settings_panel.py` | `SettingsPanel(QWidget)` — sub-tabs for Users, Risk, Strategies, Screeners, System config | — (event-driven) | `user/manager.py`, `config/settings.py`, `db/manager.py`, PyQt6 | No | Implemented |
| MD-GUI-007.001.M01 | SRD-GUI-007.001–004 | `src/us_swing/gui/log_viewer_panel.py` | `LogViewerPanel(QWidget)` — streaming log display, level/module/symbol filters, error highlighting, buffer management | — (event-driven) | `logging`, `queue`, PyQt6 | No | Implemented |
| MD-GUI-007.001.M02 | SRD-GUI-007.001 | `src/us_swing/gui/log_bridge.py` | `LogSignalEmitter(QObject)` — QueueHandler → Qt signal bridge for thread-safe log streaming | `new_log_entry` signal | `logging`, `queue`, PyQt6 | No | Implemented |
| MD-GUI-011.001.M01 | SRD-GUI-011.001–004 | `src/us_swing/gui/chart_panel.py` | `CandleChartPanel(QWidget)` — "📈 Chart" nav tab; symbol/timeframe/bars toolbar; TradingView Lightweight Charts v5 candlestick + volume histogram via `QWebEngineView`; offline JS bundle with CDN fallback | `showEvent()` (auto-refresh) | `AppService`, `PyQt6.QtWebEngineWidgets`, `theme.C`, `json`, `pathlib` | No | Implemented |

---

## Cross-FO Modifications for FO-GUI-012

FO-GUI-012 modifies existing modules rather than creating new files. The new `LiveTickWorker` module is defined in the EXE tool (MD-EXE-008.001.M01). The table below documents which GUI modules change and what SRDs drive each change.

| Module ID | File | Change Required | SRD |
|---|---|---|---|
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | Add `LiveTickWorker` lifecycle (`_on_connect_ok`, `disconnect_feed`); add `_sync_tick_subscriptions()`; add `_on_mktwatch_tick`, `_on_watchlist_tick`, `_on_position_tick`, `_on_tick_sub_failed` slots; add `_YAHOO_TO_IBKR` constant and `_make_stk_contract()` helper; add `_watch_prev_close` and `_sp500_cache` attributes; add one-shot `_fetch_mw_prev_close_once()`; remove `_MarketWatchWorker`, `_watch_timer`, `_refresh_market_watch()`, `_on_watch_data()`, `_mw_worker`; remove `_wl_timer` repeating-poll path (keep one-shot load). | SRD-GUI-012.001–007 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | Add the tick watchdog: `_tick_watchdog` QTimer plus `_start_tick_worker()`, `_on_tick_worker_finished()`, `_check_tick_health()`, `_warn_if_ticks_stale()`; stamp `_last_tick_at` in `_record_market_price`; stop the watchdog in `disconnect_feed`; emit tick failures to the GUI log panel from `_on_tick_sub_failed`. `live_tick_worker.py` is unchanged. | SRD-GUI-012.008–009 |
| MD-GUI-006.001.M01 | `src/us_swing/gui/settings_panel.py` | Add "Tick Data Client ID" `QSpinBox` row to System tab, bound to `SystemConfig.ibkr_tick_client_id`. Follows same pattern as existing clientId spinboxes. | SRD-GUI-012.001 |
| — | `src/us_swing/gui/system_store.py` | Add `ibkr_tick_client_id: int = 14` field to `SystemConfig` dataclass. No migration needed — default value handles missing key on first load. | SRD-GUI-012.001 |
| MD-GUI-006.001.M01 | `src/us_swing/gui/app_service.py` | Add `_rebuild_weekly_from_daily(conn, symbol)`; `_download_all` and `_download_benchmark` stop requesting IBKR `1 week` bars and rebuild `price_1w` per symbol after its daily bars are saved. | SRD-GUI-006.019 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | `get_latest_screener_results()` skips result folders whose preset is not found or has an empty `assigned_to`. | SRD-GUI-004.009 |
| MD-GUI-004.001.M02 | `src/us_swing/gui/manual_picks_store.py` (new) | `load_manual_picks(user_id)`, `save_manual_picks(user_id, symbols)` — per-user JSON, atomic write. | SRD-GUI-004.010 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | `add_manual_pick()`, `remove_manual_pick()`, `_manual_pick_entries()`, `_refresh_after_pick_change()`; picks lead `get_latest_screener_results()`; ledger records picks apart; empty list updates `_filtered_symbols`; `ScreenerApprovedEvent` skipped for pick changes. | SRD-GUI-004.010, .012 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/execution_panel.py` | Pick box + "+ Add" in `_FilteredStocksPane`; `_PinnedPicksProxy`; pick rows in `_FilteredStocksModel`; ✕ click removes. | SRD-GUI-004.011 |
| MD-GUI-004.001.M03 | `src/us_swing/gui/intraday_cleanup.py` (new) | `remove_stale_intraday(db_path, keep, idle_days) -> list[str]` — finds and deletes stale stocks' rows in price_1m/3m/15m. | SRD-GUI-004.013 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | `_cleanup_stale_intraday(entries)` runs first in `_boot_candle_check()`; keep-set = Filtered Stocks + open trade cycles + positions. | SRD-GUI-004.013 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py`, `src/us_swing/gui/screener_panel.py` | `notify_screener_results_updated(send_message=True)` sets the message flag for one emit; `_on_run_finished()` passes `send_message` only for a scheduled run. | SRD-GUI-004.014 |

---

## Module Dependency Graph

```
gui/main_window.py           ← all panel modules, user/manager.py, config/settings.py
gui/dashboard_panel.py       ← position_table_model.py, execution/position_tracker.py,
                                execution/circuit_breaker.py, db/manager.py
gui/position_table_model.py  ← execution/position_tracker.py
gui/screener_panel.py        ← screener/engine.py, screener/config.py, user/manager.py
gui/execution_panel.py       ← execution/execution_router.py, execution/risk_manager.py,
                                execution/position_tracker.py, user/manager.py
gui/position_monitor_panel.py ← execution/position_tracker.py, execution/risk_manager.py
gui/settings_panel.py        ← user/manager.py, config/settings.py, db/manager.py
gui/log_viewer_panel.py      ← log_bridge.py
gui/log_bridge.py            ← logging, queue
gui/chart_panel.py           ← app_service.py, theme.py, PyQt6.QtWebEngineWidgets,
                                json, pathlib, resources/lightweight-charts.standalone.production.js
gui/app_service.py (FO-GUI-012 additions)
                             ← execution/live_tick_worker.py (LiveTickWorker),
                                universe/store.py (load_sp500),
                                ib_insync (Contract)
```

---

## FO-GUI-013 — Strategy Builder Dialog Modules
- **Status:** Approved

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP | Status |
|---|---|---|---|---|---|---|---|
| MD-GUI-013.001.M01 | SRD-GUI-013.001 — .014 | `src/us_swing/gui/strategy_builder_dialog.py` | `StrategyBuilderDialog(QDialog)` — frameless modal wizard with 5 pages (Info, Triggers, Scheduler, Execution, Risk); owns indicator catalogue, `StrategyConfig` dataclass, `load_strategies()`/`save_strategies()` registry I/O, `commit()` helper; embeds `_ConditionSelectorDialog`, `_CondBubble`, `_StrategyInfoPage`, `_TriggersPage`, `_SchedulerPage`, `_SettingsPage`, `_RiskPage` | `StrategyBuilderDialog(registry, editing=None, parent=None)`, signal `saved(StrategyConfig)`; module-level `load_strategies() -> list[StrategyConfig]`, `save_strategies(configs)`, `commit(registry, cfg) -> list[StrategyConfig]`, `StrategyConfig` dataclass | `PyQt6` (`QDialog`, `QTreeWidget`, `QStackedWidget`, `QFormLayout`, `QComboBox`, `QLineEdit`, `QSpinBox`, `QDoubleSpinBox`, `QDateEdit`, `QTimeEdit`, `QCheckBox`, `QPushButton`, `QListWidget`), `theme.C`, `universe/store.py` (`load_sp500`), `dataclasses`, `json`, `pathlib` | No | Approved |

### Cross-Module Modifications for FO-GUI-013

| Module ID | File | Change Required | SRD |
|---|---|---|---|
| MD-GUI-004.001.M01 | `src/us_swing/gui/execution_panel.py` | Add an "Add Strategy" button and an "Edit" action on the strategy table that instantiate `StrategyBuilderDialog(registry, editing=…)` and connect its `saved` signal to refresh the strategy table. | SRD-GUI-013.001 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/execution_panel.py` | Add a Reset icon to each `_StrategyTablePane` row that opens a `QMessageBox` confirmation and on confirm calls `app.rex_counters.reset(strategy_id)`. Wire `app.rex_counters` from `AppService`. Update the `rex_count` `QSpinBox` tooltip in `_SettingsPage` to "Re-execution count: extra entries per stock beyond the first (0 = first entry only)". | SRD-GUI-013.015 |
| MD-GUI-013.001.M01 | `src/us_swing/gui/strategy_builder_dialog.py` | Add `_direction_combo` (Long / Short) to the execution form with load/save of `direction`; `has_open_trades` ctor flag disables it with a tooltip; amber no-stop note on the Risk page driven by direction + stop-loss toggle; `_paint_direction` colours the combo text green / red. | SRD-GUI-013.016, .017, .018, .020 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/execution_panel.py` + `src/us_swing/gui/app_service.py` | Pass `has_open_trades` to `StrategyBuilderDialog` on Edit from the new `AppService.has_live_or_pending_trades(name)`, which covers open cycles and signals awaiting the user. | SRD-GUI-013.017, .021 |
| MD-GUI-004.001.M02 | `src/us_swing/gui/strategy_table_model.py` | Add `COL_DIRECTION` after `COL_TRADE_TYPE` (later constants shift by one) with header `Direction`, `Long` / `Short` cell text and a green / red foreground. | SRD-GUI-013.019, .020 |

---

## FO-GUI-014 — Active Cycles Panel Modules

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP | Status |
|---|---|---|---|---|---|---|---|
| MD-GUI-014.001.M01 | SRD-GUI-014.001, .003 — .005, .008 — .012 | `src/us_swing/gui/active_cycles_panel.py` | `ActiveCyclesPanel(QWidget)` — replaces right pane of `_ExecutionPanel`; owns `QTableView`, `_ActiveCyclesModel`, `_RowActionsDelegate`; subscribes to FO-EXE-011 pending-signal signals and FO-EXE-012 `TradeCycleEvent` bus via Qt-queued relay; hosts confirmation dialogs (Execute, Close); manages empty-state placeholder, scope sync, circuit-breaker delegate flag, inline-editor expand/collapse via `setSpan` + `setIndexWidget` | `ActiveCyclesPanel(cycle_query, cycle_cmd, pending_store, app_service, parent=None)`, `set_scope(user_id)` | `_active_cycles_model`, `_risk_editor_widget`, `PyQt6` (`QWidget`, `QTableView`, `QStyledItemDelegate`, `QTimer`, `QMessageBox`), `theme.C`, FO-EXE-011 `PendingSignalStore`, FO-EXE-012 `TradeCycleQuery`/`TradeCycleCommand`, `AppService` | No | Approved |
| MD-GUI-014.001.M02 | SRD-GUI-014.002, .004 | `src/us_swing/gui/active_cycles_model.py` | `_ActiveCyclesModel(QAbstractTableModel)` — unified row store for PENDING + cycle rows; `_Row` dataclass, `Col` IntEnum, `_by_key` index map; incremental `on_pending_*`/`on_cycle_*` handlers; contiguous-range `dataChanged` emission; cell formatting for state badge, PnL coloring; editor-row helpers (`_insert_editor_row`, `_remove_editor_row`) | `_ActiveCyclesModel(query, pending_store)`, `refresh()`, `on_pending_added(signal)`, `on_pending_removed(id)`, `on_cycle_opened(snap)`, `on_cycle_updated(snap)`, `on_cycle_state(snap)`, `on_cycle_closed(snap)`, `on_cycle_aborted(snap)`, `set_scope(uid)` | `PyQt6.QtCore.QAbstractTableModel`, `theme.C`, FO-EXE-012 `CycleSnapshot`, FO-EXE-011 `TradeSignal`, `dataclasses`, `enum.IntEnum` | No | Approved |
| MD-GUI-014.001.M03 | SRD-GUI-014.007 | `src/us_swing/gui/risk_editor_widget.py` | `_RiskEditorWidget(QWidget)` — inline editor for HSL / Target / Trail mode / Trail offset bound to a `CycleSnapshot`; spinbox ranges anchored to `snap.current_price` for local pre-validation; emits `saved(cycle_id, fields)` / `cancelled(cycle_id)`; renders inline error on `InvariantViolation` from server | `_RiskEditorWidget(snap)`, signals `saved(int, dict)` / `cancelled(int)`, method `show_error(msg)` | `PyQt6` (`QWidget`, `QDoubleSpinBox`, `QComboBox`, `QPushButton`, `QLabel`), `theme.C`, FO-EXE-012 `CycleSnapshot` | No | Approved |

### Cross-Module Modifications for FO-GUI-014

| Module ID | File | Change Required | SRD |
|---|---|---|---|
| MD-GUI-004.001.M01 | `src/us_swing/gui/execution_panel.py` | Replace the "Pending Signals" bottom tab construction in `_build_bottom_tabs` with `_build_active_trades_pane` returning an `ActiveCyclesPanel`. Tab label "Active Trades". Legacy `_build_signals_pane` / `_refresh_signals_pane` / `_inject_action_buttons` remain dormant in the file for Phase 2 removal. | SRD-GUI-014.001 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | Construct `_AppEventStream(lifecycle_bus, strategy_bus)` after engine start; expose `event_stream`, `cycle_query`, `cycle_cmd`, `pending_store` as `@property` accessors consumed by `ActiveCyclesPanel`. | SRD-GUI-014.014 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | Wire FO-EXE-011 `PendingSignalStore` and FO-EXE-012 `TradeCycleService` into AppService construction; expose `cycle_query`, `cycle_cmd`, `pending_store` properties consumed by `ActiveCyclesPanel`. Forward `circuit_breaker_changed(bool)` (FO-EXE-003) so the delegate's button-paint can react. | SRD-GUI-014.012 |
| MD-GUI-014.001.M02 | `src/us_swing/gui/active_cycles_model.py` | Add `Col.REX` to the column enum + header label "Rex"; cell `data()` queries `app.rex_counters.get(strategy_id, symbol)`, renders the integer (or `cfg.rex_count` when `None`); a value `< 0` paints dimmed (`ForegroundRole = C.MUTED`) with `ToolTipRole = "Rex limit reached — Reset Strategy to re-enable entries"`. Refresh on `on_cycle_opened` and `on_pending_added`. | SRD-GUI-014.013 |
| MD-GUI-004.001.M01 | `src/us_swing/gui/app_service.py` | Expose `rex_counters: RexCounterRepository` constructed once in `AppService.__init__` from the shared `self._db_engine`. Consumed by `_StrategyTablePane` (Reset action, SRD-GUI-013.015) and `_ActiveCyclesModel` (Rex column, SRD-GUI-014.013). | SRD-GUI-013.015, SRD-GUI-014.013 |
| MD-GUI-014.001.M02 | `src/us_swing/gui/active_cycles_model.py` | Add `Col.SIDE` after `Col.SYMBOL` and `_Row.direction`, filled from the pending signal or cycle snapshot; green `Long` / red `Short` cell. | SRD-GUI-014.016 |
| MD-GUI-014.001.M01 | `src/us_swing/gui/active_cycles_panel.py` | Add `_order_verb(direction, is_exit)`; use it in the Execute and Close confirmations and button text; margin check stays entry-only. | SRD-GUI-014.017 |
| MD-GUI-014.001.M03 | `src/us_swing/gui/risk_editor_widget.py` | Swap the Hard Stop and Target spinbox ranges around the current price for a Short cycle. | SRD-GUI-014.018 |

---

## FO-GUI-015 — Indicator Rule Library Dialog Modules

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP | Status |
|---|---|---|---|---|---|---|---|
| MD-GUI-015.002.M01 | SRD-GUI-015.002 | `src/us_swing/gui/frameless_dialog.py` | Shared frameless dialog base with custom title bar, moved unchanged from `screener_panel.py`. | `FramelessDialog(title, min_width, min_height, extra_qss, parent)`, `content_layout()` | PyQt6, `theme.C` | No | Implemented |
| MD-GUI-015.008.M02 | SRD-GUI-015.008, .012 | `src/us_swing/gui/indicator_rule_model.py` | Table model holding the dialog's `Rule` list; no screening logic. | `RuleTableModel`, `set_rules()`, `rules()`, `add_rule()`, `remove_row()`, `set_enabled()`, `update_rule()`, signal `rules_changed` | `core.indicator_rules`, PyQt6, `theme.C` | No | Implemented |
| MD-GUI-015.009.M03 | SRD-GUI-015.009–.010, .015 | `src/us_swing/gui/indicator_rule_delegates.py` | Delegates for toggle, condition combo, number spinboxes, settings cell and remove button. | `ToggleSwitchDelegate`, `ConditionComboDelegate`, `NumberSpinDelegate`, `SettingsDelegate`, `RemoveButtonDelegate` | `indicator_rule_model`, `core.indicator_rules`, PyQt6, `theme.C` | No | Implemented |
| MD-GUI-015.003.M04 | SRD-GUI-015.003–.006 | `src/us_swing/gui/indicator_library_model.py` | Catalogue tree model with usage counts, search proxy and drag-source view. | `LibraryTreeModel`, `LibraryFilterProxy`, `LibraryTreeView`, `MIME_INDICATOR`, `set_usage()`, `find_item()` | `core.indicator_rules`, PyQt6, `theme.C` | No | Implemented |
| MD-GUI-015.011.M05 | SRD-GUI-015.011 | `src/us_swing/gui/indicator_params_dialog.py` | Title-bar-less popup panel (S2) anchored under the Settings cell; Enter saves, Esc or click outside discards. | `IndicatorParamsDialog(spec, params)`, `place_under(anchor)`, `get_params()` | `frameless_dialog`, `core.indicator_rules`, PyQt6 | No | Implemented |
| MD-GUI-015.001.M06 | SRD-GUI-015.001, .007, .013 | `src/us_swing/gui/indicator_rules_dialog.py` | Assembles library pane, rule table, header and footer; loads and returns rule-list config. | `IndicatorRulesDialog(config, parent)`, `get_config()`, `rules()`, `RuleTableView` | M01–M05, `core.indicator_rules`, PyQt6 | No | Implemented |

### Cross-Module Modifications for FO-GUI-015

| Module ID | File | Change Required | SRD |
|---|---|---|---|
| MD-GUI-003.001.M01 | `src/us_swing/gui/screener_panel.py` | Import `FramelessDialog` (keep `_FramelessDialog` alias); both builder call sites open `IndicatorRulesDialog`; Details column uses `config_summary()`; delete `_IndicatorConfigDialog`, `_INDICATOR_DEFAULTS`, `_format_indicator_config`. | SRD-GUI-015.014 |

## FO-GUI-016 — Price Action Pattern Library Dialog Modules

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP | Status |
|---|---|---|---|---|---|---|---|
| MD-GUI-016.004.M07 | SRD-GUI-016.004, .008 | `src/us_swing/gui/pattern_rule_model.py` | Table model holding the dialog's `PatternRule` list; no screening logic. | `PatternRuleTableModel`, `set_rules()`, `rules()`, `add_rule()`, `remove_row()`, `set_enabled()`, `update_rule()`, signal `rules_changed` | `core.price_patterns`, `indicator_rule_model` roles, PyQt6, `theme.C` | No | Implemented |
| MD-GUI-016.001.M08 | SRD-GUI-016.001, .003, .006–.007, .009, .011 | `src/us_swing/gui/price_action_rules_dialog.py` | Assembles pattern library, threshold header, rule table and footer; loads and returns rule-list config. | `PriceActionRulesDialog(config, parent)`, `get_config()`, `rules()`, `threshold()` | M01–M07, `core.price_patterns`, PyQt6 | No | Implemented |

### Cross-Module Modifications for FO-GUI-016

| Module ID | File | Change Required | SRD |
|---|---|---|---|
| MD-GUI-015.003.M04 | `src/us_swing/gui/indicator_library_model.py` | `LibraryTreeModel` takes optional `entries` and `categories` (defaults: indicator catalogue). | SRD-GUI-016.002 |
| MD-GUI-015.009.M03 | `src/us_swing/gui/indicator_rule_delegates.py` | Toggle / Remove use a `RuleRowsModel` Protocol; Settings paints the model's display text. | SRD-GUI-016.005 |
| MD-GUI-015.008.M02 | `src/us_swing/gui/indicator_rule_model.py` | Settings column returns `settings_summary()` as display text. | SRD-GUI-016.005 |
| MD-GUI-015.011.M05 | `src/us_swing/gui/indicator_params_dialog.py` | `spec` typed as a `ParamsOwner` Protocol so pattern specs work. | SRD-GUI-016.006 |
| MD-GUI-003.001.M01 | `src/us_swing/gui/screener_panel.py` | Price action call sites open `PriceActionRulesDialog`; Details adds `pattern_config_summary()`; delete `_PriceActionConfigDialog`, `_PA_PATTERN_LABELS`, `_PA_DEFAULTS`, `_format_price_action_config`. | SRD-GUI-016.010 |

---

## File Tree for FO-GUI-013 + FO-GUI-014

```
us_swing/src/us_swing/gui/
├── strategy_builder_dialog.py            # MD-GUI-013.001.M01 (existing — working prototype)
├── active_cycles_panel.py                # MD-GUI-014.001.M01 (NEW)
├── active_cycles_model.py                # MD-GUI-014.001.M02 (NEW)
└── risk_editor_widget.py                 # MD-GUI-014.001.M03 (NEW)
```

> The Strategy Builder Dialog is already implemented as a single file (~1620 lines). Splitting into per-page submodules is a future refactor; the working prototype's monolithic layout is retained for this FO. The Active Cycles Panel is split into three files from the start because the model + delegate + editor benefit from clear file boundaries for testing.

## FO-GUI-017 — Carbon Theme and Icon System

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-017.001.M02 | SRD-GUI-017.001 | `us_swing/src/us_swing/gui/theme.py` | Carbon tokens and QSS, danger QSS, font loading | `THEMES`, `load_theme_id()`, `load_fonts()` | `QtGui` | No |
| MD-GUI-017.003.M01 | SRD-GUI-017.003 | `us_swing/src/us_swing/gui/icons.py` | Role-coloured, cached SVG icons | `icon()`, `set_icon()`, `icon_button()`, `clear_cache()` | `theme`, `QtSvg` | No |

> MD-GUI-017.001.M02 also covers SRD-GUI-017.002 and .005. Panel edits for SRD-GUI-017.004/.005 stay under each panel's existing MD ID.

## FO-GUI-018 — Sidebar Workspace Shell

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-018.001.M01 | SRD-GUI-018.001 | `us_swing/src/us_swing/gui/sidebar.py` | Sidebar nav, mini labels, account footer | `Sidebar`, `page_requested`, `mini_toggled`, `hover_changed`, `set_mini()`, `set_current()` | `icons`, `theme`, `AppService` | No |
| MD-GUI-018.006.M02 | SRD-GUI-018.006 | `us_swing/src/us_swing/gui/reveal.py` | Size animation for hide/show panels | `RevealController`, `register()`, `on_reveal_requested()`, `revealed` | `QtCore` | No |
| MD-GUI-018.005.M03 | SRD-GUI-018.005 | `us_swing/src/us_swing/gui/main_window.py` | Shell layout, mini state, peek geometry, screen slide | `MainWindow` | `sidebar`, `reveal` | No |
| MD-GUI-018.008.M04 | SRD-GUI-018.008 | `us_swing/src/us_swing/gui/sidebar.py` | Connections panel, retry text, market countdown, mini plug | `_ConnectionsPanel`, `market_text()`, `Sidebar.set_feed_retry()`, `Sidebar.clear_feed_retry()` | `AppService`, `market_calendar`, `icons`, `theme` | No |
| MD-GUI-018.012.M05 | SRD-GUI-018.012 | `us_swing/src/us_swing/gui/sidebar.py` | Screen sub-menu under a nav item (no screen uses it yet) | `Sidebar.add_sub_nav()` | — | No |

## FO-GUI-019 — Side Panels and Exit Drawer

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-019.001.M01 | SRD-GUI-019.001 | `us_swing/src/us_swing/gui/side_panels.py` | Icon strip and Position Details panel | `IconStrip`, `PositionDetails` | `icons`, `theme`, `AppService` | No |
| MD-GUI-019.006.M02 | SRD-GUI-019.006 | `us_swing/src/us_swing/gui/dashboard_panel.py` | Exit drawer, exit and square-off forms, apply exit | `DashboardPanel.open_exit()`, `position_selected`, `watchlist_widget` | `AppService` | No |
| MD-GUI-019.002.M03 | SRD-GUI-019.002 | `us_swing/src/us_swing/gui/main_window.py` | Panel layout and wiring | `MainWindow` | `side_panels`, `reveal`, `log_viewer_panel` | No |
| MD-GUI-019.009.M03 | SRD-GUI-019.009 | `us_swing/src/us_swing/gui/main_window.py` | Sidebar mini on right panel click | `MainWindow._on_panel_toggled`, `_MiniState` | `reveal` | No |
| MD-GUI-019.010.M03 | SRD-GUI-019.010 | `us_swing/src/us_swing/gui/main_window.py` | Screens held in a scroll area | `MainWindow._fit_to_screen` | — | No |
| MD-GUI-019.011.M03 | SRD-GUI-019.011 | `us_swing/src/us_swing/gui/main_window.py` | Screens held at window height | `MainWindow._fit_to_screen`, `_WidthOnlyBox` | — | No |
| MD-GUI-019.012.M01 | SRD-GUI-019.012 | `us_swing/src/us_swing/gui/position_trades.py` | Find a position's strategy trades; exit text; pick-trade and Stop / Trail popups | `open_trades()`, `exit_text()`, `square_off_text()`, `pick_trade()`, `StopTrailDialog` | `trade_cycle`, `active_cycles_panel`, `risk_editor_widget` | No |
| MD-GUI-019.013.M02 | SRD-GUI-019.013 | `us_swing/src/us_swing/gui/dashboard_panel.py` | Exit, Stop / Trail and Square Off All go through the strategy trade; manual live positions get a message | `DashboardPanel.open_exit()`, `_on_square_off_all()` | `position_trades`, `AppService.force_exit_cycle` | No |

## FO-GUI-020 — Charts Workspace

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-020.001.M01 | SRD-GUI-020.001 | `us_swing/src/us_swing/gui/chart_workspace.py` | MDI chart windows, arrange modes, open path (superseded by MD-GUI-026.001.M01) | `ChartWorkspace`, `open_symbol()`, `refresh_theme()` | `chart_panel`, `icons` | No |

> `chart_panel.py` (MD-GUI-011) gains `chart_loaded` and a timeframe argument on `show_symbol`; `screener_panel.py` (MD-GUI-003.001.M01) emits `chart_requested` and drops `QuickChartWindow`; `main_window.py` wiring stays under MD-GUI-019.002.M03.

## FO-GUI-021 — Settings Section List

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-021.001.M01 | SRD-GUI-021.001 | `us_swing/src/us_swing/gui/settings_panel.py` | Section list, section cards, system sections, risk save | `SettingsPanel`, `theme_changed`, `trigger_fill_delta()` | `theme`, `icons`, `app_service` | No |

> `theme.py` (MD-GUI-017) gains the `settings_nav`, `settings_card`, `settings_head`, `panel_group` and `data_*` QSS rules; `side_panels.py` (MD-GUI-019.001.M01) gains the `system` and `data` strip buttons and `set_data_state()`; `main_window.py` (MD-GUI-019.002.M03) adds the System and Data panels to the right panel stack.

## FO-GUI-022 — Screener Result Views

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-022.001.M01 | SRD-GUI-022.001 | `us_swing/src/us_swing/gui/screener_views.py` | Result rows, sort, CSV rows, view switch, List + detail view, Cards view, preset filter | `ResultRow`, `RuleCheck`, `rows_from_result()`, `sort_rows()`, `csv_rows()`, `filter_presets()`, `run_date_text()`, `run_meta_text()`, `plan_start_index()`, `plan_outcome()`, `transcript_pill_text()`, `ViewSwitch`, `RunStepper`, `SideDrawer`, `ListDetailView`, `CardsView` | `theme`, `icons` | No |

> `screener_panel.py` (MD-GUI-003.001.M01) hosts the views, the Sort box and the new preset rail; `theme.py` (MD-GUI-017) gains the screener view QSS rules.
## FO-GUI-023 — Card Layout

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-023.001.M01 | SRD-GUI-023.001 | `us_swing/src/us_swing/gui/cards.py` | Wrap a section in a rounded card; mark gap widgets | `card()`, `gutter()`, `GAP`, `GUTTER` | PyQt6 | No |

> `main_window.py` (MD-GUI-001.001.M01) and `screener_panel.py` (MD-GUI-003.001.M01) use the helpers; `theme.py` styles `shell_card` and `shell_gutter`.

## FO-GUI-024 — Execution Workspace

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-024.001.M01 | SRD-GUI-024.001 | `us_swing/src/us_swing/gui/execution_header.py` | Page header with chips and Execute-for combo | `ExecutionHeader`, `last_run_text()` | AppService, strategy_store, PyQt6 | No |
| MD-GUI-024.002.M02 | SRD-GUI-024.002 | `us_swing/src/us_swing/gui/execution_watchlist.py` | Grouped watchlist with add / remove pick | `WatchlistPane`, `symbol_selected`, `get_top_symbol()`, `last_run_text()` | AppService, PyQt6 | No |
| MD-GUI-024.003.M03 | SRD-GUI-024.003 | `us_swing/src/us_swing/gui/active_cycles_panel.py` | Row filter by state and counts | `set_row_filter()`, `counts_changed` | — | No |
| MD-GUI-024.004.M04 | SRD-GUI-024.004 | `us_swing/src/us_swing/gui/strategies_pane.py` | Strategy list, detail, actions, Duplicate, Today strip | `StrategiesPane`, `count_changed` | AppService, strategy_store, strategy_builder_dialog | No |
| MD-GUI-024.006.M05 | SRD-GUI-024.006 | `us_swing/src/us_swing/gui/strategy_pnl_chart.py` | P&L line / bar chart and card | `StrategyPnlChart`, `StrategyPnlCard` | trade_cycle summary, PyQt6 | No |
| MD-GUI-024.008.M06 | SRD-GUI-024.008 | `us_swing/src/us_swing/gui/execution_panel.py` | Workspace layout, tab card, charts below with hide toggle | `ExecutionPanel` | all of the above | No |

> `_StrategyTablePane` and the filtered-stocks table leave `execution_panel.py` (MD-GUI-004.001.M01); `theme.py` gains QSS for `exec_chip`, `exec_tabs`, `detail_tile`.

## FO-GUI-025 — Dashboard Tiled Workspace

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-025.003.M01 | SRD-GUI-025.003 | `us_swing/src/us_swing/gui/dashboard_tiles.py` | Tile, tile grid with maximise, KPI strip, strategy P&L bars | `Tile` (`set_title_widget`), `TileGrid`, `KpiStrip`, `StrategyPnlList`, `PnlBar`, `table_rows()`, `TILES`, `ROW_H` | cards, icons, strategy_pnl_chart, PyQt6 | No |
| MD-GUI-025.001.M02 | SRD-GUI-025.001 | `us_swing/src/us_swing/gui/dashboard_panel.py` | Tiled layout, KPI values, switches, remembered settings, watchlist tile, tile buttons (filter, columns, history range / state, CSV export, ✕ remove) | `DashboardPanel(svc, parent, settings)`, `export_history(path)` | AppService, dashboard_tiles, strategy_store | No |
| MD-GUI-025.016.M04 | SRD-GUI-025.016 | `us_swing/src/us_swing/gui/position_table_model.py` | Side column; "No stop" / "—" for unset stop and target (extends MD-GUI-002.001.M02) | `PositionTableModel.COLUMNS`, `data()` | PyQt6 | No |
| MD-GUI-025.013.M03 | SRD-GUI-025.013 | `us_swing/src/us_swing/gui/performance_band.py` | Equity band and chart; exposure bars, totals and chart | `PerformanceBand`, `EquityChart`, `change_text()`, `ExposureView`, `ExposureChart`, `exposure_bars()`, `market_value()`, `RANGES`, `MAX_BARS` | strategy_pnl_chart (`money`, `nice_ticks`), screener_views (`ChipGroup`), PyQt6 | No |
| MD-GUI-025.019.M05 | SRD-GUI-025.019 | `us_swing/src/us_swing/gui/watchlist_store.py` | Per-user saved lists (watchlist, Market Watch tile), one file each, atomic write; `AppService` loads both at start and saves on add and remove | `load_watchlist()`, `save_watchlist()` | json, os, logging | No | Implemented |
| MD-GUI-025.022.M06 | SRD-GUI-025.022 | `us_swing/src/us_swing/gui/sector_rotation.py` | Sector moves against RSP and the ranked bar view | `SectorRotationView`, `sector_moves()`, `SectorMove`, `SECTOR_ETFS`, `SECTOR_SYMBOLS`, `RANGE_DAYS` | dashboard_tiles (`PnlBar`), PyQt6 | No | Implemented |
| MD-GUI-025.023.M07 | SRD-GUI-025.023 | `us_swing/src/us_swing/gui/app_service.py` | Daily closes read for sectors; candle download fetches RSP and sector ETFs after SPY | `AppService.get_daily_closes()`, `_CandleDownloadWorker(sector_symbols=...)` | sqlite3, sector_rotation | No | Implemented |
| MD-GUI-000.007.M01 | SRD-GUI-000.007 | `us_swing/src/us_swing/gui/quiet_platform.py` | Replaces `platform._syscmd_ver` with a `sys.getwindowsversion()` answer; called from `run_gui.py` (PyInstaller hook removed 2026-11-17, ISS-GUI-0020) | `install()` | platform, sys | No | Implemented |
| MD-GUI-000.008.M01 | SRD-GUI-000.008 | `us_swing/src/us_swing/gui/theme.py` | Theme id read from disk once and kept in memory; `save_theme_id` updates it | `load_theme_id()`, `save_theme_id()` | pathlib | No | Implemented |
| MD-GUI-000.008.M02 | SRD-GUI-000.008 | `us_swing/src/us_swing/gui/chart_source_list.py` | `SourceList` skips tick refreshes while hidden and catches up in `showEvent` | `_refresh_if()`, `showEvent()` | AppService | No | Implemented |
| MD-GUI-000.008.M03 | SRD-GUI-000.008 | `us_swing/src/us_swing/gui/app_service.py` | Tick slots mark view signals dirty; a 250 ms single-shot timer emits each once | `_queue_tick_refresh()`, `_flush_tick_refresh()` | QTimer | No | Implemented |
| MD-GUI-000.009.M01 | SRD-GUI-000.009 | `us_swing/src/us_swing/gui/popups.py` | Frameless confirm and message popups on the shared `_ConfirmDialog` | `confirm()`, `notify()` | `active_cycles_panel`, `theme` | No | Implemented |
| MD-GUI-000.009.M02 | SRD-GUI-000.009 | `gui/settings_panel.py`, `execution_panel.py`, `strategies_pane.py`, `screener_panel.py`, `position_monitor_panel.py`, `dashboard_panel.py`, `sidebar.py` | Popups call `confirm()` / `notify()`; Delete Preset reads the name from the row widget | `_on_delete_preset()` | `popups` | No | Implemented |
| MD-GUI-000.010.M01 | SRD-GUI-000.010 | `gui/sidebar.py`, `gui/screener_views.py`, `gui/screener_panel.py` | New widgets are only hidden when needed, never shown before they have a parent | `Sidebar._add_row`, `ListDetailView.__init__`, `_PresetBuilderDialog.__init__` | — | No | Implemented |

## FO-GUI-026 — Charts Workspace (Focus + Inspector)

| ID | Parent SRD | File | Responsibility | Public API | Deps | MCP |
|---|---|---|---|---|---|---|
| MD-GUI-026.001.M01 | SRD-GUI-026.001 | `us_swing/src/us_swing/gui/chart_workspace.py` | Three-card layout, chart header, overlays, remembered settings, open path | `ChartWorkspace(svc, parent, settings)`, `open_symbol()`, `refresh_theme()`, `execution_requested`, `parse_overlays()` | chart_panel, chart_source_list, chart_inspector, cards, screener_views (`ChipGroup`) | No |
| MD-GUI-026.002.M02 | SRD-GUI-026.002 | `us_swing/src/us_swing/gui/chart_source_list.py` | Source tabs, filter, rows | `SourceList`, `SourceRow`, `source_rows()`, `filter_rows()`, `symbol_selected` | AppService, screener_views (`ChipGroup`), PyQt6 | No |
| MD-GUI-026.005.M03 | SRD-GUI-026.005 | `us_swing/src/us_swing/gui/chart_inspector.py` | Section registry, collapsible sections, Trade Plan, Indicators, Patterns Found, Key Levels | `Inspector` (`plan_changed`, `send_requested`, `markers_changed`, `levels_changed`, `show_message()`), `TradePlanSection`, `IndicatorsSection`, `PatternsSection`, `KeyLevelsSection`, `PatternHit`, `InspectorSection`, `ChartContext`, `TradePlan`, `SECTIONS`, `plan_rr()`, `plan_size()`, `adx()`, `rel_volume()`, `indicator_values()`, `pattern_hits()`, `key_levels()` | TA-Lib, core.price_patterns (Phase 2), PyQt6 | No |
| MD-GUI-026.012.M04 | SRD-GUI-026.012 | `us_swing/src/us_swing/gui/chart_drawings.py` | Drawing record, SQLite store, web bridge (Phase 3) | `Drawing`, `DrawingStore`, `ChartBridge`, `drawing_from_json()`, `chart_drawings`, `KINDS` | SQLAlchemy, PyQt6 | No |

> `chart_panel.py` (MD-GUI-011) gains `study_points()`, `candles`, `set_overlays()`, `set_plan()`, `set_rsi_pane()`, `set_markers()`, `set_levels()`, `set_drawings()`, the RSI pane and the drawing primitives; `data/models.py` `FilteredStockEntry` gains `plan_entry`, `plan_stop`, `plan_target`, filled by `app_service.get_latest_screener_results`; `chart_panel.py` also gains `enable_drawing()`, `drawing_added`, `set_draw_tool()`; `app_service.py` gains `get_drawing_store()` (the store creates the `chart_drawings` table itself); `main_window.py` (MD-GUI-019.002.M03) switches to Execution on `execution_requested`.

## FO-GUI-027 — Settings Dialog

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-027.001.M01 | SRD-GUI-027.001 | `us_swing/src/us_swing/gui/settings_dialog.py` | Frameless modal dialog around the settings panel; footer and apply flow | `SettingsDialog`, `open_at()`, `apply()` | `settings_panel`, `scheduler_dialog._DialogTitleBar` | No |
| MD-GUI-027.004.M02 | SRD-GUI-027.004 | `us_swing/src/us_swing/gui/sidebar.py` | Settings item, download badge and Updates item with its dot | `Sidebar.settings_requested`, `Sidebar.set_data_state()` | `icons`, `theme`, `update_popup` | No |
| MD-GUI-027.004.M03 | SRD-GUI-027.004 | `us_swing/src/us_swing/gui/main_window.py` | Four screens, one reused dialog, two right panels | `MainWindow` | all of the above | No |
| MD-GUI-027.005.M04 | SRD-GUI-027.005 | `us_swing/src/us_swing/gui/settings_panel.py` | Eight sections, dirty tracking, reload, defaults, section dots | `SettingsPanel.show_section()`, `set_section_state()` | `app_service`, `theme` | No |
| MD-GUI-027.009.M05 | SRD-GUI-027.009 | `us_swing/src/us_swing/gui/execution_header.py` | Circuit breaker button in the page header | `ExecutionHeader.show_breaker_state()` | `app_service` | No |
| MD-GUI-027.005.M07 | SRD-GUI-027.005 | `us_swing/src/us_swing/gui/update_popup.py` | Popup with installed version, last check time and Check for Updates | `UpdatePopup`, `UpdatePopup.update_found`, `checked_text()` | `update_dialog`, `updater_stub`, `icons` | No (check runs on a `QThread`) |

> `side_panels.py` (MD-GUI-019.001.M01) drops the System and Data buttons and the data badge.

## FO-GUI-028 — Candle Data Panel Redesign

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-028.001.M01 | SRD-GUI-028.001 | `us_swing/src/us_swing/gui/settings_panel.py` | `_DataPanel` summary line, progress, stat strip, footer and reset confirm | `_DataPanel.state`, `state_changed` (unchanged) | `app_service`, `market_calendar`, `active_cycles_panel` | No |

## FO-GUI-029 — Scheduler Task Table in Settings

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-029.001.M01 | SRD-GUI-029.001 | `us_swing/src/us_swing/gui/scheduler_table.py` | Task table, status pills, TWS login fold, apply and remove all | `SchedulerTable`, `inputs`, `load()`, `apply()`, `refresh_status()`, `repair_needed` | `scheduler_dialog`, `scheduler_store` | Yes (`QThread` jobs) |
| MD-GUI-029.004.M02 | SRD-GUI-029.004 | `us_swing/src/us_swing/gui/scheduler_dialog.py` | Windows task and keyring helpers; dialog class removed; start tasks 60 min before open and start-up sync (SRD-GUI-029.007–.008) | `task_states()`, `write_tasks()`, `remove_tasks()`, `before_open_time()`, `sync_start_tasks()` | `scheduler_store` | No |

## FO-GUI-030 — Backtest Data Settings

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-030.001.M01 | SRD-GUI-030.001 | `us_swing/src/us_swing/gui/backtest_data_panel.py` | Backtest data card, range and auto delta fields, actions and type-to-confirm clear | `BacktestDataPanel`, `inputs`, `load()`, `save()`, `defaults()`, `state`, `build_clear_dialog()` | `app_service`, `backtest.settings` | No |
| MD-GUI-030.004.M02 | SRD-GUI-030.004 | `us_swing/src/us_swing/gui/app_service.py` | Own the backtest downloader, auto delta timer and stats | `start_backtest_download()`, `stop_backtest_download()`, `fill_backtest_delta()`, `clear_backtest_data()`, `refresh_backtest_stats()`, `shutdown_backtest_download()`, `backtest_progress`, `backtest_finished`, `backtest_stats_changed` | `backtest.*` | Yes (`QThread`) |
| MD-GUI-030.006.M03 | SRD-GUI-030.006 | `us_swing/src/us_swing/gui/settings_panel.py` | Register the section after Candle data and colour its dot | `SettingsPanel` (sections, `refresh_states()`) | `backtest_data_panel` | No |
| MD-GUI-030.004.M04 | SRD-GUI-030.004 | `us_swing/src/us_swing/gui/system_store.py` | Add the backtest TWS client ID | `SystemConfig.ibkr_backtest_client_id` (default 16) | — | No |
| MD-GUI-030.007.M05 | SRD-GUI-030.007 | `us_swing/src/us_swing/gui/sidebar.py` | Sidebar Connections row for backtest progress (status bar removed 2026-10-31) | `_ConnectionsPanel._on_backtest_progress()`, `_on_backtest_finished()` | `app_service` | No |
| MD-GUI-030.008.M06 | SRD-GUI-030.008 | `us_swing/src/us_swing/gui/settings_panel.py` | Universe table backtest columns | `_build_universe_html(backtest=…)`, `AppService.get_backtest_symbol_coverage()` | `app_service` | No |
| MD-GUI-030.011.M02 | SRD-GUI-030.011 | `us_swing/src/us_swing/gui/app_service.py`, `settings_panel.py` | `late` status when 3m starts after the start date; amber BT From | `get_backtest_symbol_coverage()`, `_UNIVERSE_HTML` | `backtest.settings` | No |
| MD-GUI-030.012.M02 | SRD-GUI-030.012 | `us_swing/src/us_swing/gui/app_service.py` | One stock's backtest coverage | `get_backtest_coverage_for()`, `_backtest_coverage_fn()` | `backtest.store` | No |
| MD-GUI-030.012.M06 | SRD-GUI-030.012 | `us_swing/src/us_swing/gui/settings_panel.py` | Universe row update per finished stock; complete count | `_UniverseTab._on_backtest_progress()`, `_update_backtest_row()`, `_show_meta()`, JS `updateBt()` | `app_service` | No |
| MD-GUI-030.014.M02 | SRD-GUI-030.014 | `us_swing/src/us_swing/gui/app_service.py` | Universe status and download plan use the first trade date | `_backtest_coverage_fn()`, `_backtest_plan()` | `backtest.settings` | No |

## FO-GUI-031 — Backtest Workspace

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-031.001.M01 | SRD-GUI-031.001 | `us_swing/src/us_swing/gui/main_window.py` | Backtest sidebar item and stack page | `_NAV_ITEMS`, `_WIDE_PAGES` | `backtest_workspace` | No |
| MD-GUI-031.002.M02 | SRD-GUI-031.002, .092, .097, .098 | `us_swing/src/us_swing/gui/backtest_builder.py` | Left builder that makes the run plan | `BacktestBuilder`, `plan()`, `changed`, `_NameCompleter` (SRD-GUI-031.078) | `backtest.spec`, `core.backtest_bridge`, `screener_views.ChipGroup` | No |
| MD-GUI-031.003.M03 | SRD-GUI-031.003 | `us_swing/src/us_swing/gui/backtest_workspace.py` | Step strip, data check, Step 1 run and view; view pill bar with 1 / 2 / 3 keys over a stacked view (SRD-GUI-031.068) | `BacktestWorkspace` | `backtest.service`, `backtest_builder`, `app_service` | Yes (`QThread` workers) |
| MD-GUI-031.050.M05 | SRD-GUI-031.050 | `us_swing/src/us_swing/gui/backtest_dock.py` | Section of titled panels in rows; right icon strip and ✕ turn panels on/off, kept in QSettings | `DockSection`, `Panel`, `PanelSpec` | `cards`, `icons` | No |
| MD-GUI-031.052.M06 | SRD-GUI-031.052, .076 | `us_swing/src/us_swing/gui/backtest_trade_chart.py` | Candles of one stock around a trade with entry/exit dots, path, callouts, result badge and dimmed outside bars | `TradeChart`, `time_labels()`, `trade_badge()` | `theme`, `strategy_pnl_chart.nice_ticks` | No |
| MD-GUI-031.053.M07 | SRD-GUI-031.053, .095, .096 | `us_swing/src/us_swing/gui/backtest_trade_list.py` | Trade list with Entry and Exit rows, LONG/SHORT pill, P&L %, available capital and filter chips; click sends the trade | `TradeList`, `numbered()`, `events()`, `keep()` | `screener_views.ChipGroup`, `theme` | No |
| MD-GUI-031.054.M08 | SRD-GUI-031.054 | `us_swing/src/us_swing/gui/backtest_use_charts.py` | Screener use and margin use stacked daily bars with a facts line | `UsePanel`, `StackedBars`, `screener_use()`, `margin_use()` | `theme`, `strategy_pnl_chart.nice_ticks` | No |
| MD-GUI-031.055.M09 | SRD-GUI-031.055 | `us_swing/src/us_swing/gui/backtest_reports.py` | Saved runs table and details: open, download HTML (SRD-GUI-031.082), rename, note, delete with confirm | `ReportsView`, `plan_text()`, `html_file_name()` | `backtest.service`, `active_cycles_panel._ConfirmDialog` | Yes (`QThread` list and HTML workers) |
| MD-GUI-031.071.M10 | SRD-GUI-031.071 | `us_swing/src/us_swing/gui/backtest_setup.py` | Frameless setup window: side menu with value and ✓ / !, builder pages, footer with data check, Cancel, Save, Run | `BacktestSetupDialog`, `section_marks()` | `backtest_builder`, `scheduler_dialog._DialogTitleBar`, `screener_views.PresetItem` | No |
| MD-GUI-031.075.M11 | SRD-GUI-031.075 | `us_swing/src/us_swing/gui/backtest_header.py` | Step stepper (circles, lines, tick when done) and labelled setup field grid | `StepStrip`, `PlanFields`, `repolish()` | `theme` QSS | No |
| MD-GUI-031.083.M14 | SRD-GUI-031.083 | `us_swing/src/us_swing/core/dates.py` | One DD-MM-YYYY date format for shown dates | `show_date()`, `DATE_FMT`, `DATE_TIME_FMT`, `QT_DATE_FMT` | — | No |
| MD-GUI-031.080.M13 | SRD-GUI-031.080 | `us_swing/src/us_swing/gui/backtest_report_chart.py` | Equity vs benchmark over a start line, drawdown band, month ticks, end labels, max drawdown marker; hover line with values in the legend row and a date tag | `ReportChart`, `index_at()`, `hover_lines()` | `strategy_pnl_chart.nice_ticks`, `theme` | No |
| MD-GUI-031.062.M12 | SRD-GUI-031.062 | `us_swing/src/us_swing/gui/backtest_breakdown.py` | Breakdown chips with counts, natural order with empty slots, bars, total, Stock best / worst, row click filters the Trade list | `BreakdownView`, `rows()`, `visible()`, `group_label()`; own Detail Report panel fed by `ReportView.report_changed` (SRD-GUI-031.067) | `backtest.steps.report`, `backtest_trade_list.trade_keys`, `screener_views.ChipGroup` | No |
| MD-GUI-031.040.M04 | SRD-GUI-031.040, .094 | `us_swing/src/us_swing/gui/backtest_report_view.py` | Report tab as a tear sheet: title with stocks and period, KPI tiles with a context line, signal pills, stats in 4 group cards, compact monthly table, compare, CSV export (SRD-GUI-031.079) | `ReportView`, `ReportChart`, `fmt()`, `skips_text()` | `backtest.steps.report`, `theme` | No |

## FO-GUI-032 — Strategies Views

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-032.001.M01 | SRD-GUI-032.001 | `us_swing/src/us_swing/gui/execution_panel.py` | Tab order Strategies, Active trades, Closed today; Strategies tools in the tab bar row | `_TAB_NAMES`, `_build_bottom_tabs()` | `strategies_pane` | No |
| MD-GUI-032.002.M02 | SRD-GUI-032.003 | `us_swing/src/us_swing/gui/strategies_views.py` | Row data, grouped list and table with inline detail row | `StrategyRow`, `strategy_rows()`, `group_of()`, `GroupedList`, `StrategyTable` | `execution_watchlist._GroupRow`, `theme` | No |
| MD-GUI-032.003.M03 | SRD-GUI-032.002 | `us_swing/src/us_swing/gui/strategies_pane.py` | Header tools, view switch kept in QSettings, detail placement, bulk Start / Stop / Reset count | `StrategiesPane`, `tools`, `set_view()`, `strategy_count` | `strategies_views`, AppService | No |

## FO-GUI-033 — AI Notes Settings

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-033.001.M01 | SRD-GUI-033.001 | `us_swing/src/us_swing/gui/ai_settings_block.py` | Enable AI notes tick, Claude and OpenRouter cards, fallback, validity and readiness rules | `AiSettingsBlock`, `AiSettings`, `ai_problem()`, `ai_ready()`, `claude_found()` | `screener._cloud_ai_models`, `theme` | No |
| MD-GUI-033.004.M02 | SRD-GUI-033.004 | `us_swing/src/us_swing/gui/settings_panel.py`, `gui/settings_dialog.py` | AI block on the Telegram page, save and load, dot, Apply and OK gate | `SettingsPanel.valid_changed`, `is_valid`, `telegram_state()` | `ai_settings_block`, `screener._api_key_store` | No |
| MD-GUI-033.005.M03 | SRD-GUI-033.005 | `us_swing/src/us_swing/data/models.py`, `gui/user_store.py` | Per-user AI fields with defaults | `UserProfile.ai_*` | — | No |

## FO-GUI-042 — Edit Preset Side Navigation

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-042.001.M01 | SRD-GUI-042.001 | `us_swing/src/us_swing/gui/screener_panel.py` | Preset dialog side list, four section pages, summaries and dots | `_PresetBuilderDialog._nav`, `_pages`, `_refresh_nav()`, `_nav_summary()`, `_nav_states` | `screener_views.PresetItem`, `theme` | No |

## FO-GUI-043 — Screener Focus Layout

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-043.001.M01 | SRD-GUI-043.001 | `us_swing/src/us_swing/gui/screener_panel.py` | Left pane: open-preset card, ⋯ menu, folded presets, hide strip, toolbar removed | `ScreenerPanel._open_preset()`, `_sync_folded_rows()`, `_preset_menu()`, `_set_pane_hidden()` | `screener_views`, `theme` | No |
| MD-GUI-043.003.M02 | SRD-GUI-043.003 | `us_swing/src/us_swing/gui/screener_views.py` | Two-line stock row, list taken out of the detail view, Cards view removed | `ListDetailView.detach_list()`, `_ListRow` | `theme` | No |
| MD-GUI-043.007.M03 | SRD-GUI-043.007 | `us_swing/src/us_swing/gui/screener_views.py` | Stock header with previous / next, plan strip over a stretching chart, detail tabs | `ListDetailView.prev_btn`, `next_btn`, `tabs`, `_refresh_tabs()`, `ResultRow.sector` | `theme` | No |
| MD-GUI-043.011.M04 | SRD-GUI-043.011 | `us_swing/src/us_swing/gui/chart_panel.py`, `gui/chart_drawings.py` | Drag bar above the volume strip; height saved | `_build_html(volume_height)`, `ChartBridge.set_volume_height()` | `QSettings` | No |
| MD-GUI-044.001.M01 | SRD-GUI-044.001 | `us_swing/src/us_swing/gui/screener_tree.py` | Tree rows: folder row, preset row, branch frame, folder for a preset | `FolderRow`, `PresetRow`, `TreeRow`, `branch()`, `folder_key()`, `FOLDERS` | `icons` | No |
| MD-GUI-044.001.M02 | SRD-GUI-044.001 | `us_swing/src/us_swing/gui/screener_panel.py` | Left pane as a preset tree: folders, open preset in place, search box, collapse all, status line | `ScreenerPanel._populate_preset_list()`, `_add_folder()`, `_toggle_folder()`, `_collapse_all()`, `_set_search_open()`, `_fit_stock_list()` | `screener_tree`, `screener_views` | No |
| MD-GUI-044.004.M03 | SRD-GUI-044.004 | `us_swing/src/us_swing/gui/screener_views.py` | One-line stock row with a score bar | `_ListRow`, `_ScoreBar`, `STOCK_ROW_H` | `theme` | No |
| MD-GUI-045.001.M01 | SRD-GUI-045.001 | `us_swing/src/us_swing/gui/chart_plan.py` | Builds the one-stock chart plan strategy: entry rule, percent stop and target, risk size | `build_chart_plan()`, `capital_pct()`, `chart_plan_name()`, `is_expired()` | `strategy_store`, `chart_inspector.plan_size` | No |
| MD-GUI-045.001.M02 | SRD-GUI-045.001 | `us_swing/src/us_swing/gui/app_service.py`, `gui/chart_workspace.py`, `gui/strategies_pane.py` | Send saves or replaces the plan; removed on trade close, pick removal or start after its day; Strategies tab reloads | `AppService.send_chart_plan()`, `purge_old_chart_plans()`, `_drop_chart_plans()`, `strategies_changed`, `ChartWorkspace._on_send()` | `chart_plan`, `manual_picks_store` | No |
| MD-GUI-045.007.M03 | SRD-GUI-045.007 | `us_swing/src/us_swing/gui/chart_inspector.py`, `gui/chart_workspace.py`, `gui/strategy_store.py` | Shares row from available capital with cost; Edit shares box capped at the available size; `TradePlan.shares`; `StrategyConfig.fixed_qty` | `max_shares()`, `plan_shares()`, `TradePlanSection.shares_spin`, `ChartWorkspace._available()`, `ChartContext.available` | `AppService.margin_available()` | No |

## FO-GUI-046 — Custom Indicators Screen

Minimal GUI docs: design in DD-EXE-022.*.D01 (registry, check, runner). Phases P2 (.001–.005) and P3 (.006–.007).

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-046.001.M01 | SRD-GUI-046.001 | `us_swing/src/us_swing/gui/strategy_builder_dialog.py` | Trigger popup lists loaded plugins after built-ins; rows built from `parameters` (`Number` → number box with limits and default, `Input` → dropdown with default); expression args in `parameters` order | `plugin_indicator_data(spec)`, `_ConditionSelectorDialog` indicator list | `core.indicator_plugins` registry | No |
| MD-GUI-046.003.M02 | SRD-GUI-046.003 | `us_swing/src/us_swing/gui/indicators_section.py` (new), `gui/settings_panel.py` | Settings "Indicators" section: list with name, version and status; Import (warning, check before copy), Export, Remove (asks, names and stops the strategies that use it), Reload, Check on one stock | `IndicatorsSection`, `CheckDialog`, `ProjectDialog`, `PythonSetupDialog`, `strategies_using(name)` | `AppService.reload_indicators()`, `.stop_strategies()`, `.indicator_probe()`, `.backtest_frames()`, `.get_sp500_universe()`, `core.indicator_plugins`, `strategy_store`, `popups` | Check runs in a worker thread |
| MD-GUI-046.007.M03 | SRD-GUI-046.007 | `us_swing/src/us_swing/gui/indicator_project.py` (new), `gui/indicator_guides.py`, `gui/guide_html.py` (new) | New indicator project: example indicator, test file, VS Code settings, launch (own Python) a Check indicator task (the tool's command) and a CLAUDE.md guide for AI helpers; lists projects; opens VS Code or the folder | `create_project(name) -> Path`, `list_projects()`, `import_start_folder()`, `ensure_project_files(folder)`, `check_command(file)`, `point_projects_at_python()`, `open_project(path)` | `core.indicator_plugins.plugin_dir` | No |
| MD-GUI-046.013.M04 | SRD-GUI-046.013 | `us_swing/src/us_swing/gui/indicator_python.py` (new) | Finds Python 3.10+ (`py` launcher, then PATH), makes `<plugins>/python` venv, installs pandas, numpy, pytest, points projects at it | `find_base_python()`, `setup_python(root, run, step)`, `python_ready()`, `PythonSetupError` | `indicator_project` | Runs in a worker thread from `PythonSetupDialog` |

## FO-GUI-047 — Universe Membership Dates

Minimal GUI docs: design in DD-INF-013.001.D01.

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-047.001.M01 | SRD-GUI-047.001 | `us_swing/src/us_swing/gui/settings_panel.py`, `gui/app_service.py` | Universe table Added and Left columns; left stocks greyed after current ones; count says how many left | `_build_universe_html()`, `AppService.get_sp500_history()` | `universe/store.py` | No |

## FO-GUI-048 — Dashboard Market Page

Minimal GUI docs: design in DD-GUI-048.001.D01.

| MD ID | SRD | File | Purpose | Public API | Depends on | Async |
|---|---|---|---|---|---|---|
| MD-GUI-048.001.M01 | SRD-GUI-048.001 | `us_swing/src/us_swing/gui/dashboard_panel.py` | Trading and Market chips, page stack, remembered page, Market reload after candle updates | `DashboardPanel._on_page_chip()`, `_refresh_market()` | MD-GUI-048.002.M03 | No |
| MD-GUI-048.002.M02 | SRD-GUI-048.002 | `us_swing/src/us_swing/core/market_breadth.py` | Sector breadth and Rotation Map maths | `sector_breadth()`, `rotation_trails()`, `SectorBreadth`, `BreadthRow`, `RotationTrail`, `CLOSES_NEEDED` | numpy, core.stock_context | No |
| MD-GUI-048.002.M03 | SRD-GUI-048.002 | `us_swing/src/us_swing/gui/market_page.py` | Market page: Breadth Heat Calendar, Rotation Map with Play and slider, sector bars | `MarketPage` (`refresh()`, `refresh_bars()`), `BreadthCalendar`, `RotationMap`, `heat_colour()` | MD-GUI-048.002.M02, MD-GUI-025.022.M06, PyQt6 | No |
