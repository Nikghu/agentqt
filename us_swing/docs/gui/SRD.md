# Software Requirements Document — GUI Module (GUI)

**Document ID:** SRD-GUI
**Version:** 2.152.0
**Traces To:** FO-GUI v2.6.0
**Status:** Draft
**Last Updated:** 2026-11-27
> v2.152.0: SRD-GUI-031.101 added (Approved by user 2026-12-02 (chat)) — Sector filter card removed from the backtest setup (SRD-GUI-031.092, .098, .100 retired); sector rules are in the screener.
> v2.151.0: SRD-GUI-031.100 added (Approved by user 2026-12-02 (chat)) — Sector filter card tabs Map boxes / Top sectors; SRD-GUI-031.099 chip text now "Sector not picked".
> v2.150.1: SRD-GUI-031.087 changed by user 2026-12-02 (chat) — untouched From is the first saved day.
> v2.150.0: SRD-GUI-031.098–.099 added and approved by user 2026-12-01 (chat) — sector filter card with Rotation Map boxes; replaces SRD-GUI-031.092 fields.
> v2.155.0: SRD-GUI-048.008 added — Sector Rotation removed from the Trading right tile; it stays on the Market page (user asked 2026-11-30).
> v2.154.0: SRD-GUI-048.007 added — calendar date under every column (user asked 2026-11-30).
> v2.153.0: Section FO-GUI-048 added — SRD-GUI-048.001–.006 (Dashboard Market page), approved by user 2026-11-30 (chat).
> v2.152.0: SRD-GUI-026.014 added and approved by user 2026-11-29 (chat) — Key Levels show all major levels; supersedes the minor-swing rule of SRD-GUI-026.009.
> v2.151.0: SRD-GUI-030.014 added and approved by user 2026-11-28 (chat) — late-listed stocks complete from their IBKR first trade date (ISS-BKT-0005).
> v2.150.0: SRD-GUI-031.097, SRD-GUI-013.025 and SRD-GUI-006.024 added and approved by user 2026-11-28 (chat) — Grow with P&L tick boxes.
> v2.149.0: SRD-GUI-031.096 added and approved by user 2026-11-28 (chat) — Cumulative P&L % and Sector in the Trade list.
> v2.148.0: SRD-GUI-031.095 added and approved by user 2026-11-27 (chat) — Total P&L column in the Trade list.
> v2.147.0: SRD-GUI-031.094 added and approved by user 2026-11-27 (chat) — Same stocks and Edge rows in the report.
> v2.146.0: SRD-GUI-031.092–.093 added and approved by user 2026-11-27 (chat) — Leading sectors setup card and report chip.
> v2.145.0: SRD-GUI-031.091 added and approved by user 2026-11-27 (chat) — Not in index yet chip.
> v2.144.0: Section FO-GUI-047 added — SRD-GUI-047.001–.002 (Universe membership dates), approved by user 2026-11-27 (chat).
> SRD-GUI-030.013 added and approved by user 2026-11-27 (chat) — SPY, RSP and sector ETFs shown in the Universe table.
> SRD-GUI-022.022 added and approved by user 2026-11-27 (chat) — chip groups keep an even gap on all sides in taller rows.
> SRD-GUI-017.006 added and approved by user 2026-11-27 (chat) — Stop and Trip breaker buttons: red text and icon, theme border (reworded 2026-11-27).
> SRD-GUI-032.009 added and approved by user 2026-11-26 (chat) — status pills use theme text on a light tint, no border.
> SRD-GUI-031.090 added and approved by user 2026-11-26 (chat) — trade list shades Available capital light red above 80% of start capital.
> SRD-GUI-031.089 added and approved by user 2026-11-26 (chat) — trade list Entry and Exit rows in time order, Available capital after each row.
> SRD-GUI-031.088 added and approved by user 2026-11-25 (chat) — trade list Duration (days), Allocated capital, Available capital.
> v2.143.3: SRD-GUI-046.006 reads Backtest Data and lists S&P 500 stocks (user asked 2026-11-23).
> v2.143.2: SRD-GUI-046.001/.003 wording: indicators shared by all users (user decision 2026-11-23: one shared folder, no user part).
> v2.143.1: SRD-GUI-046.010 wording: the guide is a web page opened in the browser (user asked 2026-11-23).
> v2.143.0: SRD-GUI-046.010–.013 added (user asked in chat 2026-11-23) and Implemented.
> v2.142.0: SRD-GUI-046.008–.009 added (user asked in chat 2026-11-23) and Implemented.
> v2.141.3: SRD-GUI-046.006–.007 Implemented (P3).
> v2.141.2: SRD-GUI-046.001–.005 Implemented (P2).
> v2.141.1: SRD-GUI-046.001–.007 approved by user 2026-11-23.
> v2.141.0: SRD-GUI-046.001–.007 added as Draft — Custom Indicators screen (user design 2026-11-23).
> v2.140.4: SRD-GUI-030.009/.011/.012 and SRD-GUI-031.073 reopened by user 2026-11-23 — wording updated to match the app (Partial button, partial Universe status, complete/partial top line, Direction column).
> v2.140.3: SRD-GUI-002.005 (Reopen) — Trade History adds a Value column and drag-resizable columns (ISS-GUI-0023, user request 2026-11-21).
> v2.140.2: SRD-GUI-019.012–.017 Implemented.
> v2.140.1: SRD-GUI-019.012–.017 approved by user 2026-11-20.
> v2.140.0: SRD-GUI-019.012–.017 added as Draft — Dashboard Exit and Stop / Trail go through the stock's own strategy trade (user answers 2026-11-20).
> v2.139.1: SRD-GUI-045.007–.008 approved by user 2026-11-20; Implemented.
> v2.139.0: SRD-GUI-045.007–.008 added as Draft — shares from available capital, editable, bought exactly (user answers 2026-11-20).
> v2.138.0: SRD-GUI-045.006 added and Implemented — Send without a valid plan warns and sends nothing (user request and choice 2026-11-20).
> v2.137.1: SRD-GUI-045.001–.005 approved by user 2026-11-20; Implemented.
> v2.137.0: SRD-GUI-045.001–.005 added as Draft — chart plan strategy (user answers 2026-11-20).
> v2.136.2: SRD-GUI-044.008–.010 Implemented.
> v2.136.1: SRD-GUI-044.008–.010 approved by user 2026-11-19.
> v2.136.0: SRD-GUI-044.008–.010 added as Draft — tags in status line, drag panel width, several open presets (user request 2026-11-19).
> v2.135.2: SRD-GUI-044.003 note — the run stepper moved to the pane header (left of Search), the type and run-mode tags to the open preset row, and Sort into the ⋯ menu as "Sort by"; pane 380 px; long preset names end in "…" (user request 2026-11-19).
> v2.135.1: SRD-GUI-044.004 note — the selected stock row now uses a filled highlight in place of the accent edge (user request 2026-11-19).
> v2.135.0: SRD-GUI-043.012 added and Implemented — drag bar for the detail tabs height (user request 2026-11-19).
> v2.134.0: SRD-GUI-042.007 added and Implemented — one trading style per preset (user request 2026-11-19).
> v2.133.2: SRD-GUI-044.001–.007 Implemented; SRD-GUI-043.001–.005 replaced by SRD-GUI-044.007 (user approved 2026-11-19).
> v2.133.1: SRD-GUI-044.001–.007 approved by user 2026-11-19.
> v2.133.0: SRD-GUI-044.001–.007 added as Draft — Screener preset tree (FO-GUI-044, user request 2026-11-19).
> v2.131.3: SRD-GUI-043.007–.010 Implemented (Phase 2).
> v2.131.2: SRD-GUI-043.001–.006 Implemented (Phase 1); SRD-GUI-022.001, .003, .008 replaced by SRD-GUI-043.006 (user agreed 2026-11-19).
> v2.131.1: SRD-GUI-043.001–.010 approved by user 2026-11-19.
> v2.131.0: SRD-GUI-043.001–.010 added as Draft — Screener focus layout (FO-GUI-043, user request 2026-11-19).
> v2.130.1: SRD-GUI-042.001–.006 approved by user 2026-11-18 (amber dot warns only; AI fields greyed out when AI Ranking is off).
> v2.130.0: SRD-GUI-042.001–.006 added as Draft — Edit Preset side navigation (FO-GUI-042, user request 2026-11-18).
> v2.129.2: SRD-GUI-022.020–.021 Implemented (RN-SCR-2.13.0-20261118).
> v2.129.1: SRD-GUI-022.020–.021 approved by user 2026-11-18.
> v2.129.0: SRD-GUI-022.020–.021 added as Draft — company data and Bull vs bear ticks and detail (FO-SCR-018, user request 2026-11-18).
> v2.128.1: SRD-GUI-022.018–.019 approved by user 2026-11-18 and Implemented (RN-SCR-2.12.0-20261118).
> v2.128.0: SRD-GUI-022.018–.019 added as Draft — News tone and Web research ticks, news chip, News and Web research sections (FO-SCR-017, user request 2026-11-18).
> v2.127.1: SRD-GUI-022.016–.017 approved by user 2026-11-18 and Implemented (RN-SCR-2.11.0).
> v2.127.0: SRD-GUI-022.016–.017 added as Draft — AI context tick boxes and context chips / red flags in screener results (FO-SCR-016, user request 2026-11-18).
> v2.126.0: SRD-GUI-022.015 added, approved by user 2026-11-18 and Implemented — Model box lists the provider's models (RN-SCR-2.10.0).
> v2.125.1: SRD-GUI-022.014 approved by user 2026-11-18 and Implemented (RN-SCR-2.10.0).
> v2.125.0: SRD-GUI-022.014 added as Draft — AI Ranking box: AI Provider choice, Query on its own row (user request 2026-11-18).
> v2.124.1: SRD-GUI-022.013 approved by user 2026-11-18 and Implemented (RN-GUI-2.2.0).
> v2.124.0: SRD-GUI-022.013 added as Draft — plain names for number-only screener details, no false "0 of 3" count (user request 2026-11-18).
> v2.123.1: SRD-GUI-004.014 approved by user 2026-11-17 and Implemented.
> v2.123.0: SRD-GUI-004.014 added as Draft (ISS-GUI-0021, user report 2026-11-17) — only a scheduled screener run sends the "screener approved" message.
> v2.122.0: SRD-GUI-025.021–.023 added; approved by user 2026-11-17 — Sector Rotation tab in the Market Watch tile.
> v2.121.1: SRD-GUI-018.012 and SRD-GUI-019.011 wording no longer names the AI Desk (reopened and fixed on user's call, 2026-11-17).
> v2.121.0: AI Desk and Market Floor removed (user, 2026-11-17; docs/audit/DESK_REMOVAL_2026-11-17.md): sections FO-GUI-034 to FO-GUI-041 and their SRDs removed.
> v2.120.2: SRD-GUI-041.006–.010 and SRD-GUI-034.085 Implemented 2026-11-16.
> v2.120.1: SRD-GUI-041.006–.010 and SRD-GUI-034.085 approved by user 2026-11-15.
> v2.120.0: AI Desk v3 M7b (user, 2026-11-15): SRD-GUI-041.006–.010 (tool requests, built tools, review, Enable and Disable) and SRD-GUI-034.085 (Tool builder switch) added as Draft.
> v2.117.2: SRD-GUI-034.077–.078 and SRD-GUI-035.018 Implemented 2026-11-13.
> v2.119.2: SRD-GUI-034.081–.084 Implemented 2026-11-15.
> v2.119.1: SRD-GUI-034.081–.084 approved by user 2026-11-15.
> v2.119.0: AI Desk v3 M7a (user, 2026-11-15): SRD-GUI-034.081–.084 (hire proposal card, Approve and Reject, Proposals list, Hire proposals switch) added as Draft.
> v2.118.2: SRD-GUI-041.001–.005 and SRD-GUI-034.079–.080 Implemented 2026-11-15.
> v2.118.1: SRD-GUI-041.001–.005 and SRD-GUI-034.079–.080 approved by user 2026-11-14.
> v2.118.0: AI Desk v3 M6 (user, 2026-11-14): SRD-GUI-041.001–.005 (Tools tab) and SRD-GUI-034.079–.080 (chat table, Task cards switch) added as Draft.
> v2.117.1: SRD-GUI-034.077–.078 and SRD-GUI-035.018 approved by user 2026-11-13.
> v2.117.0: AI Desk v3 M5 (user, 2026-11-13): SRD-GUI-034.077–.078 and SRD-GUI-035.018 added as Draft — Company day switch, day call and handover tiles, day strip.
> v2.116.2: SRD-GUI-034.073–.076 Implemented 2026-11-13.
> v2.116.1: SRD-GUI-034.073–.076 approved by user 2026-11-13.
> v2.116.0: AI Desk v3 M4 (user, 2026-11-13): SRD-GUI-034.073–.076 added as Draft — Chat sessions switch, session list, New discussion, updates.
> v2.115.2: SRD-GUI-034.072 and 037.005–.008 Implemented 2026-11-13.
> v2.115.1: SRD-GUI-034.072 and 037.005–.008 approved by user 2026-11-13.
> v2.115.0: AI Desk v3 M3 (user, 2026-11-13): SRD-GUI-034.072 and 037.005–.008 added as Draft — Memory v2 switch, notes and views, core block, note edits.
> v2.114.1: SRD-GUI-034.071, 035.017 and 036.011 Implemented 2026-11-13.
> v2.114.0: AI Desk v3 M2 (user, 2026-11-13): SRD-GUI-034.071, 035.017 and 036.011 added as Draft — escalation switch, escalation lines in Threads, Deputy picker.
> v2.113.2: SRD-GUI-034.070 and 035.015–.016 Implemented 2026-11-13.
> v2.113.1: SRD-GUI-034.070 and 035.015–.016 approved by user 2026-11-13.
> v2.113.0: AI Desk v3 M1 (user, 2026-11-13): SRD-GUI-034.070 and 035.015–.016 added as Draft — messages switch, message log and Threads view.
> v2.112.2: SRD-GUI-036.009–.010 Implemented 2026-11-12.
> v2.112.1: SRD-GUI-036.009–.010 approved by user 2026-11-12.
> v2.112.0: Team tree (user, 2026-11-12): SRD-GUI-036.009–.010 added as Draft — reporting tree and number codes.
> v2.111.2: SRD-GUI-040.001–.004 Implemented 2026-11-12.
> v2.111.1: SRD-GUI-040.001–.004 approved by user 2026-11-12.
> v2.111.0: Strategy test (user, 2026-11-12): SRD-GUI-040.001–.004 added as Draft — AI Desk strategy cards.
> v2.110.2: SRD-GUI-039.008 Implemented 2026-11-12.
> v2.110.1: SRD-GUI-039.008 approved by user 2026-11-12.
> v2.110.0: SRD-GUI-039.008 added as Draft — Books list on the Research tab (user, 2026-11-12).
> v2.109.2: SRD-GUI-039.006–.007 Implemented 2026-11-12.
> v2.109.1: SRD-GUI-039.006–.007 approved by user 2026-11-12.
> v2.109.0: SRD-GUI-039.006–.007 added as Draft — Add book on the Research tab (user, 2026-11-12).
> v2.108.3: SRD-GUI-034.065 updated — Last run and Next run show day and date, ET only (user approved, 2026-11-12).
> v2.108.2: Step E rows Implemented (5, 2026-11-11).
> v2.108.1: SRD-GUI-039.001–.005 approved by user 2026-11-11.
> v2.108.0: Autonomous desk step E (user, 2026-11-11): SRD-GUI-039.001–.005 added as Draft — research queue.
> v2.107.2: Step D rows Implemented (3, 2026-11-11).
> v2.107.1: SRD-GUI-038.001–.003 approved by user 2026-11-11.
> v2.107.0: Autonomous desk step D (user, 2026-11-11): SRD-GUI-038.001–.003 added as Draft — check-ins and watchers.
> v2.106.2: SRD-GUI-037.001–.004 Implemented 2026-11-11.
> v2.106.1: SRD-GUI-037.001–.004 approved by user 2026-11-11.
> v2.106.0: Autonomous desk step C (user, 2026-11-11): SRD-GUI-037.001–.004 added as Draft — memory v1.
> v2.105.2: Step A rows Implemented 2026-11-11.
> v2.105.1: Step A rows approved by user 2026-11-11.
> v2.105.0: Autonomous desk step A (user, 2026-11-10): SRD-GUI-029.007–.008 (start tasks 60 min before open) and SRD-GUI-034.068–.069 (desk lives with the app, morning-run labels) added as Draft.
> v2.104.2: SRD-GUI-036.001–.008 Implemented 2026-11-10 (Team setup tab, side pane trim, review fixes).
> v2.104.1: SRD-GUI-036.001–.008 approved by user 2026-11-10.
> v2.104.0: SRD-GUI-036.001–.008 added as Draft — AI Desk Team setup.
> v2.103.0: SRD-GUI-035.014 added and Implemented — selected card and team row use a lighter fill and grey border, not the accent (user chose Option A, 2026-11-10).
> v2.102.0: SRD-GUI-035.013 added and Implemented — AI Desk status shown by a left colour bar, no dot (user chose Option 3, 2026-11-10).
> v2.101.0: SRD-GUI-034.067 added and Implemented — AI Desk section tabs; replaces the sidebar menu of SRD-GUI-018.012 (user asked 2026-11-10).
> v2.100.0: SRD-GUI-034.065–.066 added and Implemented — AI Desk console look, design Option A (user chose 2026-11-10).
> v2.99.0: SRD-GUI-035.012 added and Implemented — Team at work clean look (user asked 2026-11-10).
> v2.98.0: SRD-GUI-018.012 added and Implemented — AI Desk sections in the sidebar (user chose the layout 2026-11-10).
> v2.97.2: SRD-GUI-034.042–.044 Implemented (RN-MKT-0.12.0-20261110).
> v2.97.1: SRD-GUI-034.042–.044 approved by user 2026-11-10.
> v2.97.0: SRD-GUI-034.042–.044 added as Draft — ask the desk for new data (MKT P10).
> v2.96.1: SRD-GUI-034.059–.064 and the reopened .034–.036 Implemented (RN-GUI-1.12.0-20261107).
> v2.96.0: SRD-GUI-034.059–.064 added and approved by user 2026-11-07 (AI Desk design, phase 3); SRD-GUI-034.034–.036 set Reopen by user 2026-11-07 for approval cards.
> v2.95.1: SRD-GUI-034.053–.058 Implemented (RN-GUI-1.11.0-20261107).
> v2.95.0: SRD-GUI-034.053–.058 added and approved by user 2026-11-07 — AI feed cards (design phase 2).
> v2.94.1: SRD-GUI-034.045–.052 Implemented (RN-GUI-1.10.0-20261107).
> v2.94.0: SRD-GUI-034.045–.052 added and approved by user 2026-11-07 — Market Floor design match (phase 1).
> v2.92.2: SRD-GUI-034.039–.041 Implemented (RN-MKT-0.11.0-20261106).
> v2.92.1: SRD-GUI-034.039–.041 approved by user 2026-11-06.
> v2.92.0: SRD-GUI-034.039–.041 added as Draft — real lead chat in Command (MKT P9).
> v2.91.2: SRD-GUI-034.037–.038 Implemented (RN-MKT-0.10.0-20261106).
> v2.91.1: SRD-GUI-034.037–.038 approved by user 2026-11-06.
> v2.91.0: SRD-GUI-034.037–.038 added as Draft — AI Desk Results section (MKT P8).
> v2.90.2: SRD-GUI-034.034–.036 Implemented (RN-MKT-0.9.0-20261106).
> v2.90.1: SRD-GUI-034.034–.036 approved by user 2026-11-06.
> v2.90.0: SRD-GUI-034.034–.036 added as Draft — trade pick approvals in Command (MKT P7).
> v2.89.1: SRD-GUI-034.027–.033 approved by user 2026-11-06.
> v2.89.0: SRD-GUI-034.027–.033 added as Draft — real Hiring, approvals, Reports and seat caps (DSK P6).
> v2.88.1: SRD-GUI-034.022–.026 approved by user 2026-11-06.
> v2.88.0: SRD-GUI-034.022–.026 added as Draft — AI Desk Pages section and sealed preview (MKT P5d).
> v2.87.0: SRD-GUI-034.018–.021 added as Draft — real news, news tags and calendar panels (MKT P5c).
> v2.86.0: SRD-GUI-034.015–.017 added as Draft — real AI feed, desk AI settings, real cost (MKT/DSK P5a).
> v2.85.0: SRD-GUI-034.014 added as Draft — Score proof panel (MKT P4).
> v2.84.0: SRD-GUI-034.013 added as Draft — Floor shows the real idea list (MKT P3).
> v2.83.0: SRD-GUI-034.012 added as Draft — Floor shows real sector strength, rotation and RS leaders (MKT P2).
> v2.82.0: SRD-GUI-034.011 added as Draft — Floor shows real regime and breadth (MKT P1).
> v2.81.0: FO-GUI-034 Market Floor and AI Desk frames, SRD-GUI-034.001–.010 added as Draft 2026-11-05.
> v2.80.0: SRD-GUI-006.023 added, asked by user 2026-11-05 in chat — Update now downloads only stocks behind (ISS-GUI-0018).
> v2.79.0: SRD-GUI-006.022 added, approved by user 2026-11-05 (chat) — IBKR gap stock listed as failed (ISS-GUI-0017).
> v2.78.0: FO-GUI-033 AI notes settings, SRD-GUI-033.001–.006 added as Draft 2026-11-05.
> v2.77.0: SRD-GUI-030.012 added and approved by user 2026-11-04 (chat) — Universe row updates per finished stock.
> v2.76.0: SRD-GUI-030.011 added and approved by user 2026-11-04 (chat) — Universe marks a late 3m start (ISS-BKT-0002).
> v2.75.0: SRD-GUI-000.009 added and approved by user 2026-11-03 — frameless confirm and message popups (ISS-GUI-0016).
> v2.74.0: SRD-GUI-022.011 reopened by user 2026-11-03 — Screener chart draws the AI plan from the next candle after the run, with a hit tag.
> v2.73.0: SRD-GUI-006.020–.021 added and approved by user 2026-11-03 — candle update no longer stuck when only some stocks are current; Retry Failed keeps the resume point (ISS-GUI-0014).
> v2.72.0: SRD-GUI-032.001–.008 added and approved by user 2026-11-03 — Strategies grouped and table views; .001 replaces the tab order of SRD-GUI-024.003 and .003 replaces the list of SRD-GUI-024.004.
> v2.71.0: SRD-GUI-031.087 added and approved by user 2026-11-03 — From / To follow the saved data.
> v2.70.0: SRD-GUI-031.086 added and approved by user 2026-11-03 — backtest start values: loss stop 10 %, commission $0.
> v2.69.0: SRD-GUI-013.024 added and approved by user 2026-11-02 — BOSS_ST form.
> v2.68.0: SRD-GUI-031.085 added and approved by user 2026-11-02 — No screener choice.
> v2.67.0: SRD-GUI-013.023 and SRD-GUI-031.084 added and approved by user 2026-11-02 — 30m timeframe.
> v2.66.0: SRD-GUI-031.083 added and approved by user 2026-11-02 — DD-MM-YYYY dates in the Backtest screens and HTML report.
> v2.65.0: SRD-GUI-031.082 added and approved by user 2026-11-02 — Download HTML report from Saved runs.
> v2.64.0: SRD-GUI-013.022 added 2026-10-31 — SWING form: Window replaces Type, LookbackDays removed, Candles 1–500 (ISS-EXE-0014).
> v2.63.0: SRD-GUI-031.079–.081 added and approved by user 2026-10-31 — Report tear sheet (option A of https://claude.ai/artifact/9FtQ5stYsFFDbewpJZUw9C) and a hover line on the chart.
> v2.62.0: SRD-GUI-031.068 added and approved by user 2026-10-31 — Backtest views switch through a pill bar (option B of https://claude.ai/artifact/DUW3e9Mv6kAzhi4zWTLDEG).
> v2.61.0: SRD-GUI-031.067 added and approved by user 2026-10-31 — Breakdown moves to its own Detail Report panel beside the Trade list.
> v2.60.0: SRD-GUI-031.062–.066 added and approved by user 2026-10-31 — breakdown redesign, option A of https://claude.ai/artifact/EwvB839pqWBrsjbQy4TCRY.
> v2.59.1: SRD-GUI-030.007 reopened by user 2026-10-31 — backtest download progress moves from the removed status bar to a sidebar Connections row.
> v2.59.0: SRD-GUI-031.078 added; asked by user 2026-10-30 — stock name suggestions while typing in setup.
> v2.58.0: SRD-GUI-031.077 added; approved by user 2026-10-30 — chart timeframe as 3m / 15m / 1D toggle in the panel title row.
> v2.57.0: SRD-GUI-031.076 added; approved by user 2026-10-30 — trade chart option D (trade path with result badge).
> v2.56.0: SRD-GUI-031.075 added; approved by user 2026-10-30 — Backtest header option A (stepper and field grid) with Hide details.
> v2.55.0: SRD-GUI-031.070–.074 added; approved by user 2026-10-30 — Backtest setup window, option C1.
> v2.54.0: SRD-GUI-031.046–.048 (Phase 4b) and .060–.061 (Phase 5) added; approved by user 2026-10-30.
> v2.53.0: SRD-GUI-031.050–.055 added; approved by user 2026-10-30 — Backtest redesign, Dock Panels (option C).
> v2.52.0: SRD-GUI-031.001–.004, .010–.012 added; approved by user 2026-10-29 — Backtest workspace.
> v2.51.0: SRD-GUI-030.001–.006 added (Draft) — Backtest data section in Settings (Option A).
> v2.50.0: SRD-GUI-019.009 added; requirement stated by user 2026-10-27 — sidebar stays mini while a right panel is open (ISS-GUI-0010).
> v2.49.0: SRD-GUI-000.008 added; approved by user 2026-10-27 — app stays responsive while ticks stream (ISS-GUI-0009).
> v2.48.0: SRD-GUI-000.007 added; approved by user 2026-10-27 — no console window flash at start (ISS-GUI-0008).
> v2.47.0: SRD-GUI-026.013 added; approved by user 2026-10-26 — Charts opens on a default stock (Trades → Screener → Watchlist).
> v2.46.0: SRD-GUI-025.020 added; approved by user 2026-10-26 — Market Watch tile has its own saved list.
> v2.45.0: SRD-GUI-025.019 added; approved by user 2026-10-26 — watchlist persists across restarts (ISS-GUI-0006).
> v2.44.0: SRD-GUI-029.001–.006 added; approved by user 2026-10-25 — Scheduler task table (Option D). Replaces the Windows Task Scheduler window.
> v2.43.0: SRD-GUI-028.001–.005 added; approved by user 2026-10-25 — Candle data panel redesign (Option A). Replaces the layout part of SRD-GUI-027.006 and SRD-GUI-021.004.
> v2.42.0: SRD-GUI-027.001–.013 added; approved by user 2026-10-25 — Settings dialog opened from the sidebar (canvas Option 5 + Open A, user 2026-10-25). On approval supersedes SRD-GUI-018.001 (five screens → four plus a Settings item), SRD-GUI-021.001 (Settings page), SRD-GUI-021.003 (System panel) and SRD-GUI-021.004 (Data panel and strip badge).
> v2.41.0: SRD-GUI-026.001–.012 added — Charts workspace Focus + Inspector (canvas Option 3); Phase 1 (.001–.007) approved by user and implemented 2026-10-24; Phase 2 (.008–.010) approved by user and implemented 2026-10-24; Phase 3 (.011–.012) approved by user and implemented 2026-10-24.
> v2.40.0: SRD-GUI-025.016–.018 added — dashboard KPI and position-table fixes, Phase 5; approved by user and implemented 2026-10-24.
> v2.39.0: SRD-GUI-025.013–.015 added — Performance band and Exposure tab, Phase 4; approved by user 2026-10-24.
> v2.38.0: SRD-GUI-025.008–.012 added — Dashboard tile buttons, Phase 2; approved by user 2026-10-24.
> v2.37.0: SRD-GUI-025.001–.007 added — Dashboard tiled workspace, Phase 1 (canvas Option E); approved by user 2026-10-24.
> v2.36.0: SRD-GUI-024.008 changed — charts toggle moved to the page header, chart header row removed, 4 px card gaps (user, 2026-10-23).
> v2.35.0: SRD-GUI-024.001–.008 added — Execution workspace (canvas Option F2); approved by user 2026-10-23.
> v2.34.0: SRD-GUI-023.004 added — lighter gap colour; requested by user 2026-10-23.
> v2.33.0: SRD-GUI-023.001–.003 added — card layout (gaps and rounded corners between sections); approved by user 2026-10-23.
> v2.32.0: SRD-GUI-022.008–.012 added — screener page header, run stepper, AI transcript drawer, list / detail polish and look (canvas Option A); approved by user 2026-10-23.
> v2.31.0: SRD-GUI-022.001–.007 added — screener result views (List + detail, Signal cards) and preset rail; approved by user 2026-10-23.
> v2.30.0: SRD-GUI-018.008–.011 added — Connections panel in the sidebar (feed toggle moved from the title bar; supersedes the feed toggle part of SRD-GUI-018.005); approved by user 2026-10-23.
> v2.29.0: SRD-GUI-021.004 added — Data panel on the right strip; approved by user 2026-10-23.
> v2.28.0: SRD-GUI-021.003 added — System panel on the right strip; approved by user 2026-10-23.
> v2.27.0: SRD-GUI-021.001–.002 added — Settings section list; approved by user 2026-10-23.
> v2.26.0: SRD-GUI-020.001–.005 added — Charts workspace (GUI redesign Phase 4); approved by user 2026-10-23.
> v2.25.0: SRD-GUI-019.001–.008 added — side panels and Exit drawer (GUI redesign Phase 3); approved by user 2026-10-23.
> v2.24.0: SRD-GUI-018.001–.007 added — sidebar workspace shell (GUI redesign Phase 2); approved by user 2026-10-23. Supersedes the layout parts of SRD-GUI-001.001, SRD-GUI-000.003 and the location of SRD-GUI-000.006.
> v2.23.0: SRD-GUI-017.001–.005 added — Carbon theme and icon system (GUI redesign Phase 1); approved by user 2026-10-23.
> v2.22.0: SRD-GUI-004.013 added — automatic cleanup of stale intraday candles at app start; user request 2026-10-22; Implemented (RN-GUI-1.8.0).
> v2.21.0: SRD-GUI-004.010–.012 added — manual picks in Trade Execution; user request and design approval 2026-10-22; Implemented (RN-GUI-1.8.0).
> v2.20.0: SRD-GUI-004.009 added — Execution feed ignores presets with no assigned users or that no longer exist (ISS-GUI-0004); approved by user in session 2026-10-22 and set to Implemented (RN-GUI-1.7.2).
> v2.19.0: SRD-GUI-006.019 added — weekly candles built from daily candles (ISS-GUI-0003); approved by user in session 2026-10-22 and set to Implemented (RN-GUI-1.7.1).
> v2.18.2: SRD-GUI-013.020 approved by user (2026-09-18) and set to Implemented.
> v2.18.1: SRD-GUI-013.021 approved by user (2026-09-18) and set to Implemented.
> v2.18.0: SRD-GUI-013.021 added (Draft) — a pending signal also locks the Direction field (deep-review finding, 2026-09-18).
> v2.17.0: SRD-GUI-013.020 added (Draft) — Direction text coloured by side in the builder combo and the strategy table column (user request, 2026-09-18).
> v2.16.2: SRD-GUI-013.016–.019 and SRD-GUI-014.016–.018 Approved → Implemented (P4 of FO-EXE-018).
> v2.16.1: SRD-GUI-013.016–.019 and SRD-GUI-014.016–.018 Draft → Approved by user (2026-09-17).
> v2.16.0: SRD-GUI-013.016–.019 and SRD-GUI-014.016–.018 added (Draft) — Short Trade Direction GUI surfaces for FO-EXE-018: Direction selector and edit lock, no-stop warning, strategy table column, Active Trades Side column, direction-aware confirm verbs and margin gate, Short risk-editor ranges.
> v2.15.0: SRD-GUI-013.006 corrected — catalogue is 10 indicators, not 15. The four BOSS/BOS entries were stubs removed in `d6c4f4db`; the row had also always miscounted its own list of 14 as 15. Reopened and re-implemented on user authority (2026-08-27).
> v2.14.0: SRD-GUI-012.008–009 added — live tick worker watchdog and GUI-visible tick failures (FO-GUI-012).
> v2.13.0: SRD-GUI-000.006 added — `_AdminContextBar` capital cell (Max Capital · Margin Available); mirrors SRD-EXE-017.021.
> v2.12.0: SRD-GUI-014.013 marked Reopen — Rex column `-1` display superseded by SRD-EXE-017.011 (FO-EXE-017: show remaining re-entries, never negative, no cross-row leakage).
> v2.11.0: SRD-GUI-002.005 marked Reopen — Trade History columns now show `Order State` and `Filled` per FO-EXE-014; `Entry`, `Exit`, and `P&L` columns removed (P&L lives on the Dashboard KPI cards and inside `trade_cycles`).
> v2.10.0: SRD-GUI-014.014 (AppService event_stream adapter) added for Active Trades panel rollout.
> v2.9.0: SRD-GUI-013.015 (Reset Strategy action) and SRD-GUI-014.013 (Rex column) added for rex_count enforcement.
> v2.8.0: Section 13 added — SRD-GUI-014.001–012 for Active Cycles Panel (FO-GUI-014).
> v2.7.0: Section 12 added — SRD-GUI-013.001–014 for Strategy Builder Dialog (FO-GUI-013).
> v2.6.0: Section 11 added — SRD-GUI-012.001–007 for Live Streaming Price Display (FO-GUI-012).
> v2.5.0: SRD-GUI-004.006–008 added — Filtered Stocks pane, FilteredStockEntry model, AppService cross-tool bridge (FO-GUI-004).
> v2.4.0: Section 10 added — SRD-GUI-011.001–004 for Candle Chart Viewer (FO-GUI-011).
> v2.3.0: SRD-GUI-006.006 updated — Universe tab candle status columns + Sync Candles button.
**Project:** US Swing Trading System

---

## Section 0: Admin Terminal Architecture

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-000.001 | FO-GUI-000 | Must | Single-admin multi-user terminal. `AppService.set_viewing_uid(uid: int \| None)` sets active scope. `None` = all-users aggregate; `int` = specific user. | Admin scope change | `viewing_changed` signal emitted | All panels connect to `viewing_changed` and refresh | Implemented |
| SRD-GUI-000.002 | FO-GUI-000 | Must | `_TitleBar` contains a `QComboBox` labelled "Scope:" populated with "🌐 All Users" and one entry per user (🔴 live / 🔵 paper). Selection calls `AppService.set_viewing_uid()`. | User interaction | Scope changed, all panels refresh | Combo syncs with dashboard scope pills | Implemented |
| SRD-GUI-000.003 | FO-GUI-000 | Must | `_AdminContextBar` is a 28px strip below the accent line. All-Users scope: user count, total equity, combined P&L, open position count. Single-user scope: username, equity, day P&L, open positions, risk %, mode, IBKR client ID. | `viewing_changed`, `positions_updated`, `account_updated` | Rendered context strip | Updates within 1 s of signal | Implemented |
| SRD-GUI-000.004 | FO-GUI-000 | Must | A `🔐 ADMIN` badge (yellow) appears in `_TitleBar` to the left of the "Scope:" label, right of the nav tabs stretch. | App launch | Badge rendered | Non-interactive; always visible | Implemented |
| SRD-GUI-000.005 | FO-GUI-000 | Must | All position mutations carry the `user_id` of the position row, not the viewing scope. | Admin action | Mutation targets correct user | Correct when admin views All-Users scope | Implemented |
| SRD-GUI-000.006 | FO-GUI-000 | Must | In single-user scope `_AdminContextBar` shows a capital cell `Cap $X · Avail $Y` from `AppService.effective_capital()` and `margin_available()`; green when `Y > 0`, red otherwise. Mirrors SRD-EXE-017.021. | `account_updated` | Rendered capital cell | Display-only; hidden in All-Users scope | Approved |
| SRD-GUI-000.007 | FO-GUI-000 | Must | On Windows the app starts without any console window flashing; Python's Windows-version check is answered without running cmd.exe. | app start | no child process | Reported version unchanged; installed by `run_gui.py` and a PyInstaller runtime hook | Implemented |
| SRD-GUI-000.008 | FO-GUI-000 | Must | The app stays responsive while live ticks stream: tick-driven view refreshes go out at most every 250 ms, hidden lists do not rebuild on ticks, and theme colours are not read from disk on each use. | live ticks | batched view signals | Non-tick refreshes (fills, user actions) stay immediate | Implemented |
| SRD-GUI-000.009 | FO-GUI-000 | Should | Every confirm and message popup uses the app's frameless style (title bar, accent bar, Cancel / confirm or one OK button), never the native Windows message box. | title, text | user choice | Replaces 27 `QMessageBox` calls in 7 panels (ISS-GUI-0016) | Implemented |
| SRD-GUI-000.010 | FO-GUI-000 | Must | No part of a screen ever shows for a moment as its own small window while the app starts or a dialog opens. | app start, dialog open | no stray window | Found in sidebar, screener list view and preset dialog (ISS-GUI-0020) | Draft |

---

## Section 1: Requirements for FO-GUI-001 — Main Window & System Status Bar

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-001.001 | FO-GUI-001 | Must | `MainWindow(QMainWindow)` is frameless. Layout (top→bottom): `_TitleBar` (40px) → HLine accent → `_AdminContextBar` (28px) → `QStackedWidget`. Nav: 4 tabs (Dashboard, Screener, Execution, Settings) in `_TitleBar`. | App launch | Main window rendered | `Qt.WindowType.FramelessWindowHint`; `AppService` is the single DI object | Implemented |
| SRD-GUI-001.002 | FO-GUI-001 | Must | `QStatusBar` (left, permanent): Internet status pill `"● Internet: Online/Offline"`, separator, `"P&L: +$X,XXX.XX"` (green/red), separator, `"Positions: N"`. Right permanent: `"⬤ NYSE"` and `"⬤ NASDAQ"` pills coloured by session state (open=green, pre_market=orange, after_hours=yellow, closed=muted). Updates on `account_updated`, `positions_updated`, `viewing_changed`, `internet_status_changed`, `market_status_updated`. | Signal events | Updated status bar | No scope label or connection-state label in status bar | Implemented |
| SRD-GUI-001.003 | FO-GUI-001 | Must | `MainWindow` saves and restores window geometry via `QSettings("USSwing", "MainWindow")`. Default size on first launch: **1180 × 740 px**, centred on primary screen. `windowState` is not saved. | App start/close | Persisted geometry | No separate `restore_geometry()` method; restore is inline in `__init__` | Implemented |
| SRD-GUI-001.004 | FO-GUI-001 | Must | Scope `QComboBox` in `_TitleBar` calls `AppService.set_viewing_uid()` on selection change; all panels react via `viewing_changed`. | User selection | Scope changed | Combo and dashboard scope pills stay in sync | Implemented |

---

## Section 2: Requirements for FO-GUI-002 — Dashboard Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-002.001 | FO-GUI-002 | Must | `DashboardPanel` has a `QTableView` backed by `PositionTableModel`. Columns: Symbol, Qty, Avg Entry, Current, P&L ($), P&L %, Stop, Target, State. In All-Users scope, a prepended "User" column is added via `PositionTableModel.set_show_user(True, labels)`. | `viewing_changed`, `positions_updated` | Rendered table | `set_show_user(False)` in single-user scope | Implemented |
| SRD-GUI-002.002 | FO-GUI-002 | Must | A scope pill strip (32px) sits in the dashboard. Pills: `🌐 All` + one per user (🔴/🔵 by mode). Click calls `AppService.set_viewing_uid()`. Pills auto-sync on `viewing_changed`. | User click / `viewing_changed` | Scope changed; pill highlight updated | Pills use `setAutoExclusive(True)` | Implemented |
| SRD-GUI-002.003 | FO-GUI-002 | Must | Unrealised P&L column uses `BackgroundRole` (green/red tinted bg) and `ForegroundRole` (green/red text). | P&L value | Coloured cell | Implemented in `PositionTableModel._background/_foreground` | Implemented |
| SRD-GUI-002.004 | FO-GUI-002 | Must | KPI cards (P&L, equity, positions, capital) reflect current scope's data. Updates on `account_updated` and `viewing_changed`. | Signal events | Refreshed cards | Same refresh path for all scopes | Implemented |
| SRD-GUI-002.005 | FO-GUI-002 | Must | Trade history `QTableView` backed by `TradeHistoryModel`. Columns: Date & Time, Symbol, Side, Mode, Qty, Filled, Avg Price, Value (Filled × Avg Price), Order State, Strategy; every column edge can be dragged. Optional "User" prefix column in All-Users scope. Sorted descending by entry time. No P&L column — P&L lives on KPI cards / `trade_cycles`. | `viewing_changed` | Filtered history table | Order State cell renders coloured badge per `BuyOrderState` / `SellOrderState` value; Qty and Filled cells turn light red when some shares filled but not the ordered number (user request 2026-11-23) | Reopen |
| SRD-GUI-002.006 | FO-GUI-002 | Must | "Manage Selected" action opens `_ExitPositionDialog` (frameless dialog, 580×540 min). Dialog has 4 tabs: Market Exit, Limit Exit, Scale Out, Stop/Trail. Admin attribution banner shown when acting on another user's position. | User interaction | Exit/update action on position | `user_id` taken from position row, not viewing scope | Implemented |

---

## Section 3: Requirements for FO-GUI-003 — Screener Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-003.001 | FO-GUI-003 | Must | `ScreenerPanel` displays filter chips loaded from `AppService.get_screener_filters()`. Each chip has a `QCheckBox` (enable/disable) with an ON/OFF badge. Enabled chips expand to show `QDoubleSpinBox` parameter fields. | Panel init | Rendered filter chips | Filter state persistence to user settings not yet implemented | Implemented |
| SRD-GUI-003.002 | FO-GUI-003 | Must | Each filter's parameter spinboxes use `QDoubleSpinBox` with range 0–10,000. Spinboxes are disabled when the parent filter chip is unchecked. | User interaction | Updated parameter values | No per-filter custom range validation | Implemented |
| SRD-GUI-003.003 | FO-GUI-003 | Must | "▶ Run Screener" button triggers `_ScreenerWorker(QThread)`. Button disabled and text changes to "Running…" during run; indeterminate `QProgressBar` (4px height) visible. Re-enabled on completion. | Button click | Screener results emitted | Worker runs `AppService.get_screener_results()` with 1.4 s simulated delay | Implemented |
| SRD-GUI-003.004 | FO-GUI-003 | Must | Results `QTableView` columns: Symbol, Name, Sector, Score, RSI, Volume, Trend, Breakout, Pullback. Score column has tinted background (green ≥80, yellow ≥60, red <60). Filter columns show ✔/✘. Sortable (default: Score descending). Single "＋ Add to Watchlist" button in toolbar, enabled when a row is selected. | Screener results | Table populated | No per-row buttons; selection enables the toolbar button | Implemented |
| SRD-GUI-003.005 | FO-GUI-003 | Should | "Add to Watchlist" emits `watchlist_add_requested(symbol)` signal; `MainWindow` forwards this to `DashboardPanel.on_watchlist_add()`. | Button click + selection | Signal emitted; result label updated | Watchlist capacity enforcement not implemented | Implemented |

---

## Section 4: Requirements for FO-GUI-004 — Trade Execution Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-004.001 | FO-GUI-004 | Must | `ExecutionPanel` header has a `🔐 ADMIN` badge and "Execute for:" `QComboBox` populated with "🌐 All / Broadcast" and one entry per user. | Panel init | Rendered header | Combo auto-syncs with `viewing_changed` | Implemented |
| SRD-GUI-004.002 | FO-GUI-004 | Must | `_on_scope_changed()` connects to `AppService.viewing_changed` and updates the Execute-for combo index to match the global scope. | `viewing_changed` | Combo index updated | Prevents scope desync | Implemented |
| SRD-GUI-004.003 | FO-GUI-004 | Must | On "Execute" click, `QMessageBox` shows symbol, qty, entry price, mode, and `"🔐 Admin · Executing for: <user>"` attribution in yellow. Execute proceeds only on Yes. | Execute button click | Confirmation dialog; `AppService.execute_signal()` called on Yes | Row disabled after submission; button text → "✔ Submitted" | Implemented |
| SRD-GUI-004.004 | FO-GUI-004 | Must | One `_SignalRow` widget per pending signal: symbol, strategy, entry/stop/target/R:R labels, recommended-qty `QSpinBox`, "Execute {side}" button. | `AppService.get_pending_signals()` | Rendered signal rows | Rows are static (loaded at init); no dynamic signal arrival yet | Implemented |
| SRD-GUI-004.005 | FO-GUI-004 | Must | When circuit breaker is active: all `_SignalRow` execute buttons disabled, "(Circuit Breaker Active)" banner visible. Deactivated on `on_circuit_breaker(False)`. | `on_circuit_breaker(True/False)` | Banner shown/hidden; buttons enabled/disabled | No exit buttons in this panel; circuit breaker only gates new entries | Implemented |
| SRD-GUI-004.006 | FO-GUI-004 | Must | `_FilteredStocksPane(QWidget)` is the left pane of a `QSplitter` in `ExecutionPanel` (initial sizes [260, 900], neither side collapsible). Layout (top→bottom): header row ("FILTERED STOCKS" muted label + count `QLabel`), date-filter row ("Date" label + `QComboBox` width 120px), `QTableView` backed by `_FilteredStocksModel` (columns: Symbol, Score, Run, Style, Screener; sortable; default sort Score descending; alternating rows; no grid; no row header), empty-state `QLabel` ("No screener results yet. Run a preset in the Screener tab.") shown when the selected date returns zero entries. Min width 180px. | `svc.screener_results_updated` signal | Pane re-renders with filtered entries | `QComboBox.blockSignals(True/False)` guards date combo population to suppress spurious filter calls | Implemented |
| SRD-GUI-004.007 | FO-GUI-004 | Must | `FilteredStockEntry` `@dataclass` in `data/models.py`: fields `symbol: str`, `score: float`, `trading_styles: list[str]`, `assigned_users: list[str]`, `screener_name: str`, `run_type: str` ("manual"\|"scheduled"), `date: str` (YYYY-MM-DD). `_FilteredStocksModel` uses `ForegroundRole` for Score column: green (`C.GREEN`) when score ≥ 0.70, yellow (`C.YELLOW`) when ≥ 0.40, red (`C.RED`) otherwise. Run column displays "Auto" for `run_type == "scheduled"` (teal, `C.TEAL`) and "Manual" otherwise (blue, `C.BLUE`). | Screener run result | Typed model instance; coloured table cells | Dataclass lives in shared `data/models.py`, not in GUI layer | Implemented |
| SRD-GUI-004.008 | FO-GUI-004 | Must | AppService cross-tool bridge for screener→execution data flow. `screener_results_updated = pyqtSignal(list)` (list[FilteredStockEntry]). `get_latest_screener_results() -> list[FilteredStockEntry]`: scans `~/.usswing/screener_results/preset_*/` dirs, loads the most recent date file per preset via `ScreenerResultsStorage`, builds one `FilteredStockEntry` per passing symbol; symbols appearing in multiple presets are deduped keeping the highest score entry. `notify_screener_results_updated()`: calls `get_latest_screener_results()` and emits `screener_results_updated`. `ScreenerPanel` calls `notify_screener_results_updated()` after every successful preset run. `_FilteredStocksPane` connects to `screener_results_updated` on init and calls `get_latest_screener_results()` at startup to populate from persisted results without requiring a fresh run. | Screener run completion or panel init | Updated `list[FilteredStockEntry]` emitted | `ScreenerResultsStorage` and `PresetManager` are lazy-imported inside the method to avoid circular imports | Implemented |
| SRD-GUI-004.009 | FO-GUI-004 | Must | The screener-to-execution feed includes only results from presets that still exist and have at least one assigned user. | Saved screener results | Filtered Stocks table, monitoring ledger and candle fetch exclude other presets' symbols | Matches the scheduler rule (SRD-SCR-004.007); manual runs of unassigned presets stay visible in the Screener tab only (ISS-GUI-0004) | Implemented |
| SRD-GUI-004.010 | FO-GUI-004 | Must | The user can add a universe stock as a manual pick, saved per user until removed; unknown, duplicate or empty symbols and adds before the universe loads are refused with a message. | Typed symbol (`BRK.B` or `BRK B`) | Pick saved in universe form; Execution list refreshed | Store `~/.usswing/manual_picks.json`; `FilteredStockEntry.run_type = "pick"` | Implemented |
| SRD-GUI-004.011 | FO-GUI-004 | Must | The Filtered Stocks pane has a symbol box with "+ Add", lists picks above screener rows in any sort order as "★ SYMBOL" / "Manual pick", and removes a pick from its "✕ Remove" cell. | Add / Enter / ✕ click | Pick added or removed; refusal shown as a tooltip | Picks are exempt from SRD-GUI-004.009 and win over a screener row for the same symbol | Implemented |
| SRD-GUI-004.012 | FO-GUI-004 | Must | Picks reach the engine, candle fetch and live prices through the screener feed; a pick change sends no "screener approved" message and is recorded in the monitoring ledger as "Manual pick". | Pick add / remove | Engine symbol list updated, also when it becomes empty | Removing a pick drops it from the engine list at once, unless it has an open trade or a screener still lists it | Implemented |
| SRD-GUI-004.013 | FO-GUI-004 | Must | At app start, all 1m/3m/15m candles of a stock are deleted when it is not in Filtered Stocks, has no open trade or position, and its newest bar is more than `intraday_retention_days` (5) older than the newest bar in the database. | App start | Stale stocks' intraday rows deleted; one `[Candles]` log line | Idle is measured against the newest stored bar, not today, so a long break deletes nothing; skipped when open trades cannot be read; daily/weekly tables untouched | Implemented |
| SRD-GUI-004.014 | FO-GUI-004 | Must | Only a scheduled screener run sends the "screener approved" message; a manual Run now refreshes the Execution list without it. | Screener run finished | Execution list refreshed; message only for a scheduled run | Run type read from the saved result (`manual` / `scheduled`) | Implemented |

---

## Section 5: Requirements for FO-GUI-005 — Position Monitor Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-005.001 | FO-GUI-005 | Must | `PositionMonitorPanel` has a `QTableView` backed by `PositionTableModel`. Columns: Symbol, Qty, Avg Entry, Current, P&L ($), P&L %, Stop, Target, State. Positions loaded from `AppService.get_positions()`. Refreshes on `positions_updated`. | `positions_updated` | Rendered position table | No "User" column in this panel; single-user view only | Implemented |
| SRD-GUI-005.002 | FO-GUI-005 | Must | Capital indicator (`_CapitalRow`): label shows `"$available of $equity"` where `available = equity − open_position_value`. Colour: green if available > 0, red otherwise. `QProgressBar` shows utilisation % (`open_val / equity × 100`), styled alert (property="alert") when ≥ 90%. | `account_updated` | Colour-coded label + progress bar | Formula uses raw equity and open_position_value from `AccountState` | Implemented |
| SRD-GUI-005.003 | FO-GUI-005 | Must | "CAN ENTER" / "CANNOT ENTER" badge. Logic: `can = available > 0 and util_pct < max_capital_pct`. Badge uses `objectName` `can_enter_yes` / `can_enter_no` for QSS styling. | `AccountState`, active user's `max_allocation_pct` | Yes/No badge | Inline logic; no external `RiskManager` call | Implemented |
| SRD-GUI-005.004 | FO-GUI-005 | Should | State column colour coding via `PositionTableModel`: NEW=grey, PARTIAL_ENTRY=yellow, OPEN=green, PARTIAL_EXIT=orange, CLOSED=muted. Applied via `BackgroundRole` and `ForegroundRole`. | `position.state` | Coloured cell | Theme colours from `C.STATE_*` constants | Implemented |

---

## Section 6: Requirements for FO-GUI-006 — Settings Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-006.001 | FO-GUI-006 | Must | `SettingsPanel` is a `QTabWidget` with 5 tabs in order: Users, Strategies, System, Universe, Database. | Panel init | Rendered sub-tabs | No standalone "Risk & Position" tab; risk settings are in the User dialog. Screeners tab removed (v2 preset config lives in the Screener panel). | Implemented |
| SRD-GUI-006.002 | FO-GUI-006 | Must | Users tab (`_UsersTab`): `QTableWidget` (11 columns: ID, Username, Display Name, IBKR ID, Mode, Risk %, Max Capital %, Max Position, Max Daily Loss, Default Order, Order Confirm). New/Edit opens `_UserDialog` which also edits risk settings. Delete confirms via `QMessageBox`; blocked if `AppService.delete_user()` returns an error string. | Button click | User CRUD via `AppService` | `users_changed` signal triggers table refresh | Implemented |
| SRD-GUI-006.003 | FO-GUI-006 | Must | Strategies tab (`_StrategiesTab`): `QGroupBox` per strategy (BREAKOUT, PULLBACK). Each has an "Enabled" `QCheckBox` and `QDoubleSpinBox` fields per parameter. No save action implemented yet. | Panel init | Rendered strategy config widgets | Parameters not persisted to `AppService` in current implementation | Implemented |
| SRD-GUI-006.004 | FO-GUI-006 | Must | ~~Screeners tab (`_ScreenersTab`)~~ **Removed.** v1 flat `ScreenerFilter` model superseded by v2 JSON preset architecture. All screener config is managed in the Screener panel via `_PresetBuilderDialog`. `ScreenerFilter` dataclass and `_DEFAULT_FILTERS` also deleted. | — | — | Removed in v2 | Verified |
| SRD-GUI-006.005 | FO-GUI-006 | Must | System tab (`_SystemTab`): fields for IBKR host (`QLineEdit`), port (`QSpinBox` 1–65535), log level (`QComboBox`: DEBUG/INFO/WARNING/ERROR), scheduler enabled (`QCheckBox`), market open time (`QLineEdit`), market close time (`QLineEdit`). "💾 Save Settings" persists via `AppService.save_system_config()`. No confirmation dialog. | User interaction | `SystemConfig` saved | No restart required; IBKR client ID is per-user (not here) | Implemented |
| SRD-GUI-006.006 | FO-GUI-006 | Should | Universe tab (`_UniverseTab`): `QWebEngineView` renders an HTML table with embedded JS for sorting and column resize/reorder. Columns: #, Symbol, IBKR, Sector, Mkt Cap, Name, **First Bar**, **Last Bar**, **Status**. `QLineEdit` search bar filters by symbol/name/sector. "🔄 Refresh" button calls `AppService.refresh_sp500_universe()`. "🔄 Sync Candles" button calls `AppService.sync_candle_data()`; disabled while sync is running. Table reloads on `sp500_updated` and `candle_sync_updated` signals. Status column: `● up_to_date` (green), `● stale` (orange), `● missing` (red). Header shows constituent count + candle readiness summary (e.g., "482 / 503 up to date"). | Panel init; refresh/sync buttons | HTML universe table | Read-only; no row selection or edit; Mkt Cap formatted as $T/$B/$M | Draft |
| SRD-GUI-006.007 | FO-GUI-006 | Must | Users table has 12 columns (add "Admin" after "Mode"). Admin column shows "✓" for users where `is_admin=True`, blank otherwise. Column is read-only; admin toggle is only via the Edit dialog. | `users_changed` signal | Table refreshed with Admin column | Admin status read from `UserProfile.is_admin` | Draft |
| SRD-GUI-006.008 | FO-GUI-006 | Must | `_UserDialog` (New / Edit) has an "Administrator" `QCheckBox`. When editing the only admin user, the checkbox is disabled (greyed) to prevent self-demotion. On save, `is_admin` is included in the `UserProfile` passed to `AppService.add_user()` / `AppService.update_user()`. | User dialog open | `is_admin` flag saved | Disabled only when editing the last admin; other users' admin checkboxes are freely togglable | Draft |
| SRD-GUI-006.009 | FO-GUI-006 | Must | Delete User: if `AppService.delete_user()` raises `LastAdminError` (the selected user is the only admin), show `QMessageBox.critical` with message "Cannot delete the only administrator. Assign admin role to another user first." Delete does not proceed. | Delete button click | Error dialog shown; no user deleted | Extends existing blocked-delete logic in SRD-GUI-006.002 | Draft |
| SRD-GUI-006.010 | FO-GUI-006 | Must | System tab adds a "System IBKR Client ID" `QSpinBox` (range 0–99999, default 0) placed adjacent to the IBKR host/port row. Bound to `SystemConfig.ibkr_system_client_id`. Tooltip: "Used for market data — must differ from all user client IDs." Saved on "💾 Save Settings". | User interaction | `SystemConfig.ibkr_system_client_id` saved | No clash validation in the GUI; clash is caught at INF startup (SRD-INF-001.006) | Draft |
| SRD-GUI-006.011 | FO-GUI-006 | Must | `SettingsPanel` has a 6th tab "Database" (`_DatabaseTab`). **Status card** (always visible): colored badge (`EMPTY`=red, `PARTIAL`=orange, `CURRENT`=green), "Data through: YYYY-MM-DD", "N / M symbols · Daily + Weekly", total candle count, last trading day. "↻ Refresh Status" button triggers background `_CandleDbStatusWorker`. Status is computed by querying `~/.usswing/candles.db` (`price_1d`, `price_1w` tables); compared against last NYSE trading day from `market_calendar.py`. **Build section**: (a) `EMPTY` — shows `QDateEdit` start-date picker (default today − 2 years) + "⬇ Build Full Database" button; (b) `PARTIAL` — "🔄 Fill Delta" button (auto-starts from last candle date); (c) `CURRENT` — disabled "✔ Database Current" button. **Progress section** (visible only while worker running): determinate `QProgressBar` 0–100%, status label "Downloading AAPL… (45 / 503)", "✕ Cancel" button. If a prior interrupted download checkpoint exists, the build section shows "▶ Resume Download" instead of the normal build button. AppService signals: `candle_db_status_changed(CandleDbInfo)`, `candle_download_progress(str, int, int)`, `candle_download_finished(int, int)`, `candle_download_failed(str)`, `candle_download_paused(str)`. | Panel init; button clicks | DB status displayed; download initiated; progress shown | DB path `~/.usswing/candles.db`; uses existing `price_1d`/`price_1w` schema; IBKR as download source (requires CONNECTED status — see SRD-GUI-006.012); checkpoint at `~/.usswing/candle_download_checkpoint.json` | Draft |
| SRD-GUI-006.012 | FO-GUI-006 | Must | **IBKR connection gate.** `AppService.start_candle_download()` checks `connection_status is ConnectionStatus.CONNECTED` before starting the worker. If not connected: emits `candle_download_failed("IBKR_NOT_CONNECTED")` and logs `WARNING "[CandleDB] IBKR Gateway not connected — connect the feed first."`. `_DatabaseTab._on_build_clicked()` shows `QMessageBox.warning` (title "IBKR Not Connected", body "Connect the IBKR feed via the title-bar button before downloading candle data.") and returns without starting download. The download worker itself creates a dedicated `ib_insync.IB()` connection using `SystemConfig.ibkr_host`, `ibkr_port`, and `ibkr_system_client_id`; connection failure emits `failed("IBKR_NOT_CONNECTED: <reason>")`. | Build/Resume button click | Guard check; warning dialog if not connected | Does not guard `refresh_candle_db_status()` — status check is always allowed | Draft |
| SRD-GUI-006.013 | FO-GUI-006 | Must | **Download checkpoint & resume.** `_CandleDownloadWorker` writes `~/.usswing/candle_download_checkpoint.json` after each symbol completes. Schema: `{version:1, start_date, end_date, mode, symbols_done:[…], symbols_todo:[…], created_at}`. On clean finish the checkpoint file is deleted. On stop/cancel/error it persists. On next `start_candle_download()` call: if checkpoint exists with matching `mode` and `start_date`, worker enters resume mode — skips `symbols_done` and re-verifies the last 5 completed symbols (queries `MAX(datetime)` per symbol in `price_1d`; if any symbol's last date is more than 5 calendar days before `end_date`, it is moved back to `symbols_todo`). `_DatabaseTab` checks for checkpoint existence on init and on status load: if a checkpoint exists, the build button is replaced with "▶ Resume Download". `AppService.has_candle_checkpoint() → bool` exposes this state. | Download start/stop; app restart | Interrupted download resumes; at-risk symbols re-downloaded | Checkpoint is keyed by mode + start_date; a full-mode checkpoint does not resume a delta-mode call | Draft |
| SRD-GUI-006.014 | FO-GUI-006 | Must | **IBKR disconnect mid-download.** If `ib_insync` raises a connection-loss exception during download, the worker emits `failed("IBKR_DISCONNECTED")` after completing the current symbol's DB write (no partial writes). The checkpoint is preserved. `AppService._on_candle_failed()` routes reason `"IBKR_DISCONNECTED"` to the new `candle_download_paused(str)` signal (reason string passed through). `_DatabaseTab._on_paused()` sets progress label to "⏸ Paused — IBKR disconnected", hides the cancel button, shows "▶ Resume" build button, and calls `_set_downloading(False)` so status can be refreshed. When the user reconnects and clicks "▶ Resume", normal `start_candle_download()` logic applies (checkpoint auto-detected). | IBKR connection drop during download | Progress shows paused state; checkpoint preserved; resume possible after reconnect | Auto-resume on reconnect is not implemented — user must click Resume | Draft |
| SRD-GUI-006.015 | FO-GUI-010 | Should | **Per-symbol failure tracking.** `_CandleDownloadWorker` adds `symbol_failed = pyqtSignal(str, str)` (symbol, reason). The `except Exception` block in `_download_all` captures the exception message and emits `symbol_failed(symbol, str(exc) or "NO_DATA")` instead of silently passing. Empty-bars results (both `bars_1d` and `bars_1w` are empty) also emit `symbol_failed(symbol, "NO_DATA")`. `AppService` adds `candle_symbol_failed = pyqtSignal(str, str)` and `candle_download_failures = pyqtSignal(object)` (emits `list[str]`). `AppService` accumulates failures in `_current_failed: list[str]`, reset to `[]` at the start of each `start_candle_download()` call. `_on_candle_finished` saves `_current_failed` to `~/.usswing/candle_failed_symbols.json` (JSON: `{version:1, symbols:[…], created_at:…}`) when non-empty, then emits `candle_download_failures(_current_failed)`. If `_current_failed` is empty the file is deleted. `AppService` exposes `get_failed_symbols() -> list[str]` (loads from file; returns `[]` if missing) and `has_failed_symbols() -> bool`. `start_candle_download()` gains an optional `symbols: list[str] | None = None` parameter; when provided it bypasses the universe lookup and checkpoint logic and downloads only those symbols. Each per-symbol failure is also logged at WARNING: `[CandleDB] Symbol {symbol} failed — {reason}`. | Download run | `symbol_failed` emitted per failure; failures file written; `candle_download_failures` emitted at end | Empty-bars check: both lists empty → NO_DATA; partial (one empty) is still written | Approved |
| SRD-GUI-006.017 | FO-GUI-006 | Should | **Auto Close.** `SchedulerDialog` adds an "Auto Close" group: a `QCheckBox` ("Close both apps automatically at") plus a `QTimeEdit` enabled only when checked (off by default). When enabled, "Update Tasks" creates one force-close scheduled task per configured app — `USSwing_App_Close` and `USSwing_IBKR_Close` — each running `taskkill /IM <exe> /F` at the shared close time on that app's own days. Disabling removes the close tasks; "Remove All Tasks" deletes them too. State persists under the `"close"` key in `scheduler.json` (`CloseConfig`: `enabled`, `close_time`). | User interaction | Close tasks created/removed; `CloseConfig` saved | Single shared close time for both apps; force kill; default off | Implemented |
| SRD-GUI-006.018 | FO-GUI-006 | Must | "Reset Database" clears the daily and weekly candle tables in place and must not delete the database file, which is held open by the app and shared with the trades, cycles and strategies tables. | Reset Database button confirmed | `price_1d` and `price_1w` emptied; checkpoint and failed-symbols files removed; trading tables and intraday candles retained; status refreshed | Must not raise into the Qt event loop — failures show an error dialog and restore the button; `VACUUM` is best-effort (ISS-GUI-0001) | Implemented |
| SRD-GUI-006.019 | FO-GUI-006 | Must | The candle download builds each stock's weekly candles from its stored daily candles instead of requesting weekly bars from IBKR. | Daily candles saved for a symbol (universe or benchmark) | `price_1w` for that symbol replaced: one row per Mon–Fri week, dated on its last trading day | Open = first, high = max, low = min, close = last, volume = sum; a symbol with no daily bars is reported as NO_DATA (ISS-GUI-0003) | Implemented |
| SRD-GUI-006.020 | FO-GUI-006 | Must | Candle data "Data to", the up-to-date check and the Update now start date use the oldest last daily candle among current index stocks. | `price_1d`, index list, failed list | Oldest last date; Update now on when any stock is behind | Stocks no longer in the index and stocks in the failed list are left out; approved by user 2026-11-03 (ISS-GUI-0014) | Implemented |
| SRD-GUI-006.021 | FO-GUI-006 | Must | Retry Failed re-downloads only the failed stocks and leaves the saved resume point of an unfinished update unchanged. | Retry Failed click | Failed stocks re-downloaded | Fix-mode run never writes or deletes the checkpoint file; approved by user 2026-11-03 (ISS-GUI-0014) | Implemented |
| SRD-GUI-006.022 | FO-GUI-006 | Must | A stock whose IBKR daily bars end before the last trading day is listed as failed after the download. | IBKR daily bars | failed list entry "IBKR has no bar for <day>" | Bars received are still saved; Retry Failed asks again; approved by user 2026-11-05 in chat (ISS-GUI-0017) | Implemented |
| SRD-GUI-006.023 | FO-GUI-006 | Must | Update now downloads only index stocks whose last daily candle is before the last trading day. | `price_1d`, index list | Stocks behind, from the day after the oldest of them | Failed stocks that are behind are asked again; none behind → no download; asked by user 2026-11-05 in chat (ISS-GUI-0018) | Implemented |
| SRD-GUI-006.016 | FO-GUI-010 | Should | **Fix Discrepancies UI.** `_DatabaseTab` adds a "Discrepancies" `QGroupBox` (initially hidden) below the build group. Contents: warning label `"⚠  N symbols have no data:"`, a read-only `QLabel` listing symbols (comma-separated, truncated to 80 chars with "…" if longer), and a `"🔧  Fix Discrepancies"` `QPushButton`. Signal wiring: `svc.candle_symbol_failed` → `_on_symbol_failed(symbol, reason)` increments a live fail counter shown in the progress label suffix `"  (N failed)"`. `svc.candle_download_failures` → `_on_failures_ready(symbols)` shows/hides the discrepancies group and populates it. `_DatabaseTab` calls `_load_persisted_failures()` on init (after status refresh) to show the group immediately if a failures file exists from a prior session. Clicking "Fix Discrepancies" checks IBKR connection (same gate as SRD-GUI-006.012), then calls `svc.start_candle_download(start_date=today, mode="fix", symbols=failed_list)`. On `candle_download_failures([])` (empty list after fix run), the discrepancy group is hidden and the failures file deleted via `svc.clear_failed_symbols()`. | Download finish; app init | Discrepancy group shown/hidden; Fix button triggers targeted re-download | Group hidden during active download; re-shown after completion if failures remain | Approved |
| SRD-GUI-006.024 | FO-GUI-006 | Should | The user's risk settings show a Grow all strategies with P&L tick box next to Max Capital, off by default. | user tick | user setting | Turns growth on for every strategy of that user; Approved by user 2026-11-28 (chat) | Implemented |

---

## Section 7: Requirements for FO-GUI-007 — Log Viewer Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-007.001 | FO-GUI-007 | Should | `LogViewerPanel` displays log entries in a read-only `QTextEdit` (monospace, no line wrap). Entries arrive via `AppService.log_message(level, message)` signal. Buffer: `list[tuple[str, str]]` capped at 10,000 entries (FIFO eviction). | `AppService.log_message` signal | Coloured HTML log entries in `QTextEdit` | Not wired to Python `logging` module; driven by `AppService` signals only | Implemented |
| SRD-GUI-007.002 | FO-GUI-007 | Should | Filter row: level `QComboBox` (ALL/DEBUG/INFO/WARNING/ERROR), keyword `QLineEdit` ("Filter by keyword…"). Filters apply without clearing buffer (`_reapply_filter` re-renders from buffer). Also has: "⏸ Pause / ▶ Resume" toggle button, "🗑 Clear" button, "Auto-scroll" `QCheckBox`. | User interaction | Filtered log view re-rendered | No separate module or symbol filter fields | Implemented |
| SRD-GUI-007.003 | FO-GUI-007 | Should | ERROR and CRITICAL entries: red background in log view. Emits `error_occurred` signal. Status bar flash not implemented. | ERROR/CRITICAL log entry | Red-background HTML entry; `error_occurred` emitted | No wiring from `error_occurred` to MainWindow status bar in current implementation | Implemented |
| SRD-GUI-007.004 | FO-GUI-007 | Should | Log buffer capped at `MAX_LINES = 10_000`. When exceeded, buffer sliced to last 10,000. No disk spill. | Buffer full + new entry | Oldest entries removed | FIFO via `self._buffer = self._buffer[-self.MAX_LINES:]` | Implemented |

---

## Section 8: Requirements for FO-GUI-008 — Feed Connection Management

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-008.001 | FO-GUI-008 | Must | Feed toggle button (140×26px) in `_TitleBar`, placed after Scope combo. Three states: "Connect Feed" (neutral, enabled) when DISCONNECTED; "⟳ Connecting…" (yellow, disabled) when RECONNECTING; "🟢 Connected" (green border, enabled) when CONNECTED. Driven by `AppService.feed_status_changed(str)`. | Button click / `feed_status_changed` | `AppService.connect_feed()` or `disconnect_feed()` called | Disconnect requires confirmation (SRD-GUI-008.002) | Implemented |
| SRD-GUI-008.002 | FO-GUI-008 | Must | Clicking "🟢 Connected" shows `QMessageBox.question` (Yes/No). `disconnect_feed()` called only on Yes. RECONNECTING state ignores click. | Button click | `disconnect_feed()` or no-op | `QMessageBox.StandardButton.Yes` guard | Implemented |
| SRD-GUI-008.003 | FO-GUI-008 | Must | `AppService.connection_status` is a typed `ConnectionStatus` enum property. `feed_status_changed(str)` broadcasts `ConnectionStatus.value` for GUI slots. | AppService state | `ConnectionStatus` enum instance | Enum identity comparison preferred in non-GUI code | Implemented |
| SRD-GUI-008.004 | FO-GUI-008 | Must | Paper mode only. `AppService.execute_signal()` logs `[PAPER]` prefix. `_DEFAULT_PAPER_EQUITY = 100_000.0`. No live execution path. | Signal execution | Paper log entry | No live mode toggle in UI or code | Implemented |

---

## Section 9: Requirements for FO-GUI-009 — Market Watch

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-009.001 | FO-GUI-009 | Must | Market Watch is rendered inline in `_AdminContextBar` (MainWindow, not Dashboard). Shows up to 3 market cells: display name, LTP (`$X,XXX.XX`), daily change % (green/red). Separated from scope items by a `"│"` divider. Default symbols: ^GSPC, ^IXIC, ^DJI. | `AppService.market_watch_updated` | Rendered market cells | Max 3 cells; placeholder "–" when data unavailable or disconnected | Implemented |
| SRD-GUI-009.002 | FO-GUI-009 | Must | `AppService` owns `_watch: list[MarketWatchItem]` and `market_watch_updated` signal. `_refresh_market_watch()` spawns `_MarketWatchWorker(QThread)` to fetch via `yfinance.fast_info`. Timer fires every 15 s while connected; fires immediately on connect. Timer stopped on disconnect. | Feed connect / QTimer | `MarketWatchItem.ltp`, `change_pct` updated | Non-blocking; runs in `QThread` | Implemented |
| SRD-GUI-009.003 | FO-GUI-009 | Should | Edit dialog for Market Watch symbols: `QDialog` with 3 rows of (symbol, display_name) `QLineEdit` fields. Saving calls `AppService.set_market_watch_symbols()`. Empty rows ignored. | Edit button click | Updated watch list + immediate refresh | Not yet implemented in `_AdminContextBar` | Implemented |
| SRD-GUI-009.004 | FO-GUI-009 | Should | Daily change % coloured green (positive) or red (negative) using `C.GREEN` / `C.RED`. LTP as `"$X,XXX.XX"`. All cells reset to "–" when disconnected. | `MarketWatchItem.change_pct` | Coloured `QLabel` | Applied in `_AdminContextBar._refresh_mw()` | Implemented |

---

## Section 10: Requirements for FO-GUI-011 — Candle Chart Viewer

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-011.001 | FO-GUI-011 | Should | `CandleChartPanel(QWidget)` in `chart_panel.py` — "📈 Chart" nav tab (index 3, before Settings). Toolbar (44px fixed height): "Symbol" editable `QComboBox` (width 120px, case-insensitive contains `QCompleter`, max 12 suggestions), "Timeframe" `QComboBox` (`["1d","1w"]`, width 70px), "Bars" `QSpinBox` (range 20–2000, default 500, step 50, width 70px), "Load Chart" `QPushButton`, stretch, status `QLabel`, "↺ Refresh List" `QPushButton`. Below toolbar: `QWebEngineView` (stretch=1) renders a self-contained HTML page. | `AppService`, panel show event | Rendered chart panel | `QWebEngineView` already in deps via `settings_panel.py` Universe tab | Implemented |
| SRD-GUI-011.002 | FO-GUI-011 | Should | **Symbol list population.** `_refresh_symbol_list()` calls `AppService.get_candle_symbols() -> list[str]` (queries `SELECT DISTINCT symbol FROM price_1d ORDER BY symbol` on `~/.usswing/candles.db`; returns `[]` if DB missing). Dropdown is repopulated; previously selected symbol is preserved if still present. `QCompleter` model updated with the new list. Status label shows `"N symbols in DB — select one and click Load Chart"` or `"No candle data in DB yet"`. `showEvent` triggers `_refresh_symbol_list()` every time the tab becomes visible. | Tab show / Refresh List click | Symbol dropdown + completer updated | `blockSignals(True/False)` guards combo repopulation to suppress spurious `currentIndexChanged` | Implemented |
| SRD-GUI-011.003 | FO-GUI-011 | Should | **Chart rendering.** `_load_chart(symbol, timeframe, limit)` calls `AppService.get_candles_for_symbol(symbol, timeframe, limit) -> list[dict]`. Each dict has keys: `time` (Unix timestamp, seconds), `open`, `high`, `low`, `close`, `volume`. `_build_html()` produces a self-contained HTML page inlining the TradingView Lightweight Charts v5 JS bundle from `gui/resources/lightweight-charts.standalone.production.js`; CDN fallback used when bundle is missing. Page contains: (1) a candlestick `CandlestickSeries` (up=#26a69a, down=#ef5350); (2) an 80px `HistogramSeries` volume chart synced to the main time-scale; (3) a crosshair `subscribeCrosshairMove` handler that writes `date O H L C Vol` to the header bar; (4) a `ResizeObserver` that calls `applyOptions({width, height})` on both charts. Placeholder HTML is shown on init; "No data" HTML is shown when `get_candles_for_symbol` returns `[]`. | Load Chart click / Enter key | `QWebEngineView.setHtml()` called with rendered page | `setHtml(html, QUrl("about:blank"))` — no file:// URL needed; JS runs inline | Implemented |
| SRD-GUI-011.004 | FO-GUI-011 | Should | **Auto-reload triggers.** Changing the timeframe `QComboBox` or finishing editing the bars `QSpinBox` calls `_auto_reload_if_loaded()`, which calls `_on_load()` only when `_current_symbol` is non-empty (i.e., a chart was previously loaded). Pressing Enter in the symbol `QLineEdit` calls `_on_load()` directly. | Timeframe change / spinbox edit / Enter key | Chart reloaded for same symbol | No reload on combo change when no chart has been loaded yet | Implemented |

---

## Section 11: Requirements for FO-GUI-012 — Live Streaming Price Display

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-012.001 | FO-GUI-012 | Must | **LiveTickWorker lifecycle in AppService:** `AppService._on_connect_ok()` instantiates `LiveTickWorker(host, port, cfg.ibkr_tick_client_id)`, connects its `tick_price` signal to three private slots (`_on_mktwatch_tick`, `_on_watchlist_tick`, `_on_position_tick`), connects its `subscription_failed` signal to `_on_tick_sub_failed`, stores the instance in `self._tick_worker`, then calls `self._tick_worker.start()`. Immediately after start, calls `_sync_tick_subscriptions()` (SRD-GUI-012.006) to send the initial contract set. `AppService.disconnect_feed()` calls `self._tick_worker.request_stop()` (if not None) and sets `self._tick_worker = None`. | IBKR connect / disconnect | `LiveTickWorker` started on connect, stopped on disconnect | `_tick_worker` must be None-guarded before every call; starting a second worker while one is running is a bug, not a feature | Approved |
| SRD-GUI-012.002 | FO-GUI-012 | Must | **Market Watch — remove yfinance polling, stream via IBKR:** Remove `_MarketWatchWorker`, `self._mw_worker`, and the `_watch_timer` QTimer and its `_refresh_market_watch()` / `_on_watch_data()` slot. Add a module-level constant `_YAHOO_TO_IBKR: dict[str, Contract]` mapping `"^GSPC" → Contract(symbol="SPX", secType="IND", exchange="CBOE", currency="USD")`, `"^IXIC" → Contract(symbol="COMP", secType="IND", exchange="NASDAQ", currency="USD")`, `"^DJI" → Contract(symbol="INDU", secType="IND", exchange="ECBOT", currency="USD")`. Tags passed to `LiveTickWorker` for Market Watch symbols are the Yahoo-notation strings (`"^GSPC"` etc.) so that `_on_mktwatch_tick` can match them against `self._watch` without translation. On IBKR connect, fetch `prev_close` for each configured Market Watch symbol once via `yfinance.Ticker.fast_info` in a one-shot QThread (reuse the existing `_MarketWatchWorker.run()` logic, but called once, not on a timer). Store `prev_close` per tag in `self._watch_prev_close: dict[str, float]`. | `_on_connect_ok` | `_watch_timer` removed; `_YAHOO_TO_IBKR` map defined; prev_close fetched once | Market Watch symbols not in `_YAHOO_TO_IBKR` are not subscribed; their `ltp` field stays `None` and displays `"–"` | Approved |
| SRD-GUI-012.003 | FO-GUI-012 | Must | **`_on_mktwatch_tick(tag: str, price: float) -> None`:** Finds the `MarketWatchItem` in `self._watch` whose `symbol == tag`. Updates `.ltp = price`. Computes `.change_pct = (price - prev_close) / prev_close * 100` using `self._watch_prev_close.get(tag)`, or `None` if prev_close is unknown. Emits `self.market_watch_updated`. Called on the GUI thread via Qt cross-thread signal queuing — no explicit lock needed. | `tick_price(tag, price)` signal | `_watch` item updated; `market_watch_updated` emitted | If `tag` not found in `_watch`: log DEBUG and return; if `prev_close` is None or 0: set `change_pct = None` to display `"–"` | Approved |
| SRD-GUI-012.004 | FO-GUI-012 | Must | **Watchlist price streaming — `_on_watchlist_tick(tag: str, price: float) -> None`:** Finds the watchlist item in `self._watchlist` (list of dicts from the existing `_WatchlistQuoteWorker` schema) whose `"symbol" == tag`. Updates `item["ltp"] = price` and recomputes `item["change"] = price - item["prev_close"]`, `item["change_pct"] = item["change"] / item["prev_close"] * 100` if `item["prev_close"]` is not 0. Emits `self.watchlist_updated`. Static metadata fields (`"day_open"`, `"day_high"`, `"day_low"`, `"year_high"`, `"year_low"`, `"volume"`, `"market_cap"`) are fetched once via the existing `_WatchlistQuoteWorker` run at watchlist-load time (keep the one-shot fetch, remove only the repeating QTimer). | `tick_price(tag, price)` signal | `_watchlist` item ltp/change/change_pct updated; `watchlist_updated` emitted | Only watchlist symbols present in the local S&P 500 universe (`load_sp500()`) are subscribed to `LiveTickWorker`; non-members retain whatever value was set at load time | Approved |
| SRD-GUI-012.005 | FO-GUI-012 | Must | **Position current_price streaming — `_on_position_tick(tag: str, price: float) -> None`:** Iterates `self._positions: list[OpenPosition]` and updates `.current_price = price` for each entry whose `.symbol == tag`. Emits `self.positions_updated`. `_AccountDataWorker` 30-second poll continues unchanged for equity, P&L, and position metadata; only `current_price` is overridden by the tick stream. For symbols not subscribed (non-S&P 500), `_AccountDataWorker` remains the sole price source (no behaviour change). | `tick_price(tag, price)` signal | Matching `OpenPosition.current_price` updated; `positions_updated` emitted | If no open position matches `tag`: no-op (symbol may belong to Market Watch or Watchlist, both handled by other slots) | Approved |
| SRD-GUI-012.006 | FO-GUI-012 | Must | **`_sync_tick_subscriptions() -> None`:** Builds the full contract dict to pass to `LiveTickWorker.set_contracts()`. Content: (1) Market Watch contracts — `{tag: contract for tag, contract in _YAHOO_TO_IBKR.items() if tag in [item.symbol for item in self._watch]}`; (2) Watchlist contracts — `{sym: _make_stk_contract(sym) for sym in self._watchlist_symbols if sym in _sp500_set()}`; (3) Position contracts — `{pos.symbol: _make_stk_contract(pos.symbol) for pos in self._positions if pos.symbol in _sp500_set() and pos.state != "CLOSED"}`. `_make_stk_contract(sym)` returns `Contract(symbol=sym, secType="STK", exchange="SMART", currency="USD")`. `_sp500_set()` returns a cached `frozenset[str]` of S&P 500 symbols from the last `load_sp500()` result (refreshed whenever `sp500_updated` fires). Called on worker start, on watchlist change, and on `positions_updated` when position count changes. | Current state of `_watch`, `_watchlist_symbols`, `_positions` | `LiveTickWorker.set_contracts()` called with merged contract dict | Total subscription count must be checked: if > 95 (near IBKR 100-line limit), log WARNING and trim position contracts first (watchlist and Market Watch take priority) | Approved |
| SRD-GUI-012.007 | FO-GUI-012 | Must | **Disconnect price behaviour:** When `disconnect_feed()` is called, in addition to stopping `_tick_worker`, AppService sets each `MarketWatchItem.ltp = None` and `change_pct = None` in `self._watch`, then emits `market_watch_updated`. This causes the Market Watch strip to display `"–"` cells (existing `_AdminContextBar._refresh_mw()` already handles `None` ltp as `"–"`). Position and watchlist prices are **not** cleared — they retain their last streamed value, consistent with the existing `_AccountDataWorker` behaviour on disconnect. | `disconnect_feed()` call | Market Watch shows `"–"`; position and watchlist LTPs retain last known value | Do not call `yfinance` on disconnect; clearing only happens for Market Watch strip | Approved |
| SRD-GUI-012.008 | FO-GUI-012 | Must | A 30-second watchdog restarts `LiveTickWorker` when its thread has finished while the feed is still connected, so a refused IBKR handshake cannot end tick streaming for the rest of the session. | watchdog timer tick | replacement worker started; one warning logged per outage | Restart fires only on a finished thread; tick silence is reported but never triggers a reconnect; skipped unless connection status is `CONNECTED` | Implemented |
| SRD-GUI-012.009 | FO-GUI-012 | Should | Tick subscription rejections and tick outages are surfaced in the GUI log panel, not only the log file. | `subscription_failed` signal, watchdog | `log_message` WARNING entries | One warning per outage, not per check; no error codes or internal names in user-facing text | Implemented |

---

## Section 12: Requirements for FO-GUI-013 — Strategy Builder Dialog

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-013.001 | FO-GUI-013 | Must | `StrategyBuilderDialog(QDialog)` is a frameless modal with a left-side `QTreeWidget` nav (Strategy Info, Triggers, Scheduler, Execution, Risk) and a right-side `QStackedWidget`. Selecting a nav entry switches pages without resetting in-progress edits. | Add Strategy / Edit click | Dialog rendered | `Qt.WindowType.FramelessWindowHint \| Qt.WindowType.Window` | Approved |
| SRD-GUI-013.002 | FO-GUI-013 | Must | `StrategyConfig` is a `@dataclass` carrying the five-page fields plus a `strategy_signal: dict` runtime block with `default_factory`. Loaded JSON records are filtered to known field names before construction. | page values / JSON dict | `StrategyConfig` instance | Unknown keys dropped silently; missing fields use dataclass defaults | Approved |
| SRD-GUI-013.003 | FO-GUI-013 | Must | `Name` is a required `QLineEdit`; Save is blocked with an inline error when empty. Names are compared case-insensitive for uniqueness against the registry. | user input | validation pass/fail | Whitespace trimmed before uniqueness check | Approved |
| SRD-GUI-013.004 | FO-GUI-013 | Must | `Symbol Scope` `QComboBox` carries `All S&P 500` / `Include Only` / `Exclude These`. Non-`All` selection reveals a stock-picker (search-completer combo + add/remove `QListWidget`); the saved record stores chosen symbols in `symbols_include` or `symbols_exclude`. | scope choice, symbol picks | `symbol_mode`, list field | Picker source = `load_sp500()`; `All` selection leaves both lists empty | Approved |
| SRD-GUI-013.005 | FO-GUI-013 | Must | `Mode` `QComboBox` carries `Disabled` / `Manual` / `Auto`. `Capital Max` `QSpinBox` accepts 5–100 inclusive, step 5, default 25, suffix `%`. | user input | `mode`, `capital_max` | Mode semantics owned by FO-EXE-011; spinbox cannot go below 5 | Approved |
| SRD-GUI-013.006 | FO-GUI-013 | Must | The trigger builder loads a static catalogue of 10 indicators (`Number`, `PNL`, `VWAP`, `Price`, `RSI`, `ADX`, `EMA`, `SUPERTREND`, `SWING`, `MACD`) with parameter specs. Selecting an indicator rebuilds the parameter form from the spec (EditBox → `QLineEdit` with int/float validator; DropDown → `QComboBox`). | indicator selection | rendered parameter form | Old widgets `deleteLater()` before rebuild; catalogue is module-level constant | Approved |
| SRD-GUI-013.007 | FO-GUI-013 | Must | The chain row reveals its next element only after the previous is set: Condition 1 → relational operator (`>`, `<`, `>=`, `<=`, `==`, `!=`) → Condition 2 → logical operator (`AND`, `OR`) → Compile. Each Condition slot is filled via a `_ConditionSelectorDialog` popup. | user interactions | chain state | Chain rebuilt by `_rebuild_chain()` on every state change | Approved |
| SRD-GUI-013.008 | FO-GUI-013 | Must | Pressing Compile appends `({cond1}) {relop} ({cond2})` to a read-only compiled-conditions buffer, joined to prior clauses with the chosen logical operator. Pressing Entry / Exit copies the buffer to `entry_condition` / `exit_condition` and clears the buffer; either with an empty buffer raises an inline error. | Compile / Entry / Exit clicks | `entry_condition` / `exit_condition` | Buffer is a `QTextEdit` set read-only | Approved |
| SRD-GUI-013.009 | FO-GUI-013 | Must | Each indicator expression saved into a Condition slot is a parseable function-call string `INDICATOR(arg1, 'arg2', ...)`, with dropdown values single-quoted and editbox numeric values bare. Empty parameter values block Add with an inline error. | indicator parameters | expression string | Grammar must match the FO-EXE-011 `ConditionEvaluator` | Approved |
| SRD-GUI-013.010 | FO-GUI-013 | Must | `Time Range` uses two `QTimeEdit` widgets (`HH:mm`, defaults 09:30 / 15:30). `Date Range` uses two `QDateEdit` widgets with calendar popup (defaults today / today + 6 months). `Days of Week` uses 5 checkable pill buttons Mon–Fri, all enabled by default. | user input | `start_time`, `end_time`, `start_date`, `end_date`, `days` | `end_time > start_time`; `end_date ≥ start_date` enforced at Save | Approved |
| SRD-GUI-013.011 | FO-GUI-013 | Must | `Auto Trade` is a `QCheckBox` writing to `auto_trade`. `Trade Type` `QComboBox` carries `Intraday` / `Positional` writing to `trade_type`. | user input | `auto_trade`, `trade_type` | No validation beyond enum membership | Approved |
| SRD-GUI-013.012 | FO-GUI-013 | Must | `Target` and `Stop Loss` each have an enable `QCheckBox`, a Type `QComboBox` (`Fixed` / `Trailing`), and a Value `QDoubleSpinBox` (range 0.1–100.0, step 0.5, suffix `%`). Type and Value are disabled until the enable checkbox is ticked. | user input | `target_*`, `stoploss_*` | Enable-checkbox `toggled` signal wired to controls' `setEnabled` | Approved |
| SRD-GUI-013.013 | FO-GUI-013 | Must | `load_strategies()` reads `~/.usswing/strategies.json`, deserializes each record into a `StrategyConfig` (unknown keys dropped), and forces `strategy_signal['Status'] = 'Inactive'` and `Running_Symbols = []` on every record before returning. | registry on disk | `list[StrategyConfig]` | UTF-8 encoded; returns `[]` on missing file or parse error | Approved |
| SRD-GUI-013.014 | FO-GUI-013 | Must | `save_strategies(configs)` writes the full list as pretty-printed JSON to `~/.usswing/strategies.json`. Saving a record whose `name` matches an existing record overwrites it; an unmatched `name` appends. | in-memory list | disk file | Parent dir created via `mkdir(parents=True, exist_ok=True)`; atomic via temp-file + replace | Approved |
| SRD-GUI-013.015 | FO-GUI-013 | Must | A Reset icon next to Edit / Delete / Run on each `_StrategyTablePane` row opens a `QMessageBox` confirmation ("Reset rex counters for {strategy_name}?") and on confirm calls `RexCounterRepository.reset(strategy_id)` which deletes every counter row for that strategy. | Click + confirm | Counter rows deleted | OPEN trade cycles are not touched; the action only clears the future-entry budget | Approved |
| SRD-GUI-013.016 | FO-GUI-013 | Must | A `Direction` `QComboBox` with `Long` / `Short` sits beside `Trade Type` and writes `StrategyConfig.direction` (`LONG` / `SHORT`); a new strategy defaults to `Long` and Edit loads the stored value. | user input | `direction` | Storage owned by SRD-EXE-018.001; standard `C.INPUT_H` height and focus-outline rule | Implemented |
| SRD-GUI-013.017 | FO-GUI-013 | Must | When editing a strategy that has open or opening trades, the `Direction` combo is disabled with tooltip `Close open trades before changing direction`. | Edit click, open-cycle check | disabled combo | Other fields stay editable; new strategies are never locked | Implemented |
| SRD-GUI-013.018 | FO-GUI-013 | Should | When `Direction` is `Short` and Stop Loss is off, the Risk page shows an amber note `Short trades have no loss limit without a stop loss`; Save is still allowed. | direction, stop-loss toggle | inline note | Non-blocking; hides as soon as either condition changes | Implemented |
| SRD-GUI-013.019 | FO-GUI-013 | Should | The Strategy Executor table shows a `Direction` column with `Long` / `Short` for each strategy. | `StrategyConfig` | table cell | Display-only; column placed beside Trade Type | Implemented |
| SRD-GUI-013.020 | FO-GUI-013 | Should | Direction reads green for `Long` and red for `Short` in both the Strategy Builder combo (repainted on every change of selection) and the Strategy Executor `Direction` column. | direction choice / strategy row | coloured text | Display-only; the combo stylesheet carries `outline: none` in the base and `:focus` rules | Implemented |
| SRD-GUI-013.021 | FO-GUI-013 | Must | A signal awaiting the user also locks the Direction field, not only an open trade; the tooltip reads `Close open trades and clear pending signals before changing direction`. | open cycles + pending signals of the strategy | disabled combo | Refines SRD-GUI-013.017; a waiting signal already carries the side that fired it | Implemented |
| SRD-GUI-013.022 | FO-GUI-013 | Must | The SWING form offers Symbol Type, Candles (1–500), Price Swing, Window (Previous / Current) and Timeframe; LookbackDays is removed. | indicator selection | 5-field form | Window defaults to Previous; matches SRD-EXE-011.026 (ISS-EXE-0014) | Implemented |
| SRD-GUI-013.023 | FO-GUI-013 | Must | Every Timeframe dropdown in the strategy builder offers 3m, 15m, 30m, 1d and 1w in that order. | indicator form | timeframe choice | One shared list for all forms | Implemented |
| SRD-GUI-013.024 | FO-GUI-013 | Must | The condition dialog offers BOSS_ST with Symbol Type, Swing Lookback (1–500, was 1–20, reopened 2026-11-22), Min Break ATR (0–5), HTF (30m / 15m), LTF (15m / 3m) and Signal (Fresh / State). | indicator selection | 6-field form | HTF must be above LTF, else an error and no condition; matches SRD-EXE-011.027 | Implemented |
| SRD-GUI-013.025 | FO-GUI-013 | Should | The strategy builder shows a Grow with P&L tick box next to Per-Trade Size, off by default. | user tick | strategy setting | Matches SRD-EXE-017.031; Approved by user 2026-11-28 (chat) | Implemented |

---

## Section 13: Requirements for FO-GUI-014 — Active Cycles Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-014.001 | FO-GUI-014 | Must | `ActiveCyclesPanel(QWidget)` in `gui/active_cycles_panel.py` replaces the right pane of `_ExecutionPanel`; the left "Filtered Stocks" pane (SRD-GUI-004.006) is unchanged. Layout: header label + `QTableView` backed by `_ActiveCyclesModel` + empty-state placeholder `QLabel`. | Panel construction | Rendered pane | Reuses existing `_ExecutionPanel` splitter; the Pending Signals widget tree from prior FO-GUI-004 is removed | Approved |
| SRD-GUI-014.002 | FO-GUI-014 | Must | `_ActiveCyclesModel(QAbstractTableModel)` columns: State, Time, Symbol, Strategy, Qty, Entry $, LTP, Exit $, PnL $, PnL %, Hard Stop, Target, Trail, Actions. Entry $ is blank for a PENDING row (no fill yet) and Exit $ is blank until a cycle closes. State cell renders a coloured badge (`PENDING` amber, `OPENING` blue spinner, `OPEN` green, `CLOSING` orange spinner) via `BackgroundRole` + `ForegroundRole`. | Row data | Painted cells | Row sort default = Time descending; Actions cell delegates to a `_RowActionsDelegate` | Approved |
| SRD-GUI-014.003 | FO-GUI-014 | Must | Panel subscribes to `pending_signal_added` and `pending_signal_removed` from FO-EXE-011 plus `CycleOpened`, `CycleUpdated`, `CycleClosing`, `CycleClosed`, `CycleAborted`, `RiskUpdated` from FO-EXE-012. Each event triggers an incremental `dataChanged` / `insertRow` / `removeRow` — never a full reset. | Event payloads | Updated rows | Events arrive on a worker thread; bridged into GUI via `QMetaObject.invokeMethod` | Approved |
| SRD-GUI-014.004 | FO-GUI-014 | Must | `CycleUpdated` payloads (≥ 500 ms throttle from FO-EXE-012) update LTP, PnL $, PnL %, Trail, and effective-stop cells in place. PnL cells use `BackgroundRole` (tinted) and `ForegroundRole` — green for positive, red for negative. A PENDING row has no cycle yet, so its LTP is driven directly by the per-symbol live tick stream (`AppService.pending_tick` → `on_pending_tick`) until execution; its pending symbol is tick-subscribed so the MARKET entry fills at the live price, not the frozen signal price. | `CycleUpdated`, `pending_tick` | Cells repainted | No row inserts on update; only column-specific `dataChanged` emit | Approved |
| SRD-GUI-014.005 | FO-GUI-014 | Must | `[Execute]` on a PENDING row opens a `QMessageBox` confirmation: `Submit BUY {qty} × {symbol} @ MKT?\nEntry at live market · Stop ${hsl} · Target ${target}`. The entry price is not shown because the MARKET order fills at the live price at confirm time, not the frozen signal price. For a BUY, the panel checks `qty × live price` against `AppService.margin_available()` (global free cash, not the per-strategy Capital Max); if it cannot be covered, the confirm button is disabled and a red warning is shown below it. A SELL is never blocked. On confirm, the panel calls `PendingSignalStore.execute(signal_id, qty_override)` (FO-EXE-011) and flips the row badge to `OPENING` optimistically. | Click + confirm | Order submitted; badge `OPENING` | Optimistic transition ≤ 100 ms; rollback to PENDING on reject event | Approved |
| SRD-GUI-014.006 | FO-GUI-014 | Must | `[✕] Dismiss` on a PENDING row calls `PendingSignalStore.dismiss(signal_id)`, removes the row, and logs INFO `[Execution] User dismissed signal for {symbol}`. | Click | Row removed; pending store updated | No confirmation dialog; dismissal is immediate | Approved |
| SRD-GUI-014.007 | FO-GUI-014 | Must | `[Edit Risk ▼]` on an OPEN row reveals an inline editor under the row with `QDoubleSpinBox` for Hard Stop (`max=current_price`), Target (`min=current_price`), Trailing Offset (`min=0.01`), and a Trailing Mode `QComboBox` (`$` / `%`). Save invokes `TradeCycleCommand.update_risk(cycle_id, …)`; `InvariantViolation` is rendered inline without closing the editor. | Click + Save | Cycle row's risk columns updated | Local spinbox max/min mirrors FO-EXE-012 §11 invariants; server-side check is authoritative | Approved |
| SRD-GUI-014.008 | FO-GUI-014 | Must | `[Close]` on an OPEN row opens a confirmation: `Close position?\nSubmit SELL {qty} × {symbol} @ MKT\nEntry ${entry} · Current ~${ltp} · Est. P&L: {pnl}`. On confirm, the panel calls `ExecutionEngine.exit_position(cycle_id, reason='manual')` and flips the row to `CLOSING` optimistically. | Click + confirm | Exit order submitted; badge `CLOSING` | Rollback to OPEN on exit-reject event | Approved |
| SRD-GUI-014.009 | FO-GUI-014 | Must | On `CycleClosed` or `CycleAborted` the panel removes the matching row within 1 s of event receipt. A 200 ms fade-out animation is permitted. | Terminal event | Row removed | Removal must not race with concurrent `CycleUpdated` for the same `cycle_id` | Approved |
| SRD-GUI-014.010 | FO-GUI-014 | Must | When `rowCount() == 0`, the `QTableView` is hidden and an empty-state `QLabel` ("No active cycles — pending signals and open positions appear here") is shown. | Row count | Placeholder shown | Visibility toggled in `rowCountChanged` handler | Approved |
| SRD-GUI-014.011 | FO-GUI-014 | Must | Panel reacts to `AppService.viewing_changed`: re-queries `TradeCycleQuery.open_cycles()` and `PendingSignalStore.list()` filtered to the new scope. "All Users" scope prepends a User column (mirroring `PositionTableModel.set_show_user`). | `viewing_changed` | Table refreshed | Single-user scope hides User column | Approved |
| SRD-GUI-014.012 | FO-GUI-014 | Must | While `AppService.circuit_breaker_active == True`, the `_RowActionsDelegate` paints `[Execute]` disabled with tooltip `Circuit breaker active — no new entries`; `[Close]` and `[Edit Risk ▼]` on OPEN rows remain enabled. | `circuit_breaker_active` | Action cells repainted | Reacts to `circuit_breaker_changed` signal from FO-EXE-003 | Approved |
| SRD-GUI-014.013 | FO-GUI-014 | Must | `_ActiveCyclesModel` gains a `Rex` column rendering the current `RexCounterRepository.get(strategy_id, symbol)` value for every row (PENDING / OPENING / OPEN / CLOSING); a value of `-1` paints dimmed with tooltip `Rex limit reached — Reset Strategy to re-enable entries`. | Row data | Painted cell | Column queries the repository on row insert and on `StrategyEntered` events; no in-memory cache. **Reopen:** the `-1` display is superseded by SRD-EXE-017.011 (show remaining re-entries, never negative; no cross-row leakage onto pending signals). | Reopen |
| SRD-GUI-014.014 | FO-GUI-014 | Must | `AppService.event_stream` exposes a `_AppEventStream` adapter with single-callback `subscribe(handler)` API that bridges `_lifecycle_bus` (typed `MonitoringEventBus`) and `_event_bus` (Qt `event_published`) into one sink; `ActiveCyclesPanel` subscribes via this adapter rather than directly to either bus. | constructor | adapter instance | Forwards every event from either source to every subscriber; subscriber exceptions logged but do not affect other subscribers; ordering not guaranteed across the two buses | Approved |
| SRD-GUI-014.015 | FO-GUI-014 | Must | The PENDING-row action reflects the signal direction: the `[Execute]` confirm dialog reads `Submit {Buy\|Sell} {qty} × {symbol} @ MKT?` — `Sell` for `Action.EXIT`, `Buy` for `Action.ENTRY` — and the `▶` Execute button paints `C.RED` for an exit and `C.GREEN` for an entry (`C.MUTED` while the circuit breaker is active). `qty` is the signal's `qty_recommended` (now the real position size for exits — SRD-EXE-011.021). | pending row render / execute click | direction-correct dialog verb + button colour | Refines SRD-GUI-014.005 (was hardcoded `BUY`); colour read from `row.signal.action` in `_RowActionsDelegate` | Implemented |
| SRD-GUI-014.016 | FO-GUI-014 | Must | `_ActiveCyclesModel` adds a `Side` column showing `Long` (green) or `Short` (red) for every row, read from the pending signal or the cycle snapshot. | row data | painted cell | Legacy rows without direction show `Long` | Implemented |
| SRD-GUI-014.017 | FO-GUI-014 | Must | Execute and Close confirmations take their verb from direction and action — Long entry `Buy`, Long exit `Sell`, Short entry `Sell short`, Short exit `Buy to cover` — and the Margin Available check applies to every entry and never to an exit. | row direction, action | dialog text, affordability gate | Refines SRD-GUI-014.005, .008 and .015 (which assume BUY = entry) | Implemented |
| SRD-GUI-014.018 | FO-GUI-014 | Must | For a Short cycle the inline risk editor limits Hard Stop to `≥ current price` and Target to `≤ current price`. | cycle snapshot | spinbox ranges | Mirrors SRD-EXE-018.011; Long ranges unchanged (SRD-GUI-014.007) | Implemented |

---

## Section 14: Requirements for FO-GUI-015 — Indicator Rule Library Dialog

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-015.001 | FO-GUI-015 | Must | `IndicatorRulesDialog` in `gui/indicator_rules_dialog.py` shows a library pane left and a rule table right, titled "Indicator Filters". | config dict | dialog | Subclasses the shared frameless dialog base | Implemented |
| SRD-GUI-015.002 | FO-GUI-015 | Must | The frameless dialog base moves unchanged from `screener_panel.py` to `gui/frameless_dialog.py` as `FramelessDialog`. | — | shared base class | Pure move; existing subclasses keep their behaviour | Implemented |
| SRD-GUI-015.003 | FO-GUI-015 | Must | The library tree lists catalogue entries under collapsible category rows showing "used / total"; empty categories are hidden. | `CATALOGUE`, rules | tree model | Built only from the core catalogue | Implemented |
| SRD-GUI-015.004 | FO-GUI-015 | Must | A search box filters the tree case-insensitively by indicator name, keeping matching items' categories visible. | search text | filtered tree | Recursive proxy filtering | Implemented |
| SRD-GUI-015.005 | FO-GUI-015 | Must | Indicators used by at least one rule show an "in use" tag that updates on add and remove. | rule list | tree item text | — | Implemented |
| SRD-GUI-015.006 | FO-GUI-015 | Must | Unavailable indicators are greyed out, show their reason as tooltip and cannot be added. | catalogue availability | disabled item | Double-click and drag do nothing | Implemented |
| SRD-GUI-015.007 | FO-GUI-015 | Must | Double-clicking or dragging an available indicator into the table appends a rule with catalogue defaults. | tree item | new table row | Same indicator may be added more than once | Implemented |
| SRD-GUI-015.008 | FO-GUI-015 | Must | The rule table shows columns On, Indicator, Condition, Value, To, Settings and remove. | rule list | table model | Table model holds no screening logic | Implemented |
| SRD-GUI-015.009 | FO-GUI-015 | Must | The Condition editor lists only the indicator's allowed conditions; To is editable only for "between". | rule row | edited condition | — | Implemented |
| SRD-GUI-015.010 | FO-GUI-015 | Must | Value and To editors are numeric spinboxes limited to the indicator's value range. | rule row | edited value | Uses `C.INPUT_H` | Implemented |
| SRD-GUI-015.011 | FO-GUI-015 | Should | Clicking the Settings cell opens a small editor for the indicator's params using `ParamSpec` ranges. | rule params | updated params | Frameless; Settings cell shows a short params summary | Implemented |
| SRD-GUI-015.012 | FO-GUI-015 | Must | The On toggle disables a rule and dims its row; the remove button deletes the row. | click | updated rule list | Tree counts and tags refresh | Implemented |
| SRD-GUI-015.013 | FO-GUI-015 | Must | The dialog loads legacy and rule-list configs via `rules_from_config()` and returns `rules_to_config()` output on OK. | config dict | rule-list config | Cancel returns nothing changed | Implemented |
| SRD-GUI-015.014 | FO-GUI-015 | Must | Both Screener Builder call sites (group and weighted rows) open the new dialog, and the Details column uses `config_summary()`. | user action | stored config, summary | Old dialog, defaults and summary helper are deleted | Implemented |
| SRD-GUI-015.015 | FO-GUI-015 | Must | Controls use `C.BTN_H` / `C.INPUT_H`, inline styles include `outline: none`, and logs use the `[Screener]` prefix. | — | — | No `setFixedHeight` | Implemented |

---

## Section 15: Requirements for FO-GUI-016 — Price Action Pattern Library Dialog

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-016.001 | FO-GUI-016 | Must | `PriceActionRulesDialog` in `gui/price_action_rules_dialog.py` shows a pattern library left and a rule table right, titled "Price Action Patterns". | config dict | dialog | Subclasses `FramelessDialog` | Implemented |
| SRD-GUI-016.002 | FO-GUI-016 | Must | The library tree model accepts any catalogue and category enum, so the pattern catalogue reuses the indicator library tree, search, "in use" tags and counts. | `PATTERNS`, rules | tree model | Indicator dialog behaviour unchanged | Implemented |
| SRD-GUI-016.003 | FO-GUI-016 | Must | Double-clicking or dragging a pattern into the table appends a rule with catalogue defaults. | tree item | new table row | Same pattern may be added more than once | Implemented |
| SRD-GUI-016.004 | FO-GUI-016 | Must | The rule table shows columns On, Pattern, Settings and remove. | rule list | table model | Table model holds no screening logic | Implemented |
| SRD-GUI-016.005 | FO-GUI-016 | Must | The toggle, settings and remove delegates work with both the indicator and the pattern table models. | click | updated rule list | Indicator dialog behaviour unchanged | Implemented |
| SRD-GUI-016.006 | FO-GUI-016 | Should | Clicking the Settings cell opens the shared params popup under the cell; patterns with no params show "—" and open nothing. | rule params | updated params | Same popup as SRD-GUI-015.011 | Implemented |
| SRD-GUI-016.007 | FO-GUI-016 | Must | The header shows the rule count, the enabled count and "Pass when ≥ [N] % match" with a 0–100 % spinbox in steps of 5. | threshold | edited threshold | Uses `C.INPUT_H` | Implemented |
| SRD-GUI-016.008 | FO-GUI-016 | Must | The On toggle disables a rule and dims its row; the remove button deletes the row. | click | updated rule list | Tree counts and tags refresh | Implemented |
| SRD-GUI-016.009 | FO-GUI-016 | Must | The dialog loads legacy and rule-list configs via `pattern_rules_from_config()` and returns `pattern_rules_to_config()` output on OK. | config dict | rule-list config | An unreadable config is kept unless the user edits it; Cancel changes nothing | Implemented |
| SRD-GUI-016.010 | FO-GUI-016 | Must | All Screener Builder call sites open the new dialog, and the Details column also shows `pattern_config_summary()` for price action. | user action | stored config, summary | Old dialog, labels and defaults are deleted | Implemented |
| SRD-GUI-016.011 | FO-GUI-016 | Must | Controls use `C.BTN_H` / `C.INPUT_H`, inline styles include `outline: none`, and logs use the `[Screener]` prefix. | — | — | No `setFixedHeight` | Implemented |

## FO-GUI-017 — Carbon Theme and Icon System

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-017.001 | FO-GUI-017 | Must | `theme.py` registers a "carbon" theme with its own tokens and runtime colours, used as the default when no saved theme exists; Settings offers it. | saved theme id | applied QSS, palette | Mocha and VS Code themes unchanged | Implemented |
| SRD-GUI-017.002 | FO-GUI-017 | Should | IBM Plex Sans and IBM Plex Mono font files are bundled and registered at app start for the Carbon theme. | font files | registered families | Falls back to Segoe UI if loading fails | Implemented |
| SRD-GUI-017.003 | FO-GUI-017 | Must | `icons.py` returns a cached `QIcon` for a bundled SVG coloured by role (neutral, add, go, danger, info) from the active theme. | icon name, role | `QIcon` | Unknown name returns an empty icon; cache clears on theme change | Implemented |
| SRD-GUI-017.004 | FO-GUI-017 | Must | Emoji on buttons, tabs and title bar navigation are replaced by an icon plus label; icon-only buttons get a tooltip and accessible name. | — | — | Log text, status dots and window controls unchanged | Implemented |
| SRD-GUI-017.005 | FO-GUI-017 | Must | Risky buttons carry the property `role="danger"`, styled in every theme with red text, red border and a red icon. | — | — | Uses `C.BTN_H`; no `setFixedHeight`; `outline: none` | Implemented |
| SRD-GUI-017.006 | FO-GUI-017 | Should | Strategy Stop and Trip breaker buttons carry `role="stop"`: red text and icon with the theme border and a red hover tint; Start icons are neutral. | — | — | Approved by user 2026-11-27 (chat); other risky buttons keep `role="danger"` | Implemented |

## FO-GUI-018 — Sidebar Workspace Shell

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-018.001 | FO-GUI-018 | Must | A left `Sidebar` lists the five screens as checkable icon + label buttons and emits `page_requested(int)`; it replaces the title bar tabs. | click | current screen | Same screens and order as before | Implemented |
| SRD-GUI-018.002 | FO-GUI-018 | Must | A collapse button switches the sidebar between 200 px and 56 px; the choice is saved in `QSettings`; Execution and Chart shrink it and leaving restores it. | click, screen | sidebar width | Auto-shrink never overrides a user choice | Implemented |
| SRD-GUI-018.003 | FO-GUI-018 | Should | In mini mode, hovering the sidebar shows it at full width on top of the screen without moving the screen. | hover | overlay sidebar | Closes on mouse leave | Implemented |
| SRD-GUI-018.004 | FO-GUI-018 | Must | The sidebar footer shows scope (All Users or user), mode, IBKR ID, risk per trade and `Cap · Avail` from `AppService`; the account strip is removed. | `viewing_changed`, `account_updated` | footer text | Same values as SRD-GUI-000.006 | Implemented |
| SRD-GUI-018.005 | FO-GUI-018 | Must | The title bar shows logo, brand, version, the market watch index prices, the feed toggle and window controls. | — | — | Drag, double-click maximise unchanged | Implemented |
| SRD-GUI-018.006 | FO-GUI-018 | Must | `RevealController` animates a registered widget between closed and open sizes in 200 ms and emits `revealed(name, bool)` when done. | `reveal_requested(name, bool)` | `revealed(name, bool)` | One animation per widget; repeat requests restart it | Implemented |
| SRD-GUI-018.007 | FO-GUI-018 | Should | Changing screen slides the new screen in from the right over 180 ms. | `page_requested` | slide | No opacity effects (web views) | Implemented |
| SRD-GUI-018.008 | FO-GUI-018 | Must | A Connections panel above the footer shows Internet, IBKR Feed (with `host:port`) and Market rows with status dots, and a power button that connects or, after a confirm, disconnects; the title bar feed toggle is removed. | `feed_status_changed`, `internet_status_changed`, `market_status_updated`, click | panel text, `connect_feed()` / `disconnect_feed()` | Connect logic unchanged; button disabled while a probe runs | Implemented |
| SRD-GUI-018.009 | FO-GUI-018 | Should | While auto-connect retries, the Feed row shows the attempt number and a countdown to the next try; the power button tries at once. | `set_feed_retry()`, `clear_feed_retry()` | Feed row text | Retry loop timing unchanged | Implemented |
| SRD-GUI-018.010 | FO-GUI-018 | Should | The Market row shows the session and the time until the close or the next regular open, skipping weekends and NYSE holidays. | clock (ET) | Market row text | Same session rules as `get_exchange_status` | Implemented |
| SRD-GUI-018.011 | FO-GUI-018 | Must | In mini mode the panel is a plug button with a worst-status dot and a tooltip of all rows; a click acts like the power button. | `set_mini()` | plug button, badge | Badge: offline > retrying > not connected > live | Implemented |
| SRD-GUI-018.012 | FO-GUI-018 | Should | A screen can put its own section menu under its sidebar item. | `add_sub_nav()`, checked item, labels shown | menu shown or hidden | Shown only while that screen is on and labels show (full or hover peek); no group headings | Implemented |

## FO-GUI-019 — Side Panels and Exit Drawer

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-019.001 | FO-GUI-019 | Must | A right `IconStrip` has checkable Details, Watchlist and Log buttons that toggle their panels; Log shows a count of new warnings and errors while hidden. | click, `log_message` | panel request | Icon-only buttons have tooltips | Implemented |
| SRD-GUI-019.002 | FO-GUI-019 | Must | A 280 px right panel shows Position Details or Watchlist and a 180 px bottom panel shows Live Log, both opened and closed through `RevealController`. | panel request | panel shown or hidden | Right panel shrinks the sidebar while open; Chart and Settings close panels | Implemented |
| SRD-GUI-019.003 | FO-GUI-019 | Must | Position Details shows the selected position's symbol, state, price, change, quantity, average entry, P&L, stop and target, with Exit, Stop / Trail and Open in Chart buttons. | Dashboard row click, `positions_updated` | details | Empty hint when nothing is selected | Implemented |
| SRD-GUI-019.004 | FO-GUI-019 | Must | The Watchlist moves from a Dashboard tab to the right panel; the Screener add-to-watchlist path is unchanged. | — | — | Same widget and data | Implemented |
| SRD-GUI-019.005 | FO-GUI-019 | Must | The Live Log moves from the Dashboard to the bottom panel using `LogViewerPanel`, with the same level, search, pause and clear controls. | `log_message` | log lines | Dashboard log section removed | Implemented |
| SRD-GUI-019.006 | FO-GUI-019 | Must | A non-modal Exit drawer on the Dashboard replaces the Exit Position dialog: same four tabs and fields, then Review, then a Confirm button naming the action. | row double-click, Details buttons | same actions as before | Live-mode block unchanged; Cancel or Esc changes nothing | Implemented |
| SRD-GUI-019.007 | FO-GUI-019 | Must | Square Off All opens the drawer in list mode with every open position and the total, then Review and Confirm. | click | close requests | Replaces the warning message box | Implemented |
| SRD-GUI-019.008 | FO-GUI-019 | Should | Open in Chart switches to the Chart screen and loads the selected symbol. | click | chart | Uses the chart's own load path | Implemented |
| SRD-GUI-019.009 | FO-GUI-019 | Must | On every screen, a right panel button click shrinks the sidebar to mini before the panel slides in, and the sidebar stays mini while the panel is open. | right panel click | sidebar mini | Window must not grow past the screen; Expand waits until the panel closes | Implemented |
| SRD-GUI-019.010 | FO-GUI-019 | Must | No screen's content can make the main window wider than the screen; a screen that needs more room scrolls inside its own area. | any screen, right panel open or closed | window, ✕, right panel and icon strip stay on screen | Found with live data at 1962 px on a 1920 px screen (ISS-GUI-0015) | Implemented |
| SRD-GUI-019.011 | FO-GUI-019 | Must | Every screen gets exactly the window height, so its top section never scrolls away; tables and panels scroll inside the screen. | any screen, window shorter than the screen's content | no up-down scroll bar on the window; header stays on top | Found on Backtest (ISS-GUI-0019) | Draft |
| SRD-GUI-019.012 | FO-GUI-019 | Must | A Dashboard position is a tool trade when its user and stock match an open Active Trades trade; otherwise it is a manual position. | selected position, open trades | tool trade(s) or manual | Only trades in the Open state count | Implemented |
| SRD-GUI-019.013 | FO-GUI-019 | Must | Exit on a tool trade shows one confirm naming the shares, stock, strategy and rough value, then sends a full exit through that trade. | Exit, row double-click, Details Exit | real exit order | Same path as the Active Trades close button; no partial exit; changes SRD-GUI-019.006 for tool trades | Implemented |
| SRD-GUI-019.014 | FO-GUI-019 | Must | Stop / Trail on a tool trade opens a popup with the Active Trades stop, target and trail editor; Save updates that trade. | Stop / Trail | trade stop, target, trail | A rejected value shows its error and the popup stays open | Implemented |
| SRD-GUI-019.015 | FO-GUI-019 | Must | When one stock has more than one open tool trade for the user, the user picks the trade before Exit or Stop / Trail. | two or more tool trades | chosen trade | Cancel sends nothing | Implemented |
| SRD-GUI-019.016 | FO-GUI-019 | Must | Square Off All exits every tool trade after one confirm; in live mode, manual positions are left and counted in a message. | Square Off All | real exit orders, message | Paper manual positions keep the old drawer; changes SRD-GUI-019.007 | Implemented |
| SRD-GUI-019.017 | FO-GUI-019 | Must | Exit or Stop / Trail on a manual position in live mode shows a message to close it in TWS. | manual position, live mode | message, no order | Direct IBKR orders wait for a design review | Implemented |

## FO-GUI-020 — Charts Workspace

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-020.001 | FO-GUI-020 | Must | The Charts screen is a `ChartWorkspace` with a `QMdiArea`; each sub-window holds one `CandleChartPanel` and shows its symbol in the title. | New Chart, open request | chart windows | At most six windows; New Chart disabled at six | Implemented |
| SRD-GUI-020.002 | FO-GUI-020 | Must | Tile, Cascade and Tabs buttons call `tileSubWindows()`, `cascadeSubWindows()` and tabbed view mode; Tabs mode has closable tabs. | click | arranged windows | One mode checked at a time | Implemented |
| SRD-GUI-020.003 | FO-GUI-020 | Must | `open_symbol(symbol, timeframe)` focuses a window already showing the symbol, else opens a new one, else loads into the active window when six are open. | symbol, timeframe | loaded chart | Uses the chart's own load path | Implemented |
| SRD-GUI-020.004 | FO-GUI-020 | Must | Open in Chart and the Screener chart button switch to Charts and call `open_symbol`; the separate Quick Chart Viewer window is removed. | click | Charts screen | Screener passes its preset timeframe | Implemented |
| SRD-GUI-020.005 | FO-GUI-020 | Should | A theme change refreshes every open chart. | `theme_changed` | re-rendered charts | — | Implemented |

## FO-GUI-021 — Settings Section List

| ID | Parent | Priority | Description | Input | Output | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-021.001 | FO-GUI-021 | Must | `SettingsPanel` shows a 180 px section list and a `QStackedWidget` of section cards; the old System tab is split into Connection, Scheduler and Telegram. | section click | one section shown | One section checked at a time; handlers unchanged | Implemented |
| SRD-GUI-021.002 | FO-GUI-021 | Must | Save Risk Settings writes risk values to the active user through `update_user`. | click Save | saved risk config | Other user fields unchanged | Implemented |
| SRD-GUI-021.003 | FO-GUI-021 | Must | Theme, Updates and Diagnostics form a System panel in the right panel stack, toggled by a System icon on the strip. | strip click | System panel shown | Shares the right panel with Details and Watchlist | Implemented |
| SRD-GUI-021.004 | FO-GUI-021 | Must | The candle database is a Data panel in the right panel stack showing percent, stock count, current stock, failed stocks and a Complete or Partial result; the strip's Data icon shows a percent, tick or ! badge. | download signals | panel state, strip badge | Build, delta, resume, retry and reset logic unchanged | Implemented |

## FO-GUI-022 — Screener Result Views

| ID | Parent | Priority | Description | Input | Output | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-022.001 | FO-GUI-022 | Must | A List / Cards switch in the screener toolbar swaps the result views; the choice is saved in `QSettings` and List is the default. | click | current view | Unknown saved value → List | Replaced by SRD-GUI-043.006 (user, 2026-11-19) |
| SRD-GUI-022.002 | FO-GUI-022 | Must | The List view shows a ranked list (rank, symbol, score bar, rule dots) and a detail panel with tier, score, Open chart, Watchlist, a compact chart, Entry / Stop / Target / R:R tiles, rule checklist and AI reasoning. | rows, selection | detail panel, `chart_requested`, `watchlist_requested` | Chart created once, on first selection | Implemented |
| SRD-GUI-022.003 | FO-GUI-022 | Must | The Cards view shows one card per stock with rank, symbol, tier, score bar, rule chips, three lines of reasoning, plan row and Chart / Watchlist buttons. | rows | cards, `chart_requested`, `watchlist_requested` | Column count follows the view width | Replaced by SRD-GUI-043.006 (user, 2026-11-19) |
| SRD-GUI-022.004 | FO-GUI-022 | Must | The preset's rule summary shows once as chips above the results; tiers are Strong ≥ 0.70, Watch ≥ 0.40, else Weak. | preset config | rule chips, tier | Same thresholds as the old score colours | Implemented |
| SRD-GUI-022.005 | FO-GUI-022 | Should | A Sort box orders both views by AI score, reward : risk or rules passed; R:R = (target − entry) / (entry − stop) when stop < entry < target, else "—". | sort choice | row order | Rows without R:R sort last | Implemented |
| SRD-GUI-022.006 | FO-GUI-022 | Must | Chart, Watchlist, CSV, date navigation and AI transcript keep working with the new views; CSV adds Entry, Stop, Target and R:R columns; the old table is removed. | — | — | `chart_requested` and `watchlist_add_requested` unchanged | Implemented |
| SRD-GUI-022.007 | FO-GUI-022 | Should | The preset rail has a search box, All / Swing / Day / Position chips in place of the style combo, and per preset a type tag (Weighted / Composite) and a last-run line from saved results. | search text, chip, storage | filtered list | Same preset sections and context menu | Implemented |
| SRD-GUI-022.008 | FO-GUI-022 | Must | A page header over the results shows the preset name, a Weighted / Composite tag, an Auto / Manual run tag and a run line (matches, ranking, run date and time); Run now is the only filled accent button and the toolbar Watchlist button is removed. | preset, result | header | Detail and cards keep their Watchlist buttons | Replaced by SRD-GUI-043.006 (user, 2026-11-19) |
| SRD-GUI-022.009 | FO-GUI-022 | Must | A run stepper joins older / newer arrows and the run date ("Oct 22, 2026", Latest tag on the newest run); clicking the date lists all saved runs. | saved run dates | loaded run | Arrows disabled at either end | Implemented |
| SRD-GUI-022.010 | FO-GUI-022 | Must | A header pill "AI transcript · N steps · $cost" opens the run transcript in a drawer over the right side of the results; the bottom transcript panel is removed. | transcript | drawer | Pill shown only for AI-ranked presets with a transcript | Implemented |
| SRD-GUI-022.011 | FO-GUI-022 | Should | List rows show rank, symbol, company name, score bar and rules passed ("2/4"); the detail shows a company line, Open in Charts, Add to watchlist, a chart without its input bar, one plan box with a risk / reward bar and a ✓ / ✕ rule list; on a daily chart the AI plan is drawn from the first candle after the run's last completed session, and the plan box shows Not entered, Open, Target hit or Stop hit with the date. | rows, run time, bars | list, detail | Supersedes the rule dots of SRD-GUI-022.002; Target and Stop in one candle count as Stop | Implemented |
| SRD-GUI-022.012 | FO-GUI-022 | Should | Numbers use the UI font, the accent colour is kept for Run now and selection, rule chips are pills, the style chips are one segmented control, New preset is a + button in the rail header and preset rows drop the type tag. | — | — | Supersedes the per-row type tag of SRD-GUI-022.007 | Implemented |
| SRD-GUI-022.013 | FO-GUI-022 | Should | Number-only details (e.g. Acc / Dist rally volume, drop volume, up/down ratio) show plain names with units and a tooltip, and are not counted as rules; a stock with only numbers shows "Details" with no count. | Result details | Detail list, list-row count, card chips | Pass/fail rules still show "RULES · n OF m" and "n/m" | Implemented |
| SRD-GUI-022.014 | FO-GUI-022 | Should | The Edit Preset AI Ranking box shows "Enable AI Ranking", then Top N, AI Provider (OpenRouter, Claude Code CLI) and Model in one row and Query on its own row below. | provider choice | model default, Validate result | Switching provider swaps a default model; Validate checks the chosen provider answers | Implemented |
| SRD-GUI-022.015 | FO-GUI-022 | Should | The Model box is a dropdown of the chosen provider's models (OpenRouter list plus the user's custom models, or the Claude models) and still accepts a typed model ID. | provider | model list | Model name shown as tooltip; list refills on provider switch; a chevron in the box opens the list and typing shows matching models | Implemented |
| SRD-GUI-022.016 | FO-GUI-022 | Should | The Edit Preset AI Ranking box shows an "Extra context for the AI" row with tick boxes Earnings date and Sector strength, saved per preset. | ticks | `Preset.ai_context` | Row shown only when AI Ranking is on; short hint below the ticks | Implemented |
| SRD-GUI-022.017 | FO-GUI-022 | Should | Result rows with context show green / yellow / red chips for earnings, sector and market under the stock name, a Red flags section in the detail, and a ⚑ count in the list and on cards. | `ai_context`, `ai_flags`, regime | chips, flag count | Nothing shown for runs without context | Implemented |
| SRD-GUI-022.018 | FO-GUI-022 | Should | The context row adds tick boxes News tone and Web research for top picks; Web research is enabled only when the provider is Claude Code CLI. | ticks, provider | `Preset.ai_context` | Switching to OpenRouter clears and disables Web research | Implemented |
| SRD-GUI-022.019 | FO-GUI-022 | Should | The detail shows a news chip, a "News, last 5 days" list with each title's source and age, and a Web research box with the summary and source links. | `ai_context`, `ai_research` | chips, lists | Sections hidden when empty; links open in the browser | Implemented |
| SRD-GUI-022.020 | FO-GUI-022 | Should | The context ticks sit in two groups: Stock data (Earnings date, Earnings surprise, Sector strength, News tone, Fundamentals, Short interest, Analyst changes) and Top picks only (Web research for top picks, Bull vs bear review). | ticks, provider | `Preset.ai_context` | Bull vs bear is enabled only for Claude Code CLI, like Web research | Implemented |
| SRD-GUI-022.021 | FO-GUI-022 | Should | The detail shows tags for surprise, fundamentals, short interest and analysts, a Fundamentals line, an Analyst changes list and a Bull vs bear box with bull and bear points, verdict and confidence. | `ai_context`, `ai_review` | tags, sections | Sections hidden when empty; Wait or Avoid notes it differs from the ranking | Implemented |
| SRD-GUI-022.022 | FO-GUI-022 | Should | A chip group keeps its own height in a taller row, so the gap round the chips is the same on all four sides. | row height | group height | Approved by user 2026-11-27 (chat); seen in the Charts header 1D / 1W | Implemented |
## FO-GUI-023 — Card Layout

| ID | Parent | Priority | Description | Input | Output | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-023.001 | FO-GUI-023 | Must | The sidebar, each screen, the right panel, the log panel and the icon strip are separate cards with 6 px corners, a 1 px border and a 4 px gap in the title-bar colour. | — | card layout | A closed right or log panel leaves no gap | Implemented |
| SRD-GUI-023.002 | FO-GUI-023 | Must | The screener shows the preset list and the results as two cards with a 4 px gap; other screens sit in one card each. | — | card layout | Inside of other screens unchanged | Implemented |
| SRD-GUI-023.003 | FO-GUI-023 | Should | Carbon, Mocha and VS Code themes use the same gap and corner sizes with their own colours. | theme | card colours | Rules live in `_sidebar_qss` | Implemented |
| SRD-GUI-023.004 | FO-GUI-023 | Should | The gap colour is lighter than the cards (the theme's hover grey) so each section stands out. | theme | gap colour | Supersedes the title-bar gap colour of SRD-GUI-023.001 | Implemented |

## FO-GUI-024 — Execution Workspace

| ID | Parent | Priority | Description | Input | Output | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-024.001 | FO-GUI-024 | Must | A page header shows "Execution", the ADMIN badge, the last screener run, one joined stat box (Unrealised P&L, Strategies X of Y running, Broker with its status word coloured by state, no dot), the Execute-for combo, a charts icon button and the Trip breaker last. | open cycles, strategies, active user, feed status | header | Replaces the "Trade Execution" row; reopened 2026-11-23 by user request: layout Option A, combo "All users" | Implemented |
| SRD-GUI-024.002 | FO-GUI-024 | Must | The watchlist groups symbols under Manual first, then each screener name with a count; rows show symbol, last 3m close and score, sorted by score. | screener entries, manual picks | grouped list | Keeps add / remove pick, candle-readiness tint and auto-select of the top row | Implemented |
| SRD-GUI-024.003 | FO-GUI-024 | Must | A tab bar "Active trades · N", "Strategies · N", "Closed today · N" sits on top; Active trades and Closed today show the one Active Trades table filtered by row state. | active-trade rows, strategies | tab card | Counts follow the table and the strategy list | Implemented |
| SRD-GUI-024.004 | FO-GUI-024 | Must | The Strategies tab lists strategies with a status dot, name, mode and a one-line summary, and an "+ Add" button. | strategies, open cycles | list | Selection drives the detail | Implemented |
| SRD-GUI-024.005 | FO-GUI-024 | Must | The detail shows name, status pill, mode and start date, buttons Edit, Duplicate, Reset count, Start / Stop and Delete, and four boxes: what it trades, when, size, exit rules. | selected strategy | detail | Duplicate saves a stopped copy under a new unique name | Implemented |
| SRD-GUI-024.006 | FO-GUI-024 | Must | A Strategy P&L card shows the running total line (or per-trade bars), the max drawdown in red, ranges 1W / 1M / 3M / All, and win rate, average win, average loss, max drawdown and today. | `get_strategy_pnl` | P&L card | Empty text when the strategy has no closed trades | Implemented |
| SRD-GUI-024.007 | FO-GUI-024 | Should | A Today strip lists the strategy's open trades and today's closed trades with side, quantity, state and P&L. | open cycles, today's closed cycles | strip | "No trades today" when empty | Implemented |
| SRD-GUI-024.008 | FO-GUI-024 | Must | The intraday charts sit below the tab card; a charts icon button in the page header (after the Execute-for combo; tooltip "Hide charts" / "Show charts") hides them completely and the choice is remembered. Execution cards sit on the gutter with the Screener's 4 px gap. | selected symbol, setting | chart pane | `QSettings("USSwing", "ExecutionPanel")` key `charts_hidden` | Implemented |

## FO-GUI-025 — Dashboard Tiled Workspace

| ID | Parent | Priority | Description | Input | Output | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-025.001 | FO-GUI-025 | Must | A one-line KPI strip shows P&L today, unrealised P&L, equity, cash, capital used "of 95%" and open positions. | account state, positions | KPI strip | Replaces the five stat cards and the scope strip | Implemented |
| SRD-GUI-025.002 | FO-GUI-025 | Must | The strip ends with the user view switch (All users plus each user) and a Comfort / Compact switch that changes table row height. | users, setting | switches | View stays in sync with the title-bar user scope | Implemented |
| SRD-GUI-025.003 | FO-GUI-025 | Must | Four tiles sit in a 2 × 2 grid: Open Positions and Market Watch on top, Trade History and P&L by Strategy below; each tile header shows its title, a count and its own buttons. | — | tile grid | Square Off All moves into the Open Positions header | Implemented |
| SRD-GUI-025.004 | FO-GUI-025 | Must | Each tile has a Maximise button that makes it fill the grid and hides the others; clicking it again restores the grid. | click | layout | Only one tile maximised at a time | Implemented |
| SRD-GUI-025.005 | FO-GUI-025 | Should | The P&L by Strategy tile lists each strategy with today's P&L as a green or red bar and a total row. | `get_strategy_pnl` | bar list | "No strategies" text when none exist | Implemented |
| SRD-GUI-025.006 | FO-GUI-025 | Must | Density, user view and the maximised tile are remembered across restarts. | setting | — | `QSettings("USSwing", "DashboardPanel")` | Implemented |
| SRD-GUI-025.007 | FO-GUI-025 | Must | The Market Watch tile shows the user's watchlist with Symbol, LTP, change, change % and volume, and an add box, Add, Remove and Refresh in its header. | watchlist | table | Index ETFs stay in the title bar; the right-panel watchlist stays | Implemented |
| SRD-GUI-025.008 | FO-GUI-025 | Must | The Open Positions Filter button shows a symbol box; typing hides rows whose symbol does not contain the text; closing the box shows all rows. | text | filtered rows | Case-insensitive; kept across price refreshes | Implemented |
| SRD-GUI-025.009 | FO-GUI-025 | Should | The Open Positions Columns button opens a checkable list of columns; unticked columns are hidden and remembered. | ticks | visible columns | Symbol cannot be hidden | Implemented |
| SRD-GUI-025.010 | FO-GUI-025 | Must | Trade History has a range menu (Today, 7 days, 30 days, All) and a state menu (All, Filled, Partial, Cancelled, Rejected, New); the header count shows the range and row count. | trades, choice | filtered rows | Range uses the market time zone; choices remembered | Implemented |
| SRD-GUI-025.011 | FO-GUI-025 | Should | The Trade History Export button saves the shown rows and columns to a CSV file the user picks. | rows | `.csv` file | Log "[Trade History] Saved N order(s) to <file>" | Implemented |
| SRD-GUI-025.012 | FO-GUI-025 | Should | The Market Watch tile shows Symbol, LTP, Chg ($) and Chg % only; right-click a row and pick Delete to remove that symbol. | right-click | watchlist | Reopened by user 2026-11-26 and text updated (was a ✕ per row); right-panel watchlist unchanged | Implemented |
| SRD-GUI-025.013 | FO-GUI-025 | Must | A Performance band above the tiles shows Account Equity, its change for the chosen range (amount and %), range buttons 1D / 1W / 1M / 3M / YTD and a line-and-area equity chart. | `get_equity_curve(range)` | band | "No equity data for this range yet" when empty; range remembered | Implemented |
| SRD-GUI-025.014 | FO-GUI-025 | Must | A "Performance" button at the end of the KPI strip shows or hides the band; the band is shown on first start and the choice is remembered. | click, setting | band visibility | Hidden band gives its space to the tiles | Implemented |
| SRD-GUI-025.015 | FO-GUI-025 | Must | The Open Positions tile has tabs "Open Positions" and "Exposure"; Exposure shows a vertical bar per symbol (largest first, long blue, short amber) with its value on top, Long, Short, Net and Gross ÷ Equity totals, and a "$ Value / % Equity" switch. | open positions, equity | bar chart | Filter and Columns hide on the Exposure tab; bars follow price updates; more than 8 bars: the smallest join one "N others" bar | Implemented |
| SRD-GUI-025.016 | FO-GUI-025 | Must | The Open Positions table shows a Side column (LONG or SHORT) right after Symbol. | position direction | column | A short's P&L sign then reads correctly | Implemented |
| SRD-GUI-025.017 | FO-GUI-025 | Must | Stop shows "No stop" in amber and Target shows "—" when the value is not set. | stop, target | cell text | Not set = 0 or missing | Implemented |
| SRD-GUI-025.018 | FO-GUI-025 | Must | "P&L Today" in the KPI strip is equity minus start-of-day equity, so it counts realised and unrealised P&L in paper and live. | account state | KPI value | — | Implemented |
| SRD-GUI-025.019 | FO-GUI-025 | Must | The watchlist is saved per user and is restored when the app starts. | add or remove a stock | `~/.usswing/watchlist.json` | A missing or broken file gives an empty watchlist | Implemented |
| SRD-GUI-025.020 | FO-GUI-025 | Must | The Market Watch tile keeps its own saved list per user, separate from the watchlist, and accepts any stock. | add or remove on the tile | `~/.usswing/market_watch.json` | Starts empty; Screener adds and Charts still use the watchlist; supersedes "the user's watchlist" in SRD-GUI-025.007 | Implemented |
| SRD-GUI-025.021 | FO-GUI-025 | Must | The Market Watch tile header has "Market Watch" and "Sector Rotation" tabs; tile tools show only on Market Watch. | click a tab | — | Same chip style as Open Positions / Exposure | Implemented |
| SRD-GUI-025.022 | FO-GUI-025 | Must | Sector Rotation shows the 11 sector ETFs as ranked bars of their move minus RSP's move over 1W, 1M or 3M (5, 21 or 63 trading days). | tab open, range chip, candle update done | `price_1d` in candles.db | Sorted strongest first; a sector without closes on both days is left out; shows the last close date; default 1M | Implemented |
| SRD-GUI-025.023 | FO-GUI-025 | Must | The candle download also fetches daily candles for RSP and the 11 sector ETFs (XLK, XLF, XLE, XLV, XLY, XLP, XLI, XLB, XLU, XLRE, XLC). | full or delta candle update | `price_1d`, `price_1w` | Same 2-year step as SPY; a failed symbol is logged and skipped | Implemented |

## FO-GUI-026 — Charts Workspace (Focus + Inspector)

| ID | Parent | Priority | Description | Input | Output | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-026.001 | FO-GUI-026 | Must | The Charts screen is a source list card, one chart card and an Inspector card on the gutter; the MDI windows and arrange buttons are removed. | — | layout | `open_symbol(symbol, timeframe)` keeps its signature | Implemented |
| SRD-GUI-026.002 | FO-GUI-026 | Must | The source list has Watchlist, Screener and Trades tabs and a filter box; rows show symbol, a sub-line, last price and change %. | watchlist, latest screener results, open positions | list, `symbol_selected` | Tab remembered; empty text per tab | Implemented |
| SRD-GUI-026.003 | FO-GUI-026 | Must | The chart header shows symbol, company line, last price and change, a 1D / 1W switch and overlay chips with ✕ plus a "+ Overlay" menu (SMA or EMA, length). | loaded bars, click | header, overlays | Default SMA 20 and SMA 50; overlays remembered | Implemented |
| SRD-GUI-026.004 | FO-GUI-026 | Must | The chart shows candles, volume and an RSI 14 pane; a plan draws entry, stop and target price lines with labels and shaded zones. | bars, plan | chart | No plan → no lines | Implemented |
| SRD-GUI-026.005 | FO-GUI-026 | Must | The Inspector shows collapsible sections taken from one section registry; a header button hides the whole Inspector. | registry, click | sections | Open / closed state and Inspector visibility remembered | Implemented |
| SRD-GUI-026.006 | FO-GUI-026 | Must | Trade Plan shows entry, stop, target, reward : risk and size at the user's risk %, from the screener plan, else the open position, else "—"; Edit changes the values and lines for the session. | plan source, risk config, equity | section, chart lines | R:R rule as SRD-GUI-022.005; invalid plan → "—" | Implemented |
| SRD-GUI-026.007 | FO-GUI-026 | Should | Indicators shows RSI 14, ATR 14, ADX 14 and relative volume (last ÷ 20-bar average) for the loaded bars. | bars | section | Too few bars → "—" | Implemented |
| SRD-GUI-026.008 | FO-GUI-026 | Should | Patterns Found lists price action patterns true on the last 5 bars with name and bars ago, and marks them on the chart. | bars, pattern catalogue | section, markers | Phase 2 | Implemented |
| SRD-GUI-026.009 | FO-GUI-026 | Should | Key Levels lists the three nearest swing highs and lows and can show them as faint lines. | bars | section, lines | Phase 2 | Implemented |
| SRD-GUI-026.010 | FO-GUI-026 | Must | Send to Execution adds the symbol as a manual pick and switches to the Execution screen. | click | manual pick | Phase 2; existing pick → message only | Implemented |
| SRD-GUI-026.011 | FO-GUI-026 | Should | A drawing bar offers horizontal line, trend line, rectangle and delete all, drawn with chart primitives. | mouse | drawings | Phase 3; Esc cancels a drawing in progress | Implemented |
| SRD-GUI-026.012 | FO-GUI-026 | Must | Drawings are saved per symbol and timeframe in SQLite and redrawn when that chart loads. | drawings | `chart_drawings` rows | Phase 3; save failure logs and keeps the drawing on screen | Implemented |
| SRD-GUI-026.013 | FO-GUI-026 | Must | When Charts opens, it shows the first stock of the first non-empty tab in the order Trades, Screener, Watchlist; the empty chart shows only when all three are empty. | open trades, screener results, watchlist | selected tab, loaded chart | User's own tab, row or open request is never overridden; tab no longer remembered (supersedes "Tab remembered" in SRD-GUI-026.002) | Implemented |
| SRD-GUI-026.014 | FO-GUI-026 | Should | Key Levels lists every major level in the loaded bars: zigzag turns of 4 average true ranges, merged when within 1.5. | bars | above and below lists, lines | Supersedes the three nearest minor swings of SRD-GUI-026.009; Above shows "—" when no level is above the close | Implemented |

## FO-GUI-027 — Settings Dialog

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-027.001 | FO-GUI-027 | Must | `SettingsDialog` is a frameless modal dialog with a custom title bar (Settings, minimise, maximise, close) and drag-to-move. | open request | dialog | Same title bar pattern as `scheduler_dialog.py` | Implemented |
| SRD-GUI-027.002 | FO-GUI-027 | Must | A left list holds Users, Connection, Scheduler, Telegram, Universe, Candle data and Appearance; clicking one shows only that section; risk is edited per user in Users. | section click | one section shown | Section bodies reuse the existing settings widgets | Implemented |
| SRD-GUI-027.003 | FO-GUI-027 | Must | The footer has Restore defaults on the left and Cancel, Apply and OK on the right; Esc acts as Cancel. | click, Esc | close or save | Apply disabled until a value changes | Implemented |
| SRD-GUI-027.004 | FO-GUI-027 | Must | A Settings item pinned to the sidebar bottom opens the dialog; the sidebar lists four screens and Settings is no longer a stacked page. | click | dialog | Current screen and checked item do not change | Implemented |
| SRD-GUI-027.005 | FO-GUI-027 | Must | Appearance (theme) is a dialog section; a sidebar Updates item below the Connections panel opens a popup with the installed version, last check time and Check for Updates. | click | popup, dot | Theme and update logic unchanged; dot on the item when an update is found | Implemented |
| SRD-GUI-027.006 | FO-GUI-027 | Must | Candle data is a dialog section showing the existing candle database panel. | download signals | section state | Panel outlives the dialog so a download keeps running after close | Implemented |
| SRD-GUI-027.007 | FO-GUI-027 | Must | The right icon strip keeps Details, Watchlist and Log; the System and Data icons and panels are removed. | — | — | Details and Watchlist behaviour unchanged | Implemented |
| SRD-GUI-027.008 | FO-GUI-027 | Must | The sidebar Settings item shows the download percent while downloading, and a dot when data is behind or stocks failed. | `state_changed` | badge | Same states as the old Data icon badge | Implemented |
| SRD-GUI-027.009 | FO-GUI-027 | Must | A Trip / Reset Circuit Breaker button sits in the Execution page header and acts at once. | click | `set_circuit_breaker()` | Same label and colour rules as the old System panel button | Implemented |
| SRD-GUI-027.010 | FO-GUI-027 | Must | Changed fields are tracked per section; Apply saves every changed section, OK applies and closes, Cancel drops unsaved changes. | edits, click | saved config | Action buttons (New user, Update now, Send test) still act at once | Implemented |
| SRD-GUI-027.011 | FO-GUI-027 | Should | Restore defaults resets the shown section's fields to default values after a confirm. | click | field values | Values are saved only on Apply or OK | Implemented |
| SRD-GUI-027.012 | FO-GUI-027 | Should | Each section's dot shows its state: green ok, amber needs attention, grey off. | feed, Telegram config, candle state | dots | Dots refresh while the dialog is open | Implemented |
| SRD-GUI-027.013 | FO-GUI-027 | Should | A theme picked in Appearance applies on Apply or OK and is reverted by Cancel. | theme click | `theme_changed` | Charts and Execution still refresh on theme change | Implemented |

## FO-GUI-028 — Candle Data Panel Redesign

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-028.001 | FO-GUI-028 | Must | A summary line and one state pill show the panel state: Checking, Downloading, Up to date, N days behind, Partial or Empty. | status, progress | summary, pill | `state` tuple and `state_changed` keep their values | Implemented |
| SRD-GUI-028.002 | FO-GUI-028 | Must | While downloading, a 4 px bar and "pct · stock · ~N min left" show; both hide when idle. | progress | bar, detail | ETA shown from the third stock on | Implemented |
| SRD-GUI-028.003 | FO-GUI-028 | Must | A four-cell strip shows Data to, Last trading day, Stocks and Candles, each with a short note. | `CandleDbInfo` | stat cells | Stocks above the index read "M / M" with "+N left the index" | Implemented |
| SRD-GUI-028.004 | FO-GUI-028 | Must | The footer has Update (Build, Fill Delta or Resume) or Cancel, Open Candle DB, and a red Reset database link on the right. | click | actions | Update disabled when up to date; Reset disabled while downloading | Implemented |
| SRD-GUI-028.005 | FO-GUI-028 | Should | Reset asks in the app's frameless confirm dialog with the line "Deletes all stored candles. The next update downloads everything again." | click | confirm | Native message box removed for this confirm | Implemented |

## FO-GUI-029 — Scheduler Task Table in Settings

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-029.001 | FO-GUI-029 | Must | The Scheduler section shows a table with rows Start TWS, Start USSwing and Close both and columns On, Task, Time, Days, Program and Windows. | scheduler.json | table | Close both has no program; its days follow each app | Implemented |
| SRD-GUI-029.002 | FO-GUI-029 | Must | The Windows pill shows Installed or Missing from a background check and Changed while the row has unapplied edits. | schtasks query | pill | The check never runs on the GUI thread | Implemented |
| SRD-GUI-029.003 | FO-GUI-029 | Must | A folded TWS login line opens username, password with show toggle, fill-in-automatically and Fill TWS login now. | click | login fields | Password lives only in Windows Credential Manager | Implemented |
| SRD-GUI-029.004 | FO-GUI-029 | Must | Apply writes switched-on tasks, deletes switched-off ones and saves the password; a Missing switched-on task marks the section changed so Apply re-creates it. | Apply | Windows tasks | Writes run in the background; errors show on the pill | Implemented |
| SRD-GUI-029.005 | FO-GUI-029 | Should | A red Remove all tasks link deletes every task, the saved configs and the password after a frameless confirm. | click | none | Cancel keeps everything | Implemented |
| SRD-GUI-029.006 | FO-GUI-029 | Must | The Edit Scheduler button and the Windows Task Scheduler window are removed; task names are kept internally. | — | — | Saved task names still used | Implemented |
| SRD-GUI-029.007 | FO-GUI-029 | Must | Start TWS and Start USSwing times are fixed at 60 minutes before the 09:30 ET open, shown read-only in local time with the note "60 min before open". | clock | time cell | Days shift with the local date when needed; Close both stays editable | Implemented |
| SRD-GUI-029.008 | FO-GUI-029 | Must | At app start a background check re-creates a switched-on start task whose Windows time or days no longer match .007. | schtasks query, clock | Windows task | Never on the GUI thread; logged with a `[Scheduler]` prefix | Implemented |

## FO-GUI-030 — Backtest Data Settings

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-030.001 | FO-GUI-030 | Must | A Backtest data section below Candle data shows a summary line with pill, 1d and 3m progress lines and a stat strip of 1d bars, 3m bars, Last delta and Disk. | store stats, progress | card | Same look as the Candle data section | Implemented |
| SRD-GUI-030.002 | FO-GUI-030 | Must | A Range card has Start date and End date with an "Up to latest trading day" check that disables End date. | settings | fields | Saved on Apply; start never after end | Implemented |
| SRD-GUI-030.003 | FO-GUI-030 | Must | An Auto delta card has an on/off switch, a run time labelled US/Eastern and Mon–Sun day chips. | settings | fields | Switch disabled while End date is fixed | Implemented |
| SRD-GUI-030.004 | FO-GUI-030 | Must | Start download (Pause while running), Fill delta now and Clear database act at once and are disabled with "Connect TWS to download" when TWS is not connected. | click | download, delta, clear | Fill and Clear disabled while a download runs | Implemented |
| SRD-GUI-030.005 | FO-GUI-030 | Must | Clear opens a frameless confirm showing the size to delete, whose Clear button enables only after typing CLEAR. | click, text | clear or nothing | Cancel deletes nothing | Implemented |
| SRD-GUI-030.006 | FO-GUI-030 | Should | The section dot is green when up to date, amber while downloading or behind, and grey when empty. | stats, run state | dot | Uses the existing section dot | Implemented |
| SRD-GUI-030.007 | FO-GUI-030 | Should | A sidebar Connections row shows backtest download progress while a run is active and the result for 15 s after it ends. | progress, result | row text | Requested by user 2026-10-28; moved from the status bar 2026-10-31 (user reopened) | Implemented |
| SRD-GUI-030.008 | FO-GUI-030 | Should | The Universe table shows each stock's backtest status, first date and last date. | backtest store | Backtest, BT From, BT To columns | Requested by user 2026-10-28; 3m dates, else 1d | Implemented |
| SRD-GUI-030.009 | FO-GUI-030 | Must | The status shows one plain sentence, the saved coverage, what is still missing with its time, and a single button labelled Download, Download missing, Save range and download, Pause, Partial or Up to date. | stats, plan size, run state, range fields | sentence, progress, button | Requested by user 2026-10-29 (Option D); replaces the Fill delta button of .004 and the progress lines and stat strip of .001; auto delta unchanged; reopened 2026-11-23: Partial state added | Implemented |
| SRD-GUI-030.010 | FO-GUI-030 | Should | Under the coverage line, one short line says 15-minute and weekly candles are built from these. | stats | note line | Approved by user 2026-10-29 | Implemented |
| SRD-GUI-030.011 | FO-GUI-030 | Must | The Universe table marks a stock as partial, with a warning icon and amber BT dates, when its 3m candles start more than 7 days after the Backtest Data start, end before the range end, or have missing days. | backtest store, Backtest Data range, gap days | `partial` status | Approved by user 2026-11-04 (ISS-BKT-0002); reopened 2026-11-23: `late` became `partial` with gap days (ISS-BKT-0003) | Implemented |
| SRD-GUI-030.012 | FO-GUI-030 | Should | During a backtest download, each stock's Universe row updates when that stock is done, and the top line shows how many stocks are complete, partial and not downloaded. | progress symbol, one stock's coverage | updated row, "N complete · N partial · N not downloaded" | Approved by user 2026-11-04; only that row changes, no full reload; full reload at the end; reopened 2026-11-23: top line text | Implemented |
| SRD-GUI-030.013 | FO-GUI-030 | Should | The Universe table also lists SPY, RSP and the 11 sector ETFs after the stocks, with sector "ETF" and a daily-candle backtest status. | daily-only coverage | ETF rows | Approved by user 2026-11-27 (chat); no fill tick box; not in the stock counts | Implemented |
| SRD-GUI-030.014 | FO-GUI-030 | Must | The Universe table counts a stock as complete when its 3m candles start at its IBKR first trade date, not only at the Backtest Data start. | first trade date, backtest store | `ok` status for late-listed stocks | Approved by user 2026-11-28 (chat, ISS-BKT-0005); a saved floor alone still does not count | Implemented |

## FO-GUI-031 — Backtest Workspace

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-031.001 | FO-GUI-031 | Must | The sidebar has a Backtest item after Charts that opens the Backtest workspace. | click | workspace | Approved by user 2026-10-29 | Implemented |
| SRD-GUI-031.002 | FO-GUI-031 | Must | A left builder has Name, From and To dates, a Stocks chip row (S&P 500, Sectors, Names), a sector check list, a names field and Add and Remove fields. | input | run plan | Names split on commas and spaces | Implemented |
| SRD-GUI-031.003 | FO-GUI-031 | Must | A step strip shows Stocks, Signals, Portfolio and Report, each Waiting, Running n of m, Done or Cached. | step state | pills | Steps 2–4 stay Waiting until built | Implemented |
| SRD-GUI-031.004 | FO-GUI-031 | Must | A data check line shows the stock count, missing 1d and 3m candles and plan errors, with a Download button for the backtest data. | estimate | text, button | Refreshed 0.5 s after a builder change, in a worker thread; Download needs TWS | Implemented |
| SRD-GUI-031.010 | FO-GUI-031 | Must | The builder has a Screener preset picker, Stocks per day (All or a number) and a disabled "Use AI ranking" tick. | presets | plan fields | AI tick tooltip says it comes in a later phase | Implemented |
| SRD-GUI-031.011 | FO-GUI-031 | Must | Run (Step 1) runs in the background, shows progress on the Stocks step and turns into Cancel while running. | click | daily list | Disabled while the data check has errors | Implemented |
| SRD-GUI-031.012 | FO-GUI-031 | Must | The Step 1 view lists days with their stock count and shows the selected day's stocks with score and rank, limited by Stocks per day. | daily list | tables | Newest day first | Implemented |
| SRD-GUI-031.013 | FO-GUI-031 | Must | Stocks tab shows Session, Data up to and Stocks for each screener day. | daily list | tables | User 2026-10-29: session = day the list is traded (SRD-BKT-002.051) | Implemented |
| SRD-GUI-031.020 | FO-GUI-031 | Must | The builder lists the live strategies with tick boxes, showing allocation % and per-trade %. | strategy store | plan strategies | Reloaded when the screen is shown | Implemented |
| SRD-GUI-031.021 | FO-GUI-031 | Must | Run does Step 1 and then Step 2 when strategies are ticked, with progress on both step pills. | click | lists | Cancel stops either step | Implemented |
| SRD-GUI-031.022 | FO-GUI-031 | Must | A Signals tab lists periods (strategy, symbol, kind, start, end, close) with a strategy filter. | signal list | table | Times shown in US/Eastern, newest first | Implemented |
| SRD-GUI-031.023 | FO-GUI-031 | Should | Double-clicking a signal row opens Charts on that stock. | double-click | Charts screen | Period shading comes later | Implemented |
| SRD-GUI-031.030 | FO-GUI-031 | Must | The builder (scrollable) has an ACCOUNT group: Capital $ and Daily loss stop % (defaults from the active user), When money short, Commission $ per order and Slippage bps. | user risk settings | plan account and costs | Daily loss 0 = off | Implemented |
| SRD-GUI-031.031 | FO-GUI-031 | Must | Run does Step 3 after Step 2, with progress on the Portfolio pill. | click | variant results | Only when strategies are ticked | Implemented |
| SRD-GUI-031.032 | FO-GUI-031 | Must | A Trades tab shows a summary line (trades, net P&L, win rate) and each trade's strategy, symbol, side, entry, shares, exit, reason and net P&L. | trades | table | Times in US/Eastern, newest first | Implemented |
| SRD-GUI-031.033 | FO-GUI-031 | Must | A Day log tab lists each decision (entered or why skipped) with margin left and strategy deployed. | day log | table | — | Implemented |
| SRD-GUI-031.034 | FO-GUI-031 | Must | A Money tab lists per day deployed, lowest margin, margin at close, open value and equity. | money rows | table | — | Implemented |
| SRD-GUI-031.040 | FO-GUI-031 | Must | A Report tab shows a KPI row: Net P&L, return %, max drawdown, win rate, profit factor, trades. | report | labels | — | Implemented |
| SRD-GUI-031.041 | FO-GUI-031 | Must | Equity curve with the benchmark line, and a drawdown chart below it. | daily equity | charts | — | Implemented |
| SRD-GUI-031.042 | FO-GUI-031 | Must | Monthly P&L heat map (year × month). | monthly P&L | table | Green gain, red loss | Implemented |
| SRD-GUI-031.043 | FO-GUI-031 | Must | Breakdown table with a "Group by" picker. | trades | table | — | Implemented |
| SRD-GUI-031.044 | FO-GUI-031 | Must | A variant picker, plus a compare table when the run has more than one variant. | reports | picker, table | — | Implemented |
| SRD-GUI-031.045 | FO-GUI-031 | Must | Export trades and stats to CSV. | report | 2 CSV files | — | Implemented |
| SRD-GUI-031.046 | FO-GUI-031 | Must | Detail Report Risk panel: MAE, MFE, profit given back, hold time and the Phase 4b robustness numbers. | report | facts | SRD-BKT-002.070, .072 | Implemented |
| SRD-GUI-031.047 | FO-GUI-031 | Must | The Group by picker also has Hold time, Score bucket and Rank. | report | table | SRD-BKT-002.071 | Implemented |
| SRD-GUI-031.048 | FO-GUI-031 | Should | Compare panel shows the capital × per-trade % return heat map when it applies. | reports | grid | SRD-BKT-002.073 | Implemented |

### Redesign — Dock Panels (Draft, design https://claude.ai/artifact/9sCtv7L7yPw4WEcsX9xVoX option C)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-031.050 | FO-GUI-031 | Must | Results show in three sections (Trade Inspector, Detail Report, Reports) made of panels that a right icon strip turns on or off. | click | panels | User picked option C 2026-10-30; on/off remembered; existing tabs become panels | Implemented |
| SRD-GUI-031.051 | FO-GUI-031 | Must | Inspector: a Sessions list (picks, trades, day P&L); picking a day shows that day in the Stocks, Signals, Trades, Day log and Money panels. | selected day | filtered panels | Reuses .012, .022, .032, .033, .034 | Implemented |
| SRD-GUI-031.052 | FO-GUI-031 | Must | Inspector Chart panel: the selected trade's stock for that day with entry and exit markers. | trade, backtest store | chart | 15m default | Implemented |
| SRD-GUI-031.053 | FO-GUI-031 | Must | Detail Report: the Report panels (.040–.045) plus a Trade list with Trade #, LONG/SHORT pill, times, prices, P&L, P&L %, qty and duration (hrs). | report, trades | panels | User screenshot 2026-10-30; row click opens that day in the Inspector | Implemented |
| SRD-GUI-031.054 | FO-GUI-031 | Should | Detail Report panels for screener use (picks per day, picks traded) and margin use (deployed and lowest margin per day). | daily list, money rows | charts | — | Implemented |
| SRD-GUI-031.055 | FO-GUI-031 | Must | Reports: a saved runs table; open a run into the other two sections, rename it, add a note or delete it. | results store | sections filled | No re-run of Step 3; Steps 1–2 from the step cache; delete asks to confirm | Implemented |
| SRD-GUI-031.060 | FO-GUI-031 | Must | The builder Screener group has a "Use saved screener lists" tick that shows how many saved days the preset has. | preset | plan field | SRD-BKT-002.080 | Implemented |
| SRD-GUI-031.061 | FO-GUI-031 | Should | The Screener screen has a Quick test button that opens Backtest with that preset and saved lists ticked. | click | Backtest screen | — | Implemented |
| SRD-GUI-031.062 | FO-GUI-031 | Must | Breakdown groups are chips with their group count; a grouping with one group is off with a reason. | report | chips | Design https://claude.ai/artifact/EwvB839pqWBrsjbQy4TCRY option A; replaces the .043 picker | Implemented |
| SRD-GUI-031.063 | FO-GUI-031 | Must | Hour, weekday, hold time, rank and score rows keep natural order with empty slots shown; other groups sort by net P&L. | breakdown | ordered rows | Sort in the GUI; SRD-BKT-002.044 unchanged | Implemented |
| SRD-GUI-031.064 | FO-GUI-031 | Must | Breakdown rows show readable names, trades with share, win rate meter, avg and net P&L, a zero-line bar and an All trades total. | breakdown | table | Groups under 5 trades greyed and marked n<5 | Implemented |
| SRD-GUI-031.065 | FO-GUI-031 | Should | Stock breakdown shows the best 5 and worst 5 with Show all, a search box and a minimum-trades filter. | breakdown | table | Collapse only above 10 rows | Implemented |
| SRD-GUI-031.066 | FO-GUI-031 | Should | Clicking a breakdown row filters the Trade list to that group; clicking it again or the total clears it. | click | filtered trade list | Filter shown in the Trade list summary | Implemented |
| SRD-GUI-031.067 | FO-GUI-031 | Should | The Breakdown shows in its own Detail Report panel beside the Trade list; panel on / off is remembered. | report | panel | Asked by user 2026-10-31: Report panel area too small | Implemented |
| SRD-GUI-031.068 | FO-GUI-031 | Should | Backtest views switch through one pill bar (icon, label, 1 / 2 / 3 keys) with a context note and the Variant picker on the right. | click, key | view | Option B of https://claude.ai/artifact/DUW3e9Mv6kAzhi4zWTLDEG; keys ignored while typing in a field | Implemented |

### Setup window (Draft, design https://claude.ai/artifact/974y5KaeuTj5YP4QYSezaB option C1)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-031.070 | FO-GUI-031 | Must | The left builder is removed; under the step strip a one-line plan summary shows with Edit setup and Run, and the results use the full width. | plan | summary chips | User picked C1 2026-10-30 | Implemented |
| SRD-GUI-031.071 | FO-GUI-031 | Must | Edit setup opens a frameless Backtest setup window with a side menu (Run, Stocks, Screener, Strategies, Account); each item shows its current value and a ✓ or ! status. | click | window | ! when candles are missing or the section has an error | Implemented |
| SRD-GUI-031.072 | FO-GUI-031 | Must | Each section shows titled cards with one help line, and rows with the label on the left and the control on the right. | plan | form | Same fields as today's builder | Implemented |
| SRD-GUI-031.073 | FO-GUI-031 | Must | Screener source is a choice of Replay the screener or Saved lists; Strategies is a table of Use, Strategy, Direction, Allocation % and Per trade %. | presets, strategies | plan fields | Allocation and per-trade % shown from the live strategy, not edited; reopened 2026-11-23: Direction column | Implemented |
| SRD-GUI-031.074 | FO-GUI-031 | Must | The window footer shows the data check line with Cancel, Save and Run; Run saves the plan, closes the window and starts the run. | click | plan, run | Cancel keeps the old plan | Implemented |
| SRD-GUI-031.075 | FO-GUI-031 | Must | The header shows a numbered step stepper, a labelled field grid (Run, Stocks, Screener, Strategy, Account) and a data line with a status dot; Hide details folds the grid and data line and is remembered. | plan, estimate | header | Replaces the .070 one-line summary; no strategy shows in yellow | Implemented |
| SRD-GUI-031.076 | FO-GUI-031 | Must | The trade chart loads candles from before entry to the exit day and shows ringed entry and exit dots joined by a path, IN / OUT price callouts and a P&L · % · sessions badge; candles outside the trade are dimmed. | trade, bars | chart | Extends .052; markers outside the loaded bars are not drawn | Implemented |
| SRD-GUI-031.077 | FO-GUI-031 | Should | The Chart panel title row holds the trade line and a 3m / 15m / 1D toggle, styled like the Charts page; no second header row. | click | chart | 15m default | Implemented |
| SRD-GUI-031.078 | FO-GUI-031 | Should | Names, Add stocks and Remove stocks suggest S&P 500 symbols for the name being typed; picking one keeps the earlier names. | typed text | name list | Starts-with match, any case | Implemented |
| SRD-GUI-031.079 | FO-GUI-031 | Should | The Report panel is a tear sheet: one title row with strategy, capital, stocks and period; KPI tiles with a context line; a signals pill row; stats in 4 named groups; a compact monthly table with a Total column. | report, run plan | panel | Option A of https://claude.ai/artifact/9FtQ5stYsFFDbewpJZUw9C; extends .040–.042 | Implemented |
| SRD-GUI-031.080 | FO-GUI-031 | Should | The report chart has a $ axis on the left, month ticks, end labels, a start-capital line, a max drawdown marker and a drawdown % scale. | daily equity | chart | Extends .041 | Implemented |
| SRD-GUI-031.081 | FO-GUI-031 | Should | A vertical line follows the mouse over the report chart and shows that day's date, strategy equity, benchmark and drawdown. | mouse | line and value box | Asked by user 2026-10-31; hides when the mouse leaves | Implemented |
| SRD-GUI-031.082 | FO-GUI-031 | Should | Report details has a Download button that saves the picked run as an HTML report without opening it. | picked run, file path | HTML file | Save runs in a worker; button reads "Saving…" until done | Implemented |
| SRD-GUI-031.083 | FO-GUI-031 | Should | The Backtest screens and the HTML report show every date as DD-MM-YYYY. | dates | shown text | Stored data, cache keys and file names stay ISO; the session list keeps the real date behind the text | Implemented |
| SRD-GUI-031.084 | FO-GUI-031 | Should | The Backtest Inspector chart offers a 30m choice next to 3m, 15m and 1D. | picked trade | 30m candles around the trade | Shows 5 days before the entry | Implemented |
| SRD-GUI-031.085 | FO-GUI-031 | Should | The Screener page Source offers No screener; it disables Preset, Stocks per day and AI ranking, and the data check warns above 50 stocks. | Source choice | plan, data check line | Warning text: Step 2 will be slow | Implemented |
| SRD-GUI-031.086 | FO-GUI-031 | Should | A new backtest plan starts with Daily loss stop 10 % and Commission $0 per order; only Capital comes from the active user. | new plan | start values | Replaces the user loss default of .030; saved plans keep their values, and old plan files without a commission still read $1 | Implemented |
| SRD-GUI-031.087 | FO-GUI-031 | Should | From and To only allow days inside the run range (SRD-BKT-002.088, reopened 2026-11-22); until the user picks a date, To is the last saved day and From the first saved day. | data check | date limits and values | Picked or loaded dates are kept, or moved to the nearest edge; no saved data allows 2000 to today | Implemented |
| SRD-GUI-031.088 | FO-GUI-031 | Should | The Trade list shows Duration in days (one decimal) instead of hours, plus Allocated capital (entry price × qty) and Available capital (free capital at entry). | saved trades | three columns | Approved by user 2026-11-25 (chat); old runs show a dash for Available; replaces the hours column of SRD-GUI-031.053 | Implemented |
| SRD-GUI-031.089 | FO-GUI-031 | Should | The Trade list shows an Entry row and an Exit row per trade in time order, with Trade and Time columns, and Available capital as start capital less open trades after each row. | saved trades, start capital | event rows | Approved by user 2026-11-26 (chat); first trade of $4,000 at $982.58 shows $3,017.42; P&L, Duration and Exit reason on Exit rows only; replaces the time and price columns of SRD-GUI-031.053 and Available of SRD-GUI-031.088 | Implemented |
| SRD-GUI-031.090 | FO-GUI-031 | Should | The Trade list shades the Available capital cell light red when it is above 80% of the start capital (money mostly idle). | event rows, start capital | cell shade | Approved by user 2026-11-26 (chat); exactly 80% stays plain; no shade when start capital is unknown | Implemented |
| SRD-GUI-031.091 | FO-GUI-031 | Should | The report's Signals chips show skips before the Added date as "Not in index yet N". | decision counts | chip | Approved by user 2026-11-27 (chat); counted in the "N of M entry signals were taken" line | Implemented |
| SRD-GUI-031.092 | FO-GUI-031 | Should | The backtest setup Stocks page has a Leading sectors card: Only trade leading sectors, Top N, Period and Must beat RSP; the header line shows it when on. | user input | plan setting | Approved by user 2026-11-27 (chat); Top N, Period and Must beat RSP are greyed while off; the tooltip says shorts use the weakest sectors | Implemented |
| SRD-GUI-031.093 | FO-GUI-031 | Should | The report shows skips as "Sector not leading N" and "Sector not weak N" chips, and Report details shows the Leading sectors setting. | decision counts, plan | chips, details row | Approved by user 2026-11-27 (chat); details show "Off" or e.g. "Top 3 · 1M · beats RSP" | Implemented |
| SRD-GUI-031.094 | FO-GUI-031 | Should | The report's Returns stats show Same stocks return, Same stocks worst drop and Edge; Edge is green above 0 and red below. | report | stat rows | Approved by user 2026-11-27 (chat); the chart benchmark line stays hidden by default | Implemented |
| SRD-GUI-031.095 | FO-GUI-031 | Should | The backtest Trade list has a Total P&L column after P&L % that shows, on each Exit row, the net P&L of all trades closed so far. | trades | column | Approved by user 2026-11-27 (chat); Entry rows empty; green above 0, red below; counts all trades, not only the filtered ones | Implemented |
| SRD-GUI-031.096 | FO-GUI-031 | Should | The Trade list names the SRD-GUI-031.095 column Cumulative P&L, adds Cumulative P&L % (cumulative P&L as % of start capital) after it, and shows a Sector column after Symbol. | trades, start capital, stock sectors | columns | Approved by user 2026-11-28 (chat); % shows a dash when start capital is unknown; a stock with no sector shows Unknown | Implemented |
| SRD-GUI-031.097 | FO-GUI-031 | Should | The backtest setup Money card has a Grow with P&L tick box, off by default, saved in the run plan and shown in Report details. | user tick | plan setting | Approved by user 2026-11-28 (chat) | Implemented |
| SRD-GUI-031.098 | FO-GUI-031 | Should | The Stocks page Sector filter card has an on/off tick and a grid of Longs and Shorts rows by Leading, Improving, Weakening and Lagging columns. | user input | plan setting | Box names in the map's colours; grid greyed while off; replaces Top N, Period and Must beat RSP; Approved by user 2026-12-01 (chat) | Implemented |
| SRD-GUI-031.099 | FO-GUI-031 | Should | Report details show "Sector filter: Longs: … · Shorts: …" or Off, and skip chips read "Sector not picked (long)" and "(short)". | plan, skips | text | Approved by user 2026-12-01 (chat) | Implemented |
| SRD-GUI-031.100 | FO-GUI-031 | Should | The Sector filter card has two tabs, Map boxes (the box grid) and Top sectors (Top N, Period, Must beat RSP); report details show "Top 3 · 1W · beats RSP" for Top sectors. | user input | plan setting, text | Old Top N runs open on Top sectors; the Stocks line shows "· top N sectors"; Approved by user 2026-12-02 (chat) | Implemented |
| SRD-GUI-031.101 | FO-GUI-031 | Should | The backtest setup Stocks page has no Sector filter card; sector choices are screener rules. | none | page layout | Report details still show an old run's setting (SRD-GUI-031.093, .099); Approved by user 2026-12-02 (chat) | Implemented |

## FO-GUI-032 — Strategies Views

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-032.001 | FO-GUI-032 | Must | The Execution tabs read Strategies, Active trades, Closed today, and Strategies is open at start. | — | tab bar | Replaces the order of SRD-GUI-024.003 | Implemented |
| SRD-GUI-032.002 | FO-GUI-032 | Must | The right of the tab bar shows "N of M running", a Find strategy box, + Add and two view icons (Grouped, Table) while Strategies is open. | strategies | header row | Find filters names in both views | Implemented |
| SRD-GUI-032.003 | FO-GUI-032 | Must | The grouped view lists strategies under Running, Stopped and Disabled headers with counts; each row shows name, P&L and a direction · mode · type · trades line. | strategies, P&L | list and detail | Replaces the list of SRD-GUI-024.004; Disabled means mode Disabled | Implemented |
| SRD-GUI-032.004 | FO-GUI-032 | Must | The table view shows one row per strategy: Strategy, Status, Dir, Mode, Type, Entry window, Per trade, Trades, Win %, Total P&L, Today, Open and a Start / Stop / Enable button. | strategies, P&L | table | Running first, then Stopped, then Disabled | Implemented |
| SRD-GUI-032.005 | FO-GUI-032 | Must | Clicking a table row opens the strategy detail under it on a warm background with an accent left stripe; clicking it again closes it. | row click | inline detail | One row open at a time | Implemented |
| SRD-GUI-032.006 | FO-GUI-032 | Should | Table rows have check boxes; a bar shows "N selected" with Start, Stop and Reset count for the checked strategies. | checked rows | bulk action | Bar hidden when nothing is checked | Implemented |
| SRD-GUI-032.007 | FO-GUI-032 | Should | Switching views keeps the picked strategy, and the last view is restored on the next start. | view icon | view | Kept in QSettings | Implemented |
| SRD-GUI-032.008 | FO-GUI-032 | Should | Status pills show the status word only, with no dot. | status | pill | — | Implemented |
| SRD-GUI-032.009 | FO-GUI-032 | Should | Status pills use the theme text colour on a light tint of the status colour, with no border. | status | pill | Approved by user 2026-11-26 (chat); list row and detail header | Implemented |

## FO-GUI-033 — AI Notes Settings

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-033.001 | FO-GUI-033 | Must | The Telegram page starts with an Enable AI notes tick and two cards, Claude Code CLI and OpenRouter, above the existing fields. | — | AI block | Layout S3 of the proposal page; off by default | Implemented |
| SRD-GUI-033.002 | FO-GUI-033 | Must | Each card has a Use tick, a Default radio, a model choice and a status line; OpenRouter also has an API key field. | user settings | card fields | Claude models Sonnet 5.5 (default), Haiku 5.5, Opus 5.5; card fields are off when its tick or AI notes is off | Implemented |
| SRD-GUI-033.003 | FO-GUI-033 | Must | Default can only be a ticked provider, and AI Fallback can only be ticked when both providers are ticked. | ticks | default, fallback | Unticking a provider moves Default to the other and clears Fallback; hint "Tick both providers to use fallback" | Implemented |
| SRD-GUI-033.004 | FO-GUI-033 | Must | Apply and OK stay disabled while AI notes are on with no provider ticked, or with OpenRouter ticked but no key or model. | AI block | footer buttons, red hint | Hint names what is missing | Implemented |
| SRD-GUI-033.005 | FO-GUI-033 | Must | AI settings are saved per user on Apply and shown again when Settings opens. | AI block | users.json, OS keychain | The OpenRouter key is the Cloud AI screener key in the OS keychain, never in users.json; a blank field never deletes it | Implemented |
| SRD-GUI-033.006 | FO-GUI-033 | Should | The Telegram dot shows warn when AI notes are on and the default AI is not ready. | saved settings | dot, status lines | Ready means the claude program is found, or the OpenRouter key and model are set; checked when Settings opens | Implemented |
| SRD-GUI-033.007 | FO-GUI-033 | Should | Test AI sends a one-line request to the shown settings in a worker thread and shows the answer, provider and time, or the error. | AI block | note line | Button off while running; uses `ask_ai` (SRD-INF-011.003) | Removed (user, 2026-11-05) |

## FO-GUI-042 — Edit Preset Side Navigation

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-042.001 | FO-GUI-042 | Must | The preset dialog shows a list of General, Screeners, AI Ranking and AI Context on the left and one section page on the right. | list click | shown page | Opens on General; frameless title bar and Save As, Cancel, Save footer kept | Implemented |
| SRD-GUI-042.002 | FO-GUI-042 | Must | General holds name, description, timeframe, trading style and Assign Users. | — | General page | Style ticks and Assign Users keep today's admin-preset rules | Implemented |
| SRD-GUI-042.003 | FO-GUI-042 | Must | Screeners holds the builder and preview; AI Ranking holds the enable tick, Top N, provider, model, query and Validate; AI Context holds the context ticks and red-flag note. | — | pages | AI fields and context ticks are disabled, not hidden, while AI Ranking is off | Implemented |
| SRD-GUI-042.004 | FO-GUI-042 | Should | Each list item shows a one-line summary that updates when its fields change. | page fields | summary text | e.g. "Daily · Swing", "1 group · AND", "Top 5 · claude-opus-5-5", "7 data · 2 top picks"; "Off" when AI is off | Implemented |
| SRD-GUI-042.005 | FO-GUI-042 | Should | Each list item shows a dot: green when set, amber when something is missing, grey when off. | page fields | dot state | Amber: no name, no screener, or AI on with no model; amber only warns, Save checks stay as today | Implemented |
| SRD-GUI-042.006 | FO-GUI-042 | Must | Saving gives the same preset as before for the same choices. | page fields | saved preset | Existing widget names and populate, build and validate steps unchanged | Implemented |
| SRD-GUI-042.007 | FO-GUI-042 | Must | Trading Style allows only one choice; ticking one unticks the others. | tick | trading style | None ticked stays valid; an old preset with several opens with the first (Swing, Day, Position); changes SRD-SCR-007.011 "check multiple" (user, 2026-11-19) | Implemented |

## FO-GUI-043 — Screener Focus Layout

Phase 1 = .001–.006 (left pane). Phase 2 = .007–.010 (right side).

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-043.001 | FO-GUI-043 | Must | The left pane shows one open preset as a card with its ranked stocks under it and the other presets as folded rows below. | preset click | open card | 300 px pane; clicking a folded row opens it and folds the current one; last open preset is saved and reopened | Replaced by SRD-GUI-044.007 (user, 2026-11-19) |
| SRD-GUI-043.002 | FO-GUI-043 | Must | The card header shows the preset name, type and run-mode pills, Run now, a ⋯ menu, the run stepper and Sort. | — | card header | ⋯ menu holds Export CSV, Quick test and AI transcript; each works as today (SRD-GUI-022.006, .009, .010) | Replaced by SRD-GUI-044.007 (user, 2026-11-19) |
| SRD-GUI-043.003 | FO-GUI-043 | Must | Each stock row shows a tier colour bar, symbol, score, company, rules passed and red flag count; clicking it shows the stock on the right. | row click | selected stock | Selected row in accent colour; a preset with no run shows "No runs yet — press Run now" | Replaced by SRD-GUI-044.007 (user, 2026-11-19) |
| SRD-GUI-043.004 | FO-GUI-043 | Should | The search box and All, Swing, Day, Position filter sit above the folded rows and filter them. | text, chip | shown presets | Same matching as today (SRD-GUI-022.007); the open preset stays shown | Replaced by SRD-GUI-044.007 (user, 2026-11-19) |
| SRD-GUI-043.005 | FO-GUI-043 | Should | A hide button folds the left pane to a thin strip, and a show button brings it back. | button click | pane shown or hidden | Choice is saved and kept after restart | Replaced by SRD-GUI-044.007 (user, 2026-11-19) |
| SRD-GUI-043.006 | FO-GUI-043 | Must | The top page toolbar and the List and Cards switch are removed, and the right side shows only the selected stock. | — | right side | Replaces SRD-GUI-022.001, .003 and .008; right-click menu on the card and folded rows keeps today's preset actions | Implemented |
| SRD-GUI-043.007 | FO-GUI-043 | Must | The stock header shows symbol, tier and context chips, a company, sector and score line, previous and next stock, Open in Charts and Add to watchlist. | selected stock | header | Previous and next follow the left list order and stop at the ends | Implemented |
| SRD-GUI-043.008 | FO-GUI-043 | Must | A plan strip under the header shows Stop, Entry, Target and Reward : risk in four cells. | selected stock | plan strip | Same values and R:R rule as today (SRD-GUI-022.005) | Implemented |
| SRD-GUI-043.009 | FO-GUI-043 | Must | The chart fills the height between the plan strip and the tabs. | selected stock | chart | Same compact chart and plan lines as today | Implemented |
| SRD-GUI-043.010 | FO-GUI-043 | Must | Tabs AI reasoning, Rules, News, Fundamentals and Bull vs bear show one detail section at a time. | tab click | shown section | Red flags in Rules, analyst changes in Fundamentals, web research in News; a tab with no data is greyed out | Implemented |
| SRD-GUI-043.011 | FO-GUI-043 | Should | The user can drag the bar above the volume strip to change its height; the height is kept. | drag | volume height | 40 px up to 60% of the chart; same height in every candle chart | Implemented |
| SRD-GUI-043.012 | FO-GUI-043 | Should | The user can drag the bar between the chart and the detail tabs to change the tabs height; the height is kept. | drag | tabs height | 110 px up to 70% of the detail area; default 200 px; the chart takes the rest | Implemented |

## FO-GUI-044 — Screener Preset Tree

One phase (left pane).

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-044.001 | FO-GUI-044 | Must | The left pane shows folders Swing, Day and Position for my presets and Ready-made for admin presets, each with a preset count. | folder click | folder open or closed | Empty folders hidden; open or closed state saved and kept after restart | Implemented |
| SRD-GUI-044.002 | FO-GUI-044 | Must | Clicking a preset opens it in place with its stocks under it, and the preset that was open closes. | preset click | open preset | Last open preset saved and reopened; closed rows show last run date and matches | Implemented |
| SRD-GUI-044.003 | FO-GUI-044 | Must | The open preset row shows its run type, run date and stock count (e.g. "Manual · Nov 19 · 3 matches"), Run and a ⋯ menu; lines under it hold the run stepper, Sort and the type and run-mode tags. | — | open preset rows | ⋯ menu as SRD-GUI-043.002; right-click on any preset row keeps Edit, Duplicate and Delete; reopened 2026-11-23 by user request: run type and date added | Implemented |
| SRD-GUI-044.004 | FO-GUI-044 | Must | Each stock row shows symbol, company, a score bar in tier colour and the red flag count; clicking it shows the stock on the right. | row click | selected stock | Tree guide lines; selected row gets an accent edge; no-run text as SRD-GUI-043.003 | Implemented |
| SRD-GUI-044.005 | FO-GUI-044 | Should | The header holds Search, New preset and Collapse all; Search shows a box that filters presets and opens folders with matches. | text | shown presets | Esc or Search again hides and clears the box; Collapse all closes every folder | Implemented |
| SRD-GUI-044.006 | FO-GUI-044 | Should | A status line at the bottom shows the open preset's last run time and matches, or the run progress. | run | status line | Same text as today's run line | Implemented |
| SRD-GUI-044.007 | FO-GUI-044 | Must | The hide panel button and thin strip, the style chips and the open preset card are removed. | — | — | Replaces SRD-GUI-043.001–.005 | Implemented |
| SRD-GUI-044.008 | FO-GUI-044 | Should | The type and run-mode tags (Weighted, Auto run) show in the bottom status line, not on the preset row. | open preset | status line | Same tag texts as today | Implemented |
| SRD-GUI-044.009 | FO-GUI-044 | Should | The user can drag the left panel's right edge to set its width; the width is kept after restart. | drag | panel width | 300 px to 600 px; default 380 px | Implemented |
| SRD-GUI-044.010 | FO-GUI-044 | Must | Several presets can be open at once, each showing its latest run's stocks; the last clicked one is active. | preset or stock click | open presets, active preset | Only the active row shows Run and ⋯; header date and status line follow it; open presets and the active one kept after restart; changes "the preset that was open closes" in SRD-GUI-044.002 | Implemented |

## FO-GUI-045 — Chart Plan Strategy

One phase. No engine change: uses the existing include scope, rex count and percent stop and target.

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-045.001 | FO-GUI-045 | Must | Send to Execution with a valid long plan adds the pick and saves the strategy "Chart plan - SYM" for that stock only. | Entry, Stop, Target | strategy row | Auto, no approval, running, long, Positional, trades once; no valid plan adds the pick only | Implemented |
| SRD-GUI-045.002 | FO-GUI-045 | Must | The strategy buys when a 3-minute candle closes above Entry, on today's date only. | 3m close | entry signal | 09:30–16:00 New York, Mon–Fri | Implemented |
| SRD-GUI-045.003 | FO-GUI-045 | Must | Stop and target are saved as percent of the buy price, measured from the plan Entry. | plan | stop %, target % | Size = Inspector risk size as a whole capital percent, 1–100 | Implemented |
| SRD-GUI-045.004 | FO-GUI-045 | Must | Sending again replaces the stock's chart plan, unless its trade is open. | resend | strategy row or message | Message "SYM already has an open chart plan trade" | Implemented |
| SRD-GUI-045.005 | FO-GUI-045 | Must | A chart plan is removed when its trade closes, when its pick is removed, or at the next start after its day. | close, remove, start | — | Never removed while its trade is open; trade count cleared; Strategies tab reloads | Implemented |
| SRD-GUI-045.006 | FO-GUI-045 | Must | Send without Entry, Stop and Target, or with Stop not below Entry and Target, shows a warning and sends nothing. | click | warning | "Set Entry, Stop and Target with Edit first" / "Stop must be below Entry and Target above Entry"; changes "no valid plan adds the pick only" in SRD-GUI-045.001 and SRD-GUI-026.010 | Implemented |
| SRD-GUI-045.007 | FO-GUI-045 | Must | The Inspector Shares row shows the shares the available capital buys at Entry (Max Capital minus open trades) and their cost; Edit can change the shares. | plan, available capital | shares, cost | The shares box cannot go above the available size; replaces the 1% risk size of SRD-GUI-026.006 and SRD-GUI-045.003 | Implemented |
| SRD-GUI-045.008 | FO-GUI-045 | Must | Send buys exactly the shown shares; with no capital available it shows "No capital available for this trade" and sends nothing. | shares | strategy with a fixed share count | Uses SRD-EXE-017.028; the engine still never buys more than the free capital | Implemented |

## FO-GUI-046 — Custom Indicators Screen

Builds on FO-EXE-022. Every popup row comes from the indicator file; the screen adds nothing of its own.

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-046.001 | FO-GUI-046 | Must | The trigger condition popup lists the custom indicators after the built-in ones. | loaded plugins | indicator list | Refused plugins are not listed | Implemented |
| SRD-GUI-046.002 | FO-GUI-046 | Must | Picking a custom indicator builds one popup row per entry of its `parameters`, with the same order, label, limits and default. | `parameters` | popup rows | `Number` gives a number box with its limits; `Input` gives a dropdown of its options | Implemented |
| SRD-GUI-046.003 | FO-GUI-046 | Must | Settings gains an Indicators section that lists the indicators (shared by all users) with name, version and status. | plugin folder | list | Status is Loaded, or Refused with its reason | Implemented |
| SRD-GUI-046.004 | FO-GUI-046 | Must | Import picks a `.py` file, warns that it runs code on this PC, and adds it only when the plugin check passes. | file | added indicator, or reason | Uses the checks of SRD-EXE-022.005–.007 | Implemented |
| SRD-GUI-046.005 | FO-GUI-046 | Must | Export saves a copy of an indicator file, Reload re-reads all files, and Remove asks first and names the strategies that use it. | selected indicator | file copy, reloaded list, removed file | Remove of a used indicator also stops those strategies | Implemented |
| SRD-GUI-046.006 | FO-GUI-046 | Should | Check runs the indicator on a chosen S&P 500 stock's Backtest Data and shows its last 20 values and debug values. | indicator, stock | values table | Same check as SRD-EXE-022.007 | Implemented |
| SRD-GUI-046.007 | FO-GUI-046 | Should | New indicator creates a project folder with an example indicator, a test file and VS Code settings, and opens it in VS Code when installed. | name | project folder | Shows the folder instead when VS Code is not found | Implemented |
| SRD-GUI-046.008 | FO-GUI-046 | Should | A new project holds a `CLAUDE.md` guide with the indicator rules, the built-in names and the exact check command. | name | guide file | Lets an AI helper write and check the indicator | Implemented |
| SRD-GUI-046.009 | FO-GUI-046 | Should | New indicator lists the user's projects to open, and also creates a new one. | user's projects | opened or new project | Opens in VS Code, or shows the folder | Implemented |
| SRD-GUI-046.010 | FO-GUI-046 | Should | Each project holds the API guide as text (`USSWING_API.md`) and as a web page (`USSWING_API.html`); Help opens the page in the browser. | — | guide, web page | Recipes in it pass the import check | Implemented |
| SRD-GUI-046.011 | FO-GUI-046 | Should | Opening a project adds any missing guide and VS Code files. | project folder | added files | Never changes the user's code or own settings | Implemented |
| SRD-GUI-046.012 | FO-GUI-046 | Could | Each project recommends the Python and Claude Code VS Code extensions. | — | `.vscode/extensions.json` | VS Code offers to install them | Implemented |
| SRD-GUI-046.013 | FO-GUI-046 | Should | Set up Python makes one shared Python environment with pandas, numpy and pytest and points every project at it. | Python 3.10+ on the PC | environment, project settings | Plain message with the download link when no Python is found | Implemented |

---

## FO-GUI-047 — Universe Membership Dates

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-047.001 | FO-GUI-047 | Should | Settings → Universe shows Added and Left columns for each S&P 500 stock. | full stock list | two date columns | Dates as DD-MM-YYYY; a missing date shows "—" | Implemented |
| SRD-GUI-047.002 | FO-GUI-047 | Should | Stocks that left the index stay in the Universe table, greyed out, after the current stocks. | full stock list | greyed rows | The stock count counts current members and says how many left | Implemented |

## FO-GUI-048 — Dashboard Market Page

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-GUI-048.001 | FO-GUI-048 | Must | The KPI strip starts with Trading and Market chips; Market swaps the area under the strip for the Market page. | chip click | shown page | KPI strip stays on both; Comfort/Compact and Performance hide on Market; last page remembered | Implemented |
| SRD-GUI-048.002 | FO-GUI-048 | Should | A Breadth Heat Calendar shows, per sector, the % of its current S&P 500 stocks closing above their 20-day average for the last 40 sessions. | daily closes, stock sectors | 11 rows × 40 squares, latest % per row | Red 0% to green 100%; a stock with under 20 closes is left out that day; hover shows date, % and stock count | Implemented |
| SRD-GUI-048.003 | FO-GUI-048 | Should | A Rotation Map plots each sector ETF by trend and momentum against RSP with its last 10 sessions as a trail. | ETF and RSP daily closes | dots, trails, 4 quadrants | Ratio smoothed over 5 sessions; trend = 100 × ratio ÷ its 20-session mean; momentum = 100 × trend ÷ trend 5 sessions before; ETF with too few closes left out | Implemented |
| SRD-GUI-048.004 | FO-GUI-048 | Should | Play steps the Rotation Map through its 10 sessions; a slider picks one session. | click, drag | map at that session, date label | Play from the first session; a second click pauses | Implemented |
| SRD-GUI-048.005 | FO-GUI-048 | Should | The Market page shows the sector move bars against RSP with 1W, 1M and 3M chips. | range chip | ranked bars | Same as SRD-GUI-025.022 | Implemented |
| SRD-GUI-048.006 | FO-GUI-048 | Must | Market views load from the candle database when the Market page opens and after each candle update. | candle database | refreshed views | Not on live ticks; a message shows when there are no candles | Implemented |
| SRD-GUI-048.007 | FO-GUI-048 | Should | The calendar shows each session's day number under its column and the month name under the first session of each month. | sessions | date row | Narrow columns show every 2nd or 5th day | Implemented |
| SRD-GUI-048.008 | FO-GUI-048 | Should | The Trading page's right tile shows only Market Watch and Strategy P&L; sector bars show only on the Market page. | — | two chips | Supersedes the Sector Rotation tab of SRD-GUI-025.021 and its place in SRD-GUI-025.022 | Implemented |
