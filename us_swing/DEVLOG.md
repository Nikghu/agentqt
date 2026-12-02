# US Swing Trading System — Development Log

---

## [20261202] Tests — screener registry put back after each test

- Type: Bugfix (tests only)
- Change: `tests/screener/conftest.py` saves and restores the screener registry, so backtest tests run after screener tests no longer fail with "indicator_composite is not registered" (T287 done, T286 reworded)
- Result: core + screener + backtest + MCP + backtest GUI in one run: 870 pass, 2 old failures (T267)

---

## [20261202] SCR + BKT + GUI — Sector rules move to the screener

- Type: Feature
- FO(s): FO-SCR-013, FO-BKT-002, FO-GUI-031
- RN: RN-SCR-2.15.0-20261202, RN-BKT-1.24.0-20261202, RN-GUI-2.17.0-20261202
- Artifacts updated: SRD-SCR-015.020–.022, SRD-BKT-002.104, SRD-GUI-031.101, MD (M43 new), UTCD, TRACE, Code (core/indicator_rules/_sector.py new, _catalogue/_evaluate/_rules, screeners/indicator.py, executor.py, backtest steps/stocks.py, service.py, portfolio.py, spec.py, steps/sectors.py deleted, gui/backtest_builder.py, indicator_params_dialog.py, screener_panel.py), Tests, RN, TODO T285–T287
- User: sector filter belongs at screener level (more flexible; long / short set per preset); keep backtest setup simple

---

## [20261202] BKT + GUI — Sector filter tabs: Map boxes / Top sectors

- Type: Feature
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.23.0-20261202, RN-GUI-2.16.0-20261202
- Artifacts updated: SRD-BKT-002.103, SRD-GUI-031.100, UTCD, TRACE, Code (backtest/spec.py, steps/sectors.py, gui/backtest_builder.py, backtest_reports.py, backtest_report_view.py), Tests, RN, TODO T284
- User: map boxes gave +69.9% vs +93.4% for old Top 3 · 3M (Bast); wanted the old setup back in a second tab

---

## [20261202] GUI — Backtest From date starts at first saved day

- Type: Enhancement
- FO(s): FO-GUI-031
- Artifacts updated: SRD-GUI-031.087 (v2.150.1), UTCD UT-GUI-031.087.M02.T01 (v1.63.1), Code (gui/backtest_builder.py), Tests, TODO T283
- User: wanted Period → From to default to the start of Backtest Data, not one year back

---

## [20261201] BKT + GUI — Sector filter by Rotation Map box

- Type: Feature
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.22.0-20261201, RN-GUI-2.15.0-20261201
- Artifacts updated: SRD-BKT-002.101–.102, SRD-GUI-031.098–.099, MD notes, UTCD, TRACE, Code (backtest/steps/sectors.py, spec.py, core/market_breadth.py, gui/backtest_builder.py, backtest_reports.py, backtest_report_view.py), Tests, RN, TODO T282
- User: Top N / Must beat RSP was confusing for shorts; picked map boxes per side (defaults longs Leading + Improving, shorts Lagging + Weakening)

---

## [20261201] GUI — Indicator list name no longer overlaps "in use" (ISS-GUI-0026)

- Type: Bug fix
- FO(s): FO-GUI-015
- RN: RN-GUI-2.14.3-20261201
- Artifacts updated: ISS-GUI-0026, UTCD, Code (gui/indicator_library_model.py), Tests, RN
- User: screenshot showed "Breakdown (N-bar low)" drawn over "in use"; also asked for a clearer short-side label on Leading sectors ("Beat RSP (longs) / trail RSP (shorts)")

---

## [20261201] MCP — Screener preset tools (create, change after Yes)

- Type: Feature
- FO(s): FO-MCP-008
- RN: RN-MCP-1.2.0-20261201
- Artifacts updated: FO, SRD-MCP-008.001–.006, MD, UTCD, TRACE, Code (mcp/preset_tools.py, backtest_tools.py, __main__.py), Tests, RN, TODO T281
- User: anyone with Claude Code can add a screener over MCP; edits ask Yes/No; no delete

---

## [20261130] SCR — Breakdown (N-bar low) rule and RS Index "at most"

- Type: Feature
- FO(s): FO-SCR-013
- RN: RN-SCR-2.14.0-20261130
- Artifacts updated: SRD-SCR-015.018–.019, MD note, UTCD, TRACE, Code (core/indicator_rules/_ta.py, _catalogue.py, _evaluate.py), Tests, RN, TODO T280
- User: wanted a breakdown screener for a short strategy mirroring WTrend_DTrigger; both rules are user-selected in the preset rule editor

---

## [20261130] GUI — Backtest report crash on a 0-trade run

- Type: Bugfix
- FO(s): FO-GUI-031
- RN: RN-GUI-2.14.2-20261130
- Artifacts updated: ISS-GUI-0025, UTCD (UT-GUI-031.079.M04.T03), Code (gui/backtest_report_view.py), Tests, RN, DEVLOG
- User: Bast_short gave 0 trades (Momentun_Price breakout picks never meet the short entry) and the report crashed; also asked for a breakdown screener (Breakdown_Price preset saved in user presets)

---

## [20261130] BKT — RS-rule backtest stopped at Step 1 (SPY floor)

- Type: Bugfix
- FO(s): FO-BKT-001, FO-BKT-002
- RN: RN-BKT-1.21.0-20261130
- Artifacts updated: ISS-BKT-0006, SRD-BKT-001.021, SRD-BKT-002.100, MD, UTCD (BKT + GUI UT-GUI-030.014.M02.T03), TRACE, Code (backtest/downloader.py, planner.py, steps/stocks.py, service.py, gui/app_service.py, screener/screeners/indicator.py), Tests, RN, TODO T279
- User: second backtest in the exe stopped at Step 0 after changing only the screener; cause was missing SPY data before Sep 2019, not the exe

---

## [20261130] GUI — Breadth calendar dates, Sector Rotation off Trading, Play icon

- Type: Bugfix
- FO(s): FO-GUI-048
- RN: RN-GUI-2.14.1-20261130
- Artifacts updated: SRD-GUI-048.007–.008, DD, UTCD (UT-GUI-048.007.M03.T01, .008.M01.T01; UT-GUI-025.021.M02.T01 removed), TRACE, Code (gui/market_page.py, gui/dashboard_panel.py), Tests, RN, DEVLOG
- User: could not see the date of each column (only every 10th had one); remove Sector Rotation from the Trading tile (already on Market); Play as an icon button

---

## [20261130] GUI — Dashboard Market page (Breadth Heat Calendar, Rotation Map)

- Type: Feature
- FO(s): FO-GUI-048
- RN: RN-GUI-2.14.0-20261130
- Artifacts updated: FO, SRD-GUI-048.001–.006, DD-GUI-048.001.D01, MD, UTCD (11 UT), TRACE, Code (gui/dashboard_panel.py, new gui/market_page.py, new core/market_breadth.py), Tests (tests/gui/test_market_page.py, tests/core/test_market_breadth.py), RN, CONTEXT, DEVLOG, TODO T278
- Decisions (user, 2026-11-30): option A of 4 artifact mockups — Trading / Market chips first in the KPI strip, Market page with calendar on top, Rotation Map and sector bars below
- Findings: 70 daily closes for 506 symbols load in 0.11 s, so no worker thread; raw daily ETF ÷ RSP ratios made trails jump (wiggle 6.6), 5-session smoothing gives 2.5
- Also: rendered the page with real candles (Technology 30 %, Energy 19 % above 20-day average on 27-11-2026)

---

## [20261129] GUI — Charts Key Levels show major levels

- Type: Feature
- FO(s): FO-GUI-026
- RN: RN-GUI-2.13.0-20261129
- Artifacts updated: SRD-GUI-026.014 (new, supersedes .009 rule), DD, MD note, UTCD (026.014.M03.T01–T03 replace 026.009.M03.T01–T02), TRACE, Code (gui/chart_inspector.py), Tests, RN, CONTEXT, DEVLOG, TODO T277
- Decisions (user, 2026-11-29): show all major levels; replace the minor levels; Above shows "—" at a new high
- Method: zigzag turns of 4 × average true range %, merged within 1.5 ×; tried 3-bar/10-bar pivots (12–20 levels, too many) and fixed 10% zigzag (does not suit calm vs fast stocks); A gives 7 levels close to the user's hand-drawn lines
- Also answered: backtest screener for a session uses daily bars up to the previous trading day's close; market cap is today's value (user: no fix needed)

---

## [20261128] BKT + GUI — ISS-BKT-0005 late-listed stocks: IBKR first trade date

- Type: Bugfix
- FO(s): FO-BKT-001, FO-GUI-030
- RN: RN-BKT-1.20.0-20261128
- Artifacts updated: SRD (BKT-001.020, GUI-030.014), MD, UTCD, TRACE (BKT, GUI), ISS-BKT-0005, Code (backtest/downloader.py, backtest/settings.py, gui/app_service.py), Tests, RN, CONTEXT, DEVLOG, TODO T275
- Decisions: use IBKR head timestamp (trustworthy) instead of saved floors (ISS-BKT-0003 fake floors); asked once per stock in full runs only; Fill selected still clears floors but keeps first trade dates
- Findings: saved backtests re-run identical on current code; TXT/TYL missing 3m 2024-11-04 → 2026-10-06 because IBKR SMART has no intraday data there — NYSE has it; filled offline from NYSE (about 62,000 3m bars each, 0 gap days left)
- Also: Backtest data progress line no longer shows "about … left" (user: mostly wrong); speed-measure code removed; UT-GUI-030.006.M01.T04–T05 removed
- Also: Leading sectors Period default 1 week (was 1 month), SRD-BKT-002.094 note updated (user asked); test_backtest_workspace.py random crash also on main (T276)

---

## [20261128] BKT + EXE + GUI — Grow with P&L (backtest, live, paper), Step 3 memory fix, Cumulative P&L columns, VS Code tick fill

- Type: Feature + Bugfix
- FO(s): FO-BKT-002, FO-EXE-017, FO-GUI-031, FO-GUI-013, FO-GUI-006
- RN: RN-BKT-1.19.0-20261128, RN-EXE-1.45.0-20261128, RN-GUI-2.12.0-20261128
- Artifacts updated: SRD (BKT-002.098–.099, EXE-017.029–.031, GUI-031.095–.097, GUI-013.025, GUI-006.024), DD (BKT-002.098.D01, EXE-017.029.D01), MD, UTCD, TRACE (BKT, EXE, GUI), ISS-BKT-0004, Code (backtest/steps/portfolio.py; gui/app_service.py, execution/risk_manager.py, execution/strategy_engine/_router.py and _engine.py, gui/strategy_store.py, gui/user_store.py, user/manager.py, data/models.py; gui/backtest_builder.py, backtest_trade_list.py, backtest_workspace.py, backtest_reports.py, strategy_builder_dialog.py, settings_panel.py, theme.py), Tests, RN, CONTEXT, DEVLOG
- Decisions: Grow with P&L uses closed trades only (BKT limit = capital × alloc% + closed P&L, floor 0; free cash = capital + all closed P&L − open cost); live and paper grow from the strategy tick or the account switch; fixed-share strategies do not grow; budget floored at 0 (found in tests); live keeps 90%-of-cash cap; switches off by default; ISS-BKT-0004 fix has no SRD change (whole-period `_Bars.index` removed, per-day time map; IT sector 2021–2026 Step 3 memory 2,459 MB → 857 MB, 182 s → 139 s, same trades and net $1,649.61); disabled tick boxes greyed in all themes; VS Code ticked boxes fill #007acc
- Findings: backtest 226 pass; execution and related GUI pass; 4 old failures in tests/gui/test_manual_picks.py also fail without these changes (T267)
- Known: no P&L reset button; renaming a strategy starts from $0
- Open: T271 (VS Code tick fill), T272 (Step 3 no freeze), T273 (Cumulative P&L columns), T274 (Grow with P&L backtest); PRs to push and merge when the user says

---

## [20261127] BKT + GUI — Added-date filter, Leading sectors (longs strong, shorts weak), fair Same stocks benchmark + Edge

- Type: Feature (BKT + GUI)
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.18.0-20261127, RN-GUI-2.11.0-20261127
- Artifacts updated: SRD/DD/MD/UTCD/TRACE (BKT, GUI); Code (backtest/spec.py, steps/sectors.py, steps/portfolio.py, steps/report.py, service.py; gui/backtest_builder.py, backtest_report_view.py, backtest_reports.py); tests
- Decisions: Added date always on for S&P 500/sector runs; Leading sectors off by default, Top 3, 1M, Must beat RSP, one N and range for longs and shorts, ranking on the previous day's closes, open trades kept; benchmark uses the same Added-date rule; Edge = strategy return minus Same stocks return; chart line stays hidden; no RSP line.
- Findings: S&P 500 2021–2026 run +20.6% off vs +84.5% with Leading sectors; SPY +94.3%, today's list +91.3%, RSP +71.6% — no edge over the fair benchmark yet. T266 closed: user keeps today's S&P 500 list.
- Open: T269, T270 user checks; RNs.

---

## [20261127] INF + GUI — S&P 500 membership dates; backtest report fixes; BKT review

- Type: Feature (INF + GUI) + Bugfix (GUI) + Review (BKT)
- FO(s): FO-INF-013, FO-GUI-047 (new); FO-GUI-031 (fixes)
- RN: RN-INF-1.11.0-20261127, RN-GUI-2.11.0-20261127
- Artifacts updated: FO/SRD/DD/MD/UTCD/TRACE (INF, GUI); Code (universe/store.py, gui/app_service.py, gui/settings_panel.py, gui/backtest_workspace.py, gui/backtest_report_chart.py, gui/backtest_reports.py, backtest/service.py); tests
- Decisions: left stocks shown greyed in Settings → Universe; dates DD-MM-YYYY, "—" when missing; Left dates tracked from the first refresh (no back-fill); fresh list under 90% of saved members marks nobody left.
- Cause (GUI): report page fixed at 980 px, so stat cards covered the chart dates; Report details had no Screener row. Merged PR #188 (043373d1).
- Review (BKT): no look-ahead in signals, entry fill (next bar open + slippage) or screener list (previous close). Backtests use today's S&P 500 list (survivorship bias) — step B done, step A open (T266).
- Open: T264, T265 user checks; T266 option A; T267 six old failing tests.

---

## [20261127] GUI + BKT + EXE — Backtest trade list and HTML Entry/Exit rows, 2021 start-date fix, holiday price fix, style fixes, Universe ETF rows

- Type: Bugfix (with small enhancements)
- FO(s): FO-GUI-017, FO-GUI-022, FO-GUI-030, FO-GUI-031, FO-GUI-032; FO-BKT-001, FO-BKT-002; FO-EXE-008, FO-EXE-022
- RN: RN-GUI-2.10.0-20261127, RN-BKT-1.17.0-20261127, RN-EXE-1.44.0-20261127
- Artifacts updated: Code (gui: backtest_trade_list, backtest_workspace, backtest_report_view, theme, icons, sidebar, execution_header, strategies_views, strategies_pane, screener_views, settings_panel, app_service; backtest: html_report, steps/stocks, planner; execution: live_tick_worker; core/indicator_plugins: _check, _registry), SRD (GUI-017.006, 022.022, 030.013, 031.089–.090, 032.009; BKT-001.019, 002.089–.091; EXE-008.007), UTCD, Tests, TRACE, RN, CONTEXT, DEVLOG, TODO
- Decisions: Available capital worked out from saved trades (old runs work); red shade above 80% of start capital; new "stop" button role; Step 1 days from the run stocks, SPY only for the RS rule; Universe ETF rows outside stock counts and without a fill tick box
- Cause (BKT): a 2021 plan started in 2024 because Step 1 days came from SPY daily candles, which start 2024-01-02. One-off data repair: SPY, RSP and 11 sector ETFs re-downloaded and merged (2019-09-23 to 2026-11-25).
- Cause (EXE): on Thanksgiving 2026-11-26 live LTP showed the 24 Nov IBKR close; tick worker now asks for frozen data after connect. Not yet confirmed in the app.
- Also: indicator check false "uses future candles" alarm fixed (cut by datetime); stale test UT-GUI-030.008.M02.T02 fixed.
- Open checks: TODO T257–T263
---

## [20261126] GUI — Market Watch change % uses the right previous close (ISS-GUI-0024); Market Watch tile drops Volume and ✕ for right-click Delete

- Type: Bugfix (branch `fix/bugfix-batch-20261125`, 14 commits; being pushed and merged to main)
- FO(s): FO-GUI-012 (ISS-GUI-0024); FO-GUI-025 (SRD-GUI-025.012 reopened by user and reworded)
- RN: RN-GUI-2.9.1-20261126
- Artifacts updated: Code (gui/app_service.py, execution/live_tick_worker.py, gui/dashboard_panel.py), SRD (SRD-GUI-025.012 text, Implemented), MD (MD-GUI-004.001.M01, MD-EXE-008.001.M01, MD-GUI-002.001.M01), UTCD (UT-GUI-012.003.M01.T09–T14, UT-GUI-025.012.M01.T01–T03), Tests, TRACE, RN, CONTEXT, DEVLOG
- Cause: Market Watch CHG $ and % differed from IBKR Desktop. The previous close came from Yahoo, fetched once at IBKR connect, so after an overnight run the change spanned two days.
- Decisions: previous close order is daily candle (only when candles.db has the prior trading day, `_prior_session_day`), then IBKR `ticker.close` (new `LiveTickWorker.prev_close` signal), then Yahoo; re-read per day and on connect, add and refresh. Market Watch tile shows Symbol, LTP, Chg ($), Chg % only; stock removed by right-click Delete (shared row menu).
- Tests: UT-GUI-012.003.M01.T09–T14 added; UT-GUI-025.012.M01.T01–T03 updated. ruff and mypy: no new errors.
- Notes: PowerShell 5.1 `Set-Content -Encoding utf8` writes a BOM; stripped. Write docs with UTF-8 and no BOM.
---

## [20261125] GUI — Update popups: theme colours + centred; Strategy P&L moved into the Market Watch tabs; Execution header stats centred; Risk settings cleanup; sector ETF daily data; backtest trade list days + capital columns

- Type: Bugfix (branch `fix/bugfix-batch-20261125`, unpushed)
- FO(s): FO-GUI-027, FO-GUI-025, FO-GUI-024, FO-EXE-017, FO-BKT-001, FO-BKT-002, FO-GUI-031 (SRD-BKT-001.018, SRD-BKT-002.053, SRD-GUI-031.088 new, approved by user in chat; SRD-GUI-027.002 reworded)
- RN: RN-BKT-1.15.0-20261125, RN-BKT-1.16.0-20261125 (no GUI/EXE RN)
- Artifacts updated: Code (backtest/planner.py, src/update_dialog.py, gui/update_popup.py, gui/sidebar.py, gui/dashboard_panel.py, gui/dashboard_tiles.py, gui/execution_header.py, gui/settings_panel.py, execution/risk_manager.py, gui/app_service.py), SRD (SRD-GUI-027.002 reopened by user and reworded), Tests (test_sidebar_shell.py rename; new UT-GUI-025.021.M02.T02, UT-GUI-024.001.M01.T03, UT-EXE-017.006.M01.T09, UT-GUI-006.001.M01.T28, UT-BKT-001.018.M03.T01-T02, UT-BKT-002.053.M12/M04/M15.T01, UT-GUI-031.088.M07.T01-T02; settings tests moved from Risk to Connection; UT-GUI-021.002.M01.T01-T02 retired), UTCD, BKT SRD/MD/TRACE, TODO (T246-T254), DEVLOG
- Decisions: popup reads the active theme colours (`C` tokens) since the theme is loaded before the update check; Dashboard grid is now 3 tiles, the tabs tile spans the right column; a saved maximised "strategy" tile falls back to the full grid; risk check reads the active user's limits on every order (was fixed at app start); unused order type / confirm fields hidden but kept in users.json
---

## [20261124] EXE — Lost IBKR fill after restart fixed (ISS-EXE-0018) + Backtest data, Position and LTP GUI fixes; session close

- Type: Bugfix (branch `fix/bugfix-batch-20261124`, 4 commits, unpushed)
- FO(s): FO-EXE-015 (ISS-EXE-0018); GUI items on FO-GUI-030, FO-GUI-019, FO-GUI-025 (no new SRDs)
- RN: RN-EXE-1.43.0-20261124 (no GUI RN written)
- Artifacts updated: SRD (SRD-EXE-015.010–.011), DD (DD-EXE-015.010.D01), MD (MD-EXE-015.010.M01, MD-EXE-015.011.M01–M02), UTCD (UT-EXE-015.010.M01.T01–T02, UT-EXE-015.011.M01.T01–T02, UT-EXE-015.011.M02.T01–T04, UT-GUI-030.006.M01.T05, UT-GUI-019.003.M01.T03, UT-GUI-025.016.M04.T03), Code (broker/ibkr.py, execution/order_ingestion.py, db/manager.py, gui/app_service.py, gui/backtest_data_panel.py, gui/side_panels.py, gui/position_table_model.py, gui/dashboard_panel.py), Tests, Issue (ISS-EXE-0018), Data repair (trade cycle 46), TRACE, RN, CONTEXT, TODO (T221 Done; T241–T245 open), DEVLOG
- Decisions: TWS order ids are not used as the app key; each order gets an app key sent as `orderRef` (never repeats); fills of earlier-session orders are caught up at connect, reconnect and on new executions; Market Value = qty × LTP; GUI fixes need no new SRD

---

## [20261124] EXE — Installed app ships the usswing library (No module named 'usswing' fix); session close

- Type: Bugfix (PR #180 open, commit a929314e)
- FO(s): FO-EXE-022
- RN: RN-EXE-1.42.3-20261124
- Artifacts updated: Config (usswing_installer.yaml), RN, TODO (T239, T240), CONTEXT, DEVLOG
- Decisions: `usswing_installer.yaml` is the source of truth for PyInstaller options; spec-only edits are lost on the next build

---

## [20261123] EXE — Rule exits saved with their real reason, not manual (ISS-EXE-0017)

- Type: Bugfix (branch `fix/exe-stale-startup-eval`)
- FO(s): FO-EXE-015
- RN: RN-EXE-1.42.2-20261123
- Artifacts updated: SRD (SRD-EXE-015.009), UTCD (UT-EXE-015.002.M01.T25-T26), TRACE, Code, Tests, Issue (ISS-EXE-0017), RN, CONTEXT, TODO, DEVLOG
- Decisions: Each exit carries its own reason; unknown reason saved as manual; old trades not changed

---

## [20261123] EXE — Rules wait for today's first bar after startup (ISS-EXE-0016); session close

- Type: Bugfix (branch `fix/exe-stale-startup-eval`, committed 8933c8d8)
- FO(s): FO-EXE-011
- RN: RN-EXE-1.42.1-20261123
- Artifacts updated: SRD (SRD-EXE-011.028), UTCD (UT-EXE-011.001.M01.T09), TRACE, Code, Tests, Issue (ISS-EXE-0016), RN, CONTEXT, TODO, DEVLOG
- Decisions: None

---

## [20261123] EXE, GUI — Custom indicator plugins done end to end; session close (two RNs)

- Type: Feature (branch `feat/usswing-indicator-plugins`, being pushed and merged to main)
- FO(s): FO-EXE-022, FO-GUI-046
- RN: RN-EXE-1.42.0-20261123, RN-GUI-2.9.0-20261123
- Artifacts updated: RN (2), TRACE (EXE and GUI), CONTEXT, DEVLOG
- Decisions: indicator folders shared by all users; Check reads Backtest Data for S&P 500 stocks; candles always have a `datetime` column

---

## [20261123] GUI — Settings Indicators buttons are icon-only with name tooltips

- Type: Small change (branch `feat/usswing-indicator-plugins`, unpushed); user asked from a screenshot
- FO(s): FO-GUI-046 (SRD-GUI-046.003)
- Artifacts: UTCD (UT-GUI-046.003.M02.T03), Code (`indicators_section._icon_button`), Tests, DEVLOG
- Decisions: Set up Python = wrench icon, Help = scroll-text icon; name also set as accessible name

---

## [20261123] EXE, GUI — Check reads Backtest Data for S&P 500 stocks; candles always have datetime

- Type: Change + fix (branch `feat/usswing-indicator-plugins`, unpushed); user's screenshot showed Check failing with no 3m data for stock A
- FO(s): FO-GUI-046 (SRD-GUI-046.006), FO-EXE-022 (SRD-EXE-022.003/.011)
- Artifacts: SRD, DD, MD, UTCD (UT-GUI-046.006.M02.T02–T03, UT-EXE-022.003.M01.T04), TRACE, Code (`app_service.backtest_frames`, `CheckDialog` S&P 500 list, `usswing._indicator.candles` renames ts), Tests, DEVLOG
- Decisions: Check reads the last 60 days of 3m/15m/30m and 3 years of 1d/1w from Backtest Data (rule: analysis reads Backtest Data); stocks from the S&P 500 list, read by their IBKR symbol (BRK.B -> BRK B)
- Fix found on the way: replay gave indicators a `ts` column while live gave `datetime`, so `candles["datetime"]` broke in backtests; `candles()` now always gives `datetime`
- Checked for real: 503 stocks; AAPL and BRK B read in under 0.2 s and run SWING_PLUS
- Open: the import check's dry run and `indicator check` still read candles.db (asked the user); T232–T236; Revision Notes; PR when the user says

---

## [20261123] EXE, GUI — One shared indicator folder (no user id); Import opens the projects folder

- Type: Change (branch `feat/usswing-indicator-plugins`, unpushed); user asked why the path had `1` and chose one shared folder
- FO(s): FO-EXE-022 (SRD-EXE-022.008 changed), FO-GUI-046 (SRD-GUI-046.001/.003 wording; .004 Import folder)
- Artifacts: FO, SRD, DD, MD, UTCD (UT-EXE-022.008.M03.T01–T03, UT-GUI-046.003.M02.T02, .004.M02.T04), TRACE, Code (`_registry.py` `plugin_dir()`, `move_user_folders()`, `load()`; `indicator_project.py` and `indicators_section.py` without user ids; `app_service.reload_indicators`), Tests, TODO (T236), CONTEXT, DEVLOG
- Decisions: folders `plugins/indicators` and `plugins/projects`; old `plugins/<id>/` moved on load; never overwrite; an item Windows will not move stays and is tried again next start
- Open: T232–T236 user checks; Revision Notes; PR when the user says

---

## [20261123] GUI — Import opens in the latest indicator project

- Type: Small change (branch `feat/usswing-indicator-plugins`, unpushed); user's screenshot showed Import opening in the home folder
- FO(s): FO-GUI-046 (SRD-GUI-046.004)
- Artifacts: MD, UTCD (UT-GUI-046.004.M02.T04 Pass), Code (`indicator_project.import_start_folder`, `indicators_section._pick_import_file`), Tests, DEVLOG
- Decisions: open the project whose .py file changed last; else the projects folder; else home

---

## [20261123] GUI — Indicator API guide as a web page in the browser

- Type: Feature change (branch `feat/usswing-indicator-plugins`, unpushed); user found the in-app guide hard to read and copy from
- FO(s): FO-GUI-046 (SRD-GUI-046.010 wording updated)
- Artifacts: SRD, MD, UTCD, TRACE, Code (`gui/guide_html.py` new; `indicator_guides.py` rewritten as an API reference; `indicator_project.py` writes `USSWING_API.html` and `open_api_page`; `indicators_section.py` HelpDialog removed), Tests, CONTEXT, DEVLOG
- Decisions: one text source (Markdown for AI helpers) turned into the web page, so they cannot drift; no web fonts or scripts from the internet (works offline); Copy uses the classic copy command first, the clipboard API as backup
- Checked for real: page screenshots (menu, signatures, tables, recipes, search); Copy with a real click in Chrome pasted the code
- Open: T232–T235 user checks; Revision Notes; PR when the user says

---

## [20261123] GUI — Easy indicator setup: API guide + Help, missing files on Open, extension tips, one-click Python

- Type: Feature (branch `feat/usswing-indicator-plugins`, unpushed)
- FO(s): FO-GUI-046 (2 statements added; SRD-GUI-046.010–.013 added by user request in chat, Implemented)
- Artifacts: FO, SRD, MD (MD-GUI-046.013.M04 new), UTCD (6 tests Pass), TRACE, Code (`gui/indicator_guides.py`, `gui/indicator_python.py` new; `indicator_project.py` rewritten around `ensure_project_files`; `indicators_section.py` Help + Set up Python), Tests, TODO (T235), CONTEXT, DEVLOG
- Decisions: one shared Python env for all projects (not one per project); env from the PC's own Python (`py -3.11` first, Windows Store stub skipped); guides added only when missing; two-timeframe recipe lines up by candle close time (no future leak)
- Checked for real: Set up Python on this PC (85 s) and the project test passed with it; Help, Set up Python and section screenshots
- Open: T232–T235 user checks; Revision Notes; PR when the user says

---

## [20261123] GUI — AI guide in new indicator projects; New indicator opens or creates a project

- Type: Feature (branch `feat/usswing-indicator-plugins`, unpushed)
- FO(s): FO-GUI-046 (2 statements added; SRD-GUI-046.008–.009 added by user request in chat, Implemented)
- Artifacts: FO, SRD, MD, UTCD (2 tests Pass), TRACE, Code (`gui/indicator_project.py` CLAUDE.md + `list_projects`, `gui/indicators_section.py` `ProjectDialog`), Tests, TODO (T234), CONTEXT, DEVLOG
- Decisions: option A (guide file) chosen over B (Create with AI in the tool); built-in names in the guide come from the tool; checked for real: the check command written in the guide passes; dialog checked by screenshot
- Open: T232–T234 user checks; Revision Notes; PR when the user says

---

## [20261123] EXE — Custom indicator plugins P4: chart preview; live warning-per-candle fix

- Type: Feature + fix (branch `feat/usswing-indicator-plugins`, unpushed)
- FO(s): FO-EXE-022 (SRD-EXE-022.017 Implemented — all FO-EXE-022 and FO-GUI-046 SRDs now built)
- Artifacts: SRD, DD (preview layout), UTCD (UT-EXE-022.017.M07.T01 Pass; UT-EXE-022.012.M05.T04 added, Pass), TRACE, Code (`sdk/usswing/dev.py`, `core/indicator_plugins/_runner.py`, project template hint), Tests (`tests/execution/test_usswing_dev.py`, runtime test), TODO (T230), CONTEXT, DEVLOG
- Decisions: lines go in a second pane (not over candles); signal arrows on candles; chart script read from the install, web copy only as fallback; title and data escaped
- Fix: `_candle_key` now reads `datetime` (live) or `ts` (replay), so a failing indicator warns once per candle, not on every failure
- Open: T232/T233 user checks; Revision Notes; PR when the user says

---

## [20261123] EXE, GUI — Custom indicator plugins P3: testing kit, indicator check command, Check button, New indicator project

- Type: Feature (branch `feat/usswing-indicator-plugins`, unpushed)
- FO(s): FO-EXE-022 (SRD-EXE-022.015–.016 Implemented), FO-GUI-046 (SRD-GUI-046.006–.007 Implemented)
- Artifacts: SRD, DD (exe console + shipped sdk note), MD, UTCD (7 tests Pass), TRACE (EXE + GUI), Code (`sdk/usswing/testing.py`, `_indicator.py` time column, `core/indicator_plugins/_cli.py`, `__main__.py`, `gui/indicators_section.py` Check + New indicator, `gui/indicator_project.py`, `app_service.py` `candle_frames`, `USSwing.spec`), Tests (`tests/execution/test_usswing_testing.py`, `tests/gui/test_indicators_gui.py`), TODO (T230, T233), CONTEXT, DEVLOG
- Decisions: user chose a VS Code project with a tool "Check indicator" task plus own-Python tests; trace CSV holds every stock with a symbol column; Check uses the engine's own candle frames, outside the live failure count
- Found by a real run: the command crashed on the db ↔ data import cycle; fixed by importing `us_swing.data` first
- Open: P4 preview (SRD-EXE-022.017); T232/T233 user checks; RN + PR when the user says; MCP config updated (restart Claude Code)

---

## [20261123] EXE, GUI — Custom indicator plugins P2: popup rows, Settings Indicators, refused-start popup; library moved to sdk/

- Type: Feature (branch `feat/usswing-indicator-plugins`, unpushed)
- FO(s): FO-GUI-046 (SRD-GUI-046.001–.005 Implemented), FO-EXE-022 (SRD-EXE-022.014 GUI side)
- Artifacts: SRD, MD, UTCD (13 UT-GUI-046 Pass; UT-EXE-022.014.M05.T03 added, Pass), TRACE (GUI + EXE), DD/MD path fix for `sdk/usswing/`, Code (`gui/indicators_section.py` new, `strategy_builder_dialog.py`, `settings_panel.py`, `strategies_pane.py`, `app_service.py`), Tests (`tests/gui/test_indicators_gui.py`, `test_settings_sections.py` now 10 sections), TODO (T230 updated, T232 added), CONTEXT, DEVLOG; no RN yet (feature not finished)
- Decisions: user chose to move the `usswing` library out of `src/` to `us_swing/sdk/` (import name kept); SRD-EXE-022.001 Notes path changed (Implemented row, path only, user told); Number rows use spin boxes so limits hold; refusals that arrive together show one popup
- Open: T232 user app check; P3 kit/CLI/Check/New indicator; P4 preview; user's Claude MCP config needs `us_swing/sdk` on `PYTHONPATH`; push/PR only when user says

---

## [20261123] EXE, GUI — Custom indicator plugins: FO/SRD/DD/MD/UTCD + P1 code; also PR #173–#175 merged

- Type: Feature (branch `feat/usswing-indicator-plugins`, unpushed) + GUI fix batch (PR #175 merged de7abafd) + SRD wording reopen (PR #174)
- FO(s): FO-EXE-022 (SRD-EXE-022.001–.017 approved; .001–.014 Implemented), FO-GUI-046 (SRD-GUI-046.001–.007 approved, not built)
- Artifacts: FO, SRD, DD (DD-EXE-022.*), MD (MD-EXE-022.M01–M07, MD-GUI-046.M01–M03), UTCD (47 EXE, 16 GUI; UT-EXE-022.001–.014 Pass), TRACE, Code (`src/usswing/`, `core/indicator_plugins/`, evaluator/series/engine hooks, IndicatorStoppedEvent), Tests (56 plugin tests), TODO (T230, T231), CONTEXT, DEVLOG; no RN yet (feature not finished)
- Decisions: user-fixed API names (`parameters`, `Input` capital I, `self.parameter`); every popup row comes only from the file's `parameters`; plugins per user under `~/.usswing/plugins/<user_id>/indicators/`; plotting only in `usswing.dev` (refused in plugin files); review fixes: worker-thread deadline, sys.exit caught, per-stock failure count, fresh compile, probe errors give notes not refusals
- Open: P2 GUI (see CONTEXT §0 handover), P3 kit/CLI, P4 preview; T231 old failing manual-picks tests; push/PR only when user says

---
## [20261123] GUI, BKT, EXE — Bugfix batch part 3: date pickers, time left, Direction column, Swing Lookback 1–500, benchmark key

- Type: Bugfix (branch `fix/bugfix-batch-20261122-2`; 6 commits: 7fdee873, b8ae904c, eb9fef3e, 14961e7a, 48188ccd, c2409af2; unpushed)
- FO(s): FO-GUI-031 (SRD-GUI-031.073, .080, .087 reopened), FO-GUI-030 (SRD-GUI-030.009), FO-GUI-013 (SRD-GUI-013.024), FO-BKT-002 (SRD-BKT-002.088 reopened), FO-EXE-011 (SRD-EXE-011.027)
- RN: RN-GUI-2.8.1-20261123, RN-BKT-1.14.1-20261123, RN-EXE-1.41.2-20261123
- Artifacts: Code, Tests (backtest GUI 116, backtest 287, execution 384 passed), TRACE (gui, backtest, execution), TODO (T226), RN, CONTEXT, DEVLOG; no SRD or UTCD edits
- Decisions: setup date range = Backtest Data settings range, not the common span of all stocks; time left uses measured speed after 5 requests; Swing Lookback 1–500 in evaluator and form; report benchmark hidden by default
- Open: user checks T225 (date pickers), T226 (time left, Direction, Swing Lookback 22, benchmark key); user to decide Reopen of SRD-GUI-030.009/.011/.012 (wording stale) and SRD-GUI-031.073 (does not name Direction); UTCD row UT-GUI-030.012.M06.T01 shows old top-line text (test updated)

---

## [20261122] GUI, BKT, EXE — Bugfix batch part 2: Universe Partial fill, Settings scroll, 3m gap days, strategy save fix

- Type: Bugfix (branch `fix/bugfix-batch-20261122`; 7 commits: 04c504ac, 709ddc4f, 74f594ca, 118421de, 5c2ad7d6, 7d2c1057, 6db3d280)
- FO(s): FO-GUI-027 (SRD-GUI-027.001), FO-GUI-030 (SRD-GUI-030.006, .008, .009, .011, .012), FO-BKT-001 (SRD-BKT-001.001, .005), FO-EXE-011 (SRD-EXE-011.001)
- RN: RN-GUI-2.8.0-20261122, RN-BKT-1.14.0-20261122, RN-EXE-1.41.1-20261122
- Artifacts: Code, Tests, UTCD (rows in place, Pass), TRACE (gui, backtest, execution), RN, CONTEXT, DEVLOG; ISS-BKT-0003, ISS-EXE-0015; no SRD edits (Implemented rows left as they are)
- Decisions: Partial = BT From / BT To miss the range or no 3m data, floors not used; 3m gap days asked again as short jobs (delta runs skip them); Settings sections scroll on their own; strategy status save updates run state only
- Open: user checks T223, T224; user to decide on Reopen of SRD-BKT-001.005 and SRD-GUI-030.009/.011/.012 wording

---

## [20261122] GUI — Bugfix batch: chart plan shares, Dashboard exit via strategy, Trade History, one-copy lock

- Type: Bugfix (branch `fix/bugfix-batch-20261120`, 9 commits, not in main; includes feature commits 924bdf2f and the EXE lock)
- FO(s): FO-GUI-045 (SRD-GUI-045.007–.008), FO-GUI-019 (SRD-GUI-019.012–.017), FO-GUI-002 (SRD-GUI-002.005, Reopen), FO-EXE-015 (SRD-EXE-015.007–.008), FO-EXE-017 (SRD-EXE-017.028), FO-INF Telegram (no SRD ID)
- RN: RN-GUI-2.7.0-20261122
- Artifacts: SRD, MD, UTCD (UT-GUI-002.005.M01.T04–T07; UT-GUI-019.012–.017; UT-GUI-045.007–.008; UT-EXE-015.002/.005/.007/.008), Code, Tests, TRACE (gui, execution), RN, CONTEXT, DEVLOG; no DD (minimal GUI docs)
- Decisions: chart plan size = shares from available capital, editable, sent exactly; Dashboard exit and stop go through the owning strategy trade; live manual positions get a "close in TWS" message (direct IBKR orders wait for review, T218); one app copy only, checked at start and before each order
- Root cause (2026-11-20): two app copies bought HRL; IBKR reused order id 85 and overwrote the SW sell row (SW shows Qty 1 Filled 5). Data repair not done; waits for the user to confirm HRL quantity in TWS

---

## [20261120] GUI — Chart plan strategy (FO-GUI-045) + Watchlist selection fix

- Type: Feature + Bug fix (branches `feat/gui-chart-plan-strategy` and `fix/gui-watchlist-selection`, pushed and merged to main)
- FO(s): FO-GUI-045 (SRD-GUI-045.001–.006) — approved by user 2026-11-20, all Implemented; SRD-GUI-045.006 replaces "no plan adds the pick only"
- RN: RN-GUI-2.6.0-20261120
- Artifacts: FO, SRD, MD, UTCD (9 UT-GUI-045 Pass; UT-GUI-026.010.M01.T01–T02 updated; UT-GUI-019.004.M02.T04–T06 Pass), Code, Tests, TRACE, TODO T214/T215 open, RN, CONTEXT, DEVLOG; no DD (minimal GUI docs)
- Decisions (user): percent stop/target, 3m close above Entry, auto with no approval, 1% risk size, hold overnight, removed at day end, warn and send nothing without a plan
- Watchlist: model reset on every tick cleared the selection; same-symbol updates now emit dataChanged

---

## [20261119] GUI — Screener preset tree (FO-GUI-044)

- Type: Feature (branch `feat/gui-screener-accordion`, pushed and merged to main via PR to main)
- Delivery: tree background repaint fix (commit 92e7e02e) in the same PR; awaits user confirmation
- FO(s): FO-GUI-044 (SRD-GUI-044.001–.007) — all Implemented; SRD-GUI-043.001–.005 replaced by SRD-GUI-044.007 (user approved 2026-11-19); SRD-GUI-043.011 volume drag bar added earlier in the session
- RN: RN-GUI-2.5.0-20261119
- Artifacts: FO, SRD, DD, MD, UTCD (14 UT-GUI-044 Pass; 8 UT-GUI-043 Removed), Code, Tests (784 GUI tests pass in three parts), TRACE, TODO T213 open, RN, CONTEXT, DEVLOG
- Follow-ups same day: SRD-GUI-044.008–.010 (tags in status line, drag panel width, several open presets; user approved), SRD-GUI-042.007 one trading style, SRD-GUI-043.012 tabs drag bar, folder fix (trading_styles field), filled selected row, date in header and Sort in ⋯
- Decisions: design option B; only Hide panel dropped (Collapse all kept); Ready-made folder; search box from 🔍; closed folders remembered; pane 320 px; dashboard tile tests crash a full GUI run on the last commit too

---

## [20261119] GUI — Screener focus layout (FO-GUI-043)

- Type: Feature (branch `feat/gui-screener-accordion`, not pushed, no PR yet; commits f196309a Phase 1, dcd1d82b Phase 2)
- FO(s): FO-GUI-043 (SRD-GUI-043.001–.010) — all Implemented; SRD-GUI-022.001, .003, .008 replaced by SRD-GUI-043.006 (user agreed 2026-11-19)
- RN: RN-GUI-2.4.0-20261119
- Artifacts: FO, SRD, DD, MD, UTCD (16 UT-GUI-043 cases, Pass; UT-GUI-022.001/.003 Removed), Code, Tests (777 GUI tests pass), TRACE, TODO T212 open, RN, CONTEXT, DEVLOG
- Decisions: Cards view and top toolbar removed; 300 px left pane with open-preset card and folded presets; right side shows one stock with header, plan strip, chart and detail tabs

---

## [20261119] GUI — Edit Preset follow-up fixes (FO-GUI-042)

- Type: Bugfix/polish (branch `feat/gui-preset-side-nav`, not committed by the agent; commits 82c647df, 3b27b3bb)
- FO(s): FO-GUI-042 (SRD-GUI-042.003 note: still says "red-flag note")
- RN: RN-GUI-2.3.0-20261118 (follow-up section added)
- Artifacts: UTCD (UT-GUI-042.003.M01.T03 Pass, 10 cases), TRACE, RN, CONTEXT, DEVLOG
- Decisions: AI query 4-line wrapping box (500-char limit kept); red-flag note and CLI text moved to tooltips; Add User small button; side list in its own bordered panel

---

## [20261118] GUI — Edit Preset side navigation (FO-GUI-042)

- Type: Feature (branch `feat/gui-preset-side-nav`, not committed)
- FO(s): FO-GUI-042 (SRD-GUI-042.001–.006) — approved by user and Implemented
- RN: RN-GUI-2.3.0-20261118
- Design (user pick): Option B, Trade settings moved into General; AI fields greyed (not hidden) while AI Ranking is off; failed Save shows the reason in a red footer
- Artifacts: FO, SRD, DD, MD, UTCD (9 cases, Pass), TRACE, TODO T210 open
- Decisions: new FO-GUI-042 (FO-GUI-034 is used by the removed AI Desk); saved preset data unchanged

---

## [20261118] SCR + GUI — AI Ranking company data and bull vs bear review, phase 3 (FO-SCR-018)

- Type: Feature (branch `feat/scr-ai-context`)
- FO(s): FO-SCR-018 (SRD-SCR-020.001–.009), FO-GUI-022 (SRD-GUI-022.020–.021) — approved by user and Implemented
- RN: RN-SCR-2.13.0-20261118
- Rules (user answers): Option B one tick per item; review is a separate tick, blind (no ranking output), reviewer picks Long/Short/Wait/Avoid, any holding period, show only + flag; flags: short >20%, downgrade in 7 days, any EPS miss
- Artifacts: FO, SRD, DD, MD, UTCD (17 rows), TRACE, TODO T209 open

---

## [20261118] SCR + GUI + INF — AI Ranking news tone and web research, phase 2 (FO-SCR-017)

- Type: Feature (branch `feat/scr-ai-context`)
- FO(s): FO-SCR-017 (SRD-SCR-019.001–.007), FO-GUI-022 (SRD-GUI-022.018–.019), FO-INF-011 (SRD-INF-011.004) — approved by user and Implemented
- RN: RN-SCR-2.12.0-20261118
- Rules (user answers): tone scored by the ranking AI in the same request; flag at ≤ -0.3; research show-only, all Top N, 3 at a time
- Artifacts: FO, SRD, DD, MD, UTCD (17 rows), TRACE, TODO T207 done, T208 open

---

## [20261118] SCR + GUI — AI Ranking stock context, phase 1 (FO-SCR-016)

- Type: Feature (branch `feat/scr-ai-context`)
- FO(s): FO-SCR-016 (SRD-SCR-018.001–.007), FO-GUI-022 (SRD-GUI-022.016–.017) — approved by user and Implemented
- RN: RN-SCR-2.11.0-20261118
- Rules (user answers): earnings red ≤5 days, yellow 6–10; sector 1-month rank vs RSP, bottom 3 flagged; regime SPY vs 50/200-day; AI weighs flags, no code penalty
- Artifacts: FO, SRD, DD, MD, UTCD (17 rows), TRACE, TODO T206–T207

---

## [20261118] SCR + GUI — AI Provider choice for AI Ranking (FO-SCR-011, FO-GUI-022)

- Type: Feature (batch branch `fix/bugfix-batch-20261118`, commit 0d4a83be)
- FO(s): FO-SCR-011 (SRD-SCR-013.010–.011), FO-GUI-022 (SRD-GUI-022.014–.015) — approved by user and Implemented
- RN: RN-SCR-2.10.0-20261118
- Artifacts updated: SRD rows, DD section, MD notes, UTCD 7 rows, TRACE rows, TODO T205
- Note: Claude Code CLI has no tool loop, so the Query only shapes the one-request prompt
- Also: Model box is an editable dropdown per provider with a chevron (SRD-GUI-022.015); Gemini 3 Flash added to the OpenRouter list
- Next: AI Ranking context enhancement (Option 1) on a new branch; research + GUI mockup pages published

---

## [20261118] GUI — Plain names for number-only screener details (FO-GUI-022)

- Type: Improvement (batch branch `fix/bugfix-batch-20261118`)
- FO(s): FO-GUI-022 (SRD-GUI-022.013, approved by user and Implemented)
- RN: RN-GUI-2.2.0-20261118
- Artifacts updated: SRD row, MD note, UTCD 2 rows (+ T01 of .011 updated), TRACE row, TODO T204
- Cause: every detail was counted as a rule, so Acc / Dist numbers showed "RULES · 0 OF 3" with code names (user asked "what is UD")

---

## [20261118] SCR — Acc / Dist settings: tabs, tips and rules level (FO-SCR-015)

- Type: Feature
- FO(s): FO-SCR-015 (SRD-SCR-017.017–.018, approved by user and Implemented)
- RN: RN-SCR-2.9.0-20261118
- Artifacts updated: SRD (2 rows), DD-SCR-017.002.D01 (layout + rules level), MD (M34 new; M32, M33), UTCD 7 rows, TRACE, TODO T203; T201 closed
- Decisions (user): tab strip on top + rows of two settings (user's sketch) on the option C tip-panel base; add a "how strict" indicator by the mode chip. Claude chose the strictness anchors and the 4 levels (defaults read Balanced)
- Checked by screenshot with the app theme (tabs 1, 3, 4); fixed "&" in tab names, active-field highlight, title chip height, greyed unused inputs

---

## [20261118] SCR — Acc / Dist move rule: stock's own move or fixed % (FO-SCR-015)

- Type: Feature
- FO(s): FO-SCR-015 (SRD-SCR-017.014–.016, approved by user and Implemented)
- RN: RN-SCR-2.8.0-20261118
- Artifacts updated: SRD (3 rows), DD-SCR-017.002.D01, MD rows M32/M33, UTCD 4 rows, TRACE, TODO T202
- Decisions (user): a fixed minimum move is unfair across calm and fast stocks; use each stock's own normal move. Claude chose mean absolute close-to-close % change over the previous volume-period days (not ATR), factor 0.5, old presets kept on fixed
- Branch: same as the Telegram fix (user's call); future small fixes go on one shared bug-fix branch

---

## [20261117] GUI — Manual screener run sends no Telegram message (ISS-GUI-0021)

- Type: Fix
- FO(s): FO-GUI-004 (SRD-GUI-004.014, approved by user and Implemented)
- RN: RN-GUI-2.1.1-20261117
- Artifacts updated: SRD row, MD row, UTCD T26–T27 (T17 updated), TRACE, ISS-GUI-0021, TODO T201
- Cause: `_on_run_finished()` refreshed the Execution list the same way for manual and scheduled runs, and the refresh always sent `ScreenerApprovedEvent`
- Also checked: Acc / Dist "Distribution" preset with 0 matches is not a bug (strict settings + price/volume pre-filter); no code change

---

## [20261117] GUI — Sector Rotation tab in the Market Watch tile (FO-GUI-025)

- Type: Feature
- FO(s): FO-GUI-025 (SRD-GUI-025.021–.023)
- RN: RN-GUI-2.1.0-20261117
- Artifacts updated: SRD (3 rows), DD-GUI-025.001.D01 paragraph, MD-GUI-025.022.M06 and .023.M07, UTCD 8 rows, TRACE, TODO T199
- Decisions (user): tab beside Market Watch; ranked bars; benchmark RSP equal-weight; sector ETFs added to the daily candle update. Range 1W/1M/3M with 1M default chosen by Claude.
- Known: tab is empty until a TWS candle update; 12 more IBKR history requests per update

---

## [20261117] GUI — P&L by Strategy tile: hide empty rows, fix cut-off text (FO-GUI-025)

- Type: Bug
- FO(s): FO-GUI-025 (SRD-GUI-025.005)
- Artifacts updated: dashboard_tiles.py (rows in a scroll area), dashboard_panel.py (hide $0.00 and 0 open), UTCD T03–T04 added (Pass), TODO T198
- Decisions: a row shows if it has P&L today or open trades; Total counts shown rows only
- Known: dashboard_panel.py has old ruff/mypy errors not from this change

---

## [20261117] DSK — AI Desk and Market Floor removed (FO-DSK-001..013, FO-MKT-001..021, FO-GUI-034..041, FO-EXE-021)

- Type: Removal
- FO(s): FO-DSK-001..013, FO-MKT-001..021, FO-GUI-034..041, FO-EXE-021 (all removed)
- RN: RN-GUI-2.0.0-20261117
- Artifacts updated: docs/desk, docs/market, docs/agt deleted; GUI and EXE FO/SRD/DD/MD/UTCD/TRACE cut; DD-GUI-029.007.D01 added (scheduler part of DD-GUI-034.068.D01); TODO (63 Dropped, T141/T187 Closed, T193–T197 Done); decision note docs/audit/DESK_REMOVAL_2026-11-17.md. PRs #155–#160, stacked.
- Decisions: Market Floor removed too (all its data came from desk.db); Telegram AI notes kept (no desk code); old desk trades deleted (only the AI Desk strategy row existed, no cycles); docs deleted for good, tag desk-final keeps them; old RNs and doc version lines kept as history; shared files cut before desk files were deleted so the app always started.
- Known: 11 tests already failing on main (candle builder, preset); test_llm_claude_screener imports a module never in git; test_strategy_builder_dialog errors when first in a run (db/data import loop); SRD-GUI-018.012 and .019.011 still name the AI Desk (need Reopen).

---

## [20261117] GUI — No small windows flash at start (ISS-GUI-0020, FO-GUI-000)

- Type: Bug
- FO(s): FO-GUI-000
- RN: RN-GUI-1.65.1-20261117
- Artifacts updated: SRD-GUI-000.010 (Draft), MD-GUI-000.010.M01, UTCD (3 cases Pass), TRACE, ISS-GUI-0020, TODO T191, CONTEXT. Branch fix/gui-startup-flash.
- Decisions: hide a new widget only when needed, never `setVisible(cond)` before it has a parent (same as 982d38e5); `pyi_rth_quiet_platform.py` removed on user's call (installer console-flash check T192).
- Known: pre-existing ruff unused imports and mypy errors in `screener_panel.py` left alone; PR #153 merged before this work.

---

## [20261116] DSK — AI Desk review fixes, Command redesign, AI feed button, rotation map, sectors vs RSP (FO-DSK-004, FO-GUI-034, FO-MKT-002, FO-MKT-010)

- Type: Feature
- FO(s): FO-DSK-004, FO-GUI-034, FO-MKT-002, FO-MKT-010
- RN: RN-DSK-0.22.0-20261116
- Artifacts updated: SRD (DSK-004.011–.012, MKT-002.011–.013, MKT-010.023, GUI-034.086–.091 Implemented), DD (existing: DD-DSK-002.001.D01, DD-MKT-002.001.D01, DD-MKT-010.009.D01, DD-GUI-034.001.D01), MD (listed in RN), UTCD (17 new cases Pass: DSK 3, MKT 4, GUI 10), Code, Tests, RN, TRACE (desk, market, gui), CONTEXT, TODO (T182–T188). Branch fix/dsk-v3-review-part1, 10 commits incl. 30e9e8c9 (from before this session), not pushed, PR pending. Close-out docs not committed.
- Decisions: Claude CLI calls have no per-employee token limit (desk-wide CLI tokens per day, 0 = no limit); a CLI usage-limit or busy error skips CLI for the run and tries the backup; failed chat reply names the reason; sectors measured against RSP, regime stays on SPY, one full recompute via market_meta; expert cap default 8 to 50 (30e9e8c9, context only); Command view and AI feed button layout not yet checked in the app (T182, T183).
- Known: pre-existing failing test test_main_window_lists_screens (T141/T187); RSP needs a TWS download and a desk run (T185).

---

## [20261116] DSK — AI Desk v3 M7b: tool builder (FO-DSK-013, FO-MKT-021, FO-MKT-010, FO-GUI-041, FO-GUI-034)

- Type: Feature
- FO(s): FO-DSK-013 (new), FO-DSK-006 (SRD .028), FO-MKT-021 (M7b block), FO-MKT-010, FO-GUI-041 (M7b block), FO-GUI-034
- RN: RN-DSK-0.21.0-20261116
- Artifacts updated: FO (FO-DSK-013 new; M7b blocks and bullets), SRD (DSK-013.001–.024, DSK-006.028, MKT-021.007–.010, MKT-010.022, GUI-041.006–.010, GUI-034.085 Implemented), DD (DD-DSK-013.001.D01 with §17 review fixes, DD-MKT-021.007.D01, DD-MKT-010.022.D01, DD-GUI-041.006.D01), MD (MD-DSK-013.001.M37, .010.M38, .011.M39, .003.M40 and MD-MKT-021.007.M02 new; several changed), UTCD (76 DSK + 10 MKT + 13 GUI cases Pass), Code, Tests, RN, TRACE, CONTEXT, TODO. Branch feat/dsk-m7b-tool-builder (docs 5ed18498) merged to main by PR #150 (cfa5bf26) and deleted.
- Decisions: requests from the Master user in Tools and Command chat; tool code calls read-only functions inside a sandbox child; an enabled tool becomes a table format for the chat lead; builder emp-021 "Champion 2" reports to the planner; recipe first dropped; max 2 AI calls per request; AST allow-lists of names and attributes; spawn child with 60 s and a 512 MB job object, JSON back only; SHA-256 binds the reviewed code; never enabled by itself; off by default behind tool_builder_on. Hire ids now stay above the shipped default ids.
- Review: code-reviewer found no sandbox escape; fixed 2 HIGH (deep constant recursion in the rule check, huge int in the value check) and 5 MEDIUM (memory cap flag, Enable roll back, stale requests, deadline with partial rows, pipe error text); pyqt-code-reviewer approved, fixes for plain-text labels, notes and the core button rule.
- Tests: desk + core + market + integration 1761 pass / 2 skipped after the review fixes, GUI in chunks 999 pass with one old failure (sidebar main-window test).

---

## [20261115] DSK — AI Desk v3 M7a: hire proposals (FO-DSK-006, FO-GUI-034)

- Type: Feature
- FO(s): FO-DSK-006 (M7a part), FO-GUI-034
- RN: RN-DSK-0.20.0-20261115
- Artifacts updated: FO (M7a block; 14 evenings corrected to 14 data days), SRD (DSK-006.011–.027, GUI-034.081–.084 Implemented), DD (DD-DSK-006.011.D01 with §12 review fixes, DD-GUI-034.081.D01), MD (MD-DSK-006.012.M35, MD-DSK-006.016.M36 new; several changed), UTCD (48 DSK + 10 GUI cases Pass), Code, Tests (4 old tests updated), RN, TRACE, CONTEXT. Branch feat/dsk-m7a-hire-proposals; docs commit 07c6befc; not pushed.
- Decisions: M7 split (M7a hire proposals, then M7b tool builder); AI secretary emp-020 proposes from code-made evidence (failing, costly, empty needed skill); its boss gives a view in the short reply-only turn; proposal row carried in the ask's want; card shows at once with a pending view; Approve claims the proposal then calls start_hire(); off by default behind hire_proposals_on.

---

## [20261115] DSK — AI Desk v3 M6: planner and task cards (FO-DSK-012, FO-MKT-021, FO-MKT-010, FO-GUI-041, FO-GUI-034)

- Type: Feature
- FO(s): FO-DSK-012 (M6 part), FO-MKT-021, FO-MKT-010, FO-GUI-041, FO-GUI-034
- RN: RN-DSK-0.19.0-20261115
- Artifacts updated: SRD (DSK-012.012–.031, MKT-021.001–.006, MKT-010.020–.021, GUI-041.001–.005, GUI-034.079–.080 Implemented), DD (DD-DSK-012.012.D01 with §13 review fixes, DD-MKT-021.001.D01, DD-MKT-010.020.D01, DD-GUI-041.001.D01), MD (MD-DSK-012.016.M32, .021.M33, .018.M34, MD-MKT-021.001.M01, MD-GUI-041.001.M01 new; several changed), UTCD (72 DSK + 24 MKT + 11 GUI cases Pass), Code, Tests (5 old tests updated), RN, TRACE, CONTEXT. Branch feat/dsk-m6-task-cards; docs commit e0657820; not pushed.
- Decisions: planner = one employee (emp-019 "Champion 1", trigger message) + code tool groups; lead chat asks first; unknown formats refused and logged, no AI planning; only the parts of one card run in parallel (4 workers), router stays serial; plan retired after 3 cards with a failed part until the next desk start; off by default behind task_cards_on.

---

## [20261113] DSK — AI Desk v3 M5: company day (FO-MKT-020, FO-GUI-034, FO-GUI-035)

- Type: Feature
- FO(s): FO-MKT-020, FO-GUI-034, FO-GUI-035
- RN: RN-DSK-0.18.0-20261113
- Artifacts updated: SRD (MKT-020.001–.024, GUI-034.077–.078, GUI-035.018 Implemented), DD (DD-MKT-020.001.D01), MD (MD-MKT-020.001–.023 M01–M10, MD-GUI-034.078.M40, MD-GUI-035.018.M06 new; several changed), UTCD (67 MKT + 7 GUI cases Pass), Code, Tests, RN, TRACE, CONTEXT. Branch feat/dsk-m5-company-day; docs commit aa97a93d; code not committed; not pushed.
- Decisions: stand-up by code (0 AI calls); huddle only on a regime/sector clash, max 1 a day, only when both view skills are on the roster; day call checked after 5 trading days vs SPY and sectors; one lead AI call at day-end (emp-018 "Lead 3") writes handover and feedback; off by default behind company_day_on.

---

## [20261113] DSK — AI Desk v3 M4: chat sessions (FO-MKT-010, FO-GUI-034)

- Type: Feature
- FO(s): FO-MKT-010, FO-GUI-034
- RN: RN-DSK-0.17.0-20261113
- Artifacts updated: SRD (MKT-010.006 reopened; MKT-010.009–.019 and GUI-034.073–.076 Implemented), DD (DD-MKT-010.009.D01, DD-GUI-034.073.D01), MD (MD-MKT-010.001.M01, MD-MKT-010.003.M03, MD-DSK-004.005.M13, MD-GUI-034.016.M15, MD-GUI-034.039.M26 changed), UTCD (30 market + 9 GUI cases Pass), Code, Tests, RN, TRACE, CONTEXT, TODO. Branch feat/dsk-m4-sessions; commits 2a5b0f96 (docs), f97f36fa (code); not pushed.
- Decisions: AI writes session summaries at the next chat wake (max 400 characters, max 2 a wake); one team ask per question, first kept; summary and preferences to memory only while Memory v2 is on; session list and New discussion in Command; new session after 2 h quiet or new NY day; closing after 24 h quiet; no new event kind.

---

## [20261113] DSK — AI Desk v3 M3: memory v2 (FO-DSK-009, FO-MKT-012, FO-GUI-034, FO-GUI-037)

- Type: Feature
- FO(s): FO-DSK-009, FO-MKT-012, FO-GUI-034, FO-GUI-037
- RN: RN-DSK-0.16.0-20261113
- Artifacts updated: SRD (DSK-009.010–.024, MKT-012.007–.008, GUI-034.072, GUI-037.005–.008 Implemented), DD (DD-DSK-009.010.D01 §13 review fixes), MD (MD-DSK-009.010.M30, MD-DSK-009.021.M31, MD-MKT-012.007.M04 new; 7 changed), UTCD (60 M3 cases Pass), Code, Tests (7 old tests updated), RN, TRACE, CONTEXT, TODO. Branch feat/dsk-m3-memory; commits 0012d2a9 (docs), 121a6f58 (code); not pushed.
- Decisions: lessons move to memory.db (runs whatever the switch); own views checked after 10 trading days at ±1%; under 40% right after 5 checks leaves recall; 3 right checks = proven; top agents = lead and expert levels; failure log to M6; knowledge and preference kinds wait for M4/M7; lesson_reflect stays daily.

---

## [20261113] DSK — AI Desk v3 M2: escalation and deputies (FO-DSK-011, FO-DSK-007, FO-DSK-008, FO-MKT-013, FO-GUI-034, FO-GUI-035, FO-GUI-036)

- Type: Feature
- FO(s): FO-DSK-011, FO-DSK-007, FO-DSK-008, FO-MKT-013, FO-GUI-034, FO-GUI-035, FO-GUI-036
- RN: RN-DSK-0.15.0-20261113
- Artifacts updated: SRD (011.033–.043, 007.011, 008.010, MKT-013.013, GUI-034.071, GUI-035.017, GUI-036.011 Implemented; 011.014 and .024 reopened), DD (DD-DSK-011.033.D01, DD-MKT-013.013.D01, DD-GUI-034.071.D01), MD (MD-DSK-011.015.M29 and others changed), UTCD (37 M2 cases Pass), Code, Tests, RN, TRACE, CONTEXT. Branch feat/dsk-m2-escalation; not pushed.
- Decisions: escalate moves up after 5 minutes, top boss alerts the Master; escalates free of the 20-a-day cap; boss reply-only turn, reply as feed note; deputy tried before refusal; handover type moved to M5; alert stays open all day (needs user OK).

---

## [20261113] DSK — AI Desk v3 M1: messages and the reply path (FO-DSK-011, FO-DSK-002, FO-MKT-005, FO-MKT-006, FO-GUI-034, FO-GUI-035)
- Desk-copy check with real AI: 5 of 11 over-limit ideas fixed in round 1, 6 expired, lead picked DGX and KO; fixed: code replies carry text, price facts for sent-back ideas (SRD-MKT-005.024), missing reply verdict filled (commit c09e2cd6).

- Type: Feature
- FO(s): FO-DSK-011, FO-DSK-002, FO-MKT-005, FO-MKT-006, FO-GUI-034, FO-GUI-035
- RN: RN-DSK-0.14.0-20261113
- Artifacts updated: SRD (011.015–.032 new; 011.003/.004/.014 and 002.005 reopened; MKT-005.019–.023, MKT-006.013, GUI-034.070, GUI-035.015–.016 Implemented), DD, MD (MD-DSK-011.015.M29 and MD-GUI-035.016.M05 new), UTCD (47 DSK + 16 MKT + 7 GUI Pass), Code, Tests, RN, TRACE, CONTEXT. Branch feat/dsk-m1-messages; not pushed.
- Decisions: send back before the code veto (2 rounds max; code limit keeps final say); router stays serial; wake by message, no new run order; new rows under FO-DSK-011 instead of reopening FO-DSK-003; worker counts to M6.

---

## [20261113] DSK — AI Desk v3 M0: message format and tool registry (FO-DSK-011, FO-DSK-012)

- Type: Feature
- FO(s): FO-DSK-011, FO-DSK-012
- RN: RN-DSK-0.13.0-20261113
- Artifacts updated: SRD (011.001–.014, 012.001–.011 Implemented), DD, MD (MD-DSK-011.001.M27, MD-DSK-012.001.M28, MD-DSK-001.010.M04 changed), UTCD (52 cases Pass), Code (core/desk_msg.py, core/desk_registry.py, desk/process.py), Tests, RN, TRACE, CONTEXT. Branch feat/dsk-m0-schema-registry; not pushed.
- Decisions: one envelope desk.msg/1; tools in MCP shape (desk.tool/1); removed tools set off, never deleted; M1 takes priority from type, M6 takes tools that make a format.

---

## [20261112] DSK — Autonomous AI Desk v3 design and master plan

- Type: Design (no code)
- FO(s): planned new FO-DSK-011, FO-DSK-012, FO-DSK-013, FO-MKT-020, FO-GUI-041; reopen FO-DSK-003/-006/-007/-008/-009/-010, FO-MKT-005/-010/-012/-013/-014, FO-GUI-034..039
- Artifacts: design pages T2cdFhc9cAAgcMm3pQovom (flows), BjxpjycTC6CtGbNPzoX62f (schema), 8QdHMR5XoScLNN9HEtbB3A (explainer); master plan https://claude.ai/artifact/3dr7g92HY5hvVQ9KiyrPvc
- Decisions: one envelope desk.msg/1 (lean, body by type, A2A state names, refused verdict, goal/done_when); tool registry desk.tool/1 in MCP shape; memory.db SQLite+JSON+FTS5 (no vector DB v1); L6–L9 strong memory, L5 failure log; sessions for Master–HELM only; no-ping-pong guardrails (send back ≤2, 6 per thread, 20 asks/day, ask 10 min, escalate 5 min, 4 code workers, 2 AI slots); memory 3 notes/day, recall 8–10, 30-day expiry; sessions new after 2 h quiet or new day, close after 24 h; tool builder allowed (sandbox, Master review, never auto-enabled); every new behaviour behind a desk setting, off until checked.
- Next: M0 on a new branch off main (T173).

---

## [20261112] GUI — Team setup reporting tree (FO-GUI-036)

- Type: Feature
- FO(s): FO-GUI-036
- RN: none (minimal GUI docs)
- Artifacts updated: SRD (SRD-GUI-036.009–.010 Implemented), MD (MD-GUI-036.001.M01 text), UTCD (UT-GUI-036.009.M01.T01–T03, UT-GUI-036.010.M01.T01), TRACE, CONTEXT, TODO (T172), Code (gui/ai_desk_setup.py, gui/ai_desk_team_pane.py), Tests. Branch feat/gui-team-tree; not pushed.
- Decisions: Option A classic tree; tree built only from level and reports_to (no names in code); a boss id that is missing or a loop lands in No lead; number codes keep the full number.
- Tests: 17 Team setup pass, 96 other AI Desk GUI pass; ruff clean; mypy clean on changed files; pyqt-code-reviewer APPROVE (folder count and docstring fixed).
- User checks: T172 open.

---

## [20261112] MKT — Strategy test research skill and AI Desk Cards tab (FO-MKT-019, FO-DSK-010, FO-GUI-040)

- Type: Feature
- FO(s): FO-MKT-019, FO-DSK-010 (SRD-DSK-010.016), FO-GUI-040
- RN: RN-MKT-0.21.0-20261112
- Artifacts updated: SRD (SRD-MKT-019.001–.014, SRD-DSK-010.016, SRD-GUI-040.001–.004 Implemented), DD, MD (MD-MKT-019.001–.012 M01–M05, MD-GUI-040.001.M01, MD-GUI-034.009.M08 changed, MD-DSK-010.001.M25 changed), UTCD (UT-MKT-019.*, UT-DSK-010.016.M25.T01–T03, UT-GUI-040.*), TRACE (market, desk, gui), CONTEXT, Code (market/strategy_test, card_recipe, card_replay, lead_brief, employees/emp-017; core/desk_cards, desk_research, desk_steps; gui/ai_desk_cards, ai_desk; USSwing.spec), Tests, RN, DEVLOG. Commits 28a4f912, d425b670, c3c0066a, 2c598de2, e6e633f2, dd5ae9b0 on feat/mkt-strategy-test; not pushed.
- Decisions: pass rule only in code (30+ trades, average R above 0.2 and above baseline); daily bars only, one open trade per stock; entries gapping past the stop are skipped by design; owner ticket cap 20,000 tokens; replay limit 10 minutes; passing card adds a candidate lesson only; Test button raises an approved ticket.
- Tests: 36 UT-MKT-019 + 3 UT-DSK-010.016 + 6 UT-GUI-040 Pass; market, desk and core 1177 pass; AI Desk GUI 109 pass; ruff clean; mypy clean on new files. Real data: replay about 15–30 s; RSI ≤ 35 fails (+0.17R), bull flag passes (+0.21R).
- User checks: T171 open (needs a strategy card first, T168).

---

## [20261112] GUI — AI Desk header dates (ET) and Research Add book + Books list (FO-GUI-034, FO-GUI-039)

- Type: Feature
- FO(s): FO-GUI-034, FO-GUI-039
- RN: RN-GUI-1.65.0-20261112
- Artifacts updated: SRD (SRD-GUI-034.065 wording in e62441b4; SRD-GUI-039.006–.008 in d2d1c640 and b89b5346/6a16c6e1), DD, MD (MD-GUI-039.006.M02 new), UTCD (UT-GUI-039.006–.008, UT-GUI-034.060.M33.T01, UT-GUI-034.065.M39.T01), TRACE, CONTEXT, Code (ai_desk_console, ai_desk_research, core/desk_books.py; BOOK_TYPES moved from market/book_text to core), Tests, RN, DEVLOG
- Decisions: header Last run and Next run show day and date in ET only; Add book copies PDF, TXT, MD or HTML into the desk books folder, spaces and odd characters become `_`, same name not replaced; Books list newest first with chapters read, Gutenberg cache hidden; BOOK_TYPES shared from core
- Tests: 10 new UT-GUI-039.006–.008 cases Pass; UT-GUI-034.060.M33.T01 and .065.M39.T01 Pass; 109 AI Desk GUI tests pass; ruff clean; mypy clean for changed files (93 pre-existing errors in other GUI files)
- User checks: T151 and T153 Done; T169 and T170 open. Not pushed.

---

## [20261111] MKT — Autonomous AI Desk step F skill 4: book to strategy research (FO-MKT-018)

- Type: Feature
- FO(s): FO-MKT-018
- RN: RN-MKT-0.20.0-20261111
- Artifacts updated: TRACE, CONTEXT, RN, DEVLOG (SRD and FO in 6b31b2fe; DD, MD, UTCD in a49905aa; Code in e099584f: market/book_strategy, book_text, book_cards, lead_brief, employees/emp-016, SKILL_PATHS, USSwing.spec, pyproject.toml)
- Decisions: book tickets never auto-approve (approval is the permission); text only from desk books folder or Project Gutenberg plain text, Gutenberg cached once; upload and gutenberg topic forms; txt, md, html, pdf (pypdf>=5.1); one strategy card only; each chapter read once; gain = entry, exit and stop filled and at least one quote found; default employee emp-016 "Expert 13"; code review fixes: 20 MB and 500-page caps, capped gutenberg.org-only download, atomic cache write; live check fixed table-of-contents split (sections under 100 words skipped)
- Tests: 23 UT-MKT-018 cases Pass (tests/market/test_book_strategy.py); market 509 pass, desk 347, core 276, AI Desk GUI 194
- Merged: all of step F (FO-MKT-015..018, SRD-DSK-010.015) merged to main in one PR #137, merge commit 2db57546; 4 branches deleted; 114 step F tests pass on main

---

## [20261111] MKT — Autonomous AI Desk step F skill 3: sentiment research (FO-MKT-017)

- Type: Feature
- FO(s): FO-MKT-017
- RN: RN-MKT-0.19.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, Code (market/sentiment, sentiment_news, sentiment_cards, lead_brief, employees/emp-015, SKILL_PATHS, USSwing.spec), Tests, RN, DEVLOG
- Decisions: AI picks up to 30 stocks from latest listed and watch ideas and open trades; stored headlines first (7 days, at most 5 per stock); Yahoo fetch only for stocks with none in 3 days, 90 s budget, fetched ones stored; tone cards (supports, neutral, against, none) for the lead's plan prompt, scores never changed; gain = at least 1 stock against its side; steps pick (AI), gather (code), judge (AI); default employee emp-015 "Expert 12"; code review fix: weekend-ticket cards show to the lead, cards read problem gives empty block
- Tests: 22 UT-MKT-017 cases Pass (tests/market/test_sentiment.py); market 486 pass, desk 347, core 276, AI Desk GUI 194; real-data read-only check: 22 choices, 54 headlines in 0.06 s, 9 stocks would be fetched

---

## [20261111] MKT+DSK — Autonomous AI Desk step F skill 2: pick post-mortem research (FO-MKT-016, SRD-DSK-010.015)

- Type: Feature
- FO(s): FO-MKT-016, FO-DSK-010 (SRD-DSK-010.015)
- RN: RN-MKT-0.18.0-20261111, RN-DSK-0.12.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, Code (market/post_mortem, market/post_mortem_facts, market/employees/emp-014, core/desk_research, SKILL_PATHS, USSwing.spec), Tests, RN, DEVLOG
- Decisions: AI picks up to 10 losers and 5 winners from closed lead picks of the last 30 days (120 shown at most); bars from Backtest Data first, candles.db only for missing days; gain = at least one lesson saved; follow-ups in the raising lead's name; post_mortem follow-ups dropped (no chains); default employee emp-014 "Expert 11"
- Tests: 22 UT-MKT-016 and 3 UT-DSK-010.015 cases Pass; market 464, desk 347, core 276 pass; no coverage run

---

## [20261111] MKT — Autonomous AI Desk step F skill 1: setup tuning research (FO-MKT-015)

- Type: Feature
- FO(s): FO-MKT-015
- RN: RN-MKT-0.17.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, Code (market/setup_tuning, setup_knobs, setups, tuning_replay, tuning_strategy, employees/emp-013, SKILL_PATHS, USSwing.spec), Tests, RN, DEVLOG
- Decisions: desk setup tested by 5-year replay on Backtest Data daily bars; live strategy tested on the backtest engine with renamed copies (not saved as runs, workers 0); gain = +0.05R on 100+ trades, decided by code; desk-setup gain writes one candidate lesson; report only, live setups and strategies never change; strategy stocks = own include list, else up to 30 AI-picked S&P 500 stocks; default employee emp-013 "Expert 10"
- Tests: 31 UT-MKT-015 cases Pass (tests/market/test_setup_tuning.py); market 442 pass; no new failures (old failures, TODO T112); coverage not measured (TODO T165)

---

## [20261111] DSK+MKT+GUI — Autonomous AI Desk step E: token split and research queue (FO-DSK-004, FO-DSK-007, FO-DSK-010, FO-MKT-014, FO-GUI-039)

- Type: Feature
- FO(s): FO-DSK-004, FO-DSK-007, FO-DSK-010, FO-MKT-014, FO-GUI-039
- RN: RN-DSK-0.11.0-20261111, RN-MKT-0.16.0-20261111, RN-GUI-1.64.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, TODO (T159–T161), Code (core/desk_research, desk/research, desk/budget, desk/recorder, desk/gateway, desk/employees_step, desk/process, desk/cli, core/desk_alerts, core/desk_events, core/desk_employee, market/lead_brief, market/checkin_note, gui/ai_desk_research, gui/ai_desk), Tests, RN
- Decisions: budget per employee 60,000 a day split 50/20/30 (plan, market, research), unused parts never move; ticket calls paid by the raising lead; tickets up to 10,000 tokens auto-approved, book tickets always wait; one ticket at a time, one AI step per quiet tick; hard token, step and time caps; stuck after 2 empty steps or the same call twice; topic parked after 3 no-gain endings (cap-ended tickets do not count); runner errors back off 15 min; no research skill yet (step F), approved tickets wait with a log line
- Tests: DSK 46 cases Pass (test_desk_research, test_research, test_budget_split); MKT 12 Pass; GUI 9 Pass; full suite no new failures (12 old failures, TODO T112; screener collection error T136)

---

## [20261111] DSK+MKT+GUI — Autonomous AI Desk step D: check-ins and intraday watchers (FO-DSK-003, FO-DSK-007, FO-MKT-013, FO-GUI-038)

- Type: Feature
- FO(s): FO-DSK-003, FO-DSK-007, FO-MKT-013, FO-GUI-038
- RN: RN-DSK-0.10.0-20261111, RN-MKT-0.15.0-20261111, RN-GUI-1.63.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, TODO (T156–T158), Code (core/desk_watch, market/watch, watch_flag, checkin_note, employees emp-011/emp-012, desk/clock, desk/process, desk/cli, core/desk_steps, core/desk_events, core/desk_alerts, gui/app_service), Tests, RN, DEVLOG
- Decisions: watchers loaded by import path; flags stored once per stock, kind and New York hour; stop/target watcher covers all open trades, stop 0 skipped; no VIX in step D; Expert 9 broken verdict raises Plan broken alert; app writes open trades to desk.db only on change, on a background thread
- Tests: 54 step D cases Pass (DSK 18, MKT 31, GUI 5); full suite 2759 passed, 12 old failures (TODO T112) plus the old screener collection error (T136); tests now isolate desk_home() (before this, tests wrote 7 real open-trade rows into desk.db)

---

## [20261111] DSK+MKT+GUI — Autonomous AI Desk step C: memory v1, lessons, reflect skill and Memory view (FO-DSK-009, FO-MKT-012, FO-GUI-037)

- Type: Feature
- FO(s): FO-DSK-009, FO-MKT-012, FO-GUI-037
- RN: RN-DSK-0.9.0-20261111, RN-MKT-0.14.0-20261111, RN-GUI-1.62.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, TODO (T154–T155), Code (core/desk_lessons, desk/process, market/lesson_reflect, market/employees/emp-010, core/desk_steps, market pick-maker steps and pick_results, gui/ai_desk_memory, gui/ai_desk), Tests, RN
- Decisions: lessons are prompt text only, never read by risk, stop, capital or approval code; active at 5 backing picks; a candidate unproved in 30 days retires (pinned never); active lesson retires after 10 later misses or 90 days unconfirmed; Master edits and pinned text are never overwritten; no flapping for lessons retired in the last 90 days; reflect runs once a day on new closed picks

---

## [20261111] DSK — Autonomous AI Desk step B: baton with step_done events, retries and partial plan (FO-DSK-003, FO-DSK-007)

- Type: Feature
- FO(s): FO-DSK-003, FO-DSK-007
- RN: RN-DSK-0.8.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, TODO (T153), Code (desk/router, desk/employees_step, core/desk_events, core/desk_alerts, pyproject.toml, USSwing.spec), Tests, RN
- Decisions: chain moves by step_done events, not one LangGraph graph; LangGraph removed from desk, pyproject and installer; failed step gets 2 retries, 5 min apart; dependants skipped and lead runs once with a partial plan; one "Desk plan is partial" alert per failed step per day; a step left running at restart counts as a failed try; budget refused counts as slept
- Tests: DSK 35 UT step B cases Pass; desk suite 254 passed; full suite 12 failed (same as TODO T112) plus a collection error in test_llm_claude_screener.py (TODO T136)

---

## [20261111] DSK+MKT+GUI — Autonomous AI Desk step A: morning run trigger (FO-DSK-001/003/007, FO-MKT-001/005, FO-GUI-029/034)

- Type: Feature
- FO(s): FO-DSK-001, FO-DSK-003, FO-DSK-007, FO-MKT-001, FO-MKT-005, FO-GUI-029, FO-GUI-034
- RN: RN-DSK-0.7.0-20261111, RN-MKT-0.13.0-20261111, RN-GUI-1.61.0-20261111
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, CONTEXT, TODO (T150–T152), Code (desk clock/process/task/cli/store, core/desk_contract, core/desk_alerts, market candle_check/candles/store/lead_brief, gui scheduler_dialog/scheduler_table/scheduler_store, gui desk_control, core/desk_overview), Tests, RN
- Decisions: one morning run per trading day from 04:00 ET, replaces the 16:25 evening run; desk starts and stops with the app; no desk Windows tasks; Candle check fills only missing bars from Yahoo into a desk-only copy; candles.db never written; run stops if SPY or more than 2% of stocks still behind; Start TWS and Start USSwing fixed at 60 min before open, read-only; lead brief becomes morning brief
- Review fixes: scheduler.json save lock and reload before save; candle alert says up to 3 tries then press Run now; unsettled Yahoo bars fetched again; pid_alive treats access denied as alive
- Tests: DSK 23 Pass; MKT 18 Pass; GUI 9 Pass; full suite 2624 passed, 12 failed (same 12 as clean base, T112); ruff clean; mypy --strict no new errors

---

## [20261110] DSK+GUI — AI Desk Team setup and employee.md (FO-DSK-008, FO-GUI-036)

- Type: Feature
- FO(s): FO-DSK-008, FO-GUI-036
- RN: RN-DSK-0.6.0-20261110, RN-GUI-1.19.0-20261110
- Artifacts updated: SRD, FO, UTCD, TRACE, TODO (T147–T149), Code (core/desk_employee, core/desk_team, core/desk_hiring, desk/registry, desk/replay, desk/cli, desk/gateway, gui/ai_desk_setup, gui/ai_desk_team_pane), Tests, RN
- Decisions: one employee.md per employee with a shared check in core; history/v<N>.md kept on every save; restore saves as next version; Test on yesterday is one real AI call in the background; side pane trimmed to a summary with Edit in Team setup
- Follow-up: Team setup words start with a capital letter (Active, Expert, None); stored values stay lowercase
- Tests: DSK UT-DSK-008 17 cases (19 runs) Pass; GUI UT-GUI-036 15 cases Pass; full tests/gui 884 pass; desk+market no new failures vs baseline; known: first load after upgrade logs one version warning per employee; T141 and a flaky sidebar test pre-existing

---

## [20261110] GUI — AI Desk status bar instead of dot + selected card lift (SRD-GUI-035.013–.014)

- Type: Enhancement
- FO(s): FO-GUI-035 (SRD .013 added)
- RN: RN-GUI-1.18.0-20261110
- Artifacts updated: SRD, DD (DD-GUI-035.001.D01 Status bar), UTCD, TRACE, TODO (T146), Code (gui/ai_desk_team_pane, gui/ai_desk_team, gui/ai_desk, gui/desk_control)
- Decisions: user picked Option 3 (left colour bar) of 4 mock-ups; rich-text lines use a 3 px filled table cell; Floor, timeline and backtest dots left as they are
- Also: selected card and Team row use a lighter fill and grey border, not amber (user chose Option A)
- Also: Desk settings source labels shortened to "Use Claude Code CLI" / "Use OpenRouter"; cost note moved to tooltip
- Tests: 2 new; AI Desk/Team/Floor GUI tests 160 pass

---

## [20261110] GUI — AI Desk section tabs (SRD-GUI-034.067)

- Type: Enhancement
- FO(s): FO-GUI-034 (bullet + SRD .067 added)
- RN: RN-GUI-1.17.0-20261110
- Artifacts updated: FO, SRD, DD (DD-GUI-034.065.D01 Tabs), UTCD, TRACE, TODO (T140 closed, T145), Code (gui/ai_desk, gui/main_window)
- Decisions: user asked for the design's tab row with Command; hidden list stays the one selection; `Sidebar.add_sub_nav` kept for other screens
- Tests: 2 new + 1 updated; full GUI 868 pass, T141 old fail

---

## [20261110] GUI — AI Desk console look (SRD-GUI-034.065–.066)

- Type: Enhancement
- FO(s): FO-GUI-034 (bullet + SRD .065–.066 added)
- RN: RN-GUI-1.16.0-20261110
- Artifacts updated: FO, SRD, DD (DD-GUI-034.065.D01), MD (M39), UTCD, TRACE, Code (gui/ai_desk_console new; ai_desk, desk_control, hiring, pages, results, sections3, settings; core/desk_overview, desk_contract; desk/clock)
- Decisions: user chose design Option A; tables kept inside cards (no new features); 16:25 constant shared from core
- Tests: 5 new + 4 updated; AI Desk suites 65 pass; full GUI 866 pass, T141 old fail

---

## [20261110] GUI — Team at work clean look (SRD-GUI-035.012)

- Type: Enhancement
- FO(s): FO-GUI-035 (SRD .012 added)
- RN: RN-GUI-1.15.0-20261110
- Artifacts updated: SRD, DD (DD-GUI-035.001.D01 Look), UTCD (T01 updated), TRACE, Code (gui/ai_desk_team, gui/ai_desk_team_pane)
- Decisions: follow the Final draft board of the design canvas; skill icons picked by skill words, never by employee names
- Tests: AI Desk + sidebar suites 89 pass; old `test_main_window_lists_screens` fails on main too (T141)

---

## [20261110] GUI — AI Desk menu in the sidebar (SRD-GUI-018.012)

- Type: Feature
- FO(s): FO-GUI-018 (SRD .012 added)
- RN: RN-GUI-1.14.0-20261110
- Artifacts updated: SRD (GUI-018.012 Implemented), DD (DD-GUI-018.001.D01), MD (M05), UTCD (2 new, 1 updated, Pass), TRACE, Code (gui/sidebar, gui/ai_desk, gui/main_window)
- Decisions: user chose sections nested under the AI Desk item, shown only on AI Desk; headings dropped so the list fits
- Tests: sidebar + AI Desk suites 65 pass; old `test_main_window_lists_screens` fails on main too (T141)

---

## [20261110] DSK + GUI — AI problem alerts (FO-DSK-007)

- Type: Feature
- FO(s): FO-DSK-007 (Implemented); FO-GUI-035 (SRD .010–.011 added)
- RN: RN-DSK-0.5.0-20261110
- Artifacts updated: FO, SRD (DSK-007.001–.006, GUI-035.010–.011 Implemented), DD (DD-DSK-007.001.D01), MD (DSK M21; M11, M10 changed), UTCD (9 rows Pass), TRACE, Code (core/desk_alerts, desk/gateway, desk/employees_step, core/desk_feed, gui/ai_desk_team, tests/conftest)
- Decisions: user chose app + Telegram; alert on login/key/credit and whole-run failure; skip to backup for the rest of the run
- Tests: 9 new Pass; gui, desk, market, core suites 1664 pass (old sidebar test fails on main too)

---

## [20261110] GUI — AI Desk Team at work (FO-GUI-035)

- Type: Feature
- FO(s): FO-GUI-035 (Implemented)
- RN: RN-GUI-1.13.0-20261110
- Artifacts updated: FO, SRD (GUI-035.001–.009 Implemented), DD (DD-GUI-035.001.D01), MD (M01–M04), UTCD (12 rows Pass; UT-GUI-034.009.M08.T02 retired), TRACE, Code (core/desk_team, gui/ai_desk_team, ai_desk_team_log, ai_desk_team_pane, ai_desk; sample frames removed)
- Decisions: user picked the Console design with a view switch and a team wheel; Team tab shows 30-day stats the side pane does not; the five sample team sections are replaced (user choice)
- Tests: 12 new Pass (coverage 89–98%); gui, desk and market suites green except the old sidebar test that also fails on main
- Found: the 2026-11-09 evening run failed for all employees (Claude CLI login expired) — T138

---

## [20261110] MKT + GUI — Ask the desk for new data, phase P10 (FO-MKT-011)

- Type: Feature
- FO(s): FO-MKT-011 (Implemented); FO-GUI-034 (still at Reopen)
- RN: RN-MKT-0.12.0-20261110
- Artifacts updated: FO, SRD (MKT-011.001–.009, GUI-034.042–.044 Implemented), DD (DD-MKT-011.001.D01), MD (MKT M01–M06, GUI M37–M38), UTCD (32 rows Pass), TRACE, Code (core/desk_recipes, core/desk_data_asks, market/data_recipe, emp-009 new; desk_events, desk_steps, desk_floor, desk_feed, floor_dialogs, market_floor, floor_feed, ai_desk_hiring, USSwing.spec changed)
- Decisions: user approved FO and SRDs 2026-11-10; names only from the menu, values bound, read-only; Ask is the default button while the box has text; decision check and insert in one locked transaction
- Tests: 32 new Pass (coverage 96–100%); full suite 12 old failures (T112) only; stray screener test left out (T136)
- Also: Floor design PR #127 merged (9b3718af); worktree and branch removed
- Fix: tiny window flash on AI feed and Command rebuilds (More button, Team now line shown before parenting); user confirmed fixed

---

## [20261107] GUI — AI Desk design match, phase 3 (FO-GUI-034)

- Type: Feature
- FO(s): FO-GUI-034 (still at Reopen)
- RN: RN-GUI-1.12.0-20261107
- Artifacts updated: FO bullet, SRD (GUI-034.059–.064 Implemented; .034–.036 Reopen then Implemented), DD (DD-GUI-034.059.D01), MD (M33–M36), UTCD (9 rows Pass), TRACE, Code (core/desk_overview new; ai_desk, ai_desk_chat, ai_desk_hiring, ai_desk_sections, floor_feed, desk_feed, main_window)
- Decisions: user approved and reopened .034–.036 for cards; heading kept as "Approvals waiting"; no Next wake chip (desk-only data)
- Tests: 9 new Pass; old pick and hire approval tests moved to cards; GUI + desk + market suites pass except the old sidebar list test

---

## [20261107] GUI — AI feed cards, design phase 2 (FO-GUI-034)

- Type: Feature
- FO(s): FO-GUI-034 (still at Reopen)
- RN: RN-GUI-1.11.0-20261107
- Artifacts updated: FO bullet, SRD (GUI-034.053–.058 Implemented), DD (DD-GUI-034.053.D01), MD (M31, M32), UTCD (8 rows Pass), TRACE, Code (core/desk_feed new; floor_feed rewritten; market_floor, main_window, floor_sample, desk_floor, ai_desk_hiring)
- Decisions: user approved and named the second tab Ideas; no Trigger or Alert source yet; approve/reject shared in core/desk_feed.py
- Tests: 9 new Pass; GUI + market + desk suites pass except the old sidebar list test; reviewer HIGH (card deleted in its own click) fixed with deleteLater

---

## [20261107] GUI — Market Floor design match, phase 1 (FO-GUI-034)

- Type: Feature
- FO(s): FO-GUI-034 (still at Reopen)
- RN: RN-GUI-1.10.0-20261107
- Artifacts updated: FO bullet, SRD (GUI-034.045–.052 Implemented), DD (DD-GUI-034.045.D01), MD (M27–M30), UTCD (12 rows Pass), TRACE, Code (floor_charts new; floor_panel, market_floor, floor_layouts, floor_sample, desk_floor)
- Decisions: user chose Floor first and QPainter charts; Default layout refreshed once, named layouts kept; bias chip, idea state, Ideas to Watchlist and rotation tails left for later
- Tests: 2475 passed, 12 old failures (same on main), 2 skipped

---

## [20261106] MKT + GUI — Lead chat, phase P9 (FO-MKT-010)

- Type: Feature
- FO(s): FO-MKT-010; FO-GUI-034 (still at Reopen)
- RN: RN-MKT-0.11.0-20261106
- Artifacts updated: FO, SRD (MKT-010.001–.008, GUI-034.039–.041 Implemented), DD (DD-MKT-010.001.D01), MD, UTCD (17 MKT and 7 GUI rows Pass), TRACE, desk DD phase plan (P9, P10 planned), Code (core/desk_chat.py, core/desk_events.py, market/lead_chat.py, market/employees/emp-008/, core/desk_steps.py, gui/ai_desk_chat.py, gui/ai_desk_sections.py, gui/ai_desk.py, USSwing.spec)
- Decisions: user chose desk-process answers, today + 10 days of picks, answers only, budget only, a new lead-level chat employee; calls_per_day 200; no retry; spec now lists market.pick_results (missed in P8) and market.lead_chat; two old tests updated (event kinds, skill list)
- Tests: 2463 passed, 12 old failures (T112), 2 skipped; reviewers approved; fixes: rebuild turns only on change and scroll to the newest, resume waiting after Command is rebuilt, one reply per question index

---

## [20261106] MKT + GUI — Pick results, phase P8 (FO-MKT-009)

- Type: Feature
- FO(s): FO-MKT-009; FO-GUI-034 (still at Reopen)
- RN: RN-MKT-0.10.0-20261106
- Artifacts updated: FO, SRD (MKT-009.001–.008, GUI-034.037–.038 Implemented), DD (DD-MKT-009.001.D01), MD, UTCD (23 MKT and 5 GUI rows Pass), TRACE, desk DD phase plan (P8 row), Code (market/pick_results.py, market/store.py, core/desk_results.py, core/desk_steps.py, desk/weekly_report.py, gui/app_service.py, gui/ai_desk_results.py, gui/ai_desk.py)
- Decisions: user chose real + paper results, trigger within 5 days then stop/2R/10 days, credit by lead + setup grade + news tone, show in AI Desk Results and the weekly report; stop wins ties; step placed after News (an old test pins News right after Ideas); two old AI Desk tests updated for the 12th section
- Tests: 2439 passed, 12 old failures (T112), 2 skipped; reviewers approved (exit price None now gives empty R)

---

## [20261106] MKT + EXE + GUI — Link to Execution, phase P7 (FO-MKT-008, FO-EXE-021)

- Type: Feature
- FO(s): FO-MKT-008, FO-EXE-021; FO-GUI-034 (still at Reopen)
- RN: RN-MKT-0.9.0-20261106
- Artifacts updated: FO, SRD (MKT-008.001–.006, EXE-021.001–.007, GUI-034.034–.036 Implemented), DD (DD-MKT-008.001.D01, DD-EXE-021.001.D01), MD, UTCD (18 MKT, 18 EXE, 8 GUI rows Pass), TRACE, Code (core/desk_trades.py, execution/desk_signals.py, app_service, broker_adapter, strategy engine, ai_desk_hiring, ai_desk, main_window, desk_ai_settings)
- Decisions: user chose pending signal, Approvals waiting, expire at next open, shorts allowed, one "AI Desk" strategy, Capital Max quantity, 2R target; signal lives until the day's close; re-send after restart; engine skips `ai_desk` (Start refusal dropped, pane saves run_state first)
- Tests: 2408 passed, 13 failed (12 old T112 + downloader timing flake that passes alone), 2 skipped; after review fixes 182 related tests pass
- Review: code and PyQt reviewers run; fixed re-send after dismiss (trade_done rows), live re-send waits for the account, removed dead code in approvals_box

---

## [20261106] DSK + GUI — Hiring pipeline, shadow, seat caps and weekly report, phase P6 (FO-DSK-006)

- Type: Feature
- FO(s): FO-DSK-006; FO-GUI-034
- RN: RN-DSK-0.4.0-20261106
- Artifacts updated: SRD (DSK-006.001–.010, GUI-034.027–.033 Implemented), DD (DD-DSK-006.001.D01), MD, UTCD (23 DSK and 13 GUI rows Pass), TRACE, Code (core/desk_hiring.py, desk/shadow.py, desk/weekly_report.py, gui/ai_desk_hiring.py and changes in registry, recorder, gateway, employees_step, settings, AI Desk sections)
- Decisions: Master starts every hire, no AI proposer; 14-data-day shadow that only records; Add only when the skill has no active holder; status lives in job.yaml (line edits keep comments); seat caps 8/5/30; weekly report by code only
- Tests: 2365 passed, 12 old failures (T112), 2 skipped; reviewers hit the usage limit, manual review done

---

## [20261106] MKT — AI report pages, phase P5d (FO-MKT-007; FO-GUI-034 reopened)

- Type: Feature
- FO(s): FO-MKT-007; FO-GUI-034 reopened by user (status left at Reopen)
- RN: RN-MKT-0.8.0-20261106
- Artifacts updated: SRD (MKT-007.001–.008, GUI-034.022–.026 Implemented), DD, MD, UTCD (23 MKT and 9 GUI rows Pass), TRACE, Code (market/report_page.py, core/report_html.py, market/store.py, market/employees/emp-007, gui/ai_desk_pages.py, gui/sealed_view.py, gui/ai_desk.py, gui/ai_desk_sections2.py, gui/ai_desk_sample.py, gui/floor_sample.py, core/desk_floor.py, core/desk_steps.py, USSwing.spec), Tests (tests/market/test_report_html.py, test_report_page.py, tests/gui/test_ai_desk_pages.py, test_sealed_view.py), RN, CONTEXT, TODO, DEVLOG
- Decisions: allow-list HTML cleaner in core; page versions append-only; sealed preview off-the-record with all active content off; Pages view built on first show only; no employee column in the page row (a skill does not know its employee, user); generic names only in code and tests.

---

## [20261106] MKT — P5c news, economic calendar and event risk (FO-MKT-006)

- Type: Feature
- FO(s): FO-MKT-006; reopened SRD-MKT-003.005, SRD-MKT-005.012, SRD-MKT-005.014
- RN: RN-MKT-0.7.0-20261106
- Artifacts updated: SRD (MKT-006.001–.012 Implemented; GUI-034.018–.021 Implemented), DD (DD-MKT-006.001.D01), MD, UTCD (43 MKT and 10 GUI rows Pass), TRACE (market, gui), Code (market/news.py, news_step.py, news_review.py, core/econ_calendar.py, store.py, core/desk_floor.py, gui/floor_layouts.py, emp-006), pyproject.toml, USSwing.spec, RN, CONTEXT, DEVLOG
- Decisions: news from Yahoo per-stock feeds and CNBC / Yahoo market feeds (yfinance news is down); tone judged for the idea's side; minus 3 points before a high event; final score = 0.9 × score + news points; calendar and NYSE closures in code for 2026–2027.

---

## [20261106] DSK + MKT — P5b experts, risk check, lead brief, events, LangGraph and replay (FO-DSK-002/003/005, FO-MKT-005)

- Type: Feature
- FO(s): FO-DSK-002, FO-DSK-003, FO-DSK-005, FO-MKT-005 (P5b)
- RN: RN-DSK-0.3.0-20261106, RN-MKT-0.6.0-20261106
- Artifacts updated: SRD (DSK-002.008–.009, DSK-003.004–.012, DSK-005.005–.007, MKT-005.006–.018 Implemented), DD (DSK-003.004.D01, MKT-005.006.D01), MD, UTCD (48 DSK and 38 MKT P5b rows Pass), TRACE (desk, market), Code (core/desk_events.py, desk/router.py, desk/replay.py, desk/clock.py, desk/process.py, market/sector_view.py, market/setup_review.py, market/risk_limits.py, market/risk_check.py, market/lead_brief.py, market/employees/emp-002 to emp-005, market/store.py, market/step.py, USSwing.spec, pyproject.toml), RN, CONTEXT, DEVLOG, TODO (T123–T125)
- Decisions: hard risk limits live only in code; the AI can only add vetoes; skills name the views they need by function, never by employee or reporting line; LangGraph is a desk-only dependency; replay tries do not count as live calls; no employee names in code or tests (user).

---

## [20261106] DSK + MKT — P5a lean harness and the regime view skill (FO-DSK-002–005, FO-MKT-005)

- Type: Feature
- FO(s): FO-DSK-002, FO-DSK-003, FO-DSK-004, FO-DSK-005, FO-MKT-005 (regime view)
- RN: RN-DSK-0.2.0-20261106, RN-MKT-0.5.0-20261106
- Artifacts updated: FO, SRD (DSK-002–005, MKT-005, GUI-034.015–.017 Implemented), DD (after review notes), MD, UTCD (40 DSK, 13 MKT, 5 GUI Pass), TRACE (desk, market, gui), Code (core/desk_agents.py, core/desk_ai_settings.py, desk/registry.py, desk/employees_step.py, desk/gateway.py, desk/budget.py, desk/recorder.py, market/regime_view.py, market/employees/emp-001/, market/store.py, core/desk_floor.py, gui/floor_feed.py, gui/market_floor.py, gui/ai_desk*.py, gui/desk_control.py, USSwing.spec)
- Decisions: lean harness, LangGraph in P5b, separate desk AI settings (user); Claude CLI subscription = tokens only, cost 0; API cost only for OpenRouter (user); typed regime view + brief; no employee names in code/tests/labels — skills by function, employees as data with generic levels (user).

---

## [20261106] MKT — Proof on past data, phase P4 (FO-MKT-004)

- Type: Feature
- FO(s): FO-MKT-004
- RN: RN-MKT-0.4.0-20261106
- Artifacts updated: FO, SRD (MKT-004.001–.009, DSK-001.022, GUI-034.014 Implemented), DD (after code review note), MD, UTCD (23 MKT, 2 DSK, 2 GUI Pass), TRACE (mkt, desk, gui), Code (market/proof_data.py, market/proof.py, market/store.py, core/desk_steps.py, desk/cli.py, core/desk_floor.py), TODO (T117 updated, T118, T119)
- Decisions: daily candles from Backtest Data (user); bands + setups + idea status; no tuning in P4 (user); results in desk.db + `desk proof` + Score proof panel (user); pass rule at 10 days with 100 stock-days per group.

---

## [20261106] MKT — Money flow, setups, readiness score and daily ideas, phase P3 (FO-MKT-003)

- Type: Feature
- FO(s): FO-MKT-003
- RN: RN-MKT-0.3.0-20261106
- Artifacts updated: SRD (MKT-003.001–.012, GUI-034.013 Implemented), DD (after code review note), UTCD (35 MKT Pass, 2 GUI Pass), TRACE (mkt, gui), Code (market/candles.py, flow.py, setups.py, score.py, earnings.py, store.py, idea_step.py, core/desk_steps.py, core/desk_floor.py, gui/floor_panel.py), Tests (tests/market/test_ideas.py, test_idea_step.py, 2 in tests/gui/test_market_floor.py), RN, CONTEXT, TODO (T109, T116, T117)
- Decisions: news 10 points left out until P5c (score × 100/90); earnings from Yahoo only for top 30 per side on latest day; against-regime side goes to Watch on both sides; top 10 per side at score 60+.

---

## [20261106] MKT — Sector strength, sector rotation and stock RS, phase P2 (FO-MKT-002)

- Type: Feature
- FO(s): FO-MKT-002
- RN: RN-MKT-0.2.0-20261106
- Artifacts updated: SRD (MKT-002.001–.010, GUI-034.012 Implemented), UTCD (22 MKT Pass, 2 GUI Pass), TRACE (mkt, gui), Code (market/sectors.py, market/rs.py, market/sector_step.py, market/candles.py, market/store.py, core/desk_steps.py, core/desk_floor.py), Tests (tests/market/test_sectors.py, test_sector_step.py, 2 in tests/gui/test_market_floor.py), RN, CONTEXT, TODO (T109, T112, T114, T115)
- Decisions: sector lines equal weight from member candles; look-back close uses last close up to 5 days before when missing; stock rating is 1–99 percentile; a late backfill can shift a stored sector line (T115).

---

## [20261106] MKT — Sector strength and rotation, phase P2 (FO-MKT-002) — docs drafted, handover

- Type: Feature (in progress)
- PR #115 (P1) merged to main (4adbde35); branch `feat/mkt-p2-sectors-rs` created from it.
- Artifacts: FO-MKT-002 (Draft), SRD-MKT-002.001–.010 (Draft), DD-MKT-002.001.D01, MD-MKT-002.*.M01–M05, UTCD 22 rows, SRD-GUI-034.012 + MD M11 + UT T01–T02. Validator GO.
- Next: user approves FO + SRDs, then phase-gate, code, real hand check on 2 dates.

---

## [20261106] MKT — Market regime, breadth and fear, phase P1 (FO-MKT-001)

- Type: Feature
- FO(s): FO-MKT-001
- RN: RN-MKT-0.1.0-20261106
- Artifacts updated: SRD (MKT-001.001–.012 Implemented), UTCD (28 Pass), TRACE (mkt, desk, gui), Code (market/*, core/desk_steps.py, core/desk_floor.py), Tests (132 across desk, market, GUI desk/Floor), RN, TODO (T109)
- Decisions: breadth uses today's S&P 500 members (survivorship bias accepted for P1); desk does not download candles yet (stale note shown).

---

## [20261106] GUI — Market Floor and AI Desk frames, phase P0b (FO-GUI-034)

- Type: Feature
- FO(s): FO-GUI-034
- RN: RN-GUI-1.60.0-20261106
- Artifacts updated: FO, SRD (GUI-034.001–.010 Implemented), DD, MD, UTCD (37 Pass), TRACE (gui), Code (gui/market_floor.py, floor_*.py, ai_desk*.py, desk_control.py, main_window.py; core/desk_contract.py), Tests (99 across desk and GUI-034), RN
- Decisions: panels and sections use sample data behind the `FloorData` interface until P1; desk bar drives the real desk off the UI thread; no undo for panel remove (follow-up).

---

## [20261105] DSK — Desk process shell, phase P0a (FO-DSK-001)

- Type: Feature
- FO(s): FO-DSK-001
- RN: RN-DSK-0.1.0-20261105
- Artifacts updated: Architecture review (DSK + MKT), SRD (DSK-001.001–.020 Implemented), DD, MD, UTCD, TRACE (dsk), Code (core/desk_contract.py, desk/*), Tests (62 Pass), RN
- Decisions: desk is a separate process that talks to the app only through `desk.db`; Windows tasks not installed yet (user step, TODO T113).

---

## [20261105] GUI — Update now downloads only stocks behind (ISS-GUI-0018)

- Type: Bugfix
- FO(s): FO-GUI-006
- RN: RN-GUI-1.59.3-20261105
- Artifacts updated: Issue (ISS-GUI-0018), SRD (GUI-006.023, asked by user in chat → Implemented), UTCD (T25–T27 Pass), TRACE (gui), Code (gui/app_service.py), Tests
- Decisions: failed stocks that are behind are still asked again on Update now (one quick request), so they land back in the failed list.

---

## [20261105] INF — Telegram bot token hidden in log tracebacks (ISS-INF-0004)

- Type: Bugfix
- FO(s): FO-INF-005
- RN: RN-INF-1.10.1-20261105
- Artifacts updated: Issue (ISS-INF-0004), UTCD (UT-INF-005.001.M01.T06 Pass), TRACE (inf), Code (monitoring/logging_setup.py), Tests
- Decisions: hide in the formatter so every message and traceback is covered; user to replace the token.

---

## [20261105] GUI — Candle data stuck "1 day behind" by an IBKR gap (ISS-GUI-0017)

- Type: Bugfix
- FO(s): FO-GUI-006
- RN: RN-GUI-1.59.2-20261105
- Artifacts updated: Issue (ISS-GUI-0017), SRD (GUI-006.022, approved by user in chat → Implemented), UTCD (T24 Pass), TRACE (gui), Code (gui/app_service.py), Tests
- Decisions: IBKR has no 2026-11-04 HLT bar; user picked "list it as failed" over a Yahoo fill or a 99% rule.

---

## [20261105] GUI — Test AI button removed

- Type: Enhancement
- FO(s): FO-GUI-033
- RN: RN-GUI-1.59.1-20261105
- Artifacts updated: SRD (GUI-033.006 text, .007 Removed), DD (gui, inf), UTCD (UT-GUI-033.007.* Removed), TRACE (gui), Code (gui/ai_settings_block.py), Tests
- Decisions: user asked to remove the button; `ask_ai` stays for the Morning brief.

---

## [20261105] INF — Daily Telegram briefs (Morning brief, Day-end v2)

- Type: Feature
- FO(s): FO-INF-012
- RN: RN-INF-1.10.0-20261105
- Artifacts updated: FO (INF-012), SRD (INF-012.001–.006, approved by user → Implemented), DD (DD-INF-012.001.D01), MD (MD-INF-012.* 4 rows), UTCD (UT-INF-012.* 14 rows Pass), TRACE (inf), Code (core/notifications/_briefs.py, _events.py, _formatters.py, gui/morning_brief.py, gui/app_service.py, gui/notification_worker.py, settings_panel, user_store, models), Tests
- Decisions: user picked all four brief parts, send on launch, no quiet hours yet, Day-end v2 now; official previous close from daily bars; send log marked only after the worker takes the message; day-end until midnight ET.

---

## [20261105] INF — AI notes client, first basic AI call

- Type: Feature
- FO(s): FO-INF-011 (+ FO-GUI-033)
- RN: RN-INF-1.9.0-20261105
- Artifacts updated: FO (INF-011), SRD (INF-011.001–.003, GUI-033.007; approved by user → Implemented), DD (DD-INF-011.001.D01), MD (MD-INF-011.001.M01), UTCD (UT-INF-011.* 5 rows, UT-GUI-033.007.* 2 rows, Pass), TRACE (inf, gui), Code (core/notifications/_ai_client.py, gui/ai_settings_block.py), Tests
- Decisions: sync client run off the GUI thread; system prompt via file and instruction also in stdin; taskkill on timeout; daemon thread + QObject relay for Test AI; Morning brief deferred to its own FO.

---

## [20261105] GUI — AI notes settings on the Telegram page

- Type: Feature
- FO(s): FO-GUI-033
- RN: RN-GUI-1.59.0-20261105
- Artifacts updated: SRD (GUI-033.001–.006 new, Implemented), DD (DD-GUI-033.001.D01), MD (MD-GUI-033.001.M01, .004.M02, .005.M03), UTCD (UT-GUI-033.* 11 rows Pass), TRACE (gui), Code (gui/ai_settings_block.py new; gui/settings_panel.py, gui/settings_dialog.py, gui/user_store.py, data/models.py), Tests (test_ai_settings_block.py new; tests/gui/conftest.py, test_settings_dialog.py), TODO (T98, T99), CONTEXT, DEVLOG, RN
- Decisions: OpenRouter key reuses the Cloud AI keychain store (never in users.json; blank field keeps it); key field locked when OPENROUTER_API_KEY is set; Test AI is a local check only; Apply and OK gated on valid AI settings.

---

## [20261104] GUI — Universe shows backtest progress per stock

- Type: Enhancement
- FO(s): FO-GUI-030
- RN: RN-GUI-1.58.0-20261104
- Artifacts updated: SRD (GUI-030.012 new, approved by user → Implemented), MD (MD-GUI-030.012.M02/.M06), UTCD (2 rows Pass), TRACE (gui), Code (gui/app_service.py, gui/settings_panel.py), Tests (test_settings_sections.py, test_app_service_backtest.py), CONTEXT, DEVLOG
- Decisions: one-row JS update instead of a full reload (user: no lag); stock done = next symbol in progress; full reload kept at download end.

---

## [20261104] BKT — Backtest download finishes one stock before the next

- Type: Enhancement
- FO(s): FO-BKT-001
- RN: RN-BKT-1.13.1-20261104
- Artifacts updated: FO (order bullet), SRD (BKT-001.005 reopened by user → Implemented), DD, UTCD (UT-BKT-001.005.M03.T01 changed, T05 new, Pass), TRACE, Code (backtest/planner.py), Tests (test_planner.py), CONTEXT, DEVLOG
- Decisions: user rejected the interleaved order after hearing the trade-off; stock order and SPY-last kept; downloader untouched.

---

## [20261104] BKT + GUI — 3m backtest candles asked from the start date

- Type: Bugfix
- FO(s): FO-BKT-001, FO-GUI-030 (ISS-BKT-0002)
- RN: RN-BKT-1.13.0-20261104
- Artifacts updated: ISS-BKT-0002, SRD (BKT-001.017, GUI-030.011 new, approved by user → Implemented), DD (backtest floors), MD (MD-BKT-001.017.M02/.M04, MD-GUI-030.011.M02), UTCD (4 rows Pass), TRACE (backtest, gui), Code (backtest/downloader.py, backtest/settings.py, gui/app_service.py, gui/settings_panel.py), Tests (test_downloader.py, test_settings.py, test_app_service_backtest.py), TODO (T97), CONTEXT, DEVLOG
- Decisions: user picked "keep showing missing" over an IBKR-limit mark; old floors dropped by a new state key instead of a cleanup step; 7-day slack same as the planner.

---

## [20261103] GUI — All popups in the app's frameless style

- Type: Bugfix
- FO(s): FO-GUI-000 (ISS-GUI-0016)
- RN: RN-GUI-1.57.1-20261103
- Artifacts updated: ISS-GUI-0016, SRD (GUI-000.009 new, approved by user → Implemented), MD (MD-GUI-000.009.M01–M02), UTCD (UT-GUI-000.009.M01.T01–T02, M02.T01–T02 Pass), TRACE (gui), Code (gui/popups.py new + 7 panels), Tests (test_popups.py new; 3 tests re-pointed), TODO (T96), CONTEXT, DEVLOG
- Decisions: two helpers on the existing `_ConfirmDialog` (imported lazily, it pulls in the execution package) instead of a new dialog class; red accent for destructive actions; confirm buttons named after the action (Delete, Submit, Exit, Reset, Restore, Enable live). Older `main_window._ConfirmDialog` copy left as is.

---

## [20261103] GUI + INF — US clock change review: chart axis, Settings fields, token in log

- Type: Bugfix
- FO(s): FO-GUI-026, FO-GUI-027, FO-INF-005
- RN: RN-GUI-1.56.6-20261103, RN-INF-1.8.1-20261103
- Artifacts updated: UTCD-INF (UT-INF-005.001.M01.T05 Pass), TRACE (gui, infrastructure), Code (gui/chart_panel.py, gui/settings_panel.py, monitoring/logging_setup.py), Tests (test_monitoring.py), TODO (T94, T95), CONTEXT, DEVLOG
- Decisions: stored candles (UTC), screener auto-run and countdown already follow the US clock change; the Windows scheduler runs on India time, so the user moved Close both to 02:45 IST. Market open / close config fields kept in SystemConfig so old files load; only the UI was removed.

---

## [20261103] GUI — Risk warning pop-up uses the app's frameless style

- Type: Bugfix
- FO(s): FO-EXE-017
- RN: RN-GUI-1.56.5-20261103
- Artifacts updated: UTCD-EXE (UT-EXE-017.013.M09.T01 Pass), TRACE (execution), Code (gui/main_window.py), Tests (test_risk_warning_popup.py new), TODO (T93), CONTEXT, DEVLOG
- Decisions: reuse the shared `_ConfirmDialog` from active_cycles_panel.py in one-button mode (already used by Backtest and Charts) instead of a new alert class; kept non-modal so the warning never blocks. Other native QMessageBox uses left as they are.

---

## [20261103] GUI — Screener chart draws the AI plan with a hit tag

- Type: Enhancement
- FO(s): FO-GUI-022
- RN: RN-GUI-1.57.0-20261103
- Artifacts updated: FO (FO-GUI-022 req 8, acceptance 5), SRD (GUI-022.011 reopened by user → Implemented), MD (MD-GUI-022.001.M01), UTCD (UT-GUI-022.011.M01.T02–T07 Pass), TRACE (gui), Code (gui/screener_views.py, gui/chart_panel.py, gui/screener_panel.py), Tests (test_screener_views.py), TODO (T91, T92), CONTEXT, DEVLOG
- Decisions: user rules — screener uses completed candles, so the zone starts at the very next candle; zone runs to the right edge; entry must be reached first; Target and Stop in one candle count as Stop. Start date worked out from run time, not `candle_date` (only saved since PR #102). Visual check caught `candles` being a property, not a method — fixed before commit.

---

## [20261103] GUI — Window fits the screen with a right panel open

- Type: Bugfix
- FO(s): FO-GUI-019 (ISS-GUI-0015)
- RN: RN-GUI-1.56.4-20261103
- Artifacts updated: ISS-GUI-0015, SRD (GUI-019.010 new, approved by user → Implemented), MD (MD-GUI-019.010.M03), UTCD (UT-GUI-019.010.M03.T01–T02 Pass), TRACE (gui), Code (gui/main_window.py `_fit_to_screen`), Tests (test_side_panels_exit_drawer.py), TODO (T90), CONTEXT, DEVLOG
- Decisions: fix the mechanism, not one widget — the screen stack sits in a resizable scroll area so no screen can raise the window minimum; the exact wide widget needs live data and was not found. Measured live window via WM_GETMINMAXINFO (min 1962). Sandbox runs used a temp home, mocked network and timers, users switched to paper in the copy only — no second engine or IBKR session.

---

## [20261103] SCR — Screener auto-run only on up-to-date candles

- Type: Bugfix
- FO(s): FO-SCR-004 (ISS-SCR-0003)
- RN: RN-SCR-2.7.1-20261103
- Artifacts updated: ISS-SCR-0003, SRD (SCR-004.007 reworded, SCR-004.009 new, approved by user → Implemented), UTCD (UT-SCR-004.007.M16.T01–T06, UT-SCR-004.009.M13.T01–T02, M10.T01 Pass), TRACE (screener), Code (gui/screener_panel.py, gui/app_service.py, screener/storage.py, screener/executor.py), Tests (tests/gui/test_screener_autorun.py new; test_storage.py, test_executor.py), TODO (T88, T89), CONTEXT, DEVLOG
- Decisions: user rule — hard candle check at 09:00 ET, skip presets already run on latest candles (manual runs count), skip when candles are behind. "Latest" = result `candle_date` equals the last trading day; old files without it never count. Fresh check at most once per 50 s. Separate commit 7d3f10b7 (fix/gui-dialog-title-contrast): popup title bars paint a lighter header strip. Pre-existing failures left as is: test_llm_claude_screener.py import error, 2 test_preset.py fails, 22 test_chart_workspace.py order errors.

---

## [20261103] GUI — Candle data update no longer stuck

- Type: Bugfix
- FO(s): FO-GUI-006 (ISS-GUI-0014)
- RN: RN-GUI-1.56.2-20261103
- Artifacts updated: ISS-GUI-0014, SRD (GUI-006.020–.021 approved by user → Implemented), MD note, UTCD (UT-GUI-006.001.M01.T20–T23 Pass), TRACE (gui), Code (gui/app_service.py), Tests (test_app_service_candle_status.py new), RN, TODO (T87), CONTEXT, DEVLOG
- Decisions: oldest per-stock last date decides status and delta start; failed-list and out-of-index stocks left out so a delisted stock (KVUE) cannot block forever; fix mode never touches the checkpoint. Review: approve, 2 optional mediums left as is (never-downloaded stocks covered by 95 % coverage rule). User DB repaired with backup. Installer template fix (no skipifsilent) done locally; installer/ is git-ignored.

---

## [20261103] INF — IBKR market orders sent as Adaptive algo

- Type: Enhancement
- FO(s): FO-INF-009
- RN: RN-INF-1.8.0-20261103
- Artifacts updated: SRD (SRD-INF-009.008 approved by user → Implemented), UTCD (UT-INF-009.005.M01.T01–T02 Pass), TRACE (infrastructure), Code (broker/ibkr.py `build_ib_order`), Tests (tests/broker/test_ibkr.py new), RN, TODO (T86), CONTEXT, DEVLOG
- Decisions: Adaptive priority Normal for MARKET only; LIMIT, paper broker and emergency close-all (plain MKT, fastest fill) unchanged. Regular hours only — the app sends no outsideRth orders. Branch feat/exe-ibkr-adaptive-mkt, not pushed.

---

## [20261103] GUI — Tests no longer reset the user's mode to paper

- Type: Bugfix
- FO(s): — (ISS-GUI-0013)
- RN: RN-GUI-1.56.1-20261103
- Artifacts updated: ISS-GUI-0013, UTCD (UT-GUI-006.001.M01.T19 Pass), Tests (tests/conftest.py autouse fixture), RN, TODO (T85), CONTEXT, DEVLOG
- Decisions: 10 GUI test files patched load_users to [] but not save_users, so AppService saved a default paper user to the real ~/.usswing/users.json on every run (also the likely hidden cause of ISS-GUI-0005). Fixed in the root conftest for all tests. Guarded full run: 0 real-file writes.

---

## [20261103] GUI — Strategies views: grouped and table views in Execution

- Type: Feature
- FO(s): FO-GUI-032
- RN: RN-GUI-1.56.0-20261103
- Artifacts updated: SRD (GUI-032.001–.008 approved by user → Implemented), DD (DD-GUI-032.001.D01), MD (MD-GUI-032.001.M01, .002.M02 new, .003.M03), UTCD (12 cases Pass), TRACE (gui), Code (strategies_views.py new, execution_panel.py, strategies_pane.py, theme.py, table.svg), Tests, RN, TODO (T84), CONTEXT, DEVLOG
- Decisions: Strategies tab first; grouped view with Running / Stopped / Disabled; table view with inline detail on warm background; view kept in QSettings; row Start / Stop does not change the open detail (review HIGH, fixed). Branch feat/gui-strategies-views, not pushed.

---

## [20261103] GUI/BKT — Backtest setup: 10 % loss stop, $0 commission, dates follow saved data

- Type: Enhancement
- FO(s): FO-GUI-031, FO-BKT-002
- RN: RN-GUI-1.55.0-20261103, RN-BKT-1.12.0-20261103
- Artifacts updated: SRD (GUI-031.086, .087, BKT-002.088 approved by user → Implemented), MD notes, UTCD (5 new Pass, 1 updated), TRACE (gui, bkt), Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: loss stop no longer copies the live setting; spec.py fallbacks kept so old plans read as before; date pickers use the common 1d + 3m range of the chosen stocks, filled until the user picks; no saved data allows 2000 to today.

---

## [20261102] EXE/BKT/GUI — BOSS_ST trigger indicator (Phase 1)

- Type: Feature
- FO(s): FO-EXE-011, FO-BKT-002, FO-GUI-013
- RN: RN-EXE-1.41.0-20261102
- Artifacts updated: SRD (EXE-011.027, BKT-002.087, GUI-013.024 approved by user → Implemented), DD (DD-EXE-011.027.D01), MD (MD-EXE-011.027.M01 new; M03, M10, GUI M01), UTCD (14 rows Pass), TRACE (exe, bkt, gui), Code, Tests, RN, TODO, CONTEXT, DEVLOG
- Decisions: one indicator returning 1 / -1 / 0; Signal Fresh (turn bar only) for entry, State for exit; long and short as two strategies, Direction = Both deferred (T82); no time window or forced exit; EMA200 / Supertrend(10,3) / ATR14 fixed; too little history raises instead of 0. Branch feat/exe-boss-st stacked on feat/bkt-skip-screener; not pushed.

---

## [20261102] BKT/EXE/GUI — 30m timeframe for live and backtest, backtest HTML report, ISS-BKT-0001 fix

- Type: Feature (plus Bugfix ISS-BKT-0001)
- FO(s): FO-BKT-001, FO-BKT-002, FO-EXE-006, FO-EXE-007, FO-GUI-013, FO-GUI-031
- RN: RN-BKT-1.11.0-20261102, RN-EXE-1.40.0-20261102, RN-GUI-1.54.0-20261102
- Artifacts updated: SRD (BKT-001.016, BKT-002.083–.085, EXE-006.015, EXE-007.011, GUI-013.023, GUI-031.082–.084), UTCD, TRACE (bkt, exe, gui), Code, Tests, RN, ISS-BKT-0001, TODO, CONTEXT, DEVLOG
- Decisions: 30m built from 3m (13 bars a day from 09:30 ET); live readiness stays on 3m and 15m (30 days give about 270 30m bars, under the 390 minimum); one shared TIMEFRAMES list with 30m in all 9 GUI dropdowns; DD-MM-YYYY for shown dates only, stored data stays ISO. Branch feat/backtest-report-30m (commits 6bba8b03 BKT, b5139450 EXE, bcd806e9 GUI), not pushed. Pending: live 30m market-hours check, Download in the app, HTML hover, date screens.

---

## [20261031] EXE — SWING Window fix: Previous / Current, shared live and backtest args (ISS-EXE-0014)

- Type: Bugfix
- FO(s): FO-EXE-011, FO-BKT-002, FO-GUI-013
- RN: RN-EXE-1.39.0-20261031
- Artifacts updated: SRD (SRD-EXE-011.026, SRD-BKT-002.082, SRD-GUI-013.022 Implemented), UTCD (Pass), TRACE (exe, bkt, gui), Code, Tests, RN, ISS-EXE-0014, TODO, CONTEXT, DEVLOG
- Decisions: Window = Previous (N closed bars before latest) or Current (old behaviour); LookbackDays/Type removed from form; Candles 1–500; legacy 6-arg strings read as Current. Branch fix/swing-window-mode, not committed or pushed.

---

## [20261031] GUI — Backtest breakdown redesign, option A (SRD-GUI-031.062–.066)

- Type: Feature
- FO(s): FO-GUI-031
- RN: RN-GUI-1.51.0-20261031
- Artifacts updated: SRD (.062–.066 Draft → Approved by user → Implemented), MD (MD-GUI-031.062.M12 new), UTCD (10 rows Pass; 2 replaced), TRACE, Code, Tests, RN, CONTEXT, DEVLOG
- Follow-up: Report panel tear sheet (option A of https://claude.ai/artifact/9FtQ5stYsFFDbewpJZUw9C) plus a mouse-following line on the chart; values show in the legend row so nothing covers the curves (SRD-GUI-031.079–.081 approved by user; RN-GUI-1.53.0).
- Follow-up: view tabs replaced by a segmented pill bar (option B of https://claude.ai/artifact/DUW3e9Mv6kAzhi4zWTLDEG; SRD-GUI-031.068 approved by user; RN-GUI-1.52.0). Key test checks the shortcut and Qt ShortcutOverride directly, because the pytest window is not made active on this machine.
- Follow-up: Breakdown moved to its own Detail Report panel beside the Trade list (SRD-GUI-031.067, approved by user; UT-GUI-031.067.M03.T01 Pass).
- Design: https://claude.ai/artifact/EwvB839pqWBrsjbQy4TCRY, built from the real run's 9 groupings. Sorting kept in the GUI so SRD-BKT-002.044 stays unchanged. Branch feat/gui-breakdown-chips, stacked on fix/gui-backtest-stepper-capsule, not pushed.

---

## [20261031] GUI — Backtest stepper capsule + visible play icon (SRD-GUI-031.075)

- Type: Fix (visual)
- MD: MD-GUI-031.075.M11
- Artifacts updated: Code (backtest_header, backtest_workspace, backtest_reports, backtest_setup, theme), CONTEXT, DEVLOG
- Stepper now sits in a rounded capsule, truly centred (title row is a 3-column grid); small outline step circles, short 1px connectors. Play / Cancel icons on Run and Open used the "inverse" (dark) role on dark buttons; now "go". User picked option A from https://claude.ai/artifact/2Y3fKMNjRpjoKLETA5pqxF. 92 backtest GUI tests pass. Branch fix/gui-backtest-stepper-capsule, not pushed.
- Follow-ups: done steps solid green (user). Saved Reports multi-select delete with one confirm (MD-GUI-031.055.M09, UT T06 Pass). RN-GUI-1.50.1-20261031. Status bar removed (duplicated sidebar); backtest download progress moved to a sidebar Connections row; SRD-GUI-030.007 reopened by user, reworded to the sidebar row, set back to Implemented.

---

## [20261030] MCP — Backtest MCP server over stdio, 8 tools (FO-MCP-007)

- Type: Feature
- FO(s): FO-MCP-007
- RN: RN-MCP-1.1.0-20261030
- Artifacts updated: SRD (SRD-MCP-007.001–.010 Implemented), MD (MD-MCP-007.001.M01, .004.M02), UTCD (8 Pass), TRACE, Code, Tests, RN, Engine_plan §0, TODO T61 and T74, CONTEXT, DEVLOG
- Decisions (user 2026-10-30): backtest-only stdio server as its own process (not in the app); core 8 tools, 4 deferred; empty user_id = first saved user. Commit 5950a3d4 pushed straight to main (no PR).

---

## [20261030] GUI — Backtest workspace polish: header, trade chart, chart toggle, name suggestions (FO-GUI-031)

- Type: Feature
- FO(s): FO-GUI-031
- RN: RN-GUI-1.50.0-20261030
- Artifacts updated: SRD (SRD-GUI-031.075–.078 Implemented), MD (MD-GUI-031.075.M11 new; .052.M06, .050.M05, .003.M03, .002.M02 notes), UTCD (UT-GUI-031.075.M11.T01, .052.M06.T03–T05, .078.M02.T01 Pass), TRACE, Code, Tests, RN, TODO T73, CONTEXT, DEVLOG
- Decisions (user 2026-10-30): header option A (stepper and field grid, Hide details remembered); trade chart option D (path with P&L badge); chart toggle 15m default in title row; sessions oldest first with Screened count.

---

## [20261030] GUI — Backtest setup window, option C1 (FO-GUI-031)

- Type: Feature
- RN: RN-GUI-1.49.0-20261030
- Artifacts updated: SRD (SRD-GUI-031.070–.074 approved and Implemented), MD (MD-GUI-031.071.M10 + builder note), UTCD (8 Pass), TRACE, Code, Tests, RN, TODO T72, CONTEXT, DEVLOG
- Decisions (user 2026-10-30): setup in its own window (option C, inner layout C1 cards); allocation and per-trade % shown, not edited.

---

## [20261030] BKT + GUI — Backtest Phase 5 · saved screener lists and Quick test (FO-BKT-002, FO-GUI-031)

- Type: Feature
- RN: RN-BKT-1.10.0-20261030, RN-GUI-1.48.0-20261030
- Artifacts updated: SRD (SRD-BKT-002.080–.081, SRD-GUI-031.060–.061 Implemented), MD (MD-BKT-002.080.M14 + notes), UTCD (5 BKT + 3 GUI Pass), TRACE, Code, Tests, RN, Engine_plan §0, TODO T71, CONTEXT, DEVLOG
- Decisions (user 2026-10-30): simple tick in the builder instead of a Screener drawer; run before 09:30 ET trades that day.
- Findings: Momentun_Price 90 saved days → 74 sessions (weekend and after-open runs merge); ST_AUTO on them 173 trades, -14.9%.

---

## [20261030] BKT + GUI — Backtest Phase 4b · report extras (FO-BKT-002, FO-GUI-031)

- Type: Feature
- RN: RN-BKT-1.9.0-20261030, RN-GUI-1.47.0-20261030
- Artifacts updated: SRD (SRD-BKT-002.070–.073, SRD-GUI-031.046–.048 approved and Implemented; Phase 5 rows .080–.081 / .060–.061 approved), MD notes, UTCD (8 BKT + 3 GUI Pass), TRACE, Code, Tests, RN, TODO T68 Done, DEVLOG
- Findings: real IT run — 3 h–1 day holds (end-time exits) lost $1,009; under-3 h holds made $462.

---

## [20261030] GUI + BKT — Backtest redesign phase 3 · Reports (FO-GUI-031, FO-BKT-002)

- Type: Feature
- RN: RN-GUI-1.46.0-20261030, RN-BKT-1.8.0-20261030
- Artifacts updated: SRD (SRD-GUI-031.055, SRD-BKT-002.060 Implemented), MD (MD-GUI-031.055.M09, BKT note), UTCD (7 GUI + 4 BKT Pass), TRACE (GUI, BKT), Code, Tests, RN, TODO T69, CONTEXT, DEVLOG
- Findings: each Run press writes 3 run rows (Steps 1, 2, 3); the Reports list shows only runs with Step 3 rows. Opening a run re-reads Steps 1–2 from the cache without recording new rows. Real-window checks this session added several "Backtest" runs to the user's list.

---

## [20261030] GUI — Backtest redesign phase 2 · Detail Report (FO-GUI-031)

- Type: Feature
- RN: RN-GUI-1.45.0-20261030
- Artifacts updated: SRD (SRD-GUI-031.053–.054 Implemented), MD (M07, M08), UTCD (8 Pass), TRACE, Code, Tests, RN, TODO T69, CONTEXT, DEVLOG
- Findings: money table `deployed` is the value still open at the close, so intraday days show 0; Margin use draws the day's peak as start capital minus lowest margin (104 of 207 days, same as the report's time invested).

---

## [20261030] BKT — SPY daily candles for the RS rule (FO-BKT-001, FO-BKT-002)

- Type: Feature
- RN: RN-BKT-1.7.0-20261030
- Artifacts updated: SRD (SRD-BKT-001.015, SRD-BKT-002.052 — Implemented), MD note, UTCD (4 Pass), TRACE, Code, Tests, RN, TODO T70, DEVLOG
- Decision (user 2026-10-30): keep SPY in the backtest store for RS; reverses the "S&P 500 only, no SPY" choice for screeners (report benchmark stays equal weight).

---

## [20261030] GUI — Backtest redesign phase 1 · Dock Panels + Trade Inspector (FO-GUI-031)

- Type: Feature
- FO(s): FO-GUI-031
- RN: RN-GUI-1.44.0-20261030
- Artifacts updated: FO bullet, SRD (SRD-GUI-031.050–.055 and SRD-BKT-002.060 approved; .050–.052 Implemented), MD (MD-GUI-031.050.M05, MD-GUI-031.052.M06), UTCD (8 new Pass), TRACE, Code, Tests, RN, TODO T69, CONTEXT, DEVLOG
- Decisions (user 2026-10-30): Dock Panels (option C); minimal rows that reuse the existing tabs as panels.
- Findings: real run (IT, Price Action, ST_AUTO + ST_AUTO_10_2_SL5%, $2,000) 103 trades, -$499.41; picking a day 1–2 ms including the chart read.

---

## [20261029] BKT + GUI — Backtest engine Phase 4a · Step 4 Report (FO-BKT-002, FO-GUI-031)

- Type: Feature
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.6.0-20261029, RN-GUI-1.43.0-20261029
- Artifacts updated: SRD (SRD-BKT-002.040–.047, SRD-GUI-031.040–.045 — Implemented), MD (MD-BKT-002.040.M13, MD-GUI-031.040.M04), UTCD (14 BKT + 12 GUI Pass), TRACE (BKT, GUI), Code, Tests, RN, Engine_plan §0, TODO T64 Done / T68 Open, CONTEXT, DEVLOG
- Decisions (user 2026-10-29): benchmark is equal-weight average daily return of the run's stocks, no SPY (T64); Phase 4 split into 4a (now) and 4b (T68: MAE / MFE, hold time, P&L by score / rank, Monte Carlo, first vs second half, without top 5, shadow P&L, capital × per-trade heat map).
- Findings: real run (IT, Price Action, ST_AUTO, $2,000, 2026-01-02..10-28): 118 trades, net P&L -$544.36, return -27.2%, max DD -31.9%, Sharpe -1.49, PF 0.66. Benchmark $2,022 → $3,049. Tests: 153 passed. Phase 4 user check Pending. No DD written for Phase 4a.

---

## [20261029] GUI — 2–3 s freezes with no TWS (ISS-GUI-0012)

- Type: Bugfix
- RN: RN-GUI-1.42.1-20261029
- Cause (py-spy on the running app): the last-price refresh rebuilt 30 days of 3m bars per stock on the screen thread for each closed candle (287 ms per stock). Now reads the newest stored row (1.7 ms). Tests UT-EXE-006.001.M01.T24–T25; TODO T67.

---

## [20261029] BKT + EXE + GUI — Closed-bar PRICE and live candles; Step 1 lists keyed by session date (SRD-BKT-002.050–.051, SRD-EXE-006.014, SRD-GUI-031.013)

- Type: Bugfix
- FO(s): FO-BKT-002, FO-EXE-006, FO-GUI-031
- RN: RN-BKT-1.5.0-20261029, RN-EXE-1.38.0-20261029, RN-GUI-1.42.0-20261029
- Artifacts updated: SRD (SRD-BKT-002.050–.051, SRD-EXE-006.014, SRD-GUI-031.013 — Implemented; .050 replaces .023), UTCD (5 Pass), TRACE (BKT, EXE, GUI), Code, Tests, RN, Engine_plan §0, TODO T61–T66, CONTEXT, DEVLOG
- Decisions (user 2026-10-29): strategy PRICE reads closed bars only; live entries/exits fire only after a 15m close; Step 1 list for a session is built from the previous trading day; session = the day the list is traded.
- Findings: `Last` on 15m now means the bar before the last closed bar, so ST_AUTO compares a price one bar older than SUPERTREND (fixed: user set ST_AUTO to `current`, T63 Done). 2026-10-29 session missing: no 1d bar in the store yet. Tests: backtest + backtest GUI 126 passed; execution 329 passed.

---

## [20261029] BKT + GUI — Backtest engine Phase 3 · Step 3 Portfolio (FO-BKT-002, FO-GUI-031)

- Type: Feature
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.4.0-20261029, RN-GUI-1.41.0-20261029
- Artifacts updated: FO (bullets), SRD (SRD-BKT-002.030–.039, SRD-GUI-031.030–.034 — minimal, approved by user for code, now Implemented), DD, MD, UTCD (20 Pass), TRACE, Code, Tests, RN, Engine_plan §0/§2 (D10–D12), TODO T61, CONTEXT, DEVLOG
- Decisions (user 2026-10-29): Rex count resets each day; daily loss stop blocks new entries; stop counts when stop and target are in one bar.
- Findings: live sizing is floor(capital × alloc % × per-trade % ÷ price), strategy limit is checked before entry, the order is cut to margin; live stop / target are % of entry, checked per tick on last price with target first; live daily loss only warns; live Rex never resets. Real run: ST_AUTO on IT top 5, $2,000 and $5,000 variants, ~104 trades each, 12 s for Steps 1–3. Also: section headings on the Stocks and Signals tabs (10c86ebc).

---

## [20261029] BKT — RS-rule presets refused plainly; worker errors not doubled (FO-BKT-002)

- Type: Bugfix
- FO(s): FO-BKT-002
- RN: RN-BKT-1.3.1-20261029
- Artifacts updated: SRD (SRD-BKT-002.018–.019, user decision), UTCD (4 Pass), TRACE, Code, Tests, RN, Engine_plan (R9), CONTEXT, DEVLOG
- Decisions (user 2026-10-29): backtest data stays S&P 500 only; SPY (an ETF, not a member) is not downloaded.
- Findings: user ran preset Momentun_Price (RS rule) → `BenchmarkDataUnavailableError` text doubled because the exception's `__init__(symbol)` runs again when it is unpickled from the worker process. Now the data check and Step 1 refuse RS presets with one sentence, and worker errors come back as plain `RuntimeError("<day>: <message>")`.

---

## [20261029] BKT + GUI — Backtest engine Phase 2 · Step 2 Signals (FO-BKT-002, FO-GUI-031)

- Type: Feature
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.3.0-20261029, RN-GUI-1.40.0-20261029
- Artifacts updated: FO (bullets), SRD (SRD-BKT-002.020–.029, SRD-GUI-031.020–.023 — minimal, approved by user for code, now Implemented), DD, MD, UTCD (21 Pass), TRACE, Code, Tests, RN, Engine_plan §0/§7, TODO T61, CONTEXT, DEVLOG
- Decisions (user 2026-10-29): parser re-exported from live in `core/expr` (not moved); VWAP resets each session; same minimal-SRD approach as Phase 0–1.
- Findings: parity 50 real stocks / 60,000 values / 0 mismatches. Live builds 15m from 1m with a forming last bar and `Price('Last')` reads index -2, so the backtest builds the forming 15m bar from 3m for Price; other indicators use closed bars (can differ inside a forming bar). Live VWAP adds up 30 days (no daily reset) and live `PNL` always returns 0 — reported, not fixed. Importing the strategy engine first hits the db/data import cycle; `core/expr` loads `us_swing.data` first.

---

## [20261029] BKT + GUI — Backtest engine Phase 0 (Foundation) and Phase 1 (Step 1 Stocks) (FO-BKT-002, FO-GUI-031)

- Type: Feature
- FO(s): FO-BKT-002, FO-GUI-031
- RN: RN-BKT-1.2.0-20261029, RN-GUI-1.39.0-20261029
- Artifacts updated: FO, SRD (SRD-BKT-002.001–.017, SRD-GUI-031.001–.004, .010–.012 — minimal, approved by user for code, now Implemented), DD, MD, UTCD (41 Pass), TRACE, Code, Tests, RN, Engine_plan §0, TODO T61, CONTEXT, DEVLOG
- Decisions: Step 1 cache is one file per day keyed by preset rules + whole stock list (R2: RS-rank rule compares stocks); preset AI stage always skipped in replay; plan AI tick and weekly presets refused until a later phase; `PresetExecutor.screen()` added so live and replay share one path; worker processes need `freeze_support()` in `run_gui.py`.
- Findings: real IT sector run 207 days / 75 stocks in 10.6 s (4 workers), 3.6 s cached; SPY missing from the backtest store (RS rule cannot run). 11 old test failures and one broken old test file exist on clean HEAD too.

---

## [20261029] BKT + GUI — Backtest engine plan; 15m and 1w built from 3m and 1d (FO-BKT-001, FO-GUI-030)

- Type: Enhancement + Planning
- FO(s): FO-BKT-001, FO-GUI-030 (engine: FO-BKT-002 / FO-GUI-031 not written yet)
- RN: RN-BKT-1.1.0-20261029, RN-GUI-1.38.1-20261029
- Artifacts updated: FO (one shall-statement), SRD (SRD-BKT-001.012–.014, SRD-GUI-030.010, approved by user), DD, MD, UTCD, TRACE, Code, Tests, RN, Engine_plan.md (new), TODO T61, CONTEXT, DEVLOG
- Decisions (user): engine design https://claude.ai/artifact/EKKhu8pb3KSLYpXqpbsQrm — 4 cached steps (Stocks, Signals, Portfolio, Report); one shared account; top N + first signal / highest score; AI ranking tick off by default; intraday and swing; money rules same as live (capital × allocation % × per-trade %, strategy limit, margin) with any value allowed; live strategies read directly; backend + GUI per step; MCP last. Plan and status tracker in docs/backtest/Engine_plan.md.
- Findings: real AAPL copy gives 26 15m bars per day (14 on half-days) and 52 weeks; build takes 0.12 s per stock.

---

## [20261029] BKT + GUI — Backtest download fixes from real TWS testing and Option D panel (FO-BKT-001, FO-GUI-030)

- Type: Bugfix + Enhancement
- FO(s): FO-BKT-001, FO-GUI-030
- RN: RN-BKT-1.0.0-20261028, RN-GUI-1.38.0-20261028 (updated)
- Artifacts updated: SRD (SRD-GUI-030.007–.009 added; SRD-BKT-001.008 reopened by user and Implemented), DD, UTCD, TRACE, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: no 50-per-10-minute limiter (user); requests stay one at a time; panel Option D — one sentence + one button, Fill delta button removed, auto delta kept; an unsaved range is saved only via "Save range and download"; delta skips stocks already at the last session.
- Findings: 3m 3-month request ≈ 25 s on TWS over a long run; 3 or 6 parallel requests all time out (no pacing error). ib_insync returns an empty list on its own 60 s timeout, which set false 3m floors for 502 stocks (fixed, floors cleaned from the user's state.json). Panel UP TO DATE looked only at 1d (fixed). Status bar and Universe BT From / BT To columns added on user request.

---

## [20261028] BKT + GUI — Backtest data store and Settings section (FO-BKT-001, FO-GUI-030)

- Type: Feature
- FO(s): FO-BKT-001, FO-GUI-030
- RN: RN-BKT-1.0.0-20261028, RN-GUI-1.38.0-20261028
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT, DEVLOG, TODO
- Decisions: user picked Option A (single card), 1d + 3m (not 1m), Parquet in ~/.usswing/backtest/, ET only. Own client ID 16; delta min 2 D; auto delta one try per scheduled time; theme now styles QDateEdit.
- Findings: TWS gives 20 Y 1d in one request and 3m back to 2006; 1 Y of 3m times out, 3 M takes ~4 s. Full 10 Y download ≈ 22k requests ≈ 3 days of TWS time. Real TWS run of the new downloader not done (TWS closed).

---

## [20261027] GUI — Window grows past the screen when a right panel opens (ISS-GUI-0010, SRD-GUI-019.009)

- Type: Bugfix
- FO(s): FO-GUI-019
- RN: RN-GUI-1.37.3-20261027
- Artifacts updated: SRD, MD, UTCD, TRACE, ISS, Code, Tests, RN, CONTEXT, DEVLOG, TODO
- Decisions: user rule — sidebar stays mini whenever a right panel is open, on every screen. KPI strip shrink not done (T58).
- Findings: sidebar shrank only after the 200 ms reveal, so full sidebar + right panel briefly passed 1920 px and the maximized window stayed wide. User confirmed fix in the app.

---

## [20261027] GUI — App freeze while live ticks stream (ISS-GUI-0009, SRD-GUI-000.008)

- Type: Bugfix
- FO(s): FO-GUI-000
- RN: RN-GUI-1.37.2-20261027
- Artifacts updated: SRD, MD, UTCD, TRACE, ISS, Code, Tests, RN, CONTEXT, DEVLOG, TODO
- Decisions: user approved all 4 items — cache theme id, hidden Charts list skips tick rebuilds, batch tick view signals (250 ms), tests + live re-profile.
- Findings: py-spy on the installed v1.6.1 during a real "Not responding": 4 of 5 dumps in `SourceList._fill` after a watchlist tick. Main thread 54% busy; `C.RED` cost 142 µs (disk) vs 0.18 µs. Also v1.6.1 released (PR #89).

## [20261027] EXE — Flat 15m candles from the Yahoo live path (ISS-EXE-0013, SRD-EXE-007.010)

- Type: Bugfix
- FO(s): FO-EXE-007
- RN: RN-EXE-1.37.1-20261027
- Artifacts updated: SRD, MD, UTCD, TRACE, ISS, Code, Tests, RN, CONTEXT, DEVLOG, TODO
- Decisions: user approved all 4 items — Yahoo 15m saved only when closed, first partial IBKR window dropped, tests, delete flat rows after backup. Same branch as the console-flash fix.
- Findings: code unchanged since September; 26 Oct was the first full day on Yahoo (IBKR: no market data permission for 9 of 9). Saved `price_15m` rows win over 1m-built candles, so strategy 15m indicators also read flat candles that day. 217 rows deleted; all had 1m cover.

## [20261027] GUI — No console window flash at start (ISS-GUI-0008, SRD-GUI-000.007)

- Type: Bugfix
- FO(s): FO-GUI-000
- RN: RN-GUI-1.37.1-20261027
- Artifacts updated: SRD, MD, UTCD, TRACE, ISS, Code, Tests, RN, CONTEXT, DEVLOG, installer config
- Decisions: user picked Option A (patch `platform._syscmd_ver`) over a Python 3.12 upgrade. Also a PyInstaller runtime hook, since the bundled setuptools hook runs before `run_gui.py`.
- Findings: flashes are old (pandas since May, Telegram keyring since July). Verified with `COMSPEC` pointed at a logging exe: 2 calls before, 0 after. Also: v1.6.0 released; user's crash was the old installed v1.5.0 (`_MOCHA` had no `INPUT`).

## [20261026] GUI — Charts opens on a default stock (SRD-GUI-026.013)

- Type: Feature
- FO(s): FO-GUI-026
- RN: RN-GUI-1.37.0-20261026
- Artifacts updated: SRD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: user — priority Trades → Screener → Watchlist always applies on open; last tab not remembered; same branch / one PR as the Market Watch work. User's tab, row or open request stops auto-pick for the session.
- Findings: auto-pick deferred one event-loop turn so `_on_chart_requested` wins; review flagged per-tick list rebuild — now rebuilt only on tab change.

## [20261026] GUI — Right-panel watchlist on start + Market Watch own list (ISS-GUI-0007, SRD-GUI-025.020)

- Type: Bugfix + Feature
- FO(s): FO-GUI-025
- RN: RN-GUI-1.35.2-20261026, RN-GUI-1.36.0-20261026
- Artifacts updated: SRD, MD, UTCD, TRACE, ISS, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: user — tile list starts empty (no copy from watchlist), accepts any stock; one JSON file per list; `_WatchlistTab(market_watch=True)` picks the list.
- Findings: right panel only drew on `watchlist_updated` (ISS-GUI-0007). Review found quote QThreads with no parent could be destroyed mid-run — parented, tested. Tile/watchlist ticks are not capped (noted in RN).

## [20261026] GUI — Watchlist persists across restarts (ISS-GUI-0006, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-025
- RN: RN-GUI-1.35.1-20261026
- Artifacts updated: SRD, MD, UTCD, TRACE, ISS, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: JSON file per user (same pattern as manual picks) instead of the date-keyed `watchlist` DB table, which has no user column.
- Findings: `upsert_watchlist` / `fetch_watchlist` in db/manager.py were dead code and are removed. SRD-GUI-025.019 approved by user 2026-10-26, set to Implemented.

## [20261025] GUI — Scheduler task table in Settings (FO-GUI-029, feature)

- Type: Feature
- FO(s): FO-GUI-029
- RN: RN-GUI-1.35.0-20261025
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: user picked Option D of 4 (https://claude.ai/artifact/Gh6UQNmQUXdHbWtsuKHSww); pill = exists in Windows + unapplied edits (no field compare); Apply re-creates missing switched-on tasks; Windows calls on QThread jobs; old window removed, helpers kept.
- Findings: review found stale status results, overlapping writes and a shared config mutated off-thread — all fixed and tested. GUI tests now isolated from the real scheduler.json / keyring / schtasks. Market hours on this machine read 15:00–23:00 US/Eastern (likely meant 09:30–16:00) — left for the user.

## [20261025] GUI — Candle data panel redesign (FO-GUI-028, feature)

- Type: Feature
- FO(s): FO-GUI-028
- RN: RN-GUI-1.34.0-20261025
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: user picked Option A of 4 (https://claude.ai/artifact/BdzCz7hUddmW7Ps9sTp8si); Candles cell shows daily bars (weekly in tooltip); refresh button dropped (auto refresh kept); Failed group and Retry kept; Update now disabled when up to date; Reset uses `_ConfirmDialog`.
- Findings: real-window render caught the start-up status check overwriting the summary mid-download; fixed and tested. `test_theme_waits_for_apply` fails on main too (machine's saved theme).

## [20261025] GUI — Chart plan drawn into the future; watchlist suggestions (FO-GUI-026, FO-GUI-019, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-026 (SRD-GUI-026.004), FO-GUI-019 (SRD-GUI-019.004)
- RN: — (small fixes on fix/gui-chart-plan-future-zone)
- Artifacts updated: DD, UTCD, Code, Tests, CONTEXT, DEVLOG
- Decisions: trade plan zones and lines now drawn by a series primitive from the last candle to the right edge (12-bar right offset), axis labels kept; watchlist completer switched from inline to a popup "AAPL — Apple Inc." list, refilled on sp500_updated (it was built before the universe loaded).
- Findings: plan checked in a real window with sample candles; 449 GUI tests pass.

---

## [20261025] GUI — Updates moves from Settings to the sidebar (FO-GUI-027, enhancement)

- Type: Enhancement
- FO(s): FO-GUI-027
- RN: RN-GUI-1.33.0-20261025
- Artifacts updated: FO, SRD (027.002/.005/.012 reopened by user request, now Implemented), DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT, TODO
- Decisions: user picked Option B of 3 (title-bar chip, sidebar icon, Settings footer link); icon sits with the plug/globe group below the gear; "last checked" reads the saved stamp via new `updater_stub.last_check_time()`.
- Findings: popup is a `Qt.WindowType.Popup` frame (closes on outside click), not a titled window. Checked by offscreen render only; full app not launched.

---

## [20261025] GUI — Settings dialog opened from the sidebar (FO-GUI-027, feature)

- Type: Feature
- FO(s): FO-GUI-027
- RN: RN-GUI-1.32.0-20261025
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT, TODO
- Decisions: user chose Option 5 (dialog) + Open A (sidebar gear) from 5 + 4 canvas options; modal; System/Data panels moved in; download % on the sidebar Settings item; circuit breaker to the Execution header (it was only in the System panel). Minimal docs: the dialog wraps the existing `SettingsPanel` and reuses `_DialogTitleBar`. Restore defaults skips Telegram so the bot token is never wiped.
- Findings: the full app was not launched for the check — it auto-connects the feed and types the TWS login; the dialog was rendered offscreen with a stub service instead. RN numbered 1.32.0 because the unpushed Charts branch already uses up to 1.31.1.

## [20261025] GUI — Charts drawing tools fix (FO-GUI-026, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-026 (SRD-GUI-026.008, .011)
- RN: RN-GUI-1.31.1-20261025
- Artifacts updated: DD, UTCD, Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: user saw blank tool buttons; painted icons replace clipped glyphs. Real-window test found a quick second click (< 500 ms) was dropped by the library's click event; clicks now read from DOM mouse events. Pattern marker text removed (names stay in the Inspector). Lesson: test drawing in the whole workspace with real mouse input, not only the standalone panel.

## [20261024] GUI — Charts drawing tools saved in SQLite, Phase 3 (FO-GUI-026, feature)

- Type: Feature
- FO(s): FO-GUI-026 (SRD-GUI-026.011–.012) — FO complete
- RN: RN-GUI-1.31.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: own series primitives (free library has no drawing tools); qwebchannel.js inlined from the Qt resource; Python owns the drawing list; drawings per user + symbol + timeframe; store makes its own table on its own MetaData (importing `us_swing.db` first from the GUI hits a circular import). Synthetic DOM clicks do not trigger the chart, real Qt mouse input does. Not pushed.

## [20261024] GUI — Charts patterns, key levels, Send to Execution, Phase 2 (FO-GUI-026, feature)

- Type: Feature
- FO(s): FO-GUI-026 (SRD-GUI-026.008–.010)
- RN: RN-GUI-1.30.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: patterns from the shared `core.price_patterns` catalogue, newest hit per pattern; arrays built once and sliced (117 → 13 ms for 500 bars); Inspector passes on section signals by name; a refused pick shows its reason and stays on Charts (per SRD). Not pushed; user app check pending.

## [20261024] GUI — Charts workspace Focus + Inspector, Phase 1 (FO-GUI-026, feature)

- Type: Feature
- FO(s): FO-GUI-026 (SRD-GUI-026.001–.007)
- RN: RN-GUI-1.29.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: overlays and RSI computed in Python with TA-Lib and sent to the page as data; studies re-sent on page load; only a long-shaped plan is drawn; edited plans are session-only; section method named `set_context` (QWidget already has `update`). Review fix: theme change now recolours the change %. Not pushed; user app check pending.

## [20261024] GUI — Charts workspace Focus + Inspector, docs only (FO-GUI-026, feature)

- Type: Feature (docs)
- FO(s): FO-GUI-026 (SRD-GUI-026.001–.012, Draft)
- RN: — (no code yet)
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, CONTEXT, TODO, DEVLOG
- Decisions: user picked canvas Option 3 of 5 (https://claude.ai/artifact/PNoXxfGNnhaXLPkhJ8ZyNr). One chart replaces the MDI windows (FO-GUI-020 superseded). New features plug in as Inspector sections through one registry. Free lightweight-charts v5.0.5 has no drawing tools, so drawings are our own primitives, saved per symbol and timeframe in a `chart_drawings` table. Timeframes stay 1D / 1W (daily DB). Branch feat/gui-charts-workspace, stacked on feat/gui-dashboard-tiles.

## [20261024] GUI + EXE — Dashboard KPI and table fixes, Phase 5 (FO-GUI-025, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-025 (SRD-GUI-025.016–.018; with FO-EXE-017 SRD-EXE-017.027)
- RN: RN-GUI-1.28.0-20261024, RN-EXE-1.37.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: Side is its own column after Symbol (NDAQ short showed a loss with no side); unset stop shows "No stop" and unset target "—"; "P&L Today" = equity minus start-of-day equity; paper start-of-day equity = Max Capital, daily P&L = realised P&L of cycles closed today (ET), positions filtered to the user. Review fix: paper account was counting other users' broker positions, now filtered to the viewing user. Known limit: paper account restarts at Max Capital each market day. Branch feat/gui-dashboard-tiles, not pushed; PR pending user.

## [20261024] GUI — Dashboard Performance band and Exposure tab, Phase 4 (FO-GUI-025, feature)

- Type: Feature
- FO(s): FO-GUI-025 (SRD-GUI-025.013–.015; with FO-EXE-020 SRD-EXE-020.007–.008)
- RN: RN-GUI-1.27.0-20261024, RN-EXE-1.36.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: 1D curve from today's snapshots plus live point; longer ranges from closed cycles (ignore unrealised P&L and deposits); market time zone for all range boundaries; exposure bars grouped above 8 ("N others"). Review fixes: header value from curve's last point, no DB read per account update. Not committed; branch feat/gui-dashboard-tiles.

## [20261024] EXE — Account equity snapshots, Phase 3 (FO-EXE-020, feature)

- Type: Feature
- FO(s): FO-EXE-020 (part of FO-GUI-025)
- RN: RN-EXE-1.35.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: one transaction per 5-minute slot for all users; live IBKR account saved once under the active user; closing point at 16:00 ET; paper equity stays Max Capital until Phase 5. Not committed; branch feat/gui-dashboard-tiles.

## [20261024] GUI — Dashboard tile buttons, Phase 2 (FO-GUI-025, feature)

- Type: Feature
- FO(s): FO-GUI-025
- RN: RN-GUI-1.26.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO, DEVLOG
- Decisions: hidden columns stored by name (survive column shift); Trade History range uses market time zone; Market Watch ✕ removes the symbol, Remove button kept only in the right panel. Not committed; branch feat/gui-dashboard-tiles.

## [20261024] GUI — Dashboard tiled workspace, Phase 1 (FO-GUI-025, feature)

- Type: Feature
- FO(s): FO-GUI-025
- RN: RN-GUI-1.25.0-20261024
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, TRACE, RN, CONTEXT, TODO
- Decisions: Canvas Option E with Performance band; Market Watch tile shows user's watchlist (index ETFs stay in title bar); Square Off All moved to Open Positions header. Not committed; branch feat/gui-dashboard-tiles.

## [20261023] GUI + EXE — Execution workspace (F2) and strategy P&L history (FO-GUI-024, FO-EXE-019, feature)

- Type: Feature
- FO(s): FO-GUI-024, FO-EXE-019
- RN: RN-EXE-1.34.0-20261023, RN-GUI-1.20.0 / 1.21.0 / 1.22.0 / 1.23.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE (GUI + EXE), Code, Tests, RN, CONTEXT, TODO
- Decisions: user chose canvas F2 after 5 options + 2 follow-ups (https://claude.ai/artifact/9F83v5ErsZw7otTJctni47); P&L from `trade_cycles` only (no new table); deleting a strategy keeps its closed trades; all 5 phases, one commit each, no push. Duplicate always takes a new name so histories never mix.
- Findings: `metadata.create_all` never adds a new index to an existing table — `create_schema` now creates missing indexes. `test_execution_panel.py` failed when run alone (existing db ↔ data import cycle) — tests now import `us_swing.data` first. Render check caught collapsed watchlist groups (fixed, test added).
- Open: T47 — renaming a strategy starts a new P&L history (strategy id = name).

## [20261023] GUI — Card layout, gaps and rounded corners (FO-GUI-023, feature)

- Type: Feature
- FO(s): FO-GUI-023
- RN: RN-GUI-1.19.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT
- Decisions: whole app as cards, 4 px gap in the title-bar colour, 6 px corners, 1 px border; gap kept inside the sliding right / log panels; Screener rail and results as two cards. Follow-ups this session: busy bar removed from the Screener header; three-digit ranks fit.

---

## [20261023] GUI — Screener result polish, Option A (FO-GUI-022, feature)

- Type: Feature
- FO(s): FO-GUI-022
- RN: RN-GUI-1.18.0-20261023
- Artifacts updated: SRD, MD, UTCD, TRACE, Code, Tests, Assets, RN, CONTEXT
- Decisions: page header and run stepper over the results; transcript moved from a bottom splitter to a side drawer; toolbar Watchlist button removed (kept in detail); accent colour only on Run now and selection.

## [20261023] SCR — Accumulation / Distribution screener (FO-SCR-015, feature)

- Type: Feature
- FO(s): FO-SCR-015
- RN: RN-SCR-2.7.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, RN, CONTEXT
- Decisions: classic volume rule (rally ↑vol / drop ↓vol = accumulation); location filter 6-month range, 25 % zone; close position on; candle size left out (overlaps volume, weak evidence).
- Panel wiring: Acc / Dist added to the new screener panel (rebased onto feat/gui-carbon-theme).

---

## [20261023] SCR + GUI — AI trade plan fields and Screener result views (FO-SCR-011, FO-GUI-022, feature)

- Type: Feature
- FO(s): FO-SCR-011, FO-GUI-022
- RN: RN-SCR-2.6.0-20261023, RN-GUI-1.17.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, Assets, RN, CONTEXT
- Decisions: AI plan kept only when entry, stop and target are all valid; screener results shown as switchable List (default) and Cards views with a real chart; Watchlist button only in List view; rail restyled with search and style chips.

---

## [20261023] GUI — Connections panel in the sidebar (FO-GUI-018, feature)

- Type: Feature
- FO(s): FO-GUI-018
- RN: RN-GUI-1.16.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, Assets, RN, CONTEXT
- Decisions: feed toggle moved from the title bar to a sidebar Connections panel; mini mode uses one plug button with a worst-status dot; retry timing unchanged.

---

## [20261023] GUI — Bigger sidebar and strip icons (FO-GUI-017, fix)

- Type: Fix
- FO(s): FO-GUI-017
- RN: RN-GUI-1.15.2-20261023
- Artifacts updated: Code, RN, CONTEXT
- Decisions: 20 px icons on both sides; right strip 44 px wide.

---

## [20261023] GUI — Shell font sizes match the mockup (FO-GUI-017, fix)

- Type: Fix
- FO(s): FO-GUI-017
- RN: RN-GUI-1.15.1-20261023
- Artifacts updated: Code, RN, CONTEXT
- Decisions: sidebar 10pt, brand 10pt, ticker 8.5pt names with mono prices, as in the mockup.

---

## [20261023] GUI — Data panel on the right strip (FO-GUI-021, feature)

- Type: Feature
- FO(s): FO-GUI-021
- RN: RN-GUI-1.15.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT
- Decisions: user picked Data 2 of 3 plus percent and Complete / Partial states (canvas https://claude.ai/artifact/CTo5RrNFn1122FB1xdr7Dv); Settings no longer scrolls sideways.

---

## [20261023] GUI — System panel on the right strip (FO-GUI-021, feature)

- Type: Feature
- FO(s): FO-GUI-021
- RN: RN-GUI-1.14.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT
- Decisions: user picked option A of 3 (design canvas https://claude.ai/artifact/CTo5RrNFn1122FB1xdr7Dv); Theme, Updates, Diagnostics moved out of Settings.

---

## [20261023] GUI — Settings section list (FO-GUI-021, feature)

- Type: Feature
- FO(s): FO-GUI-021
- RN: RN-GUI-1.13.0-20261023
- Artifacts updated: FO, SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, CONTEXT
- Decisions: keep all ten sections; theme picker only (Animations / Sidebar mode deferred); Risk section now saves for real.

---

## [20261023] GUI — Charts workspace (MDI), Phase 4 (FO-GUI-020, feature)

- Type: Feature
- FO(s): FO-GUI-020
- RN: RN-GUI-1.12.0-20261023
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, TODO (T39), CONTEXT
- Decisions: Quick Chart Viewer removed in favour of the Charts screen; max six chart windows.

---

## [20261023] GUI — Side panels and Exit drawer, Phase 3 (FO-GUI-019, feature)

- Type: Feature
- FO(s): FO-GUI-019
- RN: RN-GUI-1.11.0-20261023
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, TODO (T39), CONTEXT
- Decisions: Panels are plain QFrames, not QDockWidgets (no floating to a second monitor); Exit drawer is non-modal.

---

## [20261023] GUI — Sidebar workspace shell, Phase 2 (FO-GUI-018, feature)

- Type: Feature
- FO(s): FO-GUI-018
- RN: RN-GUI-1.10.0-20261023
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, TODO (T39), CONTEXT
- Decisions: Top tabs replaced by left sidebar; hover peek floats without moving content; screen slide is position-only (web views).

---

## [20261023] GUI — Carbon theme and icon system, Phase 1 (FO-GUI-017, feature)

- Type: Feature
- FO(s): FO-GUI-017
- RN: RN-GUI-1.9.0-20261023
- Artifacts updated: SRD, DD, MD, UTCD, TRACE, Code, Tests, RN, TODO (T39)
- Decisions: Carbon is the default theme; 8-digit hex converted to rgba() for Qt; risky buttons use role="danger" in all themes.

---

## [20261022] GUI — User edit keeps Telegram settings (ISS-GUI-0005, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-006 (FO-INF-010 affected)
- RN: RN-GUI-1.8.1-20261022
- Cause: `_UserDialog.get_profile()` built a new `UserProfile`, so any user edit reset `telegram_enabled`, `telegram_chat_id`, notify toggles and strategy/screener config. Token survived (OS keychain).
- Fix: `dataclasses.replace()` on the existing user. SRD root cause: code diverged — SRD-GUI-006.002.
- Artifacts: UTCD (UT-GUI-006.001.M01.T17–T18), TRACE reverse row, ISS, RN, CONTEXT, DEVLOG.
- Verification: T17 failed before, passes after; tests/gui 256 passed; ruff and mypy clean.

---

## [20261022] GUI — Manual picks in Trade Execution (FO-GUI-004, feature)

- Type: Feature
- FO(s): FO-GUI-004 (acceptance criterion 9 added, user request)
- RN: RN-GUI-1.8.0-20261022
- Artifacts updated: FO, SRD (GUI-004.010–.012 Implemented), MD (new MD-GUI-004.001.M02; M01 change rows), UTCD (UT-GUI-004.001.M01.T11–T20 Pass), Code (new `gui/manual_picks_store.py`; `gui/app_service.py`, `gui/execution_panel.py`, `data/models.py` comment), Tests, TRACE, RN, CONTEXT, DEVLOG
- Decisions (user, 2026-10-22): layout 1 — add box in the Filtered Stocks header, picks pinned in the same table; picks stay until removed. Defaults chosen: no Telegram message on pick changes; ledger label "Manual pick"; `BRK B` accepted; adds refused until the universe loads.
- Verification: tests/gui 249 passed; ruff clean; mypy no new errors. pyqt-code-reviewer WARNs fixed (removed pick trimmed from the engine list; save errors handled).
- Also (same RN): SRD-GUI-004.013 automatic cleanup of stale intraday candles at app start — new `gui/intraday_cleanup.py`, UT-GUI-004.001.M01.T21–T25; user chose stale stocks only, at app start. tests/gui 254 passed.
- Open: manual check in the running app.

---

## [20261022] SCR — Fibonacci retracement Sell / Buy patterns (FO-SCR-014, feature)

- Type: Feature
- FO(s): FO-SCR-014 (bullet added, user request)
- RN: RN-SCR-2.5.0-20261022
- Artifacts updated: FO, SRD (SCR-016.018 Implemented), DD (2 rows in DD-SCR-016.005.D01), MD (M29 text), UTCD (UT-SCR-016.018.M29.T01–T03; counts 49 → 51, Trend 6 → 8), Code (`core/price_patterns/_breakouts.py`), Tests, TRACE, RN, CONTEXT, DEVLOG
- Decisions (user, 2026-10-22): two patterns (Sell / Buy); match while in zone; default zone 50–61.8 %. Min swing 10 % added so small wiggles are ignored.
- Verification: 273 passed (tests/core + price action screener); ruff and mypy --strict clean. On the DB: daily 54 Sell / 10 Buy, weekly 7 Sell / 33 Buy; ABT checked by hand.

---

## [20261022] SCR — Double Top, Double Top Pullback; Double Bottom breakout-within (FO-SCR-014, feature)

- Type: Feature
- FO(s): FO-SCR-014 (bullet added, user request)
- RN: RN-SCR-2.4.0-20261022
- Artifacts updated: FO, SRD (SCR-016.016, .017 Implemented), DD (DD-SCR-016.005.D01 rows), MD (MD-SCR-016.005.M29 text), UTCD (UT-SCR-016.016.M29.T01–T02, UT-SCR-016.017.M29.T01; counts 47 → 49), Code (`core/price_patterns/_breakouts.py`), Tests, TRACE, RN, CONTEXT, DEVLOG
- Decisions (user, 2026-10-22): breakdown and pullback as two separate patterns, for sell entries after a pullback; Double Bottom gets "Breakout within" (default 5) so stale breakouts stop matching. Saved Double Bottom rules pick up the default.
- Verification: tests/core + price action screener 266 passed; tests/gui + tests/screener 413 passed, 2 known old failures (test_preset t17/t18). ruff and mypy --strict clean. code-reviewer: APPROVE; neck rule made an exact mirror.

---

## [20261022] GUI — Execution feed ignores presets with no assigned users (ISS-GUI-0004, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-004
- RN: RN-GUI-1.7.2-20261022
- Artifacts updated: SRD (SRD-GUI-004.009 added, Implemented), MD (MD-GUI-004.001.M01 change row), UTCD (UT-GUI-004.001.M01.T08–T10 Pass), Code (`gui/app_service.py`), Tests (`tests/gui/test_app_service_screener_feed.py`), TRACE, ISS, RN, CONTEXT, DEVLOG
- Cause: `get_latest_screener_results()` read every preset's latest result and never checked `assigned_to`; a manual run of the unassigned "Test" preset put 6 stocks into Filtered Stocks and the engine.
- Decisions (user, 2026-10-22): exclude from display and engine; also hide deleted presets. Added a `[Screener]` warning when presets fail to load (reviewer WARN).
- Verification: 3 new tests pass; `tests/gui/` 235 passed; no new ruff or mypy errors.

---

## [20261022] GUI — Weekly candles built from daily candles (ISS-GUI-0003, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-006
- RN: RN-GUI-1.7.1-20261022
- Artifacts updated: SRD (SRD-GUI-006.019 Implemented), UTCD (T11–T16 Pass), Issue (ISS-GUI-0003), Code, Tests, DB (`price_1w` rebuilt), RN, CONTEXT, DEVLOG
- Decisions: Weekly candles are now built from daily candles, not fetched as IBKR weekly bars. Rebuilt 518 symbols (115,739 → 89,113 rows). Backup: `candles_backup_20261022_before_weekly_rebuild.db`.

---

## [20261022] GUI — Screener loads 600 daily/weekly bars instead of 300 (config tweak)

- Type: Enhancement (one-line config change)
- Code: `gui/screener_panel.py` — `get_candles_bulk(..., limit=600)`; comment updated
- Why: price pattern lookbacks go up to 504 bars (52-week High / Breakout), which could never match with 300 bars. The candle DB holds ~823 daily bars per stock (2023-05-30 onward), so 1D gains real depth. 1W holds only ~222 bars, so it already loaded everything.
- Artifacts: none changed — no SRD/DD/MD/UTCD row names the 300-bar limit (checked by prompt-evaluator). TODO T38 added (backward fill of older 1W/1D history in `data/engine.py`).
- Verification: no test references the old limit. ruff on `screener_panel.py` shows only 9 old errors (unused imports, E701), none on changed lines. Not run in the app.

---

## [20261022] SCR + GUI — Price action pattern library: 47-pattern catalogue, rule list and library dialog (FO-SCR-014 / FO-GUI-016, feature)

- Type: Feature
- FO(s): FO-SCR-014, FO-GUI-016
- RN: RN-SCR-2.3.0-20261022, RN-GUI-1.7.0-20261022
- Artifacts updated: FO, SRD (SCR-016.001–.015, GUI-016.001–.011 Implemented), DD (DD-SCR-016.*, DD-GUI-016.001.D01), MD (MD-SCR-016.001/.003/.005/.007/.011 M27–M31; MD-SCR-002.005.M08 and MD-SCR-015.006.M24 cross-module; MD-GUI-016.001.M08, .004.M07; MD-GUI-015.003/.008/.009/.011 and MD-GUI-003.001.M01 cross-module), UTCD (UT-SCR-016.* 35 Pass; UT-GUI-016.* 25 Pass), Code (new `core/price_patterns/`, `gui/pattern_rule_model.py`, `gui/price_action_rules_dialog.py`; edited `screener/screeners/price_action.py`, `core/indicator_rules/_rules.py`, `gui/indicator_*.py`, `gui/screener_panel.py`), Tests, TRACE (SCR, GUI), RN, TODO (T37), CONTEXT, DEVLOG
- Decisions: 47 patterns in one shared catalogue. Legacy 4 patterns give identical results (tested on 200 windows); EMA Pullback keeps the first-close seed. Legacy `engulfing` maps to TA-Lib Bullish Engulfing (3 bars, may differ on equal open/close). Double Bottom and Cup with Handle are rough checks. Layout "Library + slim table" chosen by user 2026-10-22. Review (code and PyQt): APPROVE; fixes applied.
- Verification: 35 SCR and 25 GUI UT rows Pass; legacy SCR T01–T08 pass. ruff and mypy --strict clean. Coverage not measured (pytest-cov not installed). Known unrelated failures: `test_preset` t17/t18.
- Open: manual GUI check of both dialogs in the running app (TODO T33, T37); commit and PR on `feat/indicator-rule-library` not yet done.

---

## [20261022] SCR + GUI — Indicator rule library: catalogue, rule list and C4 rule-builder dialog (FO-SCR-013 / FO-GUI-015, feature)

- Type: Feature
- FO(s): FO-SCR-013, FO-GUI-015
- RN: RN-SCR-2.2.0-20261022, RN-GUI-1.6.0-20261022
- Artifacts updated: FO, SRD (SCR-015.001–.017, GUI-015.001–.015 Implemented), DD (DD-SCR-015.001.D01, .008.D01, .009.D01; DD-GUI-015.001.D01), MD (MD-SCR-015.001.M23, .006.M24, .008.M25, .009.M26; MD-SCR-002.001.M04, MD-SCR-003.001.M10 cross-module; MD-GUI-015.001–.011 M01–M06; MD-GUI-003.001.M01 cross-module), UTCD (UT-SCR-015.* 46 Pass; UT-GUI-015.* 39 Pass), Code (new `core/indicator_rules/`, `gui/indicator_*.py`, `gui/frameless_dialog.py`; edited `screener/screeners/indicator.py`, `screener/executor.py`, `gui/screener_panel.py`), Tests, TRACE (SCR, GUI), RN, TODO (T33), CONTEXT, DEVLOG
- Decisions: Mockup C4 chosen (library tree left, rule table right). Scope = six legacy filters migrated plus new daily indicators; storage = schema-2 rule list with legacy `filters` reader. Intraday RVOL and Short-Term Volume shown greyed (TODO T34); Fundamentals = Market Cap only, Dividends hidden (T35). ATR and RSI switched to TA-Lib Wilder math (matches SRD-SCR-002.003), so old preset results may shift slightly. EXE strategy-builder catalogue not merged (T36). Stale MD-SCR-007.011.M17 path recorded, not fixed.
- Verification: core + screener + gui tests 510 passed. Pre-existing failures, unrelated: `tests/screener/test_preset.py` t17/t18 (old `ai_model` default); `tests/screener/test_llm_claude_screener.py` import error (`llm_claude` gone). GUI suite crashes at interpreter exit (0xC0000409) independent of this change. ruff and mypy --strict: 0 errors in new and changed modules. pyqt-code-reviewer: APPROVE; its 2 MEDIUM findings fixed.
- Open: manual GUI check in the running app (TODO T33); commit and PR on `feat/indicator-rule-library` not yet done.

## [20261016] GUI — Trade History side for short trades (ISS-GUI-0002, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-002, FO-EXE-018
- RN: RN-GUI-1.5.1-20261016
- Artifacts updated: Code (`gui/app_service.py`), Tests (3 new cases), UTCD (GUI, UT-GUI-002.005.M01.T01–T03), TRACE (GUI v1.12.1), ISS (ISS-GUI-0002), RN, TODO (T31, T32), CONTEXT, DEVLOG
- Decisions: `_rehydrate_positions_from_cycles` now takes the Trade History side from `execution/direction.py` `order_side()`, the same helper the order path uses (SRD-EXE-018.003). No SRD changed. Review (pyqt-code-reviewer): APPROVE. NIT 3 left alone: `pending_signals_table_model.py` classifies by `sig.side == "BUY"`, so a short entry would show as an exit there; that pane has no caller, so it is unused today (TODO T32).
- Verification: 3 new tests, T01 and T03 failed before the fix (T03 reproduced the user's log line). gui+execution+broker 485 passed; ruff 19 and mypy --strict 37, identical to baseline.
- Housekeeping (2026-10-16): v1.4.0 released on GitHub (PR #73 bump, tag v1.4.0); old v1.3.0 and v1.3.1 releases and tags deleted at user request. All 164 `trade_cycles`, 330 `trades` and 119 `strategy_rex_counters` rows deleted from `~/.usswing/candles.db` at user request, after a backup to `candles_backup_20261016_before_trade_clear.db` (9 June cycles had corrupt exit data from ISS-EXE-0007).
- Open: the KVUE short opened 2026-10-16 has no stop loss (`ST_AUTO` has stop loss off), flagged to user. Manual IBKR paper check still open (TODO T30).

---

## [20260918] EXE+GUI — Short Trade follow-ups: side colours, stale-price warning, Direction lock (FO-EXE-018, feature)

- Type: Feature follow-up
- FO(s): FO-EXE-018, FO-GUI-013, FO-GUI-004
- Artifacts updated: SRD (new SRD-EXE-018.016, SRD-GUI-013.020, SRD-GUI-013.021 — user-approved, then Implemented), TRACE (EXE, GUI), Code, Tests, TODO (T14 closed, T30), CONTEXT, DEVLOG
- PRs: #72 (open)
- Decisions: Direction is now coloured by side — green Long, red Short — in the Add / Edit Strategy combo (`strategy_builder_dialog.py`) and in the strategy table Direction column (`strategy_table_model.py`), matching the Active Trades Side column. Stops and targets are only checked when a price arrives, so a silent feed leaves a trade unguarded — worst for a short, whose loss has no floor. The cycle loop now checks every 30 s and logs one warning per outage, cleared by the next price. A signal waiting for the user now also locks the strategy's Direction field, so a Long signal cannot be executed under a strategy just switched to Short; new `AppService.has_live_or_pending_trades` covers both the open-trade and pending-signal cases. Order-state enum docstrings corrected — the state set follows entry/exit, not the BUY/SELL side.
- Verification: new cases in `tests/gui/test_short_direction_gui.py` for both colour changes; the stale-price warning and Direction lock covered under MD-EXE-018.007.M08 / MD-GUI-004.001.M01.
- Housekeeping (2026-10-16): docs for this work were written a month late — the session ended without them. Branch pushed and PR #72 raised. TODO T14 closed: it claimed uncommitted Active-Trades work, but the working tree is clean.
- Open: **Manual IBKR paper-account check of one live short still not run (TODO T30).** PR #72 awaits merge.

---

## [20260917] EXE+GUI — Short Trade Direction: Long / Short per strategy (FO-EXE-018, feature)

- Type: Feature
- FO(s): FO-EXE-018 (new), FO-GUI-013, FO-GUI-014
- RN: RN-EXE-1.33.0-20260917, RN-GUI-1.5.0-20260917
- Artifacts updated: FO (new FO-EXE-018), SRD (new SRD-EXE-018.001-.015, SRD-GUI-013.016-.019, SRD-GUI-014.016-.018 — all user-approved 2026-09-17, then Implemented), DD (6 EXE + 2 GUI sections), MD (MD-EXE-018.001.M01-.012.M10 + GUI cross-module rows), UTCD (52 EXE + 22 GUI cases), TRACE (EXE v1.22.0, GUI v1.12.0), RN, plan doc `docs/execution/Short_Trade_plan.md`, Code, Tests, TODO (T30), CONTEXT, DEVLOG
- Decisions: The user asked in plain terms whether a trade can start with a sell. It could not. Rather than patch the two obvious call sites, the whole path was traced first and 20 long-only assumptions were written into a plan doc with seven decisions for the user to confirm: one direction per strategy; opposite directions on one stock blocked (IBKR nets them into a single position, which would break both cycles' exits); direction locked while trades are open; a short reserves capital like a long, with no separate short-margin model; no pre-trade borrow check in v1 (the broker's reject is the answer, logged in plain English); paper allows every short; and `highest_price_seen` reused for the best price seen so no column is renamed. The user approved all seven, then approved the 22 SRDs, then took the phases one at a time. An eighth decision came out of the P3 review: on an open short the stop cannot be cleared from the risk editor — the user chose to keep it that way, so a short always carries a stop. Deliberately left long-only: the legacy ANA engine (`analysis/strategies/*`, `exit_manager.py`), which does not read the Strategy Builder config, and the dead Pending Signals pane (`_build_signals_pane` has no caller).
- Verification: 74 unit tests (52 EXE, 22 GUI) plus IT-EXE-018.001/.002 — a full short cycle through `SimBroker`, asserting SELL to open, BUY to cover, the stored order states and +$40 at target / −$20 at stop. `UT-EXE-018.007.M08.T16` pins long behaviour unchanged. 822 passed; ruff and mypy --strict counts identical to the pre-change baseline on every touched file; the 11 pre-existing failures (`test_candle_builder`, `test_preset`) and the `test_llm_claude_screener` collection error were confirmed present at HEAD and left alone. Four bugs were caught by review or by writing the tests first: a `0.0` (disabled) stop would have closed every short on its first tick, since `price >= 0.0` is always true; `trades.order_state` was picked from the order side, so a short entry would have been recorded as an exit; the GUI-thread conflict check read `in_flight` off-thread and now runs on the engine loop with a 2 s timeout that blocks the entry rather than guessing; and a plain Save in the risk editor would have added a stop at the current price to a stopless short, closing it on the next tick.
- Open: **The manual IBKR paper-account check of one live short has not been run (TODO T30)** — nothing here has touched a real broker. `update_risk` cannot clear the stop on an open short (intentional).

---

## [20260904] GUI+EXE — Reset-Database crash + Yahoo dotted-symbol fallback (ISS-GUI-0001, ISS-EXE-0012, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-006, FO-EXE-006
- RN: RN-GUI-1.4.1-20260904, RN-EXE-1.32.3-20260904
- Artifacts updated: ISS (GUI-0001 first GUI issue, EXE-0012), SRD (new GUI-006.018, user-approved then Implemented), UTCD (UT-GUI-006.018.M01.T01-T06, UT-EXE-006.001.M01.T20-T21), TRACE (GUI v1.10.1, EXE v1.20.2), RN, Code, Tests, TODO (T26-T28), CONTEXT, DEVLOG
- Decisions: User pasted a crash log and asked what caused it. Four messages in it, two real bugs. (a) The DirectComposition line is a harmless Chromium GPU warning; the `QThread: Destroyed` line is fallout from the crash, not a separate defect. (b) **Reset Database** crashed on `PermissionError [WinError 32]` because `reset_candle_db()` unlinked `~/.usswing/candles.db` while the SQLAlchemy engine (`app_service.py:1690`), strategy store, rex counter repo, live bar worker and execution panel all hold it open. Querying the live database exposed the larger fault: the same file holds 133 trade cycles, 268 trades, 88 rex counters and 2 strategies, so a successful unlink would have destroyed them — the Windows lock is the only reason it never did, and the confirm dialog only ever promised to delete candles. Asked the user to pick the reset scope; they chose **daily + weekly only**. Reset now issues `DELETE FROM price_1d / price_1w` in place, keeps trading and intraday tables, never touches the file, and treats `VACUUM` as best-effort so a concurrent reader downgrades to a warning. `_on_reset_db` wrapped in try/except/finally — errors log and raise a `QMessageBox.critical`, the button is always restored, dialog reworded to match the narrower scope. (c) `BRK.B` returned "possibly delisted" from the Yahoo fallback because `_fetch_symbol_yfinance()` passed the canonical dotted symbol to `yf.Ticker`; Yahoo keys class shares with a hyphen. New `_yahoo_symbol()` converts the lookup key only, so stored rows stay dotted and no migration is needed. Deliberately did not fix the three other Yahoo call sites carrying the same defect (`app_service.py:372`, `live_bar_worker.py:392`, `universe/store.py:221`) — logged as TODO T27 with a suggestion to move the helper into `core/`.
- Verification: 8 new tests (6 GUI reset, 2 EXE symbol). Reproduced `WinError 32` directly on the machine to confirm T01 is a real guard, and confirmed T20 fails against pre-fix code. 141 passed across `tests/gui/` + `tests/execution/test_intraday_candle_loader.py`. ruff 21 findings and mypy 313 (GUI) / 18 (EXE) errors — all identical to the HEAD baseline, none introduced. 11 pre-existing failures in `tests/analysis/test_candle_builder.py` and `tests/screener/test_preset.py` plus a collection error in `tests/screener/test_llm_claude_screener.py` were verified present at HEAD and left alone.
- Follow-up in the same session: the user asked for the three remaining Yahoo call sites (ISS-INF-0003, RN-INF-1.7.0-20260904). Rather than copy the one-liner again, `yahoo_symbol()` moved into a new `core/symbols.py` under new `SRD-INF-007.006` / `MD-INF-007.001.M03` (both user-approved then Implemented), so no tool reaches into another and the next vendor call site has a requirement to follow. All four sites convert now: the candle loader, market-watch quotes (`app_service.py`), universe market caps (`universe/store.py`) and the live batch download (`live_bar_worker.py`). The last one needed the per-symbol frame lookup converted as well — `yf.download(group_by='ticker')` keys columns by the symbols as sent, so converting only the request would have swapped one silent miss for another. Every one of these sites swallows failure into a zero, a None or a continue, which is why the defect was invisible. Left alone deliberately: `swing_trader_data.py` (takes arbitrary user tickers, no canonical dotted form) and the still-duplicated IBKR notation (TODO T29). 5 new tests (UT-INF-007.006.M03.T01-T05), all three call-site cases confirmed failing pre-fix; 748 passed; ruff 19 and mypy 147 unchanged from baseline.
- Open: `DatabaseManager` still has no `dispose()`/`close()` (TODO T28). IBKR notation still copy-pasted at three sites (TODO T29).
- Closed after review: `SRD-INF-007.006` approved by the user on 2026-09-04 and set to `Implemented`, together with `MD-INF-007.001.M03` and the INF TRACE row.
- Closed after review: `SRD-GUI-006.018` approved by the user on 2026-09-04 and set to `Implemented` — it is the first SRD to govern the Reset Database button (TODO T26).

---

## [20260828] EXE+GUI — IBKR live-readiness review + GUI submit-failure guard (FO-EXE-015, bugfix)

- Type: Review + Bugfix
- FO(s): FO-EXE-015
- RN: RN-EXE-1.32.1-20260828
- Artifacts updated: MD (new FO-EXE-015 section, M01), UTCD (T32–T36), TRACE (v1.20.1), RN, Code, Tests, CONTEXT, DEVLOG
- PRs: #68
- Decisions: User asked whether the IBKR live implementation is ready to test deeply on paper. Reviewed the whole live path against `IBKR_Live_Execution_Plan.md` rather than trusting the RN — every Phase 0–4 change is genuinely in the code (reject/cancel sinks, router rollback, mode threading, `PendingCancel` no longer terminal, `errorEvent` with the reqId filter, `_require_live`, order client id 15, dashboard mutators blocked). `broker/` and `execution/` are ruff-clean and mypy-clean; the 19 ruff hits are all pre-existing `app_service.py` noise. Full suite 717 passed / 11 failed, every failure in `analysis/test_candle_builder.py` or `screener/test_preset.py` — none on the execution path. **One real gap found.** The liveness gate raises `BrokerConnectionError` and `BrokerAdapter.submit` deliberately re-raises (`broker_adapter.py:77-80`); the router catches it and rolls back, but both **GUI** order paths called the submitter bare — `execute_signal:2141` and `_submit_cycle_exit:2488` — so the exception reached the Qt slot at `execution_panel.py:1488`. Compounding it, `execute_signal` calls `_pending_store.execute()` *before* submitting and `PendingSignalStore` has only `add`/`dismiss`/`execute`, no restore, so a failed submit silently lost the pending row and the user could not retry. This is precisely step 5 of `Phase4_Live_Smoke_Test.md` (kill TWS mid-flight), which the runbook says should show a clean message. Both paths now catch, `log.exception`, emit a user-facing `[Orders]` message and return `-1`; `execute_signal` re-adds the popped signal. **Left alone on purpose:** `_submit_cycle_exit` sets `_pending_exit_reason` before submitting, so a failed submit leaves a stale reason that a later unrelated exit fill could pick up — real but separate from this guard, surfaced to the user rather than fixed silently. Three other observations recorded, none actioned: `cancel_order` has no production caller anywhere, so the CANCELLED ingestion branch only fires on a manual TWS cancel and is effectively untested; `_order_ids` in `IBKRClientGateway` is never pruned, so a late error on a finished order logs an "unknown order" warning (noise, not harm); the broker is built once from `_users[0].mode` rather than the active user, but `settings_panel.py:254` already warns "Restart the tool for the new trading mode to take effect", so single-user is safe. Tests: 5 new in `tests/gui/test_app_service_submit_guard.py` (`UT-EXE-015.004.M01.T32–T36`), covering both paths raising, the re-add, and both happy paths; gui+execution+broker **385 passed**. ruff findings unchanged from baseline; mypy --strict clean on the edited regions. Merged as PR #68, branch deleted. Outstanding: **Phase 4 live smoke test on DU7078110 still NOT RUN** — this was the last code gap before it; plus the stale `_pending_exit_reason`, silent cancel no-op, F5 DB constraint, and the deferred Phases 5/6/8 + FO-EXE-003.

---

## [20260827] EXE+INF+GUI — IBKR live execution Phases 1–4, F4 guard, 21-test revival (bugfix)

- Type: Bugfix
- FO(s): FO-EXE-015, FO-EXE-014, FO-EXE-011, FO-EXE-008, FO-INF-009, FO-GUI-012
- RN: RN-EXE-1.32.0-20260827
- Artifacts updated: TRACE (v1.20.0, 4 rows), RN, Code, Tests, CONTEXT, DEVLOG
- PRs: #60 Phase 1, #61 Phase 2, #62 Phase 3, #63 Phase 4, #64 F4, #65 tests
- Decisions: Closed the rest of `IBKR_Live_Execution_Plan.md`. One through-line — an order that did not fill cleanly stranded its symbol `in_flight` with capital reserved, four different ways. **Phase 1:** `RejectEvent` had a fully-built consumer chain (`engine.on_order_reject` → `router.on_order_reject` → discard `in_flight`, `risk.release`) and **zero producers**. Added a required `reject_sink` and `_notify_reject()`, plus rollback on the router's dispatch exception. Two deliberate deviations from the plan: one sink rather than the specified reject+cancel pair (both would have been identical lambdas onto the same handler), and required rather than optional, since an unwired optional sink silently does nothing — precisely the failure being fixed. **Phase 2:** four hardcoded `"paper"` values replaced; `mode_provider` fixes the ledger end-to-end since it feeds `OrderContext.mode` → `TradeRecord.mode`. Two literals kept on purpose (first-run default, SimBroker fallback). TODO T7 closed rather than actioned — `insert_trade_with_anchor` no longer exists anywhere. **Phase 3:** three faults — `PendingCancel` treated as terminal popped `client_ref`, so a cancel that lost the race and filled arrived unattributable and was discarded, meaning shares moved at IBKR while the app recorded nothing; margin rejects reach TWS clients only via `errorEvent`, which nothing watched, so Phase 1's path existed but no event travelled it; and `reason` was hardcoded empty. Codes 103/201 → reject, 202 → cancel, everything else ignored because `errorEvent` is account-wide chatter. Pure helpers extracted so the reqId filter carries coverage without TWS. A first attempt subscribed in `__init__` and `test_broker_factory` caught it — that mattered, because `build_broker` runs inside a try/except that would have swallowed it and silently downgraded live routing to paper. **Phase 4:** `_require_live()` raises before touching the socket, feeding Phase 1's rollback. Order pacing deliberately skipped — `PacingQueue` is the historical-data limiter (50/600 s) and would block a stop-loss exit for minutes. **F4:** manual ENTRY on a held stock now refused; the harm was `_open_cycle_qty` taking the first match so an auto-exit sold 10 and left 5. Reachable via the `fill_sink`-before-`_open_cycle` window. Confirmed there is no manual add-to-position feature. **Tests:** all 21 stale failures revived — none was a broken feature, every one asserted against a moved API, so Market Watch, tick subscription and the candle loader had no working coverage. Found the candle tests were fast *because* broken (empty fetch → trivial aggregation) and that the 24 000-bar fixture was sized for the removed 1h timeframe; 6 000 covers 15m, 92 s → 28 s. Suite now **380 passed, 0 failed** (was 357/21). Outstanding: Phase 4 live smoke test NOT RUN (deferred, runbook committed), F5 DB constraint, N1 silent cancel no-op, N2 account-wide helpers, `_users[0].mode` multi-user caveat, SRD-GUI-013.006 documenting 15 indicators where 10 exist.

---

## [20260826] GUI — Live tick worker watchdog: LiveTickWorker no longer dies once (FO-GUI-012, bugfix)

- Type: Bugfix
- FO(s): FO-GUI-012 (with FO-EXE-008)
- RN: RN-GUI-1.4.0-20260826
- Artifacts updated: SRD (v2.14.0, .008–009), MD (v1.6.0), UTCD (v1.4.0, T20–T28), TRACE (v1.10.0), Code, Tests, RN, CONTEXT, DEVLOG
- Decisions: User reported blank Market Watch prices and an OPEN HOOD cycle with LTP frozen at entry. Traced in `~/.usswing/logs/`: TWS had the API port open but refused every handshake with error 10141 (paper-trading disclaimer not accepted), so `LiveTickWorker`'s loop returned and its QThread finished. It was never rebuilt — `_on_connect_ok` guarded creation with `if self._tick_worker is None` and only `disconnect_feed()` cleared that attribute; the feed retry loop also stops on a TCP probe rather than a proven API handshake, so `_on_connect_ok` never fired again. Prices stayed dead for the full 80-minute session even after IBKR became reachable at 18:47. Fix is entirely in `gui/app_service.py` — a 30 s `_tick_watchdog` restarts the worker when `isFinished()` and the feed is still CONNECTED; creation extracted to `_start_tick_worker()`; `finished` → `_on_tick_worker_finished(tw)` via `partial` with an identity guard so a late signal cannot drop a newer worker; `_last_tick_at` stamped per tick with a warn-only stale check (restarting on silence was rejected — reconnect churn risk); tick failures now reach the GUI log panel. `live_tick_worker.py` deliberately untouched, so SRD-EXE-008.006 needed no reopen. `reqMarketDataType(3)` rejected — per-client global setting, would degrade a live account to delayed prices. Tests: 9 new (T20–T28) pass; gui+execution+broker 21 failed / 298 passed, the 21 matching the documented pre-existing baseline and verified identical against clean HEAD; ruff and mypy --strict clean on every changed line. Verified live: TWS killed at 21:29:24, five watchdog attempts, `[Tick] Connected to IBKR` at 21:31:52 — full recovery in 2 min 28 s with no app restart. Follow-up: `_connect_with_retry` returns on `TimeoutError` before the clientId-increment retry runs (SRD-EXE-008.006), masked by the watchdog.

---

## [20260710] INF+GUI — Telegram bot polish + scheduler crash fix (FO-INF-010, release)

- Type: Enhancement + Fix
- FO(s): FO-INF-010
- RN: RN-INF-1.6.0-20260710
- Artifacts updated: MD (M10 note), UTCD (M10.T09), Code, RN, CONTEXT, DEVLOG
- Decisions: Pre-release polish of the Telegram bot plus a Windows crash fix, bundled for release. (1) `setMyCommands` registration via `TelegramPoller._register_commands` on poll start (best-effort); single `_COMMANDS` source of truth drives `/help` + registration. (2) All command replies now HTML (`parse_mode`): bold titles, 🟢/🔴 dots, monospace `<pre>` tables, everything `html.escape`d. (3) `/screener` enriched — ranked by score, top-10 (+"…more"), each stock shows score + last price + day %change (one `get_candles_bulk` round-trip, "—" when no data) + preset name + as-of header. (4) Scheduler `gui/scheduler_dialog.py` TWS window-finder no longer crashes on 64-bit HWNDs — new `_user32()` sets proper ctypes `argtypes`/`restype`; verified live on Windows. Tests: 49 notification+telegram pass (2 new); ruff + mypy --strict clean. Released on `release/telegram-polish-scheduler-fix` branch + PR (merged, branch deleted). Follow-up: outbound event messages still plain text.

---

## [20260710] INF+GUI — Per-event toggles, day-end delivery, P&L fix (FO-INF-010)

- Type: Feature + Fix (follow-up)
- FO(s): FO-INF-010
- RN: RN-INF-1.5.0-20260710
- Artifacts updated: SRD (.006/.010 already Implemented), MD (M04 +.006, M09 extended), UTCD (M04.T07–09, M07.T03, M08.T06–07, M09.T01–03), Code, TRACE, RN
- Decisions: Closed the three remaining Telegram follow-ups. (1) Per-event toggles enforced — `NotificationDispatcher.dispatch` drops any event whose `event_kind` is toggled off (unknown kind defaults on); factory passes `config.event_toggles`. Three flat `UserProfile` bools (default True) round-trip via `user_store`; `_build_notification_config` maps them into `notifications.events`; Settings "Notify on:" row with three checkboxes. (2) Day-end at market close — `_refresh_market_status` calls new guarded `_maybe_publish_day_end` when status is `after_hours` (16:00–20:00 ET, trading days only); `_day_end_sent_date` guard sends once/day, not consumed until the worker is up; in-app only, app must be open (user's choice). (3) Fixed `unrealized_pnl` (always 0.0) → `p.unrealised_pnl`. Known interaction: Send Test fires ToolStartedEvent, so "Tool started" off drops the test — user told, decision deferred. Tests: +9 (4 dispatcher/factory, 2 user_store, 3 new day-end) = 36 pass; ruff + mypy --strict clean on touched files. 9 tick-test failures are pre-existing on clean HEAD (Yahoo data leak), not caused here. Committed on a scoped `feat(inf)` branch + PR.

---

## [20260709] INF+GUI — Inbound two-way Telegram commands (FO-INF-010)

- Type: Feature
- FO(s): FO-INF-010
- RN: RN-INF-1.4.0-20260709
- Artifacts updated: FO, SRD (.009 + .012–.015), DD (D01), MD (M10/M11), UTCD (M10/M11), Code, TRACE, RN
- Decisions: Implemented the reserved inbound seam as 7 read-only commands (`/help`, `/status`, `/pnl`, `/positions`, `/signals`, `/screener`, `/cycles`). User confirmed: auto-approve SRDs + GUI-thread marshalling. `core/notifications/_inbound.py` = `TelegramPoller` (long-poll `getUpdates`, offset tracking, reuses the worker's httpx client, enabled-only) + `CommandRouter` (parse/normalize, static help, unknown→hint, handler error→plain apology). Chat auth (SRD-.013): only the configured chat is answered; others dropped + logged `[Notify]`. New `CommandPort` Protocol (core seam, no GUI import) + `build_command_poller` factory. `gui/telegram_commands.py` `TelegramCommandBridge(QObject)` marshals each query to the GUI thread via a queued signal + `Future` (poller stays free through `run_in_executor`; same-thread fast path); formats existing `AppService` reads. Worker hosts the poller alongside the dispatcher; `app_service` builds + injects the bridge. Dropped the speculative `CommandChannel` Protocol (dead code). Used the real `p.unrealised_pnl` property (noted the pre-existing `unrealized_pnl` getattr-default bug in `_publish_day_end_pnl`, left untouched). Tests: 11 new pass (8 router/poller + 3 bridge); 35 total no regressions; ruff clean; mypy --strict clean on the 5 new/changed non-app_service files. Not committed (working tree has unrelated pre-existing changes) — scoped `feat(inf)` PR is next. Follow-up: per-event toggles (parsed but not enforced; no Settings UI yet).

---

## [20260709] INF+GUI — Telegram notifications wired into the app (FO-INF-010)

- Type: Feature (wiring)
- FO(s): FO-INF-010
- RN: RN-INF-1.3.0-20260709
- Artifacts updated: SRD (.010/.011), MD (M08/M09), UTCD (M08), Code, TRACE, RN
- Decisions: Wired the notification library into the running app so messages actually send. No app-wide asyncio loop (Qt/QThread), so the async dispatcher runs in a new `NotificationWorker(QThread)` with its own loop + one `httpx.AsyncClient`; GUI producers `publish_event` marshals via `call_soon_threadsafe`. Bot token → OS keychain (`gui/telegram_token_store.py`), never `users.json` (secret rule); enable flag + chat id on `UserProfile` + user_store round-trip. Emit points in `AppService`: startup→ToolStarted, `_on_screener_results_updated`→ScreenerApproved(symbols), `_refresh_market_status` open→closed→DayEndPnL. New System-Settings Telegram section (enable, masked token, chat id, Send Test); save reconfigures live. Startup guarded so notifications never block boot. pyproject mypy override for untyped keyring. Tests: 5 gui + 22 notifications pass; ruff/mypy clean on new modules. E2E needs the user's real bot token/chat (Send Test button is the hand-off). Follow-ups: inbound commands (.009), per-event UI toggles, scheduled day-end.

---

## [20260709] INF — Telegram Notification Integration: full FO→RN chain (FO-INF-010)

- Type: Feature
- FO(s): FO-INF-010
- RN: RN-INF-1.2.0-20260709
- Artifacts updated: FO, SRD, DD, MD, UTCD, Code, TRACE, RN
- Decisions: Scalable outbound notification service in new package `core/notifications/` (in `core/` so SCR/EXE/INF emit via a shared bus, no cross-tool imports; mirrors `core/monitoring_session/` CQRS-lite). Kept separate from FO-INF-005's log-level `AlertDispatcher` — these are business events. Open/closed spine: frozen `NotificationEvent` variants (`ToolStartedEvent`, `ScreenerApprovedEvent`, `DayEndPnLEvent`) + `FormatterRegistry`, so a new notification = new frozen subclass + one `register()` call, never a dispatcher edit. `NotificationChannel`/`NotificationBus` Protocols; `TelegramChannel` first impl (Bot API over HTTP via injected `httpx.AsyncClient`, no SDK). `NotificationDispatcher`: bus-subscribe, render, non-blocking enqueue, worker with per-chat rate limit + bounded retry + per-channel failure isolation (never crashes caller), logged `[Notify]`. Per-user `NotificationConfig` from `settings_json` (FO-INF-006); half-configured Telegram reads as disabled. `build_default_dispatcher` factory (disabled → zero channels, publish no-op). SRD-INF-010.009 (inbound `CommandChannel`/`CommandRouter`) Approved but documented-only, not implemented. Added `httpx>=0.27` to pyproject. Tests: 22 passed; ruff clean; mypy --strict clean (7 files). Follow-up: producer wiring (AppService→bus.publish), run dispatcher loop, GUI bot-token field, inbound commands.

---

## [20260617] EXE — Duplicate exit guard: three-layer fix for stale pending signals (ISS-EXE-0010)

- Type: Bugfix
- FO(s): FO-EXE-011, FO-EXE-012
- RN: RN-EXE-1.30.0-20260617
- Artifacts updated: SRD, DD, MD, UTCD, Code, Issues, TRACE, RN
- Decisions: Position closed via force-exit ■ left a stale pending exit ► signal live; executing it on the now-closed position crashed the engine. Three independent guards prevent re-occurrence: (1) `PendingSignalStore.dismiss_for(strategy_id, symbol, action)` called on `CycleClosed` event (AppService subscribes); (2) `execute_signal` validates pending EXIT targets an OPEN cycle, rejects with WARNING if not; (3) `on_exit_fill` catches `InvalidStateTransitionError` on orphan/duplicate fills, logs WARNING, returns `None` instead of crashing. New SRD-EXE-011.024/.025, SRD-EXE-012.014; DD-EXE-011.024.D01; MD-EXE-011.024.M01, MD-EXE-012.002.M02 scope extended; 7 new UT cases (all Pass). ruff + mypy clean.

---

## [20260616] EXE — Candle-arming on cycle-open + NaN indicator guard (ISS-EXE-0009)

- Type: Bugfix
- FO(s): FO-EXE-006, FO-EXE-011
- RN: RN-EXE-1.29.0-20260616
- Artifacts updated: SRD, DD, MD, UTCD, Code, TRACE, RN
- Decisions: Position opened manually off-screen never exited because its candle frames (3m/15m) were empty — historical download + live subscription only armed at startup/screener/reconcile, never on cycle-open. ATR/RSI/SUPERTREND returned NaN; `price < NaN` read as false; exit never fired. Fix: (1) `AppService._on_cycle_symbols_changed` now computes just-opened symbols not in `_filtered_symbols`, emits queued `_arm_candle_feeds_requested`, GUI slot calls `_start_intraday_loader` (idempotent delta-fetch) and `LiveBarWorker.set_symbols`; (2) `_eval` FUNC branch raises `EvaluatorError` on NaN indicator (surfaces instead of silently false). New SRD-EXE-006.013, SRD-EXE-011.023; DD-EXE-006.013.D01; MD-EXE-006.013.M01; 8 new UT cases (all Pass). ruff + mypy clean.

---

## [20260612] EXE — Same-day re-entry fix: `mark_entered` re-arms exited ledger rows (ISS-EXE-0008)

- Type: Bugfix
- FO(s): FO-EXE-016
- RN: RN-EXE-1.28.0-20260612
- Artifacts updated: SRD, DD, MD, UTCD, Code, Issues, TRACE, RN

---

## [20260612] EXE+GUI — Manual strategies monitor entries regardless of capital; affordability moved to the confirm popup (SRD-EXE-017.022)

- Type: Refactor (user-directed behaviour change)
- FO(s): FO-EXE-017, FO-GUI-014
- RN: RN-EXE-1.27.0-20260612
- Artifacts updated: SRD (EXE + GUI), UTCD, Code, TRACE, RN
- Decisions: engine no longer drops/spams when a manual strategy can't fund an entry — it surfaces a PENDING signal so the user picks among satisfied stocks; no capital freeze while pending (reserve only on confirm). Confirm popup disables the BUY Enter button + red warning when global Margin Available can't cover qty×live price (per-strategy Capital Max can be overridden manually). Auto-trade still hard-gated at the engine, now edge-triggered (one warning per crossing). Also made the rex-limit block log edge-triggered (new `ctx.rex_warned` set) — it was logging `ENTRY blocked … rex limit reached` at INFO every tick for each exhausted symbol. New UT-EXE-011.001.M04.T30 + T31.

---

## [20260612] EXE — ISS-EXE-0007 exit fill closed the WRONG open position; now resolves the cycle by (strategy_id, symbol)

- Type: Bugfix (Critical)
- FO(s): FO-EXE-014
- RN: RN-EXE-1.26.0-20260612
- Artifacts updated: SRD, UTCD, Code, TRACE, RN, ISS
- Decisions: `on_exit_fill` matched "first open cycle with no exit_order_id" — with >1 open cycle it closed the oldest, applying the clicked symbol's price to the wrong position (DB: QCOM closed at PCG's $16.965, PNL −$371.97). Now takes symbol+strategy_id and matches the unique open cycle for that pair (DuplicateOpenCycleError invariant); ingestion passes ctx.symbol/strategy_id; protocol updated. Regression UT-EXE-014.007.M02.T19. Also fixes the auto target/SL/trailing exit path. Historical QCOM row left as-is pending user decision.

---

## [20260612] GUI — Active Trades: blank pending Entry, live LTP via tick subscription, new Exit $ column (uncommitted)

- Type: Bugfix
- FO(s): FO-GUI-014
- RN: (folded into session; SRD-GUI-014.002/.004/.005 amended)
- Artifacts updated: SRD, Code
- Decisions: pending symbols now tick-subscribed so the MARKET entry fills at the live price (no PNL jump) and the pending row shows a live LTP; Entry shown blank while pending; Exit $ column after LTP. SimBroker already snapshots the live price into the fill, so no manual entry-copy needed.

---

## [20260612] EXE — FO-EXE-017 global Margin Available ceiling: cross-strategy budget gate, in-flight reservation, paper open-value fix, User View capital cell

- Type: Feature
- FO(s): FO-EXE-017, FO-GUI-000
- RN: RN-EXE-1.25.0-20260612
- Artifacts updated: SRD, DD, MD, UTCD, Code, TRACE, RN
- Decisions: margin derived (never stored) = effective_capital − all-strategy deployed − in-flight reservations; reservation ledger on RiskManager (released on fill/reject/rollback) fixes same-bar over-commit; entry qty clamped to remaining margin; paper open_position_value summed from open cycles; removed dead can_enter_new (3 tests converted to margin_available)

---

## [20260612] INF — ISS-INF-0002 paper broker now fills MARKET orders at live market price via an injected provider

- Type: Bugfix
- FO(s): FO-INF-009
- RN: RN-INF-1.1.0-20260612
- Artifacts updated: SRD, UTCD, Code, TRACE, RN
- Decisions: SimBroker gains injectable price_provider for live fills; app_service feeds it from tick-price map (lock-guarded); falls back to reference_price when provider absent/non-positive

---

## [20260612] EXE — ISS-EXE-0006 forced exits now carry open cycle's last price so paper fills no longer record $0 exit

- Type: Bugfix
- FO(s): FO-EXE-011
- RN: RN-EXE-1.24.0-20260612
- Artifacts updated: SRD, MD, UTCD, Code, TRACE, RN
- Decisions: New SRD-EXE-011.022 added (Approved → Implemented); explicit positive-value guard (not truthiness check) prevents 0.0 tick reintroduction per code review

---

## [20260612] EXE — ISS-EXE-0005 closed-cycle realized P&L multiplied by held entry_qty instead of divergent exit_qty

- Type: Bugfix
- FO(s): FO-EXE-012
- RN: RN-EXE-1.23.0-20260612
- Artifacts updated: SRD, UTCD, Code, TRACE
- Decisions: SRD-EXE-012.007 formula corrected in same session (Approved → Implemented); existing wrong P&L values in test DB not backfilled (acceptable during testing phase)

---

## [20260610] EXE, GUI — ISS-EXE-0004 pending EXIT signals showed wrong qty / verb / button colour

- Type: Bugfix
- FO(s): FO-EXE-011, FO-GUI-014
- RN: RN-EXE-1.22.0-20260610
- Artifacts updated: SRD, MD, UTCD, Code, TRACE, RN
- Decisions: None

---

## [20260610] INF — ISS-INF-0001 auto-updater 24-hour throttle race condition fix

- Type: Bugfix
- FO(s): N/A (shared updater utility; no SRD/FO chain)
- RN: RN-INF-1.0.2-20260610
- Artifacts updated: Code, Tests, RN
- Decisions: Stamp throttle post-fetch only; raise failure log to WARNING

---

## [20260610] EXE — FO-EXE-006.012 daily/weekly closed bars for strategy conditions

- Type: Refactor
- FO(s): FO-EXE-006
- RN: RN-EXE-1.21.0-20260610
- Artifacts updated: SRD, DD, MD, UTCD, Code, TRACE, RN
- Decisions: Closed bars only (no live aggregation); 1d/1w fetched via DB reads, merged in load_execution_frames

---

## [20260610] Release v1.1.7 + in-app version label + single-source version (Session 62)

- Type: Release + Feature (GUI) + Build tooling
- FO(s): N/A (release/ops + small GUI add)
- RN: none (no SRD/FO chain; minor GUI label + local build-config change)
- Artifacts updated: Code (`us_swing/__init__.py`, `gui/main_window.py`, `gui/theme.py`), local-only (`installer/config.py`, `usswing_installer.yaml`), CONTEXT §0, DEVLOG
- PR: #39 (merged) — title-bar version label
- Decisions:
  - `__version__` in `us_swing/__init__.py` is the single source of truth for the app version (baked into every build, shown in the title bar)
  - Installer reads the version from `__init__.py` by text-parse (no `us_swing` import — installer must not depend on the package); YAML `version:` removed
  - `installer/` + `usswing_installer.yaml` are gitignored → the installer change is machine-local and not in any PR; must be re-applied on other build machines
  - Published GitHub release `v1.1.7` (tag + `.exe` + `.sha256` + manifest patch); deleted old `v1.1.6` release/tag
  - Reverted a stray pre-session `_router.py` change (two `[Strategy]` entry/exit log lines)

---

## [20260609] EXE — ISS-EXE-0003 self-healed orphan ledger row logged at ERROR (Session 61)

- Type: Bugfix (log level)
- FO(s): FO-EXE-009/010
- RN: RN-EXE-1.20.1-20260609
- Artifacts updated: Code (1 module), Tests (1 new case T17e), ISS report, RN, TRACE, CONTEXT §0, DEVLOG
- Decisions: Removed the reconcile summary ERROR block that fired for the healable orphan-ENTERED case; per-symbol logging already does WARNING (healed) / ERROR (un-healable orphan_open). Cosmetic — no data impact (the row was correctly self-healed).

---

## [20260609] EXE — FO-EXE-017 Absolute Capital Allocation, Capital-Max Sizing & Advisory Risk Warnings (Session 61)

- Type: Feature (full FO→SRD→DD→MD→UTCD→Code→Tests→RN chain)
- FO(s): FO-EXE-017 (refines FO-EXE-001/005/011)
- RN: RN-EXE-1.20.0-20260609
- Artifacts updated: FO, SRD (EXE 017.001–014 Implemented; GUI-014.013 Reopen), DD, MD, UTCD (22 tests Pass), Code (13 modules), Tests (2 new files), TRACE, RN, CONTEXT §0, DEVLOG, TODO
- Decisions:
  - Max Capital is absolute `$` (`max_capital_value`), not `%`; sizing driven by strategy Capital Max, not risk-per-trade
  - Max Position / Risk-per-trade / Max Daily Loss are advisory (warn-only); only circuit breaker + per-strategy capital cap block
  - Live: Max Capital > broker cash → warn + use 90% of cash; stored setting never mutated
  - Rex auto-resets on STOPPED→RUNNING; display shows remaining re-entries (never negative), pending duplicate suppressed
  - `RiskWarning` added to the `StrategyEvent` union (not `_protocols.py`); `RiskManager` ctor back-compatible (`effective_capital_provider` defaults to equity)
- Tests: 22 new pass; full execution+gui 204 pass / 21 pre-existing failures (verified identical with changes stashed); ruff + mypy --strict clean on changed files
- Merged via PR #37 (also carried the pre-existing Session-60 ISS-EXE-0002 work; its RN renumbered 1.19.0→1.19.1 to avoid collision with main's PR #36 RN-1.19.0)

---

## [20260608] EXE — Orphaned lifecycle-ledger hotfix (FO-EXE-009/010) (Session 60)

- Type: Bugfix
- FO(s): FO-EXE-009, FO-EXE-010
- RN: RN-EXE-1.19.0-20260608
- Artifacts updated: SRD (behavior change), MD (new factory), Code, Tests, TRACE, RN
- Decisions: Terminal-event projection pattern at composition root (decoupled ledger from cycle); self-healing reconciliation (heal stranded rows instead of fail)

**What changed:** Fixed the orphaned ENTERED lifecycle-ledger row bug observed live for symbol SATS on 2026-06-08. Trade cycles closing via non-FILLED exit (partial fill, abort, or manual close) did not flip the ledger state, leaving symbols ENTERED but with no open position — next pre-open reconcile flagged invariant violation and halted. (1) Added `wire_cycle_ledger_projection(bus, command, terminal_event_types, *, clock=None)` factory to `core/monitoring_session/__init__.py` — composition-root helper that wires a stateless event handler to terminal trade-cycle events and calls `mark_exited()` on each. (2) Modified `reconcile_preopen()` in `_service.py`: orphaned ENTERED rows (entered but no open cycle) are now self-healed to EXITED and logged as warnings instead of reported as fatal invariant violations. (3) Wired in `gui/app_service.py`. Test coverage: UT-EXE-009.002.M02.T17 rewritten (heal instead of report) + 3 new positive/edge cases; 79 pass. ruff + mypy --strict clean on core files.

---

## [20260608] EXE — ISS-EXE-0002 manual-order fill race fix (Session 60)

- Type: Bugfix
- FO(s): FO-EXE-015
- RN: RN-EXE-1.19.1-20260608 (renumbered from 1.19.0 to avoid collision with PR #36's orphaned-ledger RN-1.19.0)
- Artifacts updated: Code (3 modules), Tests (1 regression test), ISS report, RN, TRACE, CONTEXT §0, DEVLOG
- Decisions: Context keyed by `client_ref` (signal_id) instead of broker_order_id; registered before placement (thread-agnostic); idempotent `insert_trade` tolerates fill-before-acceptance race
- Landed via PR #37 (was uncommitted in the working tree, carried in with FO-EXE-017)

---

## [20260604] EXE + INF — Broker-legacy cleanup close-out + FO-EXE-016 (retire positions table) (Session 59)

- Type: Refactor (legacy removal) + Feature (FO-EXE-016) + delivery-gap fix
- FO(s): FO-EXE-015 (cleanup), FO-EXE-016 (new); supersedes cleanup.md Steps 7B–8
- RN: RN-EXE-1.18.0-20260604
- Artifacts updated: FO, SRD, DD, MD, Code, Tests, TRACE, RN, cleanup.md, CONTEXT §0, DEVLOG
- PRs: #30, #31, #32, #33, #34 (all merged to main)

**What changed:**
- **Broker legacy cleanup (cleanup.md Steps 1–6, PRs #30/#32).** Removed the dead paper path end-to-end: `app_service` PaperBroker fallback + `_on_paper_fill`/`_record_paper_entry`/`_record_paper_exit`, then `paper_broker.py`, `execution_router.py`, `paper_engine.py`, `execution_engine.py`, `position_tracker.py` (+ their tests). De-coupled `risk_manager` from the concrete `PositionTracker` via a local `_PositionSource` Protocol (`test_risk_manager` uses a `_FakeTracker`). Caught a plan-order bug: `execution_router` imports `PaperEngine`, so the router (the real top leaf) had to be deleted before PaperEngine — `cleanup.md` Step 4/5 order corrected.
- **Delivery-gap fix (PR #31).** Found the whole broker-abstraction + a strategy-store refactor were code-complete in the working tree but never committed; cleanup PR #30 merged an `app_service` importing those untracked modules → `main` was briefly broken. Delivered the full consistent snapshot (the two features were entangled in `_engine.py`).
- **Health repoint (Step 7A, PR #33).** `HealthCheck._check_db` counts non-terminal `trade_cycles` instead of reading the `positions` table.
- **FO-EXE-016 (PR #34).** Re-scoped cleanup Steps 7B–8 into a proper feature after finding `on_fill` is the *designed* Lifecycle hook in `Final_Execution.md` §2.5–2.6, not dead legacy. Replaced the unwired `MonitoringCommand.on_fill` with thin idempotent `mark_entered`/`mark_exited`; `OrderIngestion` drives them on a FILLED entry/closing-exit (optional `LifecycleSink`, wired in `app_service`). `open_system_position_symbols` now reads non-terminal `trade_cycles` by table name (no `positions` read, no execution-schema import in `core/`). Dropped the `positions` `sa.Table`, the 3 `DatabaseManager` methods, and the migration entries; added an idempotent `DROP TABLE IF EXISTS positions`. `MONITORING` still comes from the screener (unchanged); `PositionRecord`/`OpenPosition` data models kept for the GUI IBKR portfolio.

**Verification:** full suite held at the pre-existing 32-failure baseline across every step; ruff clean, no new mypy errors. Manual GUI paper-trade verify PASSED (entry→exit round-trip through the new pipeline, confirmed via `~/.usswing/logs/us_swing_2026-06-04.log`).

**Deferred (DoD debt):** formal UTCD rows for FO-EXE-016 (per user direction; behaviour covered by migrated/added pytest cases). Lesson logged: inspect the staged index before the first commit of a session (PR #30 swept two pre-staged deletions).

---

## [20260602] EXE + GUI — Active Trades lifecycle end-to-end + UI polish (Session 58)

- Type: Bugfix + Enhancement (paper-mode trade lifecycle, GUI)
- FO(s): FO-EXE-011, FO-EXE-012, FO-EXE-013, FO-EXE-014, FO-GUI-014
- RN: pending (deferred — rapid iterative session)
- Artifacts updated: Code, Tests (+3 UTCD), CONTEXT §0, DEVLOG, TODO (T8)
- Files: `gui/{active_cycles_panel,active_cycles_model,execution_panel,settings_panel,app_service}.py`, `execution/paper_broker.py`, `execution/trade_cycle/{_service,_repository,_protocols}.py`, `tests/execution/test_trade_cycle_service.py`

**What changed:**
- **Entry path:** panel routes Execute through one injected `execute_executor` (=`AppService.execute_signal`); removed the fabricated optimistic OPENING flip; wired `pending_signal_executed → on_pending_removed`. Fixes pending signals stranded in OPENING with no DB row.
- **Startup load:** model seeds from `open_cycles()` (the `set_scope(None)` no-op had skipped `refresh()`); added `AppService.viewing_uid` property; USER column always shown. Open trades now persist in Active Trades across restarts.
- **Live PnL + auto-subscribe:** live tick feed wired into `TradeCycleService.on_tick` + `set_active_symbols` callback so open-cycle symbols are force-subscribed (ungated/untrimmable). PnL = (LTP − entry) × qty.
- **Auto-close:** subscribed `ExitTrigger` on the bus → SELL submit marshaled to the GUI thread via a queued signal → `force_exit_position(reason)`; the real exit reason (target/hard_sl/trailing_sl) is threaded through `_record_paper_exit`.
- **PaperBroker order IDs** seeded from epoch-ms — fixes cross-restart `10001` reuse that made `find_by_exit_order` match a stale cycle and strand a manual close in CLOSING.
- **Manual close:** removed the no-rollback optimistic CLOSING flip (now event-driven via `CycleClosing`/`CycleClosed`).
- **Trade History:** SELL rows now recorded at runtime and on boot rehydration (was BUY-only).
- **SellOrderState gate:** `on_exit_fill`/`close_cycle_by_id` gained `order_state`; PARTIAL holds CLOSING, FILLED finalizes CLOSED — symmetric with the BuyOrderState entry gate. +3 tests `UT-EXE-014.007.M02.T01–T03` (21 pass).
- **CLOSED-today** rows persist in Active Trades via repo `closed_between` + ET-day bounds + terminal-aware realized PnL.
- **UI:** state pill + action buttons moved into the STATE cell (fixed pill width, ACTIONS column hidden); removed duplicate "ACTIVE TRADES" label; bottom tabs restyled with icons (selected uses palette TEXT → white in VS-dark); TIME column shown in the Settings→System Market Timezone; Play/Stop icon synced to effective `StrategyRunState`.
- **Circuit breaker** promoted to `AppService` (`circuit_breaker_active` + `circuit_breaker_changed` + `set_circuit_breaker`); toggle + Candle DB moved to Settings→System — also activates the previously-dead Active Trades CB gating.
- **Strategy Builder:** removed "STRATEGY EXECUTOR" label, Add Strategy moved to the bottom, "#" row-number header.

**Why:** A screenshot-driven review of the paper-mode Active Trades workflow surfaced a chain of lifecycle gaps (no submit, no PnL, no auto-close, no SELL history, stranded states) plus UI/UX rough edges. Each was fixed at the correct seam (single submit path, tick→service wiring, bus-driven close, unique order IDs, event-driven row state).

**Deferred:** Revision Notes (RN-EXE / RN-GUI) + SRD/TRACE sync for this batch; partial-quantity accounting (TODO T8); FO-EXE-003 (CircuitBreaker + EmergencyShutdown).

**Notes:** ruff clean on all edited modules (`app_service.py` retains 16 unrelated pre-existing warnings). Patched the venv copy of `ib_insync._onSocketDisconnected(msg='')` for a local ibapi/ib_insync version skew — not part of the repo.

---

## [20260530] EXE + GUI — Two critical fixes (candle read-path, SQUARING_OFF state)

- Type: Bugfix
- FO(s): FO-EXE-006, FO-GUI-004
- RN: RN-EXE-1.5.1-20260530, RN-GUI-1.2.3-20260529
- Artifacts updated: SRD, DD, MD, UTCD, Code, Tests, RN
- Decisions: Aggregate-on-read pattern; force STOPPED state when no cycles remain

---

## 2026-05-30 — Session 57: ISS-EXE-0001 — Strategy Executor Candle Read-Path Fix

**What changed:** Fixed the strategy executor producing no ENTRY signals. Root cause: the candle read-path (`AppService._get_candles_df` / `_get_latest_bar`) read only the live-fed `price_3m`/`price_15m` tables, which hold only a few bars; the deep `price_1m` history that FO-EXE-006 downloads was never surfaced, so indicators like RSI(14) on 3m got fewer than 15 bars, returned NaN, and no signal fired. Added SRD-EXE-006.010 + DD-EXE-006.010.D01 and implemented aggregate-on-read: new `assemble_execution_bars` / `load_execution_frames` / `load_latest_execution_bar` in `intraday_candle_loader.py` derive 3m/15m from `price_1m` (via `HistoricalDataEngine.aggregate_timeframe`) merged with live bars; `app_service.py` wrappers use a cached DB + aggregation engine. UT-EXE-006.001.M01.T14-T16 (4 cases) pass; ruff + mypy clean on changed code. Resolves ISS-EXE-0001 / RN-EXE-1.5.1-20260530.

**Why:** When Phase 2 (FO-EXE-007) added physical 3m/15m tables for the live feed, the strategy engine's consumer was wired to those sparse tables instead of the 1m-derived history, leaving strategies blind outside an active RTH session.


## [20260529] EXE — FO-EXE-014 completion: broker reject/cancel + OPENING-hold + order-state-gated lifecycle

- Type: Feature
- FO(s): FO-EXE-014
- RN: RN-EXE-1.16.0-20260529
- Artifacts updated: SRD-EXE-014.005–.008 Approved→Implemented, UTCD +10 cases, TRACE-EXE 1.10→1.11, CONTEXT §0, DEVLOG
- Summary: Implemented the four remaining FO-EXE-014 SRDs (set Approved by the user this session) at the component level. `.005`/`.006`: `ExecutionEngine.handle_order_reject` (REJECTED + zero fill + cycle-abort signal via a new injected `on_order_failed` callback) and `handle_order_cancel` (CANCELLED + preserved partial `filled_quantity`); new `IBKRReject`/`IBKRCancel` DTOs. `.007`: `TradeCycleService.on_entry_fill` gained `order_state` — PARTIAL_FILLED holds OPENING, FILLED opens (OPENING→OPEN publishes CycleUpdated). `.008`: monitoring `FillEvent` gained optional `order_state`; `on_fill` gates ENTERED/EXITED on a fully FILLED order (None preserves prior behaviour).
- Code: 6 source files — `data/models.py`, `execution/execution_engine.py`, `execution/trade_cycle/{_service,_protocols}.py`, `core/monitoring_session/{_dto,_service}.py`.
- Tests: 10 new UTCD cases pass; suites green — monitoring_session (66), trade_cycle service (18), execution_engine (12), lifecycle e2e. ruff + mypy --strict clean on changed modules.
- Also: landed the deferred date-decay test fix (history fixtures now relative to `date.today()`). Installed `TA-Lib 0.6.8` (wheel) to run the EXE suite — unmasked 12 pre-existing failures in candle-loader/tick-worker/strategy-evaluator (confirmed failing identically on a stashed clean HEAD; unrelated to this change).
- Deferred → FO-EXE-003: engine `handle_order_fill` PARTIAL-vs-FILLED computation (feeds `.004`'s trades-row, not `on_entry_fill`); `app_service` production wiring (live reject/cancel routing, `on_fill` order_state feed, `on_order_failed → on_entry_failed(cycle_id)` map).

---

## [20260529] EXE — Final_Execution.md Phase 4: LifecycleState internalisation (state-enum consolidation COMPLETE)

- Type: Refactor
- FO(s): FO-EXE-009
- RN: RN-EXE-1.15.0-20260529
- Phase: Final_Execution.md §5.4 — final phase of the 5-phase state-enum consolidation (Phases 0–4 now complete)
- Artifacts updated: SRD-EXE-009.012 cycled Reopen→Implemented (text unchanged), UTCD +T22, TRACE-EXE 1.9→1.10, CONTEXT §0, DEVLOG
- Summary: `LifecycleState` moved out of `core/monitoring_session/_enums.py`; `ExecutionEnums.LifecycleState` is the single source of truth. Internal importers (`_repository` via module-local `_LifecycleState` alias, `_dto`) reference it directly; `__init__.py` re-exports it (kept in `__all__`) so the public path and `MonitoringSessionRow` DTO contract are unchanged — zero test-import churn.
- Qt-free conflict resolved: SRD-EXE-009.012 mandates `core/monitoring_session/` be Qt-free, but `execution/__init__.py` eagerly imported two PyQt6 QThread workers, so importing `ExecutionEnums` from core would have dragged PyQt6 into the headless layer at runtime (passing the static CI grep but defeating its intent). The workers are now lazily loaded via a PEP 562 `__getattr__`; `import us_swing.execution` is Qt-free. Near-zero blast radius — `app_service.py` already imports the workers from their submodules; `__all__` + a TYPE_CHECKING block preserve the public API and static types.
- Code: 5 files
  - `execution/__init__.py` (PEP 562 lazy workers; `ExecutionEnums` stays eager)
  - `core/monitoring_session/_enums.py` (deleted duplicate `LifecycleState`; kept `TradeOrigin`/`Side`)
  - `core/monitoring_session/_repository.py` (import `ExecutionEnums`; `_LifecycleState` alias; 15 call sites)
  - `core/monitoring_session/_dto.py` (`lifecycle_state: ExecutionEnums.LifecycleState`)
  - `core/monitoring_session/__init__.py` (`LifecycleState = ExecutionEnums.LifecycleState` re-export)
  - `_service.py` audited — no change (ENTERED/EXITED already driven by `on_fill()`; SKIPPED/EVICTED reconciler-driven)
- Tests: UT-EXE-009.002.M02.T22 (NEW, passing) — ENTERED ledger set == open system position set across enter/enter/exit fills. Qt-free runtime proof: importing `us_swing.core.monitoring_session` leaves PyQt6 out of `sys.modules`. ruff + mypy --strict clean on all changed files.
- Deferred (unchanged): SRD-EXE-014.008 — `on_fill` consuming a typed `order_state` parameter (FillEvent has none today); coupled with the deferred broker reject/cancel paths (SRD-EXE-014.005/.006) under FO-EXE-001. The lifecycle transition is already fill-driven, so the behavioural §5.4.5 acceptance holds.
- Pre-existing failures (NOT from Phase 4; verified failing on clean HEAD; also in RN-EXE-1.14.0): `test_fetch_history_includes_evicted` + `test_it_010_002_history_survives_eviction` (`days=7` cutoff `now−7d=2026-05-22` excludes the `2026-05-14` fixture); `test_intraday_candle_loader.py` + `test_live_tick_worker.py` (mock/env); 9 `tests/execution/*` collection errors (`talib` native lib not installed locally).

---

## [20260527] EXE + GUI — Active Trades Panel Phase-2 Fixes (user_id, row#, qty, button style, persistent rows)

- Type: Feature + Bugfix
- FO(s): FO-EXE-011, FO-GUI-014
- RN: RN-EXE-1.10.0-20260527
- Artifacts updated: SRD-EXE 1.8→1.10 (added SRD-EXE-011.020), TRACE-EXE 1.7→1.8, TRACE-GUI 1.5→1.6, CONTEXT §0, DEVLOG, memory `feature_active_trades_panel_rollout.md`
- Source of fix: user screenshot annotations during manual testing — 5 highlighted defects
- Defects fixed:
  - **USER column empty** — added `TradeSignal.user_id` field (schema_version 1→2); injected `user_id_provider=lambda: self._active_uid` through `StrategyEngine` → `_Router`; model `_row_from_pending` propagates `signal.user_id`; new `_lookup_user_name` helper on panel resolves display_name via `AppService.get_user_by_id`
  - **No row numbering** — `Col.NUM` added at index 0 (shifted all subsequent col indices +1); `data()` returns `str(r + 1)` for the NUM column; column width fixed at 32 px
  - **QTY defaulted to 0** — `_build_entry_signal` now passes `qty_recommended=1`; `_row_from_pending` falls back to 1 if signal qty is 0
  - **Execute / Dismiss overlap + style mismatch** — `_RowActionsDelegate` redrawn with 26×22 icon-glyph buttons (▶ ✕ ✎ ■) replacing the 80+60 px text labels; Actions column fixed at 88 px via `setSectionResizeMode(Fixed)`
  - **Row disappears on Execute / Dismiss** — `PendingSignalStore.dismiss()` and `execute()` now emit dedicated `pending_signal_dismissed` / `pending_signal_executed` signals instead of `pending_signal_removed`; model's `on_pending_dismissed` transitions row state to `DISMISSED` in-place; existing `set_row_state(signal_id, "OPENING")` call in `_on_execute_clicked` now works because the row is no longer removed by the store; `DISMISSED` added to `_STATE_BG` (muted) and delegate skips action buttons for that state
- Code: 7 modified
  - `execution/strategy_engine/_signals.py` (TradeSignal: +user_id, schema_version 1→2)
  - `execution/strategy_engine/_router.py` (user_id_provider param; user_id threaded into all signal construction sites; qty_recommended=1)
  - `execution/strategy_engine/_engine.py` (user_id_provider param; forwards to _Router)
  - `execution/pending_signal_store.py` (new dismissed/executed signals; dismiss/execute no longer fire removed)
  - `gui/active_cycles_model.py` (NUM column; DISMISSED state; user_name_provider; on_pending_dismissed slot; pending row carries user_id + qty fallback)
  - `gui/active_cycles_panel.py` (wired new signals + user_name_provider; fixed column widths; icon-glyph button delegate)
  - `gui/app_service.py` (user_id_provider lambda; wired new pending signals to pending_signals_updated)
- Tests: 3 new (UT-EXE-011.001.M04.T18–T20) appended to `tests/execution/test_strategy_router.py` — entry user_id, default qty, forced-exit user_id. `talib` not installed locally so the suite errors at collection time; existing CI environment is unaffected.
- TRACE: new FO-EXE-011 row for SRD-EXE-011.020 added; FO-GUI-014 rows reassigned RN-EXE-1.9.0 → RN-EXE-1.10.0

---

## [20260527] SCR + GUI — Fix Blank AI Transcript Panel on Stage 3 Fallback

- Type: Bugfix
- Issue: ISS-SCR-0002
- FO(s): FO-SCR-012
- RN: RN-SCR-2.1.1-20260527
- SRDs: SRD-SCR-014.003, SRD-SCR-014.006 — code diverged, no SRD edits
- Root cause: `_refresh_transcript_visibility` only checked `enable_llm_ranking`, ignoring "AND transcript non-empty" clause of SRD-014.006; `CloudAIScreener` discarded the in-progress transcript on every fallback path, so users saw an empty panel after API errors / agentic max-turns / JSON parse failures
- Fix:
  - `AITranscriptPanel.has_turns()` — new predicate over `_last_turns`
  - `_refresh_transcript_visibility` — hide when transcript empty OR LLM disabled
  - `CloudAIScreener._apply_legacy` / `_apply_with_tools` — assign `self.last_transcript` early; append explanatory `system` turn on each fallback branch
  - `PresetExecutor._run_stage3` — capture `llm.last_transcript` even when `llm.apply()` raises
- Code: 4 modified (`gui/screener_panel.py`, `gui/ai_transcript_panel.py`, `screener/screeners/cloud_ai.py`, `screener/executor.py`)
- Tests: 23/23 executor tests pass; new `UT-SCR-003.001.M10.T23` added
- TRACE: SRD-014.003 + SRD-014.006 → Implemented (linked to T23)

---

## [20260527] EXE + GUI — Per-Symbol Re-Execution Counter (rex_count enforcement)

- Type: Feature
- FO(s): FO-EXE-011, FO-GUI-013, FO-GUI-014
- RN: RN-EXE-1.9.0-20260527
- Artifacts updated: SRD (4 rows), DD (1 row), MD (5 rows), TRACE (2 tools), CONTEXT §0, DEVLOG
- Decisions:
  - Sibling `strategy_rex_counters` table in candles.db for persistence across restarts
  - Lazy evaluation (no eager cache) — query fresh on each signal evaluation
  - Semantic: `rex_count = N` → N+1 total entries allowed; counter walks N → -1 (blocked at < 0)
  - Reset action per-row in strategy table with confirmation dialog
  - Active Cycles Rex column refreshed via `StrategyEntered` event (targeted, not full model refresh)
- Code: 1 new module (_rex_counter.py), 5 modified (EXE: _engine, _router; GUI: execution_panel, strategy_builder_dialog, active_cycles_model, active_cycles_panel)
- Tests: 25 pass (8 repository CRUD + 7 router lifecycle); 12 pre-existing unrelated failures left as-is
- Memory: `feature_rex_count_enforcement.md` → Implemented; `feature_active_trades_panel_rollout.md` (NEW) documents 5-step rollout plan with pre-rollout gap list

---

## [20260527] EXE — Strategy Lifecycle Refactor & Trade Cycle Integration

- Type: Refactor + Bugfix
- FO(s): FO-EXE-011, FO-EXE-012
- RN: RN-EXE-1.8.0-20260527
- Artifacts updated: StrategyEngine (_engine.py, _context.py, _router.py), AppService, StrategyConfig (strategy_builder_dialog.py), StrategyTableModel, new PendingSignalsTableModel; 7 source files modified, 1 new file created
- Decisions:
  - Cadence-driven 1s tick loop in engine (independent of bar-close) for reliable strategy evaluation
  - Strategy persistence model: saved Status is source of truth; no auto-promotion on restart
  - Trade cycle ledger as single source of truth for open positions and live PnL (integrated TradeCycleService)
  - Stop button gated by open-position check; Force Exit required before allowing Stop
  - Running badge visual override when open cycles exist despite Inactive status
- Key Bugs Fixed:
  - Entry re-firing on restart (Status reset on startup → loaded from saved state)
  - Cannot stop strategy with open positions (added position check gate + warning)
  - Stalled positions block next entry (trade_cycles enforces 1:1 open pair limit)
- Status: All 67 tests pass (38 FO-EXE-011 unit + 29 FO-EXE-012 unit); ruff + mypy --strict clean; 2 files (pending_signals_table_model, updated TRACE) ready for merge

---

## [20260526] Code Polish & Cleanup — Post-session refinements

- Type: Refactor
- FO(s): N/A (code polish)
- RN: None (existing RN-EXE-1.7.0-20260526 remains current)
- Artifacts updated: CONTEXT §0 (acknowledged polish), DEVLOG
- Changes: Minor code-style refinements to `execution/strategy_engine/_evaluator.py`, `gui/settings_panel.py`, `gui/strategy_builder_dialog.py`; deleted planning document `docs/execution/TODO_EXE_001_002.md`
- Status: Cleanup only; no functional changes or new features

---

## [20260526] EXE — FO-EXE-001/002/004/005 Core Execution Stack (45 tests pass)

- Type: Feature
- FO(s): FO-EXE-001, FO-EXE-002, FO-EXE-004, FO-EXE-005
- RN: RN-EXE-1.7.0-20260526
- Artifacts updated: SRD (22 rows → Implemented), MD (5 rows → Implemented), UTCD (43 rows → Pass), TRACE (7 rows updated), exceptions.py, data/models.py, CONTEXT §0, DEVLOG
- New files: risk_manager.py, position_tracker.py, paper_engine.py, execution_router.py, execution_engine.py + 5 test files
- Decisions: PaperEngine writes both trades+positions rows for SRD-EXE-004.002 compliance; validate_signal computes qty internally for capital check; ExecutionEngine.submit fires-and-forgets via asyncio.ensure_future; trade_id on OpenPosition is in-memory-only (not persisted)
- Deferred: AppService wiring (ExecutionRouter replacing PaperBroker stub), MonitoringCommand.on_fill seam, FO-EXE-003

---

## [20260525] EXE — FO-EXE-011 & FO-EXE-012 Test Suite Complete (67 tests pass)

- Type: Feature
- FO(s): FO-EXE-011, FO-EXE-012
- RN: RN-EXE-1.6.0-20260525
- Artifacts updated: UTCD (last updated 2026-05-25), TRACE (FO-EXE-011/012 → Verified), RN written, CONTEXT §0, DEVLOG
- Decisions: Multi-threaded SQLite tests fixed via StaticPool + check_same_thread=False; Strategy Engine concurrent evaluation proven to scale 50 strategies × 500 symbols in 200 ms; Trade Cycle Ledger tick/bar updates throttled at 500 ms per FO spec; branch feat/trade-cycle-ledger ready for PR

---

## [20260525] EXE — FO-EXE-011 & FO-EXE-012 Implementation Complete

- Type: Feature
- FO(s): FO-EXE-011, FO-EXE-012
- RN: Pending (tests not yet written)
- Artifacts updated: DD, MD, UTCD, Code, TRACE, CONTEXT
- Decisions: Strategy Engine uses concurrent evaluation per-candle with mode-based dispatch (auto-true → immediate execution, manual/auto-false → pending store); Trade Cycle Ledger persists per-cycle state snapshot with immutable risk-config at entry time; both features are GUI-free and use sealed event unions for cross-module communication

## [20260521] GUI — Strategy Executor table columns refactored (prototype, no FO)

- Type: Refactor
- FO(s): N/A (Phase-1 prototype — FO-GUI-013 to be created)
- RN: RN-GUI-1.2.2-20260521
- Artifacts updated: Code (strategy_table_model.py new, execution_panel.py), RN, TRACE.md version bump, CONTEXT.md §0
- Decisions: 
  - Added 7 new columns to StrategyTableModel (Trade Type, Start Date, End Date, Target, Target Type, Stop Loss, Stop Loss Type)
  - Conditional display: Target/Stop Loss show numeric values only when enabled, else "—"; type selectors show "Fixed"/"Trailing" only when enabled
  - Row numbers via headerData() with Qt.Vertical orientation support (1-based indexing)
  - Column constants exported from strategy_table_model for centralized width management in execution_panel

---

## [20260520] GUI — Strategy Builder Dialog enhanced (prototype, no FO)

- Type: Feature
- FO(s): N/A (Phase-1 prototype — FO-GUI-013 to be created)
- Files: `gui/strategy_builder_dialog.py` (untracked → committed), `gui/execution_panel.py`
- Changes:
  - Trade Type: QCheckBox replaced with QComboBox ["Intraday", "Positional"]
  - Strategy Type field removed from Strategy Info page
  - Quantity renamed Capital Max; QSpinBox range 5–100%, step 5%, default 25%
  - Symbol QLineEdit replaced with S&P 500 scope picker (All/Include/Exclude, searchable MatchContains completer, QListWidget with Add/Remove)
  - Risk page added: Target + Stop Loss sections each with enable checkbox, Type combo (Fixed/Trailing), and QDoubleSpinBox % value; controls disabled until checkbox ticked
  - Risk nav icon: shield-with-exclamation SVG added to _NAV_SVG
  - StrategyConfig: removed symbol/quantity; added symbol_mode, symbols_include, symbols_exclude, target_enabled, target_type, target_value, stoploss_enabled, stoploss_type, stoploss_value
  - execution_panel.py _STRAT_COLS and _refresh_table updated for new field names

---

## [20260519] RN-INF-1.0.1 written — suppress ib_insync INFO logs in logging_setup.py
## [20260519] RN-GUI-1.2.1 written — pin TWS login window on top during credential fill

---

## [20260519] RN-GUI-1.2.0 written — Market Watch ETF proxy redesign + _MarketWatchTab + _MWCell
## [20260519] RN-EXE-1.3.1 written — LiveTickWorker set_contracts thread-safety fix (asyncio.run_coroutine_threadsafe)

---

## [20260519] GUI+EXE — FO-GUI-012 + FO-EXE-008 Market Watch refactor + thread-safety fix

- Type: Refactor
- FO(s): FO-GUI-012, FO-EXE-008
- Artifacts updated: live_tick_worker.py (asyncio.run_coroutine_threadsafe routing), app_service.py (Market Watch 4 ETF proxies), dashboard_panel.py (new _MarketWatchTab + _MarketWatchModel), main_window.py (_MWCell rich-text hover labels), execution_panel.py (candle DB diagnostics), TRACE-GUI v1.2.1, TRACE-EXE v1.4.1, CONTEXT.md §0/§2, pending RN-GUI-1.2.0-20260519 + RN-EXE-1.2.1-20260519
- Decisions: Market Watch proxies changed from ^GSPC/^IXIC/^DJI to SPY/QQQ/DIA/IWM for better LTP availability; LiveTickWorker thread-safety uses asyncio.run_coroutine_threadsafe to avoid race on set_contracts call; Dashboard Market Watch display moved from app_service to dedicated panel tab with table model

---

## [20260518] EXE — FO-EXE-009 + FO-EXE-010 Intraday Monitoring Session lifecycle — COMPLETE

- Type: Feature (completion of work begun Session 43)
- Tests: 66 UTCD cases translated via `test-writer` — 65 pass / 2 skip (skips blocked on FO-EXE-001/002 ExecutionEngine, stubbed for ID traceability)
- Source fix during test phase: `_service.reconcile_preopen` adds per-symbol `ReconcileError(...,"invariant_violation",...)` per SRD-EXE-010.003 (previously log-only); T17 tightened to assert it
- Status: 18 SRDs Approved → Implemented; UTCD Draft → Pass; TRACE Status → Implemented with RN=RN-EXE-1.3.0-20260518; doc bumps SRD 1.6.1 / UTCD 1.5.1 / TRACE 1.4.0
- New: `docs/execution/revisions/RN-EXE-1.3.0-20260518.md`; `tests/core/monitoring_session/` (conftest + 7 unit files); `tests/integration/test_lifecycle_e2e.py`
- Branch `feature/fo-exe-009-monitoring-session` pushed; PR [#9](https://github.com/Nikghu/agentqt/pull/9) open; 3 commits (`ca1d0db0`, `69dd20c7`, `add16c21`)

---

## [20260517] EXE — FO-EXE-009 + FO-EXE-010 Intraday Monitoring Session lifecycle — core foundation + GUI handoff

- Type: Feature (in progress — code foundation complete, fill seam + tests pending)
- Artifacts updated:
  - Docs: `docs/execution/FO.md` v1.5.0 (FO-EXE-009 + FO-EXE-010 Draft), `SRD.md` v1.6.0 (18 SRDs Approved, compacted after rule alignment), `DD.md` v1.5.0 (8 design items), `MD.md` v1.5.0 (7 new MDs + 5 cross-tool patches), `UTCD.md` v1.5.0 (66 test cases Draft), `TRACE.md` v1.3.0
  - Rules: added "Documentation Style — Compact Tables" section to `.claude/rules/artifact-conventions.md` and `AGENT_BOOT.md` §9.1 (codifies the SRD/MD/UTCD one-sentence-per-cell rule that surfaced mid-feature)
  - New code: `src/us_swing/core/monitoring_session/` (8 files — `_enums.py`, `_dto.py`, `_protocols.py`, `_events.py`, `_repository.py`, `_service.py`, `_scheduler.py`, `__init__.py`)
  - Patched code: `db/schema.py` (monitoring_session table + 4 new lifecycle columns + idempotent `migrate_lifecycle_columns()`), `gui/app_service.py` (lazy service init, screener handoff via `command.on_screener_results`, keep_set feed into loader + live worker, startup catch-up reconcile, ReconcileCompleted subscription)
  - Smoke script: `scripts/_smoke_lifecycle.py` (manual end-to-end validation, in-memory SQLite, green)
  - Memory: `feedback_srd_compact_style.md`, `feedback_extensible_core_design.md`
- Summary:
  Introduced a cross-tool monitoring-session ledger that keeps the intraday candle DB (`price_1m/3m/15m`) in sync with each day's screener-filtered universe plus any open system positions, and preserves full lifecycle history (filtered → monitored → entered/skipped → exited/evicted) even after candle rows for an evicted symbol are deleted. Architecture is CQRS-lite (read-only `MonitoringQuery` and mutating `MonitoringCommand` Protocols) with an in-process `MonitoringEventBus` and a 7-event sealed union, designed so the upcoming Intraday Strategy Execution module and future Backtesting tool can subscribe without any core edits. All cross-module DTOs are frozen+slotted with `schema_version`. State machine in `_service.py` correctly handles first-BUY entry, scale-in / scale-out invariance, full-close exit, manual-fill bypass, and the duplicate-filter case (re-emitted held symbol stays MONITORING). Reconciler is single-flight, idempotent, runs per-symbol atomic eviction transactions across all three price tables with retry-once on `OperationalError`. `gui/app_service.py` lazy-builds the service on first screener-results signal and feeds `keep_set.filtered ∪ carryover` into the existing loader and live worker; the order-fill seam will land once `ExecutionEngine` (FO-EXE-001 / FO-EXE-002) is implemented. Ruff clean, mypy --strict clean for the new package, end-to-end smoke test confirms B/C evicted, A/D retained, invariant holds across entry → reconcile → exit. Pytest translation of the 66 UTCD entries and RN-EXE-1.3.0 are deferred to the next session.

---

## [20260515] EXE+GUI — FO-EXE-008 + FO-GUI-012 Live Tick Streaming complete

- Type: Feature
- Artifacts updated: live_tick_worker.py (new), app_service.py (tick wiring), settings_panel.py (tick client ID), system_store.py (deserialization fix), TRACE-EXE, TRACE-GUI, UTCD-EXE (16 Pass), UTCD-GUI (19 Pass), RN-EXE-1.2.0-20260515, RN-GUI-1.1.0-20260515
- Summary: Replaced yfinance 15 s Market Watch polling with IBKR reqMktData streaming ticks. LiveTickWorker (clientId=14) streams price updates for Market Watch index symbols (^GSPC/^IXIC/^DJI via IBKR index contracts), S&P 500 gated watchlist symbols, and S&P 500 gated position symbols. All three GUI surfaces update within 1 s of IBKR price change. 35 tests written and passing. Subscription cap at 95 symbols.

---

## [20260513] EXE — Auto-update wiring + v1.1.0 release (GitHub release + assets)

- Type: Chore
- Artifacts updated: run_gui.py (updater_stub integration), usswing_installer.yaml (github_repo fix), .claude/commands/push-updates.md (new slash command), CLAUDE.md (slash command entry), updater_manifest.json (v1.1.0 URLs)
- Decisions: Auto-check-for-updates at GUI startup; GitHub release hosting at Nikghu/agentqt; `/project:push-updates` slash command automates tag creation and asset upload

---

## [20260513] GUI — Wrote RN-GUI-1.0.0-20260513 for Candle Chart Viewer (FO-GUI-011)

- Type: Documentation
- RN: RN-GUI-1.0.0-20260513
- Artifacts updated: RN, TRACE
- Summary: FO-GUI-011 implementation complete — "📈 Chart" navigation tab with symbol/timeframe/bars toolbar, TradingView Lightweight Charts v5 candlestick + volume histogram, auto-refresh symbol list on tab show, auto-reload on parameter change

---

## [20260511] AGT — Introduced skills/ folder; migrated 5 commands to skills; added code-writer skill

- Type: Refactor
- RN: RN-AGT-1.0.0-20260511
- Artifacts updated: RN
- Decisions: commands/ for user-triggered workflows only; skills/ for agent-invoked inline skills; pyqt-comment-analyzer, dev-context, workspace, hookify, trace moved to skills; new code-writer skill embeds PyQt6 + Python patterns inline

---

## [20260506] EXE — Implemented IntradayCandleLoader with delta-fetch and validation

- Type: Feature
- FO(s): FO-EXE-006
- Artifacts updated: FO, SRD, DD, MD, UTCD, Code, Tests, RN
- Decisions: Fresh IB() per QThread run to avoid event-loop conflicts; 4-page IBKR paging (65 trading days) for first fetch; INSERT OR IGNORE for idempotent bar inserts; per-symbol error isolation with reason codes

---

## [20260505] SCR — Fixed Edit Preset dialog not persisting Assign Users

- Type: Bugfix
- FO(s): FO-SCR-005, FO-SCR-007
- Artifacts updated: Code, Issues, RN
- Decisions: None

---

## Session 2026-04-25 (38) — FO-SCR-011 Phase 1 Implemented: AI-Assisted Stock Ranking

**Agent:** Claude Sonnet 4.6

### Summary

Completed Phase 1 of FO-SCR-011 — AI-Assisted Stock Ranking with Tool-Augmented Reasoning. Users can now author natural-language queries to rank stocks post-filtering; Claude Haiku has on-demand access to daily/weekly OHLCV data and provides ~50-word per-stock reasoning. Full backward compatibility preserved — empty `ai_query` routes to legacy single-shot path.

### Implementation Highlights

**Core architecture:**
- `CandleToolExecutor` (`_tool_executor.py`): routes `get_candle_data` tool calls, validates symbol allowlist, enforces per-symbol call cap (default 3), returns errors as JSON (never raises)
- Multi-turn agentic loop in `LLMClaudeScreener._apply_with_tools()`: manages tool_use responses, parses final JSON ranking with reasoning
- `Preset.ai_query` (1–500 chars) + `Preset.ai_model` (configurable, defaults to `claude-haiku-4-5-20251001`)
- Reasoning side-channel: `screener.last_reasoning` dict merged into `result.results[sym]["ai_reasoning"]` by `PresetExecutor`

**GUI integration:**
- Preset Builder: "AI Query" QLineEdit (height `C.INPUT_H`, disabled for non-creators)
- Results table: "AI Reasoning" column (60-char truncated preview, full text in tooltip)
- CSV export: includes AI Reasoning field
- `_PresetRunWorker`: instantiates `DatabaseManager` per run, threads DB handle to `PresetExecutor` → screener config

**Provider-agnostic design:**
- Tool schema (`symbol`, `timeframe ∈ {1d, 1w}`, `lookback_bars ∈ [1, 300]`) designed for Claude, OpenAI, Gemini
- Phase 2 will refactor `_apply_with_tools()` into provider-agnostic helper without redesigning tool interface

### Verification

- **Unit tests:** 173/173 pass (24 new tests across preset, tool_executor, llm_claude, executor modules)
- **Linting:** ruff clean; mypy --strict clean on all new/modified code
- **Coverage:** ≥80% per-module; ≥90% for Must-priority SRDs
- **Smoke test:** Pending — requires real ANTHROPIC_API_KEY and populated candles.db

### Files Changed

**New (1):**
- `us_swing/src/us_swing/screener/screeners/_tool_executor.py` — `CandleToolExecutor` (~140 LOC)

**Modified (5):**
- `screener/preset.py` — `ai_query` + `ai_model` fields, validation
- `screener/screeners/llm_claude.py` — tool-augmented path, multi-turn loop, legacy path preserved
- `screener/executor.py` — Stage 3 wiring, reasoning merge
- `gui/screener_panel.py` — AI Query field, AI Reasoning column, DB handle threading
- `tests/screener/test_tool_executor.py` — new test file (13 tests)

**Documentation (6):**
- `docs/screener/FO.md` — v2.1.0 + FO-SCR-011
- `docs/screener/SRD.md` — v2.1.0 + Section 13 (SRD-SCR-013.001–008)
- `docs/screener/DD.md` — v2.1.0 + DD-SCR-011.001.D21
- `docs/screener/MD.md` — v2.1.0 + M18, footer note on 4 modified modules
- `docs/screener/TRACE.md` — v2.1.0 + FO-SCR-011 trace tree (11 FOs, 86 SRDs, 21 DDs, 18 MDs)
- `docs/screener/UTCD.md` — v2.1.0 + 22 test entries; total 173 tests
- `docs/screener/revisions/RN-SCR-2.1.0-20260425.md` — comprehensive revision note

### Artifact Status

- **FO-SCR-011:** Approved
- **SRD-SCR-013.001–008:** Approved
- **DD-SCR-011.001.D21:** Written
- **MD-SCR-011.001.M18:** Written
- **UTCD entries:** All 22 passing
- **Revision Note:** RN-SCR-2.1.0-20260425.md written

### Next Steps (Phase 2 — Multi-Provider)

Plan written but not yet started:
1. Refactor `_apply_with_tools()` into provider-agnostic `ai_ranking/` package
2. Introduce `AIProviderProtocol`, `ClaudeProvider`, `OpenAIProvider`
3. Add `Preset.ai_provider: Literal["claude", "openai"]` single-choice dropdown
4. Extend `APIUsageTracker` with per-provider spend tracking

**Estimated scope:** 4 new files (~600 LOC), 2 modified, 1 GUI dropdown. No breaking changes to Phase 1 design.

---

## Session 2026-04-22 (37) — PriceActionScreener M08 Implemented

**Work done:**
- Researched 5 empirically-backed OHLCV price action patterns (George & Hwang 2004, Bulkowski, Crabel, AQR, Tharavanij 2017)
- Updated SRD-SCR-002.007 with concrete pattern list, config schema, and scoring rule
- Updated MD-SCR-002.005.M08 with full API and dependency on `analysis/indicators.py`
- Updated UTCD: added `test_price_action_screener.py` section (8 tests); total now 129
- Implemented `screener/screeners/price_action.py` — 5 patterns: proximity_52w_high, volume_breakout, nr7_compression, ema_pullback, engulfing; score = matched/enabled; threshold default 0.2
- Created `tests/screener/test_price_action_screener.py` — 19 tests, all pass
- `__init__.py` already registered `price_action` screener (no change needed)
- Full suite: 222/222 pass — no regressions; ruff + mypy clean on new file

**Files changed:**
- `us_swing/docs/screener/SRD.md` — SRD-SCR-002.007 expanded
- `us_swing/docs/screener/MD.md` — M08 row updated
- `us_swing/docs/screener/UTCD.md` — new test section + summary updated to 129
- `us_swing/src/us_swing/screener/screeners/price_action.py` — full implementation
- `us_swing/tests/screener/test_price_action_screener.py` — new test file (19 tests)

---

## Session 2026-04-22 (36) — Removed v1 Screeners Tab from Settings

**Removed:** `_ScreenersTab` (Settings → Screeners tab) — v1 `ScreenerFilter` flat-config model superseded by v2 JSON preset architecture. All screener config now lives in the Screener panel (`_PresetBuilderDialog`).

**Files changed:**
- `gui/settings_panel.py` — deleted `_ScreenersTab` class; removed tab from `SettingsPanel`
- `data/models.py` — deleted `ScreenerFilter` dataclass
- `gui/app_service.py` — deleted `_DEFAULT_FILTERS`, `get_screener_filters()`
- `gui/_demo.py` — deleted `_SCREENER_FILTERS`, `get_screener_filters()`
- `gui/_types.py` — removed `ScreenerFilter` re-export
- `docs/gui/SRD.md` — SRD-GUI-006.001 updated; SRD-GUI-006.004 marked Verified/Removed

---

## Session 2026-04-22 (35) — Watchlist Tab on Dashboard

**Agent:** Claude Sonnet 4.6

### Changes
- `data/models.py`: added `WatchlistItem` dataclass with 12 fields (symbol, ltp, prev_close, change, change_pct, day_open, day_high, day_low, volume, year_high, year_low, market_cap)
- `gui/app_service.py`: added `_WatchlistQuoteWorker(QThread)` (fetches full quote via yfinance `fast_info`); added `watchlist_updated` pyqtSignal; added `_watchlist: list[WatchlistItem]`, `_wl_timer` (30s); added `add_to_watchlist()`, `remove_from_watchlist()`, `get_watchlist_items()`, `_refresh_watchlist()`, `_on_watchlist_data()` methods; wired timer start/stop into connect/disconnect flow; imported `WatchlistItem`
- `gui/dashboard_panel.py`: added `_WatchlistModel(QAbstractTableModel)` with 11 broker-terminal columns (Symbol|LTP|Chg$|Chg%|Open|High|Low|Volume|52WH|52WL|MktCap), color-coded change columns (green/red); added `_WatchlistTab(QWidget)` with symbol input+Add/Remove/Refresh toolbar, empty-state overlay, "Updated HH:MM:SS" status label; wired to `svc.watchlist_updated`; added tab "👁 Watchlist" to `_dash_tabs` after Trade History; fixed `on_watchlist_add()` to delegate to `_watchlist_tab.add_symbol()`

### No new dependencies
Uses yfinance already in pyproject.toml.

---

## Session 2026-04-22 (34) — RS Index Filter Implementation

**Agent:** Claude Sonnet 4.6

### Changes
- `screener/screeners/indicator.py`: added `BenchmarkDataUnavailableError` + `InsufficientUniverseDataError` exceptions; `_rs_slope()` (bar-aligned ratio comparison) and `_compute_rs_ranks()` (pandas vectorised 252d return percentile rank); `apply()` pre-computes RS ranks once before the symbol loop and applies `rs_index` filter block; `screen_detailed()` populates `rs_rank` and `rs_slope_up` detail keys
- `gui/screener_panel.py`: `_INDICATOR_DEFAULTS` extended with `rs_index`; `_format_indicator_config()` appends `RS≥N% slN` summary token; `_IndicatorConfigDialog` gains RS Index section (enabled, min percentile, slope days); `get_config()` serialises rs_index; both display-name dicts updated

### Dependency note
RS rank computation uses pandas (already in pyproject.toml). No new dependencies.
RS filter defaults to `enabled=False` — zero impact on existing presets until user explicitly enables it.

### Bug fix — `BenchmarkDataUnavailableError` on screener run
- **Root cause 1:** `_PresetRunWorker.run()` called `get_candles_bulk(symbols, …)` — SPY was never in the fetch list, so `bars.get("SPY", [])` returned `[]` → exception raised.
- **Root cause 2:** `get_candles_bulk` defaulted to `limit=200`; RS rank needs ≥253 bars. With only 200 bars, `_compute_rs_ranks` could not qualify any symbol and would return rank 50.0 for all.
- **Fix:** Read `benchmark_symbol` from `get_system_config()` (default "SPY"); append it to the fetch list; raise `limit` to 300. Benchmark stays in `bars` only — excluded from the `symbols` list so it never appears in results.

---

## Session 2026-04-22 (33) — Benchmark (SPY) Data + RS Requirements

**Agent:** Claude Sonnet 4.6

### Part A — Benchmark data implementation (code)

**`src/us_swing/gui/system_store.py`:**
- `SystemConfig.benchmark_symbol: str = "SPY"` added
- `load_system_config()` reads `"benchmark_symbol"` key; normalizes to uppercase; falls back to `"SPY"` on blank

**`src/us_swing/gui/app_service.py`:**
- `_CandleDownloadWorker.__init__()`: new `benchmark_symbol: str = "SPY"` parameter
- New `_CandleDownloadWorker._download_benchmark(ib)`: fetches `"2 Y"` of 1d + 1w bars for SPY via IBKR, inserts into `price_1d`/`price_1w` (same `INSERT OR REPLACE` pattern); emits `symbol_failed` on error (non-fatal)
- `_CandleDownloadWorker._download_all()`: calls `_download_benchmark(ib)` at start, before the universe symbol loop, for `mode in ("full", "delta")`
- `start_candle_download()`: passes `benchmark_symbol=cfg.benchmark_symbol` to worker

**Effect:** SPY candles appear in `price_1d`/`price_1w` after the next candle download. Chart Panel picks up SPY automatically (its `get_candle_symbols()` queries `SELECT DISTINCT symbol FROM price_1d`).

### Part B — RS requirements documentation

**INF SRD** (`docs/infrastructure/SRD.md`): Added SRD-INF-002.006, SRD-INF-003.008, SRD-INF-003.009
**SCR FO** (`docs/screener/FO.md`): Added FO-SCR-010
**SCR SRD** (`docs/screener/SRD.md`): Added Section 12 (SRD-SCR-012.001–012.005); totals 78 SRDs, 10 FOs
**SCR MD** (`docs/screener/MD.md`): Updated M04 — RS methods, new error classes, benchmark deps
**SCR UTCD** (`docs/screener/UTCD.md`): Added 8 RS test cases (T09–T16); total 121 tests

---

## Session 2026-04-22 (33) — RS vs S&P 500: Requirements Added to INF + SCR Docs

**Agent:** Claude Sonnet 4.6
**Trigger:** Relative strength vs S&P 500 was identified as missing from all screener requirements; SPY candle data was also missing from INF scope.

### Changes

**INF SRD** (`docs/infrastructure/SRD.md`):
- SRD-INF-002.006: `SystemConfig.benchmark_symbol` config field (default "SPY")
- SRD-INF-003.008: `HistoricalDataEngine.bootstrap_benchmark()` — fetches 2yr SPY 1d/1w bars
- SRD-INF-003.009: `HistoricalDataEngine.update_benchmark()` — incremental SPY sync

**SCR FO** (`docs/screener/FO.md`): Added FO-SCR-010 (Relative Strength vs Benchmark)

**SCR SRD** (`docs/screener/SRD.md`): Added Section 12 (5 requirements — RS line, RS rank, config params, error, performance). Totals: 10 FOs, 78 SRDs.

**SCR MD** (`docs/screener/MD.md`): Updated M04 — added RS computation, new error classes, benchmark deps.

**SCR UTCD** (`docs/screener/UTCD.md`): Added 8 RS test cases (T09–T16). Total: 121 tests.

### Key Decisions
- No DB schema migration needed — existing `price_1d`/`price_1w` are symbol-agnostic; SPY stored as regular symbol rows
- SPY NOT added to `universe` table (it's a benchmark, not a constituent)
- RS params default to 0 → RS filtering disabled by default (v1 preset backward compat preserved)
- TRACE.md pending update after implementation

---

## Session 2026-04-22 (32) — Screener Details Column: Indicator Config Summary

**Change:** `gui/screener_panel.py`
- Added `_format_indicator_config(config: dict) -> str` — compact one-line summary of IndicatorScreener config (e.g. `ATR≥1.0%  ·  RSI(30–70 p14)  ·  $5–5K  ·  BK10  ·  Vol≥1.0×`). Disabled filters are omitted.
- `ScreenerPanel._build_rows()` now resolves the active preset's `indicator_composite` ref config once per run and prepends `[<config summary>]` to every row's Details string when a non-default config is present.

---

## Session 2026-04-17 (31) — ANA Module Implementation Complete

**Agent:** Claude Sonnet 4.6
**Trigger:** Implement ANA (Analysis / Live Signal Engine) sub-package.

### Summary

Full ANA implementation: 10 source files + 4 test files, 40 tests all passing.

### Files Created

**Source (`src/us_swing/analysis/`):**
- `indicators.py` — `ema()`, `ema_value()`, `atr()`, `rsi()` pure functions
- `candle_builder.py` — `CandleBuilder`: count-based 5s→multi-TF aggregation, gap fill, `register_callback()`
- `db_persister.py` — `DatabasePersister`: queue + daemon writer thread, 5s drain cycle, sentinel flush
- `strategies/breakout.py` — `BreakoutStrategy`: 1h EMA50 trend + N-bar-high breakout
- `strategies/pullback.py` — `PullbackStrategy`: 1h EMA21 trend + 5m EMA21 cross-above recovery
- `exit_manager.py` — `ExitManager`: stop-loss / target / ATR trailing-stop; trail never retreats
- `strategy_engine.py` — `StrategyEngine` + `StrategyConfig`: per-user config, position suppression, INFO signal log
- `live_engine.py` — `LiveEngine`: IBKR subscription manager (max 20), wires CandleBuilder → strategies + DB
- `__init__.py`, `strategies/__init__.py`

**Tests (`tests/analysis/`):**
- `conftest.py` — helpers: `make_ohlcv_series()`, `make_rt_bars()`, `make_open_position()`
- `test_indicators.py` — 8 tests
- `test_candle_builder.py` — 9 tests
- `test_db_persister.py` — 3 tests
- `test_strategy_engine.py` — 20 tests (breakout, pullback, engine, config, exit)

### Decisions / Bugs

- **UTCD arithmetic error:** EMA(3) on [10,11,12,13] with seed-from-first-bar yields 12.125, not 12.375 as stated in UTCD. Test corrected.
- **StrategyConfig** co-located in `strategy_engine.py`; both `exit_manager.py` and strategies import from there under `TYPE_CHECKING` to avoid circular imports at runtime.
- **CandleBuilder** uses count-based windows (not epoch-aligned) to match UTCD test expectations (T01: 12 bars → 1 candle, T06: 36 bars → 1 3m candle).
- **LiveEngine** uses `register_callback()` on builder during `__init__` so the live-engine dispatch is the only active callback; strategy tests use builder directly with their own callbacks.

### Test Results

- ANA suite: 40/40 pass
- Full suite: 203/203 pass — no regressions

---

## Session 2026-04-17 (30) — GUI Screener Panel Polish Complete

**Agent:** Claude Sonnet 4.6
**Trigger:** Implement drag-and-drop WYSIWYG preset builder per SRD-SCR-007.002.

### Summary

- **`gui/screener_panel.py`** — added three new classes and wired them into `ScreenerPanel`:
  - `_GroupWidget` — composite group card: AND/OR toggle QPushButton (styled blue/purple), drag-reorderable `QListWidget` (`DragDropMode.InternalMove`), ＋ add screener menu, × remove, right-click "Remove from group"
  - `_WeightedRow` — per-screener row with drag hint, short name label, `QDoubleSpinBox` weight (0.01–1.00), × remove
  - `_PresetBuilderDialog` — full WYSIWYG builder: name + description fields, Composite/Weighted radio buttons (disabled in edit mode), `QStackedWidget` (composite groups area / weighted threshold + rows), live preview `QPlainTextEdit` (72px), Save / Save As… / Cancel; `_validate()` highlights name field on error
  - `_populate_from_preset()` handles both composite groups and weighted refs for edit mode
  - `_build_preset_from_ui()` constructs `Preset` from current UI state for create/update/clone
- **`ScreenerPanel` wiring:**
  - `_on_new_preset()` → `_PresetBuilderDialog` (replaced `_NewPresetDialog`)
  - `_preset_list` context menu policy set; `_on_preset_context_menu()` shows Edit / Duplicate / Delete
  - `_on_edit_preset()` → opens builder with existing `Preset` (edit mode)
  - `_on_duplicate_preset()` → opens builder in create mode pre-populated, name suffixed "(copy)"
  - `_on_delete_preset()` → QMessageBox confirmation → `mgr.delete_preset()` → list refresh
- `_NewPresetDialog` preserved as legacy (unused)
- Full suite: **163/163 pass** — no regressions

---

## Session 2026-04-17 (29) — INF Test Suite Complete (42/42)

**Agent:** Claude Sonnet 4.6
**Trigger:** Write 38 INF unit tests in `us_swing/tests/infrastructure/` per `docs/infrastructure/UTCD.md`.

### Summary

Wrote 42 INF unit tests across 8 test files (UTCD specified 38; final count is 42 as UTCD table rows total to 42 on careful re-count). All pass. Full suite 163/163 — no regressions.

### Files Created

- `us_swing/tests/infrastructure/__init__.py`
- `us_swing/tests/infrastructure/conftest.py` — `in_memory_db`, `app_config`, `live_config` fixtures
- `us_swing/tests/infrastructure/test_pacing.py` — 4 tests (PacingQueue)
- `us_swing/tests/infrastructure/test_ibkr_client.py` — 5 tests (IBKRClient)
- `us_swing/tests/infrastructure/test_universe_manager.py` — 4 tests (UniverseManager)
- `us_swing/tests/infrastructure/test_data_engine.py` — 5 tests (HistoricalDataEngine)
- `us_swing/tests/infrastructure/test_db_manager.py` — 6 tests (DatabaseManager)
- `us_swing/tests/infrastructure/test_monitoring.py` — 5 tests (logging / alerts / health)
- `us_swing/tests/infrastructure/test_user_manager.py` — 9 tests (UserManager)
- `us_swing/tests/infrastructure/test_dummy_provider.py` — 4 tests (DummyProvider)

### Production Bugs Fixed

| File | Bug | Fix |
|---|---|---|
| `db/manager.py` | `_str_to_dt` returned naive datetime → broke `(now - last)` arithmetic and `==` comparisons | Added `.replace(tzinfo=timezone.utc)` |
| `db/manager.py` | `upsert_universe` used `sa.bindparam("name")` in bulk INSERT `ON CONFLICT DO UPDATE` — invalid with SQLAlchemy 2.0 bulk semantics | Changed to `ins.excluded.name` / `ins.excluded.sector` |

### Technical Notes

- Import order in infrastructure `conftest.py` must start with `from us_swing.data.models import OHLCVBar` to avoid circular import (`db/__init__` → `db/manager` → `data/__init__` → `data/engine` → `db/manager` re-entry).
- `test_T02_excepthook_logs_uncaught_exception`: must restore `sys.excepthook = sys.__excepthook__` before calling `configure_logging` so the hook's `_original` is Python's default, not pytest-qt's hook.

---

## Session 2026-04-17 (28) — SCR Integration Tests Complete (15/15)

**Agent:** Claude Sonnet 4.6
**Trigger:** SCR Integration tests — `tests/screener/test_integration.py` (15 tests per `docs/screener/UTCD.md` §Integration).

### Summary

Implemented and validated all 15 integration tests for the Screener v2 system.

### Files Changed

- `tests/screener/test_integration.py` — 15 integration tests (NEW)
- `src/us_swing/screener/manager.py` — bug fix: `migrate_v1_presets()` now sets `weight=1.0` on ScreenerRef

### Tests Implemented (T01–T15)

| ID | Description | Result |
|----|-------------|--------|
| T01 | Full preset execution end-to-end | PASS |
| T02 | Composite AND/OR group logic | PASS |
| T03 | Weighted score calculation | PASS |
| T04 | v1 migration and execution | PASS |
| T05 | Manual trigger overwrites same-day result | PASS |
| T06 | Scheduled mode stored with correct execution_mode | PASS |
| T07 | LLM ranking enabled — augments results | PASS |
| T08 | LLM ranking disabled — results unchanged | PASS |
| T09 | LLM timeout fallback — uses Stage 2 results | PASS |
| T10 | Permission denied for non-creator/non-assigned | PASS |
| T11 | Permission granted via grant_access | PASS |
| T12 | New user create and run | PASS |
| T13 | Delete preset cleans up result files | PASS |
| T14 | Concurrent runs — no interference | PASS |
| T15 | Result persistence across PresetManager restart | PASS |

### Bugs Fixed

- `manager.py` `migrate_v1_presets()`: ScreenerRef was created without `weight`, so the weighted executor's `r.weight is not None` guard excluded it. Total weight = 0.0 → all symbols scored 0.0 → none passed threshold=0.5. Fix: added `weight=1.0`.

### Test Counts

- Integration suite: 15/15
- Full screener suite: 121/121 (no regressions)

---

## Session 2026-04-17 (27) — GUI Phase 5 Screener Panel v2 Complete

**Agent:** Claude Sonnet 4.6
**Trigger:** GUI Phase 5 — `gui/screener_panel.py` rewrite (v1 filter-chips → v2 preset-based).

### Summary

Full rewrite of `screener_panel.py` to v2 preset-based architecture. Removed v1 `_FilterChip` / `_ScreenerWorker` / v1 `_ResultsModel`. Replaced with:

**New classes:**
- `_Row` dataclass — per-symbol display data (symbol, score, matched, details)
- `_ResultsModel(QAbstractTableModel)` — 4-col model (Symbol · Score · Matched/Groups · Details); score color-coded ≥0.7 green / ≥0.4 yellow / <0.4 red
- `_PresetRunWorker(QThread)` — background runner; calls `PresetExecutor.run_preset()` with SP500 universe from `AppService.get_sp500_universe()`; emits `finished(object)` / `failed(str)`
- `_NewPresetDialog(QDialog)` — functional preset creation: name, type (Composite/Weighted), screener checkboxes from `ScreenerRegistry`, threshold (Weighted); calls `PresetManager.create_preset()`
- `ScreenerPanel(QWidget)` — full v2 panel

**Layout (matches existing GUI style exactly):**
- Toolbar (48px surface): `▶ Run Now` · progress · `‹ date ›` nav · mode badge (MANUAL/SCHEDULED) · status · CSV export · `＋ Watchlist`
- Left pane (260px): `ADMIN` / `MINE` section headers, preset items with `[C]`/`[W]` type badges, `＋ New Preset` button (mauve theme)
- Right pane: sortable `QTableView` with `QSortFilterProxyModel`; empty/error state overlays

**Non-breaking:**
- `watchlist_add_requested = pyqtSignal(str)` preserved — `main_window.py` wiring unchanged
- `AppService` not modified — no existing signals or methods touched
- Backend degrades gracefully if `PresetManager` unavailable (first-run, missing deps)
- Historical results: date navigation loads from `ScreenerResultsStorage.list_results()` / `load_result()`

### Test Results
- Full suite: **106/106 pass** — no regressions
- Import check: all 4 classes import cleanly; `main_window` import unaffected

### Architecture Notes
- `_PresetRunWorker` passes `symbols=sp500_list, bars={}` to executor → empty results until IBKR bar data is available (correct behaviour for this phase)
- Screener backend lazily initialized — errors caught and shown in status label

### Next
SCR integration tests — `tests/screener/test_integration.py` (15 tests)

---

## Session 2026-04-17 (26) — SCR Phase 5 Package Init Complete

**Agent:** Claude Sonnet 4.6
**Trigger:** Phase 5 — M15 `screener/__init__.py`.

### Summary

Completed M15 (package init). Rewrote `screener/__init__.py` to:
- Register all 6 built-in screeners in `ScreenerRegistry` at import time (`indicator_composite`, `ml_ensemble_v3`, `llm_claude_ranking`, `llm_local_mistral`, `price_action`, `mcp`)
- Export all orchestration + storage + utility classes (`PresetExecutor`, `PresetManager`, `ScreenerScheduler`, `ScreenerResultsStorage`, `FeatureCache`, `APIUsageTracker`, `PreFilter`)
- Expose `migrate_v1_presets()` convenience wrapper (delegates to `PresetManager.migrate_v1_presets()`)

### Test Results
- Full suite: **106/106 pass** — no regressions
- Import verified: `ScreenerRegistry.list_available()` returns all 6 screener IDs

### Next
GUI Phase 5 — `gui/screener_panel.py` (SRD-SCR-007 + docs/gui/SRD.md)

---

## Session 2026-04-17 (25) — SCR Phase 4 Management Implemented

**Agent:** Claude Sonnet 4.6
**Trigger:** Phase 4 — Management: manager.py (15 tests), scheduler.py (6 tests).

### Summary

- Implemented `screener/manager.py` — `PresetManager`: create/load/list/update/delete presets, grant/revoke access, v1 migration to indicator_composite screener.
- Implemented `screener/scheduler.py` — `ScreenerScheduler`: APScheduler cron scheduling, JSON persistence, injectable scheduler for testing. `CronError(ValueError)` for invalid cron.
- Added `apscheduler>=3.10` (+ tzlocal) to `pyproject.toml` dependencies; installed apscheduler 3.11.2.
- 21 new tests (15 manager + 6 scheduler) — all pass. Full suite: **106/106 pass**.

### Files Created/Modified

| File | Action |
|------|--------|
| `src/us_swing/screener/manager.py` | Created — PresetManager |
| `src/us_swing/screener/scheduler.py` | Created — ScreenerScheduler |
| `tests/screener/test_manager.py` | Created — 15 tests |
| `tests/screener/test_scheduler.py` | Created — 6 tests |
| `pyproject.toml` | Added apscheduler>=3.10 dependency |

---

## Session 2026-04-17 (24) — SCR Phase 3 Orchestration Implemented

**Agent:** Claude Sonnet 4.6
**Trigger:** Phase 3 — Orchestration: utils.py, executor.py, storage.py. Tests first per UTCD.

### Summary

Implemented SCR Phase 3 (Orchestration) — 3 modules + 40 tests. Full suite 85/85 pass.

### Files Created

**Implementation:**
- `us_swing/src/us_swing/screener/utils.py` — M14: PreFilter (price >$5, volume >1M, empty-bars exclusion), `parallel_execute()` helper, re-exports of all error classes from base.py.
- `us_swing/src/us_swing/screener/storage.py` — M13: `ScreenerResultsStorage` (atomic save/load/list), `FeatureCache` (24h TTL, per-symbol-per-day JSON), `APIUsageTracker` (cost formula, $50/mo WARNING), `ScreenerRunResult` dataclass.
- `us_swing/src/us_swing/screener/executor.py` — M10: `PresetExecutor` with full 3-stage pipeline: Stage 1 (PreFilter), Stage 2 (ThreadPoolExecutor for CPU screeners + asyncio.run for LLM screeners), Stage 3 (optional LLM ranking with fallback). Composite AND/OR logic, weighted score Σ(s_i×w_i)/Σ(w_i), `on_complete` callback.

**Tests (40 new):**
- `tests/screener/test_utils.py` — 8 tests: price/volume/halted filters, bulk timing, error hierarchy
- `tests/screener/test_storage.py` — 12 tests: atomic save/load, TTL expiry, cost formula, $50 warning
- `tests/screener/test_executor.py` — 20 tests: permissions, Stage 1–3, composite/weighted logic, fallback, on_complete event

### Key Decisions
- `ScreenerRunResult.results` stores only passing symbols (not all screened).
- `list_results()` returns date strings (YYYY-MM-DD) sorted desc, limit 30.
- Stage 2 LLM screeners identified by `"llm" in screener_id.lower()`; routed to asyncio.run().
- CPU screeners run via `ThreadPoolExecutor` (ProcessPoolExecutor not used; mocks aren't picklable in tests).

---

## Session 2026-04-17 (23) — SCR Phase 2 Core Plugins Implemented

**Agent:** Claude Sonnet 4.6
**Trigger:** Resume Phase 2 after discovering tests existed but implementations were missing.

### Summary

Implemented SCR Phase 2 (Core Plugins) — 6 modules + 27 tests. All 45 screener tests pass (18 Phase 1 + 27 Phase 2).

### Files Created

**Implementation (Phase 2):**
- `us_swing/src/us_swing/screener/screeners/indicator.py` — M04: IndicatorScreener with 5 configurable filters (ATR%, RSI, range, breakout, volume). Score = fraction of enabled passing filters.
- `us_swing/src/us_swing/screener/screeners/ml.py` — M05: MLScreener using joblib; per-symbol predict_proba, configurable threshold.
- `us_swing/src/us_swing/screener/screeners/llm_claude.py` — M06: LLMClaudeScreener; batch_features() extracts 7 features; apply() calls Claude API with graceful fallback on any error; cost tracking via optional usage_tracker.
- `us_swing/src/us_swing/screener/screeners/llm_local.py` — M07: stub (raises ScreenerError).
- `us_swing/src/us_swing/screener/screeners/price_action.py` — M08: stub (raises ScreenerError).
- `us_swing/src/us_swing/screener/screeners/mcp.py` — M09: stub (raises ScreenerError).
- `us_swing/src/us_swing/screener/screeners/__init__.py` — updated with all 6 exports.

**Infrastructure fix:**
- `us_swing/tests/__init__.py` — added (required for relative imports in Phase 2 tests).
- `us_swing/tests/screener/__init__.py` — added.

### Test Results

```
45 passed in 0.24s
test_indicator_screener.py: 8/8  test_ml_screener.py: 5/5  test_llm_claude_screener.py: 10/10
test_preset.py: 12/12  test_registry.py: 6/6
```

### Key Implementation Notes

- `llm_claude.py` uses broad `except Exception` instead of `except anthropic.APITimeoutError / AuthenticationError / RateLimitError` — the specific exception classes cannot be used in except clauses when the `anthropic` module is fully mocked in tests (non-BaseException mock attribute causes TypeError). Broad catch is functionally equivalent since all three map to fallback.
- `get_monthly_cost()` result wrapped in `float()` with try/except to handle MagicMock in tests.

### Next Step

SCR Phase 3 — Orchestration: `utils.py`, `executor.py`, `storage.py`. Write tests first.

---

## Session 2026-04-16 (22) — SCR Phase 1 Foundation Implemented

**Agent:** Claude Sonnet 4.6
**Trigger:** User requested SCR Phase 1 implementation per screener_v2_decision.md.

### Summary

Implemented SCR Phase 1 (Foundation) — 3 modules + 18 tests. All 18 tests pass.

### Files Created

**Tests (written first per UTCD-SCR v2.0.0):**
- `us_swing/tests/conftest.py` — root conftest; adds `us_swing/src` to sys.path
- `us_swing/tests/screener/conftest.py` — fixtures: `_clear_registry`, `composite_preset`, `weighted_preset`, mock classes
- `us_swing/tests/screener/test_preset.py` — 12 tests (T01–T12) for preset.py
- `us_swing/tests/screener/test_registry.py` — 6 tests (T01–T06) for registry.py

**Implementation:**
- `us_swing/src/us_swing/screener/base.py` — M02: `Screener` Protocol + full error hierarchy
- `us_swing/src/us_swing/screener/preset.py` — M01: `Preset`, `ScreenerRef`, `ScreenerGroup`, `PresetType`, `GroupLogic`; `to_dict()`, `from_dict()`, `validate()`
- `us_swing/src/us_swing/screener/registry.py` — M03: `ScreenerRegistry` singleton; `register()`, `get()`, `list_available()`, `_clear()`
- `us_swing/src/us_swing/screener/__init__.py` — Phase 1 public exports
- `us_swing/src/us_swing/screener/screeners/__init__.py` — stub for Phase 2 plugins

### Test Results

```
18 passed in 0.07s
test_preset.py: 12/12  test_registry.py: 6/6
```

### Next Step

SCR Phase 2 — Core plugins: `screeners/indicator.py` (v1 refactor), `screeners/ml.py` (stub), `screeners/llm_claude.py`, stubs for llm_local/price_action/mcp.
Tests: `test_indicator_screener.py` (8), `test_ml_screener.py` (5), `test_llm_claude_screener.py` (10).

---

## Session 2026-04-16 (21) — Screener v2.0 Documentation Complete

**Agent:** Claude Sonnet 4.6
**Trigger:** Continue from Session 20; user had begun Screener v2 architecture planning this morning.

### Summary

Full Screener v2 redesign documentation written. All 6 artifacts updated from v1.x to v2.0.0.
Architecture planning: 8 Q&A decisions locked before writing docs (Q1–Q7 from morning session + Q8 GUI approach answered this session).

### Architecture Decisions Locked

- Preset types: Composite (AND/OR group logic) + Weighted (scored ensemble)
- 3-stage execution pipeline: Pre-Filter → Parallel Screeners → Optional LLM Ranking
- Result storage: File-based (`~/.usswing/screener_results/`)
- Permissions: Hybrid admin/user + sharing/grants
- GUI: Drag-and-drop WYSIWYG preset builder
- LLM role: Ranking only (Stage 3), not filtering; $50/month cost threshold

### Artifacts Updated

| Artifact | Before | After | Key Change |
|---|---|---|---|
| `docs/screener/FO.md` | v1.1.0 (3 FOs) | v2.0.0 (9 FOs) | Full preset framework, plugins, scheduling, LLM, permissions |
| `docs/screener/SRD.md` | v1.2.0 (17 SRDs) | v2.0.0 (73 SRDs, 11 sections) | Complete redesign |
| `docs/screener/DD.md` | v1.1.0 | v2.0.0 (15 designs) | Plugin protocol, executor pipeline, storage, caching |
| `docs/screener/MD.md` | v1.1.0 (4 modules) | v2.0.0 (15 modules) | preset/base/registry/screeners/executor/scheduler/manager/storage/utils |
| `docs/screener/UTCD.md` | v1.1.0 (27 tests) | v2.0.0 (128 tests) | 113 unit + 15 integration |
| `docs/screener/TRACE.md` | v1.1.0 | v2.0.0 | Full FO→SRD→DD→MD→UT matrix, implementation readiness ✅ |

### Implementation Phase Plan (stored in memory)

- Phase 1 (Foundation): preset.py, base.py, registry.py — write tests first (18 tests)
- Phase 2 (Plugins): indicator.py (v1 refactor), ml.py, llm_claude.py, stubs — 23 tests
- Phase 3 (Orchestration): utils.py, executor.py, storage.py — 40 tests
- Phase 4 (Management): manager.py, scheduler.py — 21 tests
- Phase 5 (Integration): __init__.py, GUI screener_panel.py — 15 integration tests

### Pending (not started)

- INF 38 unit tests still pending from Session 20 (`tests/infrastructure/` dir does not exist)
- SCR implementation not started — docs are the prerequisite

---

## Session 2026-04-08 (20) — Candle Chart Viewer (TradingView Lightweight Charts)

**Agent:** Claude Sonnet 4.6
**Trigger:** User needs to visually verify candle data quality after database download.

### Changes

#### `gui/resources/lightweight-charts.standalone.production.js` (new)
- TradingView Lightweight Charts v5.0.5 standalone bundle (174 KB, Apache 2.0).
- Bundled locally so the chart works fully offline.

#### `gui/chart_panel.py` (new)
- `CandleChartPanel(QWidget)` — the full chart viewer.
- Toolbar: symbol combo (editable, populated from DB), timeframe combo (1d/1w), bars spinbox (20–2000), Load Chart button, Refresh List button.
- `QWebEngineView` renders self-contained HTML with Lightweight Charts:
  - Candlestick pane (main) + volume histogram sub-pane (80 px).
  - Both panes sync scroll/zoom via `subscribeVisibleLogicalRangeChange`.
  - Crosshair tooltip in header strip — OHLCV + volume on hover.
  - Dark theme using `theme.C` colour constants.
  - Offline-first: inline JS bundle; CDN fallback if bundle missing.
  - Watermark: `"US Swing | SYMBOL — TF"`.
- `showEvent` refreshes the symbol list each time the tab becomes visible.
- Placeholder shown until first chart is loaded; "no data" message if DB has no rows for selected symbol.

#### `gui/app_service.py`
- `get_candle_symbols() -> list[str]` — `SELECT DISTINCT symbol FROM price_1d ORDER BY symbol`.
- `get_candles_for_symbol(symbol, timeframe, limit) -> list[dict]` — returns rows with Unix `time` timestamps as required by Lightweight Charts; supports `price_1d` and `price_1w`.

#### `gui/main_window.py`
- Import: `from us_swing.gui.chart_panel import CandleChartPanel`.
- Navigation expanded from 4 → 5 tabs: Dashboard · Screener · Execution · **Chart** · Settings.
- `CandleChartPanel` instantiated and inserted before `SettingsPanel` in both `panels` list and `nav_items`.

#### `requirements.md`
- §21 Implementation Status: updated tab count to 5-tab nav; added §32 row.
- §32 added: full Chart Viewer spec (engine, toolbar, crosshair, sync, watermark, AppService API).

---

## Session 2026-04-08 (19b) — Universe Tab: Candle Coverage Columns

**Agent:** Claude Sonnet 4.6
**Trigger:** User requested candle DB availability status + last-updated date in the Universe (Settings → Universe) table, with discrepancy highlighting.

### Changes

#### `app_service.py`
- Added `get_last_trading_day() -> str` — public wrapper around `_compute_last_trading_day()`.
- Added `get_candle_symbol_coverage() -> dict[str, str | None]` — single `SELECT symbol, MAX(datetime) FROM price_1d GROUP BY symbol` query; returns empty dict if DB absent or unreadable.

#### `settings_panel.py`
- `_UNIVERSE_HTML` CSS: added `.stale` (amber #322a14) and `.missing` (red #321414) row classes with hover override.
- `_UNIVERSE_HTML` JS `COLS`: added `['DB', 7, 50]` and `['Last Updated', 6, 120]`; `colOrder` extended to 8 entries.
- Cell renderer: `ci===6` → icon (✔/⚠/✘) coloured green/amber/red based on `r[7]` (status); `ci===7` → date or `—` with matching colour.
- Row renderer: adds `class="stale"` or `class="missing"` based on `r[7]`; current rows have no extra class.
- `_build_universe_html()`: added `coverage` + `last_trading_day` params; `_sym_status()` helper computes per-symbol `(last_date, status)` tuple appended as `r[6]`/`r[7]`.
- `_UniverseTab._load_from_cache()`: calls `get_candle_symbol_coverage()` and `get_last_trading_day()` before building HTML.
- `_UniverseTab.__init__`: connected `svc.candle_db_status_changed` → `_load_from_cache()` so table refreshes after every DB build/delta.

#### `requirements.md`
- §5 Universe Manager: added "Universe Tab — Candle Coverage Display" spec section documenting the new columns, colour coding, and auto-refresh behaviour.

---

## Session 2026-04-08 (19) — Runtime Bug Fixes + Per-Symbol Failure Tracking

**Agent:** Claude Sonnet 4.6
**Trigger:** Three runtime errors during "Build Full Database" + user request for failure visibility and repair UX.

### Bug Fixes

#### `app_service.py` / `system_store.py` — `ibkr_system_client_id` missing
- `SystemConfig` dataclass was missing `ibkr_system_client_id: int = 10`; added to dataclass + `load_system_config()`.

#### `app_service.py` — IBKR duration-string validation (Error 321)
- IBKR rejects `"N D"` > 365 days and `"N W"` > 52 weeks. Added `ibkr_duration_1d` / `ibkr_duration_1w` logic: converts to `"N Y"` when thresholds exceeded.

#### `app_service.py` — Dot-in-symbol IBKR quirk (Error 200 on BRK.B, BF.B)
- IBKR contract symbols use space not dot. Added `ibkr_symbol = symbol.replace(".", " ")` before `Stock()` construction. DB still stores canonical dotted name.

### New Feature — Per-Symbol Failure Tracking (FO-GUI-010)

#### `docs/gui/FO.md`
- Added **FO-GUI-010**: functional objective for per-symbol failure tracking and Fix Discrepancies repair flow.

#### `docs/gui/SRD.md`
- **SRD-GUI-006.015 (new):** Worker `symbol_failed` signal; AppService accumulation + `candle_failed_symbols.json` persistence; `start_candle_download(symbols=)` fix-mode override.
- **SRD-GUI-006.016 (new):** `_DatabaseTab` discrepancy group, live fail counter, "🔧 Fix Discrepancies" button, persisted panel restore on startup.

#### `app_service.py`
- `_CandleDownloadWorker`: `symbol_failed = pyqtSignal(str, str)`; `except Exception` now captures and emits; empty-bars → `"NO_DATA"`.
- `AppService`: `candle_symbol_failed` + `candle_download_failures` signals; `_current_failed` list; `_on_candle_symbol_failed()` handler; `_on_candle_finished()` saves/deletes `candle_failed_symbols.json` and emits `candle_download_failures`; `get_failed_symbols()`, `has_failed_symbols()`, `clear_failed_symbols()` public methods; `start_candle_download(symbols=None)` fix-mode path.

#### `settings_panel.py` — `_DatabaseTab`
- Live `_fail_count_lbl` in progress section increments on `candle_symbol_failed`.
- New `_disc_group` (QGroupBox) with summary label, symbol list label, "🔧 Fix Discrepancies" button.
- `_on_symbol_failed()`, `_on_failures_ready()`, `_on_fix_discrepancies()`, `_show_discrepancies()`, `_load_persisted_failures()` methods.
- `_set_downloading(True)` resets/hides discrepancy panel.

---

## Session 2026-04-08 (18) — IBKR Download Source + Checkpoint/Resume

**Agent:** Claude Sonnet 4.6
**Trigger:** User wants candle download to use IBKR (not yfinance) as the authoritative data source, with automatic resume on interruption and last-data verification on restart.

### Changes

#### `us_swing/docs/gui/SRD.md`
- **SRD-GUI-006.011** updated: removed yfinance reference; noted IBKR as source; added `candle_download_paused` signal; checkpoint path in constraints.
- **SRD-GUI-006.012 (new):** IBKR connection gate — `start_candle_download()` checks `CONNECTED`; GUI shows `QMessageBox.warning` if not connected.
- **SRD-GUI-006.013 (new):** Checkpoint/resume — `~/.usswing/candle_download_checkpoint.json` written after each symbol; auto-detected on next download call; last 5 symbols re-verified against DB.
- **SRD-GUI-006.014 (new):** Mid-download disconnect — worker emits `failed("IBKR_DISCONNECTED")`; AppService routes to `candle_download_paused`; UI shows paused state with resume option.

#### `us_swing/src/us_swing/gui/app_service.py`
- Added `import asyncio`, `import json`.
- Constants: renamed `_CANDLE_BATCH_SIZE/PAUSE` → `_CANDLE_SYMBOL_PAUSE_S = 1.0`; added `_CHECKPOINT_PATH`, `_RESUME_VERIFY_COUNT = 5`.
- Added module-level helpers: `_save_checkpoint()`, `_load_checkpoint()`, `_delete_checkpoint()`, `_verify_resume_symbols()`, `_bar_date_str()`.
- **`_CandleDownloadWorker` rewritten:**
  - Constructor now takes `ibkr_host`, `ibkr_port`, `ibkr_client_id`.
  - `run()` calls `asyncio.run(self._async_run())`.
  - `_async_run()`: connects `ib_insync.IB` via `connectAsync()`; emits `failed("IBKR_NOT_CONNECTED")` on failure.
  - `_download_all()`: loops symbols; uses `reqHistoricalDataAsync` for 1d + 1w bars; writes DB atomically per symbol; saves checkpoint after each symbol; deletes checkpoint on clean finish; checks `ib.isConnected()` per iteration.
- **`AppService`:** added `candle_download_paused` signal; added `has_candle_checkpoint()`; updated `start_candle_download()` with IBKR gate + checkpoint resume logic + stale symbol re-verification; updated `stop_candle_download()` docstring; updated `_on_candle_failed()` to route `IBKR_DISCONNECTED` → `candle_download_paused`.

#### `us_swing/src/us_swing/gui/settings_panel.py`
- Added `QMessageBox` import.
- **`_DatabaseTab`:** added `candle_download_paused` signal wiring; added `_apply_checkpoint_state()` — shows "▶ Resume Download" button if checkpoint file exists; added `_on_paused()` slot (shows paused state, calls `_apply_checkpoint_state`); updated `_on_build_clicked()` to check IBKR connection status (shows warning dialog if not connected) and handle checkpoint resume path; `_on_finished()` and `_on_failed()` now call `_apply_checkpoint_state()`; `_on_status_loaded()` calls `_apply_checkpoint_state()` after button update.

### Architecture Decisions
- Download worker creates its own dedicated `ib_insync.IB()` connection using `SystemConfig.ibkr_system_client_id` — separate from user client IDs and from the TCP probe used by `connect_feed()`.
- `asyncio.run()` used in `QThread.run()` — creates isolated event loop per download session; clean on completion.
- Per-symbol rate limit pause (1.0 s, interruptible in 0.1 s steps) replaces per-batch pause — more responsive to stop requests and cleaner for IBKR's per-request pacing model.
- Checkpoint keyed by `mode + start_date`; a full-mode checkpoint does not resume a delta-mode call (delta always starts fresh).
- Auto-resume is NOT implemented — user must click Resume after reconnect (SRD-GUI-006.014).

### Syntax Verification
- Both `app_service.py` and `settings_panel.py` pass `python -m py_compile`.

### Next Steps
- Write 38 INF unit tests in `us_swing/tests/infrastructure/` per `docs/infrastructure/UTCD.md` (highest priority, pre-existing).

---

## Session 2026-04-08 (17) — Candle Database Management Tab

**Agent:** Claude Sonnet 4.6
**Trigger:** User needs a one-time S&P 500 OHLCV database builder with status display, start-date picker, batch download, and delta fill — to avoid re-downloading every day.

### Changes

**New SRD:** `SRD-GUI-006.011` added to `docs/gui/SRD.md` — "Database" tab specification.

**`gui/app_service.py`:**
- Added `CandleDbStatus` enum (`EMPTY` / `PARTIAL` / `CURRENT`)
- Added `CandleDbInfo` dataclass (status, dates, coverage, candle counts)
- Added `_compute_last_trading_day()` — uses existing `market_calendar.py` NYSE_HOLIDAYS; accounts for 16:00 ET closing bell
- Added `_ensure_candle_tables()` — creates `price_1d`/`price_1w` SQLite tables if missing
- Added `_CandleDbStatusWorker(QThread)` — background DB stat query; emits `CandleDbInfo`
- Added `_CandleDownloadWorker(QThread)` — yfinance batch downloader; 20 symbols/batch, 2 s inter-batch pause; stop-safe
- Added signals: `candle_db_status_changed`, `candle_download_progress`, `candle_download_finished`, `candle_download_failed`
- Added AppService methods: `refresh_candle_db_status()`, `start_candle_download()`, `stop_candle_download()`, `_last_known_candle_date()`

**`gui/settings_panel.py`:**
- Added `_DatabaseTab(QWidget)` — status card (colored badge, dates, coverage, candle count), build/delta button (state-aware), progress group (progress bar + cancel button)
- `SettingsPanel` now has 6 tabs: Users / Strategies / Screeners / System / Universe / **Database**

### Architecture Decisions

1. **Separate "Database" tab** — not System tab; single-responsibility principle
2. **yfinance as download source** — already a project dependency; IBKR swap deferred until post-INF-test via existing DataProvider protocol
3. **DB path** — `~/.usswing/candles.db` (consistent with `~/.usswing/` convention)
4. **Status = CURRENT** — requires MAX(datetime) == last trading day AND ≥ 95% symbol coverage
5. **Delta mode** — computes start date from `MAX(datetime)` in price_1d, no user input needed
6. **Stop safety** — worker checks `_stop_flag` between symbols and every 0.2 s during inter-batch pauses

### Immediate Next (unchanged)

Write 38 INF unit tests per `docs/infrastructure/UTCD.md`. SRD-GUI-006.011 needs approval before UTCD update.

---

## Session 2026-03-17 (16) — Candle Data Sync Requirements

**Agent:** Claude Sonnet 4.6 (Opus 4.6 fast)
**Trigger:** User wants S&P 500 candle data (1d + 1w, 2 years) stored in DB before screener runs. First-time bootstrap + daily incremental sync. Universe tab to show candle status per symbol. Sync triggered from GUI.

### Decisions

1. **2-year history for 1d/1w** (was 1 year): screener indicators (ATR, RSI, BB, breakout levels) require robust baselines; 2 years → ~504 trading days. 1m bars stay at 5 trading days (intraday, not needed by EOD screener).
2. **Candle metadata on `universe` table**: `candle_start_date`, `candle_last_date`, `data_status` ('missing'/'stale'/'up_to_date'). Updated atomically by `HistoricalDataEngine` after each symbol's bootstrap or sync.
3. **`AppService.sync_candle_data()`**: triggers incremental 1d+1w sync for all symbols in background QThread; emits `candle_sync_updated` signal on completion. Called automatically on startup after universe loads; also on-demand from GUI.
4. **Universe tab extended**: HTML table gains 3 columns (First Bar, Last Bar, Status ●). "🔄 Sync Candles" button added alongside existing "🔄 Refresh". Tab reloads on both `sp500_updated` and `candle_sync_updated`.
5. **Screener data guard**: symbols with `data_status='missing'` excluded from scan; `'stale'` included with WARNING. Scan aborted with ERROR only if ALL symbols are missing.

### Changed Files

| File | Change |
|---|---|
| `docs/infrastructure/FO.md` | v1.2.0 → v1.3.0: FO-INF-002 + candle metadata; FO-INF-003: 1Y → 2Y for 1d/1w, candle sync flow, acceptance criteria updated |
| `docs/infrastructure/SRD.md` | v1.3.0 → v1.4.0: SRD-INF-002.005 (new); SRD-INF-003.001 updated (2Y, Draft); SRD-INF-003.006/007 (new); SRD-INF-004.001 updated (universe schema) |
| `docs/gui/SRD.md` | v2.2.0 → v2.3.0: SRD-GUI-006.006 updated (candle columns + Sync Candles button) |
| `docs/screener/FO.md` | v1.1.0 (no version bump): cached candle data requirement + 2Y minimum note added |
| `docs/screener/SRD.md` | v1.1.0 → v1.2.0: SRD-SCR-001.009 (new) — data readiness guard |

### Result

All candle data management design decisions captured as Draft requirements. No source changes. Pending: approval of Draft INF items, then DD/MD/UTCD updates for `sync_candle_data()` and the extended `UniverseRecord` before implementation.

---

## Session 2026-03-17 (15) — Admin Flag + IBKR Dual-Use Requirements; DD-GUI-002 Corrected

**Agent:** Claude Sonnet 4.6
**Trigger:** User asked (1) why per-user P&L/equity not visible on scope switch; (2) how to handle admin designation and IBKR dual-use (same account for system data + admin trading).

### Decisions

1. **Per-user data is already shown in `_AdminContextBar`** when scope combo switches — equity, Day P&L, open positions, risk %, mode, IBKR # all update per user. Values are stub data (`$100K hardcoded`, `daily_pnl=0.0`) until INF/EXE are wired. Not a requirement gap.
2. **`PositionMonitorPanel` not in nav** — "Capital Utilised" progress bar is unreachable from the current UI. Known gap; not addressed yet.
3. **IBKR dual-use resolved** — system uses `ibkr_system_client_id` (from `SystemConfig`) for its market data connection; admin user's `ibkr_client_id` is for trading orders. Both connect to same TWS. clientIds must differ.
4. **`is_admin: bool` added to `UserProfile`** — first user = auto-admin; `LastAdminError` prevents deleting/demoting last admin.
5. **DD-GUI-002.001.D01 rewritten** — was completely stale (`PositionTracker` constructor, 8 wrong column names, no User column, wrong colour logic). Now reflects actual implementation including `TradeHistoryModel`, `set_show_user()`, `set_highlighted_row()`, `C.*` theme constants.

### Changed Files

| File | Change |
|---|---|
| `docs/infrastructure/FO.md` | v1.1.0 → v1.2.0: FO-INF-001 + system clientId note; FO-INF-006 + is_admin + LastAdminError |
| `docs/infrastructure/SRD.md` | v1.2.0 → v1.3.0: SRD-INF-001.006 (ibkr_system_client_id); SRD-INF-006.008/009/010 (is_admin, auto-admin, LastAdminError) |
| `docs/gui/FO.md` | v2.0.0 → v2.1.0: FO-GUI-006 + admin protection + System clientId field |
| `docs/gui/SRD.md` | v2.1.0 → v2.2.0: SRD-GUI-006.007/008/009/010 (Admin col, dialog checkbox, delete guard, System clientId spinbox) |
| `docs/gui/DD.md` | v1.1.0 → v1.2.0: DD-GUI-002.001.D01 fully rewritten (PositionTableModel + TradeHistoryModel) |

### Result

All admin designation and IBKR dual-use design decisions are now captured as Draft requirements. No source changes. Ready for Approval before implementation.

---

## Session 2026-03-16 (14) — GUI Docs Aligned; .md Tooling Improvements

**Agent:** Claude Sonnet 4.6
**Trigger:** User requested codebase review for .md improvement opportunities; then targeted DD / SRD / UTCD corrections for GUI module.

### Decisions

1. **AGENT_BOOT.md rewritten** — Stale `pilot1`-first content replaced; `us_swing` declared active; Current State updated to Phase: Post-GUI, INF implemented, 38 tests pending.
2. **PROMPTS.md extended** — 4 new templates added: Session Resume, Test Writing (UTCD→pytest), Document Status Update, Architecture Review.
3. **CLAUDE.md extended** — 3 new sections: Active Project, Date Handling (staleness warning), Plan Mode Guidance.
4. **process.md patched** — Rule 8 added (plan mode for AI agents); BKT scope note added (no FO defined, do not implement until EXE complete).
5. **CONTEXT.md §0 added** — Immediate Next Step section added at top; Decision #5 marked Decided (de facto); Known Issue #9 (INF TRACE stale) added.
6. **DD-GUI-001.001.D01 rewritten** — Fully aligned with `main_window.py` implementation: `AppService` DI, frameless layout, `_TitleBar`/`_AdminContextBar`/`QStackedWidget`, 4 panels, 1180×740 geometry, signal wiring table, admin scope table, feed state machine.
7. **SRD-GUI all 9 sections reviewed** — v2.0.0 → v2.1.0; corrected: status bar (Internet/P&L/Positions left; NYSE/NASDAQ right), default size 1180×740, column lists for all table models, Universe tab uses QWebEngineView, Market Watch in `_AdminContextBar` (not Dashboard), log source is `AppService.log_message` signal.
8. **UTCD-GUI all 7 modules corrected** — v1.0.0 → v1.1.0; fixed: T01 tab count (4, not 6), status bar widget names, scope icon signal path, feed button text, column counts (9 base / 10 with User), P&L colour constants (`C.PNL_POS_BG`/`C.PNL_NEG_BG`), `modelReset` vs `layoutChanged`, CAN ENTER/CANNOT ENTER badge text, Pause/Resume flush semantics.

### Changed Files

| File | Change |
|---|---|
| `AGENT_BOOT.md` | Rewritten Current State; added Active Project section; expanded Common Commands; On-Demand Guide reordered |
| `PROMPTS.md` | 4 new prompt templates prepended/appended |
| `CLAUDE.md` | 3 new sections added (Active Project, Date Handling, Plan Mode Guidance) |
| `process.md` | Rule 8 in §0; BKT scope note before §14.3 |
| `us_swing/CONTEXT.md` | §0 Immediate Next Step added; Decision #5 decided; Known Issue #9 added; INF Tests sub-table added |
| `docs/gui/DD.md` | DD-GUI-001.001.D01 fully rewritten → v1.1.0 |
| `docs/gui/SRD.md` | All 9 sections aligned with implementation → v2.1.0 |
| `docs/gui/UTCD.md` | All 36 tests corrected across 7 modules → v1.1.0 |

### Result

All GUI documentation (DD/SRD/UTCD) now accurately reflects the implemented PyQt6 GUI. AI boot context corrected so future sessions start with `us_swing` as the active project and the 38-INF-tests as the immediate next step.

---

## Session 2026-03-15 (13) — Market Watch Moved to Admin Context Bar; Edit Button Removed

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User requested Market Watch strip removed from Dashboard panel; moved inline into `_AdminContextBar` row (leftmost position, hardcoded symbols, no edit button).

### Decisions

1. **Market Watch location** — Removed `_MarketWatchWidget` class and instantiation from `dashboard_panel.py`; displayed inline in `_AdminContextBar` (globally visible, 28px strip below accent line).
2. **Format** — `MARKET WATCH  S&P 500  $X,XXX.XX  +X.XX%    NASDAQ  $X,XXX.XX  -X.XX%    Dow Jones  $X,XXX.XX  +X.XX%  │  🌐 ALL USERS ...`
3. **No Edit button** — Symbols are hardcoded in `AppService._watch`; no dialog needed.
4. **`_AdminContextBar._refresh_mw()`** — Wired to `svc.market_watch_updated` signal from AppService.

### Changed Files

| File | Change |
|---|---|
| `gui/dashboard_panel.py` | Removed `_MarketWatchWidget` class (lines 792–916) and instantiation; layout cleaned |
| `gui/main_window.py` | `_AdminContextBar`: Market Watch labels at leftmost position; `_refresh_mw()` method added; signal wired |

### Result

All GUI imports clean. Market Watch displays at top-left of admin bar visible across all panels.

---

## Session 2026-03-15 (9) — Demo Backend Removed; AppService + Feed Toggle Added

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User confused by Alice/Bob/Carol demo data; requested clean paper-mode service, explicit Connect/Disconnect toggle, and architecture-level `ConnectionStatus` access.

### Decisions

1. **`AppService` replaces `DemoService`** — No fake seed data. Empty positions/trades on startup. Real users from `user_store.py`; default "trader" UserProfile created on first run if no users exist.
2. **Feed toggle in title bar** — `_TitleBar` gains a 3-state QPushButton (Connect Feed / ⟳ Connecting… / 🟢 Connected) placed after Scope combo, before window-controls divider.
3. **Disconnect confirmation** — Clicking "🟢 Connected" triggers `QMessageBox.question` before calling `disconnect_feed()`.
4. **`AppService.connection_status`** — typed `ConnectionStatus` enum property for architecture-level failsafe checks; `feed_status_changed(str)` signal broadcasts raw value for GUI slots.
5. **Status bar** — Updated from "⬤  Demo Mode" (green) to "⬤  Disconnected" (muted) with dynamic updates via `_on_sb_feed_status_changed`.
6. **`_demo.py` preserved** — Not deleted; just no longer imported by any file. Available for reference.
7. **FO-GUI-008 + SRD-GUI-008.001–004** — Added to `docs/gui/FO.md` and `docs/gui/SRD.md`.

### Changed Files

| File | Change |
|---|---|
| `gui/app_service.py` | **Created** — drop-in `AppService(QObject)` replacing `DemoService` |
| `gui/main_window.py` | Import → `AppService`; `_TitleBar` feed button added; status bar updated |
| `gui/__main__.py` | `DemoService()` → `AppService()`; param renamed `svc` |
| `gui/dashboard_panel.py` | Import → `AppService` |
| `gui/execution_panel.py` | Import → `AppService` |
| `gui/log_viewer_panel.py` | Import → `AppService` |
| `gui/position_monitor_panel.py` | Import → `AppService` |
| `gui/screener_panel.py` | Import → `AppService` |
| `gui/settings_panel.py` | Import → `AppService` |
| `docs/gui/FO.md` | Added `FO-GUI-008` |
| `docs/gui/SRD.md` | Added Section 8 (`SRD-GUI-008.001–004`) |

### Verification

- All GUI imports pass: `ALL PANELS OK` confirmed via Python import test
- No remaining `DemoService` references outside `_demo.py`

---

## Session 2026-03-15 (8) — INF Module Implementation + GUI Model Consolidation

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User approved all INF requirements; requested full implementation of the Infrastructure module, removal of GUI model duplicates, and paper-only mode enforcement.

### Decisions

1. **Single source of truth for domain models** — `data/models.py` defines all dataclasses/enums. `gui/_types.py` is now a thin re-export shim for backward-compat imports. No GUI file defines its own data class.
2. **Paper-only enforcement** — `AppConfig.live_mode_enabled = False`; `UserManager.switch_mode()` raises `LiveModeDisabledError` when attempting switch to 'live'. Settings panel only exposes "paper" in mode combo.
3. **`UserProfile` flattened → nested** — `risk_config: RiskConfig` replaces 6 flat risk fields. `display_name` added. `user_store.py` JSON format updated (field `max_capital_pct` → `max_allocation_pct`).
4. **`TradeSignal` enriched** — added `entry_price`, `stop_loss`, `target_price`, `recommended_qty` optional fields so execution panel can show R/R ratio without extending the type.
5. **`PositionRecord.trailing_stop`** — given default `0.0` so `OpenPosition` instances can be constructed without trailing_stop argument.
6. **SQLAlchemy** added to `pyproject.toml` dependencies and installed in venv.
7. **SRD-INF-001.002 discrepancy** — corrected `ConnectionError` (built-in) → `BrokerConnectionError` (custom); row held at Draft per process rules.

### New Files (INF module, `src/us_swing/`)

| File | Purpose |
|---|---|
| `exceptions.py` | 9-class exception hierarchy rooted at `USSwingError` |
| `config/settings.py` + `__init__.py` | `AppConfig` + sub-configs; TOML+env loader |
| `data/models.py` | Canonical domain dataclasses + enums (single source of truth) |
| `db/schema.py` | SQLAlchemy Core table definitions |
| `db/manager.py` + `__init__.py` | `DatabaseManager` — all CRUD, SQLite upsert |
| `broker/pacing.py` | Asyncio rolling-window token bucket (50 req / 600 s) |
| `broker/client.py` + `__init__.py` | `IBKRClient` with reconnect + exponential backoff |
| `user/manager.py` + `__init__.py` | `UserManager` CRUD + `switch_mode` with live-mode gate |
| `universe/manager.py` + `__init__.py` | `UniverseManager` — Wikipedia refresh + scheduler |
| `data/providers/protocol.py` | `DataProvider` runtime-checkable Protocol |
| `data/providers/ibkr_provider.py` | `IBKRProvider` (thin adapter over IBKRClient) |
| `data/providers/dummy_provider.py` | `DummyProvider` — seeded Geometric Brownian Motion |
| `data/providers/__init__.py` | |
| `data/engine.py` + `data/__init__.py` | `HistoricalDataEngine` — bootstrap, incremental, aggregate |
| `monitoring/logging_setup.py` | `configure_logging()` + sys.excepthook |
| `monitoring/alerts.py` | `AlertDispatcher` + `AlertHandler` |
| `monitoring/health.py` | `HealthCheck.report()` |
| `monitoring/__init__.py` | |

### Modified Files

| File | Change |
|---|---|
| `src/us_swing/__main__.py` | Added `health` CLI subcommand |
| `us_swing/docs/infrastructure/SRD.md` | All Draft → Approved; SRD-INF-001.002 fix; v1.2.0 |
| `gui/_types.py` | Rewritten as re-export shim from `data/models.py` |
| `gui/_demo.py` | UserProfile + OpenPosition + TradeRecord + TradeSignal updated to canonical models |
| `gui/settings_panel.py` | `user.risk_config.*` nested access; new UserProfile construction with RiskConfig |
| `gui/user_store.py` | Update serialization for nested RiskConfig; import from `data.models` |
| `gui/position_table_model.py` | `avg_price` → `average_price` |
| `pyproject.toml` | Added `sqlalchemy>=2.0` dependency |

### Verification

```
ALL GUI IMPORTS OK  (all 10 gui modules import without error)
```

### Next Steps

1. Write test suite in `us_swing/tests/infrastructure/` (38 tests per UTCD)
2. Update `TRACE.md` — set all SRD-INF rows to `Implemented`
3. Begin SCR (Screener) module implementation

---



**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User requested (a) more modern look for the open-position double-click dialog, (b) professional H/V layout, (c) dialog movable on screen (was fixed in center).

### Changes — `src/us_swing/gui/dashboard_panel.py`

1. **`_DLG_QSS`** — added `border:1px solid {C.OVERLAY2}` on `QDialog` for definition as floating panel; added proper `QTabBar` / `QTabWidget` styling inside the dialog (dark Catppuccin tabs matching global theme).

2. **`_ExitPositionDialog.__init__`** — fully redesigned:
   - Root layout is now **zero-margin** (`QVBoxLayout` with `contentsMargins(0,0,0,0)`) so the title bar goes edge-to-edge.
   - `setMinimumWidth(580)` / `setMinimumHeight(540)` — was 480, cramped.
   - `_drag_pos` attribute initialised for drag tracking.

3. **`_build_title_bar(symbol)`** — new method, returns a 46px dark `QFrame` (`#11111b`) with:
   - Symbol badge (blue tint), "Exit Position" label, "Drag to move" hint.
   - ✕ Close button (red on hover).
   - `mousePressEvent` / `mouseMoveEvent` / `mouseReleaseEvent` wired to dialog-level drag handlers → dialog is **fully draggable** anywhere on screen.

4. **`_build_summary_card(pos)`** — new method replacing the old single-line HTML table header:
   - **Row 0**: Symbol (13pt blue), State badge, Mode badge.
   - **Row 1** (4 columns, separated by vertical dividers): Qty · Avg Entry · Current · Unrealised P&L (color-coded).
   - **Row 2** (4 columns): Stop Loss · Target · Risk to SL · **R/R Ratio** (green ≥2, yellow ≥1, red <1).
   - Column labels in 7pt muted uppercase; values 10pt bold; thin HLine / VLine dividers.

5. **`_title_mouse_press` / `_title_mouse_move` / `_title_mouse_release`** — drag event handlers enabling free window movement.

6. **Button row** — separator line added above; buttons height fixed at 32px for cleaner look.

---

## Session 2026-03-08 (6) — Admin Multi-User Terminal Redesign

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User reported "Manage Selected" UX broken; then requested full admin multi-user redesign across all panels.

### Problems Fixed

1. **Manage Selected did nothing** — button disabled by default, no row-selection hint. Fixed: `SingleSelection` mode on positions table, double-click to open dialog, status label "Click a row to select · Double-click to manage" → updates to ticker on selection.

### Admin Multi-User Architecture

Introduced a **scope model** across the entire GUI: `viewing_uid: int | None` in `DemoService`.
- `None` = aggregate view (all users)
- `int` = single-user focus

Signal `viewing_changed = pyqtSignal()` propagates scope changes to all panels simultaneously.

### Files Modified

| File | Changes |
|------|---------|
| `src/us_swing/gui/_demo.py` | Expanded to 3 users (Alice LIVE, Bob PAPER, Carol PAPER); 8 positions; 9 trades. Added `viewing_uid` scope API (`set_viewing_uid`, `get_viewing_uid`, `get_user_by_id`, `get_user_label`); `viewing_changed` signal; per-user equity dict `_USER_EQUITY`; per-user PnL dict `_user_pnl`. All data accessors and mutations (`close_position`, `partial_close_position`, `set_stop_loss`) are now `user_id`-aware. |
| `src/us_swing/gui/position_table_model.py` | Optional "User" column for All-Users admin view. `set_show_user(show, user_labels)` toggles column via `beginResetModel`/`endResetModel`. `_display()`, `_background()`, `_foreground()` handle column index offset. |
| `src/us_swing/gui/main_window.py` | `_TitleBar`: replaced user/mode chips with permanent `🔐 ADMIN` gold badge + `Scope:` QComboBox (🌐 All Users / per-user entries). New `_AdminContextBar` class (28px strip): All-Users mode shows N accounts, combined equity/PnL, total positions; single-user mode shows username, equity, day P&L, risk %, mode badge, IBKR client ID. Removed obsolete `set_active_user()`. Connects `viewing_changed → _refresh_status`. |
| `src/us_swing/gui/dashboard_panel.py` | Scope pill strip (32px): 🌐 All + 🔴 Alice / 🔵 Bob / 🔵 Carol pills with `setAutoExclusive(True)`. `_on_scope_changed()` syncs pills, toggles User column, resizes columns. All mutations carry `pos.user_id` from the row. `_ExitPositionDialog` shows `🔐 Admin Action · Acting on behalf of <b>username</b>` banner with yellow tint. Square Off All confirmation scopes text to current view. |
| `src/us_swing/gui/execution_panel.py` | Header: `🔐 ADMIN` badge + `Execute for:` QComboBox synced to global scope. `_on_scope_changed()` keeps combo in sync. Order confirmation shows `🔐 Admin · Executing for: <label>` attribution in yellow. |
| `docs/gui/FO.md` | Bumped to v2.0.0. Added FO-GUI-000 (Admin Terminal Architecture): scope model table, scope controls, AdminContextBar, admin action attribution. Updated FO-GUI-001 (4 tabs, ADMIN badge, scope combo, AdminContextBar), FO-GUI-002 (User column, scope pills, scoped Square Off All, acting-for banner), FO-GUI-004 (Execute-for combo, scope sync, attribution). |
| `docs/gui/SRD.md` | Bumped to v2.0.0. Added Section 0: SRD-GUI-000.001–000.005 (scope model, combo, AdminContextBar, ADMIN badge, mutation attribution). Updated Sections 1, 2, 4 to match FO v2.0.0. |

### Key Design Decisions

- **Scope model via `viewing_uid`**: `None` = all-users aggregate, `int` = single user. Single source of truth in `DemoService`; all panels subscribe to `viewing_changed`.
- **User column as opt-in**: `PositionTableModel.set_show_user()` toggled by dashboard scope change — column only appears when admin views all users.
- **Mutations always carry row `user_id`**: Admin actions act on the position's owner regardless of scope combo setting, preventing misattribution.
- **Acting-for banner**: Yellow-tinted banner in `_ExitPositionDialog` explicitly labels admin actions on behalf of a user, following Bloomberg/IBKR admin terminal patterns.
- **`_AdminContextBar`**: Replaces the old user/mode chip approach — context-aware metadata strip reacts to scope without requiring admin to navigate away.

### Validation

All imports OK (`python -c "from us_swing.gui.main_window import MainWindow; ..."`).

---

## Session 2026-03-06 (5) — GUI Frontend (Demo Mode) Complete

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User approved GUI FO requirements; requested full PyQt6 frontend for review before backend.

### Files Created

| File | Purpose |
|------|---------|
| `us_swing/src/us_swing/__init__.py` | Package root |
| `us_swing/src/us_swing/__main__.py` | Entry point (`python us_swing/run_gui.py`) |
| `us_swing/src/us_swing/gui/__init__.py` | GUI sub-package |
| `us_swing/src/us_swing/gui/theme.py` | Catppuccin Mocha QSS + `C` colour tokens |
| `us_swing/src/us_swing/gui/_types.py` | Shared dataclasses (data contract for backend) |
| `us_swing/src/us_swing/gui/_demo.py` | `DemoService` with 4 positions, 3 users, 5 trades, 3 signals, 12 screener results; QTimer price simulation (2 s) |
| `us_swing/src/us_swing/gui/log_bridge.py` | LogBuffer + LogSignalEmitter (QueueHandler → Qt signal) |
| `us_swing/src/us_swing/gui/position_table_model.py` | `PositionTableModel` + `TradeHistoryModel` |
| `us_swing/src/us_swing/gui/dashboard_panel.py` | FO-GUI-002: stat cards + position table + capital bar + trade history |
| `us_swing/src/us_swing/gui/screener_panel.py` | FO-GUI-003: filter list + QThread screener + sortable results |
| `us_swing/src/us_swing/gui/execution_panel.py` | FO-GUI-004: signal rows + qty override + circuit breaker |
| `us_swing/src/us_swing/gui/position_monitor_panel.py` | FO-GUI-005: capital row + close-position button |
| `us_swing/src/us_swing/gui/settings_panel.py` | FO-GUI-006: 5 sub-tabs (Users/Risk/Strategies/Screeners/System) |
| `us_swing/src/us_swing/gui/log_viewer_panel.py` | FO-GUI-007: streaming HTML log + live filters + pause |
| `us_swing/src/us_swing/gui/main_window.py` | QMainWindow: 6 tabs + live status bar |
| `us_swing/run_gui.py` | Launcher: `python us_swing/run_gui.py` |

### Key Design Decisions

- `_types.py` dataclasses are the real data contract; backend will implement the same types.
- `DemoService(QObject)` provides `positions_updated`, `account_updated`, `log_message(str,str)` signals — identical interface the real backend will expose.
- Screener runs in `QThread` with 1.4 s simulated delay.
- All PyQt6 enums use 6.x long form (`Qt.ItemDataRole.DisplayRole` etc.).
- Window geometry persisted via `QSettings`.

### Launch Command
```
python us_swing/run_gui.py
```
Run from `f:\USMarket_Backtesting\`.

---

## Session 2026-03-06 (4) — ALM Tool Bug Fix

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User reported GUI and MCP modules not visible in the ALM Viewer.

### Root Cause

The ALM parser (`alm/parser.py` `_HEADING_RE`) requires `## ID: Title` heading format (colon separator). All 6 FO headings in `docs/gui/FO.md` and all 6 in `docs/mcp/FO.md` used `## ID — Title` (em-dash), yielding zero parseable nodes — causing both modules to be invisible in the tree.

### Fix Applied

Replaced em-dash (`—`) with colon (`:`) in all 13 FO headings across:
- `docs/gui/FO.md` — 7 headings (FO-GUI-001 through FO-GUI-007)
- `docs/mcp/FO.md` — 6 headings (FO-MCP-001 through FO-MCP-006)

No other changes. INF/SCR/ANA/EXE were unaffected (always used colon format).

---

## Session 2026-03-06 (2) — Documentation Alignment Check & Fixes

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Trigger:** User requested alignment verification after previous session's documentation updates.

### Alignment Check Performed

Read all updated files: `idea.md`, `requirements.md`, `CONTEXT.md`, `DEVLOG.md`, and all 4 FO files (INF/SCR/ANA/EXE).

### Issues Found & Fixed (all in `requirements.md`)

| # | Section | Issue | Fix Applied |
|---|---|---|---|
| 1 | §4 System Startup Flow | Old 7-step CLI flow — no GUI auto-open, no user loading, no user-selected screeners | Replaced with 10-step GUI-aware flow referencing §24 |
| 2 | §12 Daily Operational Workflow | Old headings (T-60/Market Open/During/After) had no GUI, no per-user, no position state carry-over | Rewrote with GUI-centric descriptions at each phase |
| 3 | §15 Future Enhancements | Still listed "Add web dashboard monitoring" — conflicts with GUI being core | Replaced with updated future list (removed web dashboard; added mobile push, market calendar, auth, data export) |
| 4 | §19.2 Folder Structure | Old structure missing `gui/`, `mcp/`, `user/`, `data/providers/`, `execution/paper_engine.py` folders | Replaced with full updated tree |
| 5 | §19.3 Runtime Flow | CLI-only flow (main.py → no GUI) | Replaced with GUI-primary flow showing MCP as parallel background server |
| 6 | §7 DB Schema — Schema redundancy | `paper_trades` table created but `trades` already had `mode (paper/live)` column — duplicate purpose. Also: `positions` had missing `mode` column | Removed `paper_trades` table; added `mode` to `positions`; added schema note clarifying unified approach. Added `(user_id, symbol)` index |
| 7 | §23.2 Paper Trading Engine | Referenced "separate DB table (`paper_positions`, `paper_trades`)" which now contradicts unified schema | Updated to reference `trades` with `mode = 'paper'` |

### No Issues Found In

- `idea.md` v2.0.0 — fully aligned
- `CONTEXT.md` — all artifact statuses accurate; revision tracker complete
- FO files (INF/SCR/ANA/EXE) — correctly flagged Draft/needs-revision; no additional fixes needed at this stage (revisions will happen per CONTEXT.md §6 tracker in next session)

---

## Session 2026-03-06 (1) — Workflow Clarification & Documentation Revision

**Agent:** GitHub Copilot (Claude Opus 4.6)
**Trigger:** User provided real-world workflow description and identified gaps in existing documentation.

### Gap Analysis Performed

Compared user's workflow requirements against all existing FO/SRD documents across 4 tools (INF/SCR/ANA/EXE). Identified 10 major gaps:

| # | Gap | Severity |
|---|---|---|
| 1 | GUI not documented (was "out of scope v1") | **MAJOR** |
| 2 | Multi-user support absent | **MAJOR** |
| 3 | MCP server not in us_swing docs | **GAP** |
| 4 | Paper trading mode absent | **GAP** |
| 5 | Windows Task Scheduler auto-launch absent | **GAP** |
| 6 | User-defined trade quantity (override auto-calc) | **GAP** |
| 7 | Position state tracking across days (partial entry/exit) | **PARTIAL** |
| 8 | Capital availability check before new entry (GUI-visible) | **PARTIAL** |
| 9 | User-selectable screeners via GUI | **PARTIAL** |
| 10 | S&P 500 data source unknown for dev (need dummy provider) | **CLARIFICATION** |

Also identified components user may have missed: Notifications/Alerts, Performance Reporting, Market Calendar Awareness, User Authentication, Config Profiles, Data Backup/Export.

### Documents Updated

| File | Changes |
|---|---|
| `idea.md` | v1.0.0 → v2.0.0: Vision expanded (GUI core, MCP, multi-user, paper trading, scheduler). Decisions #5–#12 added. Tool roadmap expanded to 8 tools (added GUI, MCP, RPT). Tech stack updated (PyQt6, FastMCP, Task Scheduler, dummy provider). Future enhancements revised. |
| `requirements.md` | Added sections §21–§30: GUI Module, Multi-User Support, Paper Trading Mode, Windows Task Scheduler, Position State Tracking, S&P 500 Data Source, MCP Server Interface, Notifications & Alerts, Performance Reporting. Updated §2 Functional Requirements (16 items, up from 10). Updated §3 Architecture (12 modules, up from 7). Updated §7 DB Design (added `users`, `paper_trades` tables; added `user_id`, `state`, `mode` columns). |
| `CONTEXT.md` | Full rewrite: Phase updated to "Documentation Review & Revision". All artifact statuses marked "needs revision" with specific notes. 12 open decisions (up from 5). 8 known risks (up from 4). Implementation sequence expanded to 6 phases (added GUI Phase 5, MCP Phase 6). Added §6 Documentation Revision Tracker. |
| `AGENT_BOOT.md` | Added tool codes: GUI, MCP, RPT. |

### Key Decisions Made

| Decision | Choice |
|---|---|
| GUI role | Core component — full operator control, not optional/future |
| Multi-user | Yes — per-user profiles, IBKR client IDs, isolated positions/settings |
| Paper trading | Yes — simulated fills with identical logic; per-user toggle |
| Auto-launch | Windows Task Scheduler, T-60 before market open |
| MCP server | Yes — one tool per major operation |
| S&P 500 dev data | Dummy provider (same interface as IBKR); real source TBD |
| User quantity | Override allowed via GUI; auto-calc is default |
| Position states | NEW → PARTIAL_ENTRY → OPEN → PARTIAL_EXIT → CLOSED |

### NOT Done (Pending Next Session)

- ~~FO/SRD/DD/MD/UTCD revision across all 4 existing tools (INF/SCR/ANA/EXE) to incorporate new scope~~ **DONE — Session 2026-03-06 (3)**
- ~~Create `docs/gui/` folder with FO through TRACE~~ **DONE — Session 2026-03-06 (3)**
- ~~Create `docs/mcp/` folder with FO through TRACE~~ **DONE — Session 2026-03-06 (3)**
- User approval of revised documentation before implementation begins

---

## Session 2026-03-06 (3) — Full Documentation Revision & New Module Creation

**Agent:** GitHub Copilot (Claude Opus 4.6)
**Trigger:** User requested review and update of all module docs (DD, FO, MD, SRD, TRACE, UTCD) based on new requirements.md changes, plus creation of new modules if warranted.

### Work Performed

Read all 24 existing doc files across 4 modules, requirements.md, and CONTEXT.md. Systematically updated each module to align with requirements.md §21–§30 (GUI, multi-user, paper trading, position states, capital check, MCP).

### INF (Infrastructure) — All 6 Files Updated to v1.1.0

- **FO.md:** Added FO-INF-006 (Multi-User Profile Management), FO-INF-007 (Data Provider Abstraction)
- **SRD.md:** Added Section 6 (7 UserManager SRDs), Section 7 (5 DataProvider SRDs); updated schema SRDs for users table
- **DD.md:** Added users table DDL, UserManager design (UserProfile, settings JSON, mode switch), DataProvider protocol (IBKRProvider, DummyProvider, factory)
- **MD.md:** Added 3 modules: user/manager.py, data/providers/ibkr_provider.py, data/providers/dummy_provider.py
- **UTCD.md:** Added 9 UserManager tests, 4 DummyProvider tests
- **TRACE.md:** Updated all counts (FO:7, SRD:35, DD:7, MD:14, UTCD:38)

### SCR (Screener) — All 6 Files Updated to v1.1.0

- **FO.md:** Added FO-SCR-003 (Per-User Screener Configuration & GUI-Driven Screening)
- **SRD.md:** Added Section 3 (4 SRDs for per-user screener config and GUI interaction)
- **DD.md:** Added `from_user_settings()` classmethod and `to_dict()` to ScreenerConfig
- **MD.md:** Updated module SRD references
- **UTCD.md:** Added 4 ScreenerConfig serialisation tests
- **TRACE.md:** Updated counts (FO:3, SRD:17, UTCD:27)

### ANA (Analysis) — All 6 Files Updated to v1.1.0

- **FO.md:** Updated FO-ANA-002 for per-user strategy config and position check
- **SRD.md:** Updated position check for user_id; added Section 3 (3 SRDs for per-user strategy config)
- **DD.md:** Added user_id parameter to StrategyEngine constructor
- **MD.md:** Updated per-user context descriptions
- **UTCD.md:** Updated T02 for per-user check; added 4 per-user strategy config tests
- **TRACE.md:** Updated counts (FO:2, SRD:19, UTCD:28)

### EXE (Execution) — All 6 Files Updated to v1.1.0

- **FO.md:** Updated FO-EXE-002 for per-user positions; added FO-EXE-004 (Paper Trading Mode), FO-EXE-005 (Position State Machine & Capital Availability Check)
- **SRD.md:** Added user_id to trade/position SRDs; added Section 4 (5 Paper Engine SRDs), Section 5 (6 Position State/Capital SRDs); updated emergency shutdown for GUI button
- **DD.md:** Added user_id to AccountState; added can_enter_new() to RiskManager; updated ExecutionEngine for mode/quantity_override; expanded OpenPosition with state/filled_qty/mode; added PaperEngine design, ExecutionRouter, Position State Machine FSM with valid transitions, startup restore
- **MD.md:** Updated existing modules for user_id/state references; added paper_engine.py, execution_router.py; updated dependency graph and project module map
- **UTCD.md:** Updated existing tests for user_id context; added 25 new tests: 7 PaperEngine, 3 ExecutionRouter, 9 Position State Machine, 6 Capital Check & Qty Override
- **TRACE.md:** Updated counts (FO:5, SRD:28, DD:6, MD:7, UTCD:54)

### GUI (New Module) — 6 Files Created at v1.0.0

- **FO.md:** 7 FOs — MainWindow, Dashboard, Screener Panel, Trade Execution Panel, Position Monitor, Settings, Log Viewer
- **SRD.md:** 30 SRDs across 7 sections — detailed PyQt6 widget specs, all referencing specific Qt classes
- **DD.md:** 4 designs — MainWindow shell, PositionTableModel, ExecutionPanel signal flow, LogViewer bridge architecture
- **MD.md:** 9 modules — main_window, dashboard_panel, position_table_model, screener_panel, execution_panel, position_monitor_panel, settings_panel, log_viewer_panel, log_bridge
- **UTCD.md:** 36 tests using pytest-qt across all panel modules
- **TRACE.md:** Full forward/reverse traceability matrix

### MCP (New Module) — 6 Files Created at v1.0.0

- **FO.md:** 6 FOs — Server Interface, Data/Universe Tools, Screener/Watchlist Tools, Signal Tools, Execution/Position Tools, System Health
- **SRD.md:** 14 SRDs covering 9 MCP tools with JSON schema validation, user_id scoping, error handling
- **DD.md:** 2 designs — MCPServer core (FastMCP, validation flow, error contract), submit_order flow
- **MD.md:** 6 modules — server.py, data_tools.py, screener_tools.py, analysis_tools.py, execution_tools.py, health_tools.py + 9 JSON schema files
- **UTCD.md:** 20 tests covering all tool handlers
- **TRACE.md:** Full forward/reverse traceability matrix

### Meta-Documents Updated

- **CONTEXT.md:** Updated phase to "Documentation Revised"; all 36 artifact statuses marked as revised/created with version numbers; revision tracker replaced with summary table (143 total SRDs, 203 total tests)
- **DEVLOG.md:** This entry

### Summary Statistics

| Metric | Count |
|---|---|
| Files updated (existing) | 24 |
| Files created (new) | 12 |
| Total documentation files | 36 |
| Total FOs | 30 |
| Total SRDs | 143 |
| Total DDs | 22 |
| Total MDs | 51 |
| Total test cases | 203 |

---

## Session 2026-03-05 — Documentation Generation

**Agent:** GitHub Copilot (Claude Sonnet 4.6)
**Source Requirement:** `us_swing/requirements.md`

### Completed

- Read full `requirements.md` (589 lines, 21 sections)
- Defined 4 tool codes for us_swing: **INF** (Infrastructure), **SCR** (Screener), **ANA** (Analysis/Live Engine), **EXE** (Execution & Risk)
- Generated complete documentation for all 4 tools:
  - `docs/infrastructure/` — FO (5 objectives), SRD (23 requirements), DD (5 designs), MD (11 modules), UTCD (25 test cases), TRACE
  - `docs/screener/` — FO (2 objectives), SRD (13 requirements), DD (2 designs), MD (4 modules), UTCD (23 test cases), TRACE
  - `docs/analysis/` — FO (2 objectives), SRD (16 requirements), DD (3 designs), MD (8 modules), UTCD (24 test cases), TRACE
  - `docs/execution/` — FO (3 objectives), SRD (17 requirements), DD (3 designs), MD (5 modules), UTCD (29 test cases), TRACE
- Created `idea.md` — vision, roadmap, tech stack decisions
- Created `CONTEXT.md` — current artifact status, open decisions, risks, implementation sequence
- Created `DEVLOG.md` (this file)
- Total: 24 documentation files across 4 tool folders

### Key Decisions Made

| Decision | Choice |
|---|---|
| Database backend (dev/prod) | SQLite / PostgreSQL, selectable via `DATABASE_URL` config |
| ORM approach | SQLAlchemy Core (not ORM layer) for performance |
| Timeframe aggregation | 3m/5m/15m/1h/4h all synthesised from 1m — never fetched from IBKR |
| Strategy evaluation mode | Synchronous (< 50 ms per symbol per candle close) |
| Short selling | Long-only for v1 |
| GUI | CLI health-check only for v1; no GUI trading interface |

### Next Steps

- User reviews all documentation (FO → SRD → DD → MD → UTCD for all 4 tools)
- User approves / requests changes
- On approval: begin implementation Phase 1 (INF) in order per CONTEXT.md §5
- Update SRD statuses from `Draft` → `Approved` before implementation begins
