# Software Requirement Document — Screener (SCR)

**Document ID:** SRD-SCR
**Version:** 2.6.0
**Traces To:** FO-SCR v2.2.0
**Status:** Draft
**Last Updated:** 2026-11-18
> Note 2026-11-19: SRD-SCR-007.011 "Creator can check multiple" is changed by SRD-GUI-042.007 — one trading style only (user request).
> v2.13.0: SRD-SCR-015.018–.019 added and approved by user 2026-11-30 (chat) — Breakdown (N-bar low) rule and RS Index "at most" for short screeners.
> v2.12.2: SRD-SCR-020.001–.009 Implemented (RN-SCR-2.13.0-20261118).
> v2.12.1: FO-SCR-018 and SRD-SCR-020.001–.009 approved by user 2026-11-18.
> v2.12.0: FO-SCR-018 Section 20 added as Draft — AI Ranking company data and bull vs bear review (phase 3); user request 2026-11-18.
> v2.11.1: FO-SCR-017 and SRD-SCR-019.001–.007 approved by user 2026-11-18 and Implemented (RN-SCR-2.12.0-20261118).
> v2.11.0: FO-SCR-017 Section 19 added as Draft — AI Ranking news tone and web research (phase 2); user request 2026-11-18.
> v2.10.1: FO-SCR-016 and SRD-SCR-018.001–.007 approved by user 2026-11-18 and Implemented (RN-SCR-2.11.0).
> v2.10.0: FO-SCR-016 Section 18 added as Draft — AI Ranking stock context Phase 1 (earnings, sector, regime, red flags); user request 2026-11-18.
> v2.9.1: SRD-SCR-013.010–.011 approved by user 2026-11-18 and Implemented (RN-SCR-2.10.0).
> v2.9.0: SRD-SCR-013.010–.011 added as Draft — AI Provider choice (OpenRouter or Claude Code CLI) for AI ranking; user request 2026-11-18.
> v2.8.1: SRD-SCR-017.017–.018 approved by user 2026-11-18 and Implemented (RN-SCR-2.9.0).
> v2.8.0: SRD-SCR-017.017–.018 added as Draft — tabbed Acc / Dist settings with tips and a rules level; user request 2026-11-18.
> v2.7.1: SRD-SCR-017.014–.016 approved by user 2026-11-18 and Implemented (RN-SCR-2.8.0).
> v2.7.0: SRD-SCR-017.014–.016 added as Draft — Acc / Dist move rule (stock's own move or fixed %); user request 2026-11-18.
> v2.6.0: SRD-SCR-013.009 added — AI trade plan fields (`ai_plan`) for the screener result views (FO-GUI-022); approved by user 2026-10-23.
> v2.5.0: SRD-SCR-016.018 added — Fibonacci retracement Sell / Buy patterns; user request 2026-10-22; Implemented (RN-SCR-2.5.0).
> v2.4.0: SRD-SCR-016.016 (Double Top + Double Top Pullback) and SRD-SCR-016.017 (Double Bottom breakout-within) added; user request 2026-10-22; Implemented (RN-SCR-2.4.0).
> v2.3.0: SRD-SCR-014.008 added — CustomAIModel persistent store (FO-SCR-012).
**Project:** US Swing Trading System

---

## Compact Format Key

| Column | Meaning |
|---|---|
| P | Priority: **Must** / Should / Could |
| Status | Draft / Approved / Implemented / Verified / Reopen |
| In | Primary inputs |
| Out | Primary outputs / side-effects |

---

## Section 1: Preset Model & Data Structures (FO-SCR-001)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-001.001 | FO-SCR-001 | Must | `Preset` dataclass with fields: `id`, `name`, `description`, `preset_type` (Literal["Composite", "Weighted"]), `created_by`, `is_admin`, `is_shared`, `assigned_to`, `trading_styles`, `created_at`, `updated_at`, `enabled` (bool). For Composite: `groups` (list of ScreenerGroup). For Weighted: `screeners` (flat list), `weights`, `threshold`. Serializable to/from JSON. | user input or JSON | `Preset` instance | All required fields must be validated; unknown fields rejected on load | Approved |
| SRD-SCR-001.002 | FO-SCR-001 | Must | `ScreenerGroup` dataclass (for Composite presets): `id`, `logic` (Literal["AND", "OR"]), `screeners` (list of ScreenerRef). | user input | `ScreenerGroup` instance | Group IDs must be unique per preset | Approved |
| SRD-SCR-001.003 | FO-SCR-001 | Must | `ScreenerRef` dataclass: `screener_id`, `screener_type`, `enabled`, `config` (dict), `weight` (for weighted only). | user input | `ScreenerRef` instance | Config must be validated against screener type; unknown keys rejected | Approved |
| SRD-SCR-001.004 | FO-SCR-001 | Must | `Preset.to_dict()` serializes to JSON-compatible dict (all dates ISO-8601 strings). Round-trip: `Preset.from_dict(preset.to_dict())` must produce equal instance. | `Preset` instance | `dict` | No data loss; enums serialized as strings | Approved |
| SRD-SCR-001.005 | FO-SCR-001 | Must | `Preset.validate()` checks: preset_type matches structure (Composite has groups, Weighted has screeners+weights+threshold); all screener IDs registered in ScreenerRegistry; weights sum to 1.0 (weighted); threshold in [0, 1]. Raises `PresetValidationError` if invalid. | `Preset` instance | validation result | Validation occurs on load and before save | Approved |
| SRD-SCR-001.006 | FO-SCR-001 | Must | Composite preset result includes: `{symbol: {passed: bool, score: float, matching_groups: [group_ids], details: {screener_id: passed/score}}}`. A symbol passes if ANY group passes entirely (all screeners in group pass AND logic). | execution output | result dict | Score is average of passing group scores | Approved |
| SRD-SCR-001.007 | FO-SCR-001 | Must | Weighted preset result includes: `{symbol: {passed: bool, score: float, details: {screener_id: score}}}`. Score = Σ(screener_score × weight) / Σ(weights). Symbol passes if score ≥ threshold. | execution output | result dict | Disabled screeners excluded from calculation | Approved |
| SRD-SCR-001.008 | FO-SCR-001 | Must | Preset config is **JSON only** — stored in `~/.usswing/screener_results/presets_admin/{id}.json` (admin) or `~/.usswing/screener_results/presets_user/{user_id}/{id}.json` (user). No YAML, no Python dataclass files. | preset definition | JSON file | File permissions: world-readable (admin), user-readable (user presets) | Approved |
| SRD-SCR-001.009 | FO-SCR-001 | Must | `Preset` dataclass includes `trading_styles: list[Literal["swing", "day", "position"]]` field. Default: `[]` (empty list = untagged; visible to all users regardless of style filter). Preset creator sets this when creating or editing. Serialized as a JSON array of strings. `Preset.validate()` rejects unknown style values. | user input | `Preset` instance | Valid values: `"swing"`, `"day"`, `"position"`. Unknown values raise `PresetValidationError`. Empty list is valid and means no style restriction. | Approved |

---

## Section 2: Plugin-Based Screener Architecture (FO-SCR-002)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-002.001 | FO-SCR-002 | Must | `Screener` protocol (abstract base or Protocol) defines: `screener_id: str`, `screener_type: str`, `name: str`, `apply(symbols, bars, config) -> dict[str, tuple[bool, float]]`, `batch_features(symbols, bars, config) -> dict[str, dict]` (optional). | protocol definition | interface spec | All screeners must implement; batch_features defaults to empty dict | Approved |
| SRD-SCR-002.002 | FO-SCR-002 | Must | `ScreenerRegistry` class with class methods: `register(screener_id, screener_class)`, `get(screener_id) -> Screener`, `list_available() -> dict[screener_id: name]`. Thread-safe. Raises `ScreenerNotFoundError` if screener_id not found. | screener_id str | `Screener` instance or registry dict | Registry is populated at app startup with built-in screeners | Approved |
| SRD-SCR-002.003 | FO-SCR-002 | Must | `IndicatorScreener` (plugin): screener_type="indicator". Implements v1 filter logic (RSI, ATR, Range Compression, Breakout Proximity, Volume Spike). Config params match v1 ScreenerConfig. Returns identical results to v1 with same input/config. | `list[OHLCVBar]`, `dict` config | `dict[symbol: (bool, float)]` | Must use identical ATR/RSI calculation to v1 (Wilder's smoothing) | Approved |
| SRD-SCR-002.004 | FO-SCR-002 | Must | `MLScreener` (plugin): screener_type="ml". Loads trained model from config["model_path"]. Extracts features from bars. Runs inference. Returns binary pass + confidence score. | bars, config (model_path, feature_set) | `dict[symbol: (bool, float)]` | Model path must exist; missing model raises `ScreenerError`. Features cached or computed on-demand per config | Approved |
| SRD-SCR-002.005 | FO-SCR-002 | Must | `LLMClaudeScreener` (plugin): screener_type="llm_claude". Used for ranking ONLY (Stage 3), not filtering. Calls Claude API with features. Returns ranked list with scores + reasoning. Optional; enabled via preset config. | features dict, config (prompt_template, top_n) | ranked list `{symbol: score, reasoning}` | API key from env var ANTHROPIC_API_KEY; timeouts handled with fallback | Approved |
| SRD-SCR-002.006 | FO-SCR-002 | Should | `LLMLocalScreener` (plugin): screener_type="llm_local". Similar to Claude screener but uses local LLM (ollama). Stub implementation for v2.0; MVP may skip or implement as-is depending on scope. | features dict, config (model_name, endpoint) | ranked list | Requires local LLM endpoint (e.g., http://localhost:11434) | Approved |
| SRD-SCR-002.007 | FO-SCR-002 | Could | `PriceActionScreener` (plugin): `screener_id="price_action"`, `screener_type="price_action"`. Detects 5 OHLCV-based patterns, each independently toggleable: **proximity_52w_high** (close / 252-day-high ≥ `min_ratio`; empirical: George & Hwang 2004), **volume_breakout** (close > N-day high AND volume > vol_ma × multiplier; Bulkowski), **nr7_compression** (current bar range = smallest of last 7; Crabel), **ema_pullback** (close crosses above EMA(N); AQR momentum), **engulfing** (bullish engulfing candle; Tharavanij 2017). Score = `patterns_matched / patterns_enabled`. Symbol passes if `score ≥ threshold` (default 0.2). Pattern skipped silently if insufficient bars (min: 2 bars for engulfing; 7 for NR7; 21 for EMA; 22 for volume_breakout; 252 for 52w_high). | bars (list[OHLCVBar]) per symbol, config dict | `dict[symbol: (bool, float)]` | Config schema: `{"patterns": {"proximity_52w_high": {"enabled": bool, "min_ratio": float, "lookback": int}, "volume_breakout": {"enabled": bool, "lookback": int, "vol_multiplier": float}, "nr7_compression": {"enabled": bool}, "ema_pullback": {"enabled": bool, "ema_period": int}, "engulfing": {"enabled": bool}}, "threshold": float}`. Default: proximity_52w_high + volume_breakout enabled; others disabled. Symbols with <2 bars excluded from output. | Approved |
| SRD-SCR-002.008 | FO-SCR-002 | Could | `MCPScreener` (plugin): screener_type="mcp". External MCP tool integration. Delegates screening to MCP server. Stub for v2.0. | config (mcp_tool_name, params) | `dict[symbol: (bool, float)]` | MVP may skip; extensibility point for future integrations | Approved |

---

## Section 3: Three-Stage Execution Pipeline (FO-SCR-003)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-003.001 | FO-SCR-003 | Must | `PreFilter` class: Quick, single-threaded filter. Checks: price > $5, volume (from latest bar) > 1M, stock not halted. Returns filtered list of symbols. Time: <1s for 500 symbols (includes DB fetch). | 500 symbols, latest 1d bars | ~300 symbols | Hard filters; no scoring | Draft |
| SRD-SCR-003.002 | FO-SCR-003 | Must | `PresetExecutor.run_preset(preset_id, user_id, manual=False)` orchestrates 3-stage pipeline. Loads preset, validates permissions, fetches bars from DB, runs pre-filter, Stage 2 (parallel), Stage 3 (optional LLM), returns `ScreenerRunResult` with timestamp, execution_mode, results. | preset_id str, user_id str | `ScreenerRunResult` dict | Execution mode: "scheduled" or "manual" | Draft |
| SRD-SCR-003.003 | FO-SCR-003 | Must | **Stage 2: Parallel Screener Execution.** Instantiate screeners from ScreenerRegistry per preset config. CPU-bound screeners (indicator, ML) run in multiprocessing.Pool (max_workers=4). I/O-bound screeners (LLM for filtering, MCP) run in asyncio (if any; else skip asyncio). Collect results per screener. | 300 symbols, screener list | per-screener results dict | No dependencies between screeners; safe to parallelize | Draft |
| SRD-SCR-003.004 | FO-SCR-003 | Must | **Composite preset logic (Stage 2).** For each symbol, check each group: group passes if ALL screeners in group pass (AND). Preset passes if ANY group passes (OR). Assign score as average of passing group scores. Include `matching_groups` in result. | per-screener results | composite result dict | Short-circuit evaluation: skip remaining groups if one passes | Draft |
| SRD-SCR-003.005 | FO-SCR-003 | Must | **Weighted preset logic (Stage 2).** For each symbol, sum weighted scores: Σ(score_i × weight_i) / Σ(weights). Symbol passes if combined score ≥ threshold. Include individual scores in details. | per-screener results, weights | composite result dict | Disabled screeners have weight 0 (excluded from sum) | Draft |
| SRD-SCR-003.006 | FO-SCR-003 | Must | **Stage 3: Optional LLM Ranking.** If preset includes LLM screener (screener_type="llm_claude" or "llm_local"), execute this stage. (1) Extract features (batch) from symbols that passed Stage 2 (~20 symbols). (2) Cache features per symbol per day. (3) Call LLM with feature-rich prompt. (4) Parse ranking response. (5) Return top-N (e.g., top-5). On LLM error/timeout (>30s): fallback to unranked Stage 2 results, emit warning. | Stage 2 results (~20 symbols), preset config | ranked list or unranked fallback | Features cached for 24h; miss = recompute | Draft |
| SRD-SCR-003.007 | FO-SCR-003 | Must | `ScreenerRunResult` dataclass: `preset_id`, `preset_type`, `run_timestamp` (ISO-8601), `execution_mode` (Literal["scheduled", "manual"]), `total_symbols_screened`, `symbols_after_prefilter`, `passed_count`, `results` (list of symbol result dicts), `llm_ranking` (optional). | execution output | result object | Serializable to JSON | Draft |
| SRD-SCR-003.008 | FO-SCR-003 | Should | Execution time targets: Stage 1 <1s, Stage 2 <30s, Stage 3 (if enabled) <2s. Total <2min for full S&P 500. Monitor and log times per stage for performance tuning. | timing checkpoints | log entries | Times are informational; no hard timeout enforced | Draft |

---

## Section 4: Hybrid Execution Modes (FO-SCR-004)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-004.001 | FO-SCR-004 | Must | `ScreenerScheduler` class: manages cron jobs for presets. Methods: `schedule(preset_id, user_id, cron_expr)`, `unschedule(preset_id)`, `get_schedule(preset_id) -> str`, `start()` (begin listening). Uses APScheduler or similar library for cron. | cron expression (e.g., "0 8 * * 1-5"), preset_id, user_id | cron job registered | Cron evaluated in EST timezone; default "0 8 * * 1-5" (08:00 EST, Mon–Fri) | Draft |
| SRD-SCR-004.002 | FO-SCR-004 | Must | On scheduled trigger (cron fires), invoke `PresetExecutor.run_preset(preset_id, user_id, manual=False)`. Execution mode is "scheduled". On completion, save result to file and emit event for GUI refresh. | cron trigger | result file, event | Trigger must occur within 10s of configured time | Draft |
| SRD-SCR-004.003 | FO-SCR-004 | Must | On-demand manual trigger: User clicks "Run Screener Now" in GUI. Invoke `PresetExecutor.run_preset(preset_id, user_id, manual=True)`. Execution mode is "manual". Allow multiple manual runs per day; each overwrites same-day result file (timestamp updated). | GUI button click, preset_id, user_id | result file, GUI update | Overwrites prior same-day result for same preset_id | Draft |
| SRD-SCR-004.004 | FO-SCR-004 | Must | Result file path: `~/.usswing/screener_results/preset_{preset_id}/{date_YYYY_MM_DD}.json`. File created within 100ms of run completion. File permissions: 0644 (world-readable). File contains full `ScreenerRunResult` serialized to JSON. | execution output | file | One file per preset per date; subsequent same-date runs overwrite | Draft |
| SRD-SCR-004.005 | FO-SCR-004 | Must | Scheduled cron expressions persisted to config file: `~/.usswing/screener_schedules.json`. Format: `{preset_id: cron_expr}`. Load on app startup; resume listening. | schedule changes | config file | Atomically write (temp file + rename) to avoid corruption | Draft |
| SRD-SCR-004.006 | FO-SCR-004 | Should | Emit events for GUI: `screener_run_started(preset_id)`, `screener_run_completed(preset_id, result)`. GUI listens and updates results table, progress indicator. | execution lifecycle | GUI signals | Events are queued; GUI processes at 100ms intervals max | Draft |
| SRD-SCR-004.007 | FO-SCR-004 | Must | With the daily scheduler on, between 09:00 and 09:30 ET, auto-run every assigned preset whose latest result was not made on the last trading day's candles, only after a fresh candle check confirms candles are up to date. | scheduler flag, assigned presets, latest results, fresh candle status | `execution_mode="scheduled"` results, one at a time | Never uses the cached candle status; candles behind → no run and one warning per day; never while a run is active | Implemented |
| SRD-SCR-004.008 | FO-SCR-004 | Must | `ScreenerResultsStorage.load_for_execution(preset_id: str, prefer_scheduled: bool = True) -> ScreenerRunResult \| None` — loads today's result for the given preset. If `prefer_scheduled=True`: loads the result only if `execution_mode == "scheduled"`, returns `None` otherwise. If `prefer_scheduled=False`: loads the most recent result for today regardless of `execution_mode`, returns `None` if absent. Date compared against today in local timezone. Never raises; returns `None` on missing or corrupted file. This is the contract method for the Execution module to call when deciding which stock list to use. | preset_id, prefer_scheduled flag | `ScreenerRunResult` or `None` | Does not trigger a run; read-only access | Draft |
| SRD-SCR-004.009 | FO-SCR-004 | Must | Every saved `ScreenerRunResult` records `candle_date`, the last daily candle date of the data it screened. | candle DB at run start | `candle_date` "YYYY-MM-DD" or `None` | Files saved before this field load with `None`, which never counts as up to date | Implemented |

---

## Section 5: Preset Management & Permissions (FO-SCR-005)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-005.001 | FO-SCR-005 | Must | `PresetManager` class: manages preset CRUD + permissions. Storage: admin presets in `~/.usswing/screener_results/presets_admin/`, user presets in `~/.usswing/screener_results/presets_user/{user_id}/`. | user operations | preset files | Atomic file operations (temp + rename) | Draft |
| SRD-SCR-005.002 | FO-SCR-005 | Must | `PresetManager.create_preset(preset: Preset, user_id: str) -> str` returns preset_id. Validates preset (FO-SCR-001 fields). For admin presets: user must be admin. For user presets: set `created_by=user_id`, `is_admin=False`. | `Preset`, user_id | preset_id str | Preset ID is UUID or user-friendly slug; must be globally unique | Draft |
| SRD-SCR-005.003 | FO-SCR-005 | Must | `PresetManager.load_preset(preset_id: str, user_id: str) -> Preset` loads and deserializes from file. Checks permissions: if preset is user-owned, only creator can load unless shared. If preset is admin, all users can load. Raises `PresetAccessDenied` if not permitted. | preset_id, user_id | `Preset` | JSON deserialization with schema validation | Draft |
| SRD-SCR-005.004 | FO-SCR-005 | Must | `PresetManager.list_admin_presets(style_filter: str \| None = None) -> list[Preset]` returns all admin presets. If `style_filter` is given, include only presets where `style_filter in preset.trading_styles` OR `preset.trading_styles` is empty (untagged presets are always visible). `PresetManager.list_user_presets(user_id: str, style_filter: str \| None = None) -> list[Preset]` returns user's own presets + shared presets in `assigned_to`; same `style_filter` logic applies. | user_id, optional style_filter str | list of `Preset` | Returns metadata only (no full screener configs); lazy-load on demand. Invalid style_filter value raises `ValueError`. | Approved |
| SRD-SCR-005.005 | FO-SCR-005 | Must | `PresetManager.update_preset(preset_id: str, preset: Preset, user_id: str) -> None` updates existing preset. Only creator (or admin) can update. Re-validate preset before save. Raise `PresetAccessDenied` if not permitted. Update `updated_at` timestamp. | preset_id, preset object, user_id | updated file | Atomic write | Draft |
| SRD-SCR-005.006 | FO-SCR-005 | Must | `PresetManager.delete_preset(preset_id: str, user_id: str) -> None` deletes preset file. Only creator (or admin) can delete. Also delete associated result files (entire `preset_{id}/` directory). Raise `PresetAccessDenied` if not permitted. | preset_id, user_id | file deleted | Deletion is permanent; no trash/undo | Draft |
| SRD-SCR-005.007 | FO-SCR-005 | Must | `PresetManager.grant_access(preset_id: str, user_ids: list[str], user_id: str) -> None` adds user_ids to `preset.assigned_to`. Only preset creator or admin can grant. Does not require target users to accept; access is granted immediately. Raise `PresetAccessDenied` if not permitted. | preset_id, user_ids, requestor_id | preset.assigned_to updated | Users in assigned_to can load/run the preset, not edit | Draft |
| SRD-SCR-005.008 | FO-SCR-005 | Must | `PresetManager.revoke_access(preset_id: str, user_id_to_revoke: str, requestor_id: str) -> None` removes user_id_to_revoke from `preset.assigned_to`. Only preset creator or admin can revoke. Raise `PresetAccessDenied` if not permitted. | preset_id, user_id, requestor_id | preset.assigned_to updated | Once revoked, user cannot load preset | Draft |

---

## Section 6: LLM Ranking & Cost Tracking (FO-SCR-006)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-006.001 | FO-SCR-006 | Must | `LLMClaudeScreener.batch_features(symbols, bars, config)` extracts features (batch, not per-symbol) from top-N symbols (~20). Features: price, trend (up/down/neutral), RSI, ATR, 52w high/low distance, support/resistance, volume trend. Return `dict[symbol: {feature_name: value}}`. | bars dict, symbols | features dict | No API call in this method; features computed from bars only | Draft |
| SRD-SCR-006.002 | FO-SCR-006 | Must | `FeatureCache` class: caches extracted features per symbol per day (key: `"{date}_{symbol}"`). TTL: 24 hours. `get(date, symbol) -> dict or None`, `set(date, symbol, features)`, `clear_expired()`. Auto-cleanup on retrieval. | feature dict, symbol, date | cached features or cache miss | Cache stored in `~/.usswing/screener_cache/features_{date}.json` | Draft |
| SRD-SCR-006.003 | FO-SCR-006 | Must | `LLMClaudeScreener.apply()` for ranking (Stage 3): (1) Calls `batch_features()` to extract. (2) Checks `FeatureCache`; if hit, use cached. If miss, compute and cache. (3) Call Claude API with prompt: "Rank these {len(symbols)} stocks by swing trading setup quality. Return ranked list with scores 0–1 and brief reasoning." (4) Parse response. (5) Return `{symbol: (True, score)}` for all ranked symbols. | features, symbols, config | ranked dict | API call made once per preset per day (batch) | Draft |
| SRD-SCR-006.004 | FO-SCR-006 | Must | `APIUsageTracker` class: logs each Claude API call with tokens_input, tokens_output, cost_usd (calculated). Stores in `~/.usswing/screener_api_usage.json` with entries: `{date, preset_id, tokens_in, tokens_out, cost}`. Accumulate monthly cost. Emit WARNING if monthly cost exceeds threshold (default $50). | API call details | usage log, alert | Tokens calculated from Claude response metadata; cost = (tokens_in * 0.003 + tokens_out * 0.009) / 1000 USD (Sonnet rates; configurable) | Draft |
| SRD-SCR-006.005 | FO-SCR-006 | Must | `PresetExecutor.run_preset()` catches Claude API errors (timeout >30s, rate limit, auth error). On error: skip LLM ranking, emit WARNING log "LLM ranking failed: {error}. Continuing with Stage 2 results (unranked)." Preset completes successfully with Stage 2 results. | API call error | fallback completion, warning log | Fallback is deterministic (Stage 2 results); no silent failure | Draft |
| SRD-SCR-006.006 | FO-SCR-006 | Must | LLM ranking is **optional per preset**: preset config includes `enable_llm_ranking: bool` (default False). Only run Stage 3 if `enable_llm_ranking=True` AND preset includes LLM screener. If disabled, skip Stage 3 entirely. | preset config | execution flow | Stage 2 results returned directly if disabled | Draft |
| SRD-SCR-006.007 | FO-SCR-006 | Must | Cost threshold and API rates configurable via `config/settings.py`: `llm_cost_threshold_monthly_usd`, `llm_cost_input_per_1k_tokens`, `llm_cost_output_per_1k_tokens`. | config file | cost tracking | Rates default to Claude Sonnet pricing; updated manually on price changes | Draft |

---

## Section 7: GUI Preset Builder (FO-SCR-007)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-007.001 | FO-SCR-007 | Must | GUI **Screener Panel** includes: (1) Preset dropdown (Admin Presets, User Presets, "Create New"). (2) "Run Now" button. (3) Results table (symbol, score, details, optional ranking). (4) Status bar ("Run completed at HH:MM:SS", "Running...", errors). | user interactions | GUI updates, preset execution | Panel is 5th main nav tab (after Dashboard, Screener, Execution, Chart, Settings) | Draft |
| SRD-SCR-007.002 | FO-SCR-007 | Must | Preset builder (modal or side panel): Drag-and-drop **add/remove screeners**. For Composite: groups visible; toggle AND/OR per group. For Weighted: flat list of screeners. Each screener has collapsible config panel (params: RSI range, ATR period, weight, threshold, etc.). | user drag-drop, form input | preset structure, JSON file saved | Builder uses drag-drop library (e.g., react-beautiful-dnd or vanilla JS) | Draft |
| SRD-SCR-007.003 | FO-SCR-007 | Must | Preview pane in builder: Real-time display of preset structure and logic. Example: "Group 1 (AND): RSI + ATR \n Group 2 (OR): Volume \n Final: Group1 OR Group2". Updates on every change. | preset config | preview text | No execution; purely informational | Draft |
| SRD-SCR-007.004 | FO-SCR-007 | Must | "Save Preset" button: Validates preset (check screener IDs in registry, weights sum, etc.). On error: show inline error message (red highlight). On success: persist to JSON, close builder, show success toast. | form submission | file saved, UI feedback | Validation reuses `Preset.validate()` | Draft |
| SRD-SCR-007.005 | FO-SCR-007 | Should | "Save As" button: Clone existing preset with new name/ID. Ownership remains creator. | cloning action | new preset file | Useful for "tweak and test" workflows | Draft |
| SRD-SCR-007.006 | FO-SCR-007 | Must | Results table columns: Symbol, Score (2 decimals), Composite Logic (e.g., "G1 passed") or Weighted Score (e.g., "0.78"), Per-Screener Details (collapsible). Optional: LLM Rank (if ranking enabled). Sorting: by score desc. Pagination: top-50 results visible; horizontal scroll for detail columns. | execution result | table rendering | Colours: header dark, alternating row background, score colour-coded (red <0.3, yellow 0.3–0.7, green >0.7) | Draft |
| SRD-SCR-007.007 | FO-SCR-007 | Must | "Run Now" button triggers `PresetExecutor.run_preset()` with selected preset_id and active user_id. On click: disable button, show "Running..." spinner, disable preset dropdown. On completion (or error): re-enable controls, show results or error toast. | user click | execution flow, UI state | Client-side UI blocks for UX clarity; execution runs in background thread | Draft |
| SRD-SCR-007.008 | FO-SCR-007 | Should | Historical results selector: Date picker showing available result dates (last 30 days). Clicking date loads and displays that result in the same table. | date selection | results table refresh | Dates with results are highlighted; unavailable dates disabled | Draft |
| SRD-SCR-007.009 | FO-SCR-007 | Should | "Export CSV" button: Export current results table to CSV (symbol, score, details, ranking). Headers: Symbol, Score, Matching Groups (Composite) or Rank (LLM), Details JSON. | export action | CSV file download | Delimiter: comma; quote strings with embedded commas | Draft |
| SRD-SCR-007.010 | FO-SCR-007 | Must | **Style filter dropdown** in the Screener Panel (above the preset selector): options are "All Styles", "Swing Trading", "Day Trading", "Position Trading". Selecting a style calls `list_admin_presets(style_filter=...)` and `list_user_presets(user_id, style_filter=...)` and refreshes the preset dropdown. Default: "All Styles" (no filter). Selection is not persisted across sessions. | user dropdown selection | preset dropdown contents refreshed | Untagged presets (empty `trading_styles`) always appear regardless of filter. Style labels map to values: Swing→`"swing"`, Day→`"day"`, Position→`"position"`. | Approved |
| SRD-SCR-007.011 | FO-SCR-007 | Must | **Trading Style** section in the Preset Builder: three checkboxes — "Swing Trading", "Day Trading", "Position Trading" — mapping to `preset.trading_styles`. All unchecked = empty list (untagged). Creator can check multiple. Persisted to `preset.trading_styles` on save. Visible and editable only by the preset creator (or admin). Non-owners see the badges as read-only labels. | user checkbox interaction | `preset.trading_styles` updated on save | At least zero checked is valid; no mandatory selection. Display as badge-style labels in read-only view. | Approved |
| SRD-SCR-007.012 | FO-SCR-007 | Should | **Assign Users** section in the Preset Builder: a tokenized text input where creator types user IDs (one per token). Adding a token calls `PresetManager.grant_access(preset_id, [user_id])`. Existing `assigned_to` entries displayed as removable tags; clicking × calls `PresetManager.revoke_access(preset_id, user_id)`. Visible only when editing a user-owned preset (not admin presets). Non-owners see `assigned_to` as a read-only comma-separated list. | user text input + tag interaction | `preset.assigned_to` updated via grant_access / revoke_access | Changes to assigned_to are applied immediately on token add/remove, not deferred to Save. Invalid user IDs shown with error badge. | Approved |

---

## Section 8: Result Persistence & History (FO-SCR-008)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-008.001 | FO-SCR-008 | Must | `ScreenerResultsStorage` class: manages file I/O for results. Methods: `save_result(result: ScreenerRunResult)`, `load_result(preset_id, date) -> ScreenerRunResult`, `load_latest(preset_id) -> ScreenerRunResult`, `list_results(preset_id, limit=30) -> list[ScreenerRunResult]`. | result object, preset_id, date | file I/O, deserialized results | Storage path: `~/.usswing/screener_results/preset_{preset_id}/{date_YYYY_MM_DD}.json` | Draft |
| SRD-SCR-008.002 | FO-SCR-008 | Must | `save_result()` writes atomically: write to temp file, then rename (atomic on POSIX/Windows). File permissions 0644. Datetime formatting: ISO-8601. Raises `StorageError` on disk full or permission denied. | `ScreenerRunResult` | JSON file written | One file per preset per date; overwrites if exists | Draft |
| SRD-SCR-008.003 | FO-SCR-008 | Must | `load_result()` reads and deserializes JSON. Returns `ScreenerRunResult` with all fields. Raises `FileNotFoundError` if no result for date. Raises `JSONDecodeError` if corrupted; emit ERROR log and re-raise. | file path | `ScreenerRunResult` | Deserialization includes type conversion (strings to datetime, enums) | Draft |
| SRD-SCR-008.004 | FO-SCR-008 | Must | `list_results()` scans preset directory, returns up to `limit` results (default 30) sorted by date descending. Returns lightweight metadata only (no full screener details). Useful for GUI date picker. | preset_id | `list[{date, passed_count, timestamp}]` | Fast scan; no deserialization of details | Draft |
| SRD-SCR-008.005 | FO-SCR-008 | Must | Result files are **immutable** once written. No post-hoc edits. If user re-runs screener same date/preset, file is overwritten entirely (timestamp updated). | file semantics | read-only after write | Prevents data corruption; audit trail via filesystem timestamps | Draft |

---

## Section 9: Backward Compatibility & Migration (FO-SCR-009)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-009.001 | FO-SCR-009 | Must | On first v2 app launch, `PresetManager.migrate_v1_presets()` executes: (1) Scan all users in DB. (2) For each user with `settings_json["screener_config"]`: create private user preset "{user_name}'s v1 Settings" with equivalent v1 Indicator screener config. (3) Create admin preset "Legacy v1" with default v1 config. (4) Mark complete (flag in config). | v1 ScreenerConfig in DB | user presets created | Migration is one-time; subsequent launches skip it | Draft |
| SRD-SCR-009.002 | FO-SCR-009 | Must | v1 `ScreenerConfig` fields map 1:1 to v2 Indicator screener config. Migration uses IndicatorScreener with all v1 params (RSI, ATR, Range, Breakout, Volume) enabled. Score calculation identical to v1. Test: run v1 config on test data, verify result matches v2 IndicatorScreener result. | v1 config dict | v2 Preset with IndicatorScreener | Mapping covers all v1 fields; unknown fields logged as WARNING | Draft |
| SRD-SCR-009.003 | FO-SCR-009 | Must | v1 `ScreenerEngine` class is **removed entirely** — no backward compatibility shim. v1 code deleted from codebase. Docs reference only v2. | code cleanup | reduced codebase | Clean break; encourages users to adopt v2 | Draft |
| SRD-SCR-009.004 | FO-SCR-009 | Must | v1 results in database (screener_results table) are **kept read-only** (no deletion). GUI does not expose them; they remain for audit only. New results stored in v2 file format. | legacy data | frozen | Supports compliance/audit if needed | Draft |

---

## Section 10: Error Handling & Robustness

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-010.001 | FO-SCR-003 | Must | If symbol has no candle data (DB fetch returns empty list), skip symbol in Stage 2 with WARNING log "Symbol {symbol}: no candle data available. Skipping." Do not include in passed results. | symbol, DB query | filtered symbol list, log | Prevents crashes on missing data | Draft |
| SRD-SCR-010.002 | FO-SCR-003 | Must | If screener plugin raises exception (invalid config, insufficient data, compute error), catch and log: ERROR "Screener {screener_id} failed for symbol {symbol}: {error}". Treat as screener failure (score 0, passed=False) and continue. Emit `screener_symbol_failed` event. | exception in screener | error log, continued execution | Preset completes despite partial failures; user sees which symbols/screeners failed | Draft |
| SRD-SCR-010.003 | FO-SCR-006 | Must | If Claude API fails (timeout, rate limit, auth): log ERROR, skip LLM ranking, emit WARNING "LLM ranking unavailable; continuing with unranked results." Preset completes with Stage 2 results. | API error | fallback completion | No silent failures; user always knows LLM skipped | Draft |
| SRD-SCR-010.004 | FO-SCR-005 | Must | If PresetManager operations fail (file I/O, permission denied, invalid preset), raise custom exception (`PresetError`, `PresetAccessDenied`, `PresetValidationError`) with clear message. Caller logs and displays to user. | operation error | exception raised, user message | Prevents data corruption; clear error propagation | Draft |

---

## Section 11: Performance & Scalability

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-011.001 | FO-SCR-003 | Must | Measure and log execution time per stage: Pre-Filter, Parallel Screeners, LLM Ranking. Include in result metadata: `execution_times: {pre_filter_ms, stage2_ms, stage3_ms}`. | execution flow | result object, logs | Times informational; no enforced timeout (except LLM 30s) | Draft |
| SRD-SCR-011.002 | FO-SCR-003 | Should | Optimize multiprocessing: Use `multiprocessing.Pool(max_workers=4)` for CPU-bound screeners. Avoid spawning workers per symbol; batch by screener. | parallelization design | reduced overhead | Benchmarks: target <30s for Stage 2 on 300 symbols, 5 screeners | Draft |
| SRD-SCR-011.003 | FO-SCR-004 | Should | Cron scheduler runs in background thread; does not block GUI. Main thread processes scheduled triggers asynchronously. | concurrency design | responsive GUI | APScheduler or similar handles thread pool internally | Draft |

---

## Section 12: Requirements for FO-SCR-010 — Relative Strength vs Benchmark

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-012.001 | FO-SCR-010 | Must | `IndicatorScreener` shall compute the **RS line** for each symbol: `rs_line[t] = stock_close[t] / spy_close[t]`, normalized so `rs_line[0] = 1.0` at the start of the lookback window. RS line is computed over the last `max(rs_slope_days, 252)` trading days of 1d bars. | `price_1d` rows for the symbol and `SystemConfig.benchmark_symbol`; `rs_slope_days: int` config | `rs_line: list[float]` per symbol | Requires SPY 1d bars in `price_1d`; raises `BenchmarkDataUnavailableError` if benchmark rows are absent | Approved |
| SRD-SCR-012.002 | FO-SCR-010 | Must | `IndicatorScreener` shall compute the **RS percentile rank** for each symbol: `252d_return = (close[-1] - close[-252]) / close[-252]`; rank = `scipy.stats.percentileofscore(all_universe_252d_returns, symbol_252d_return)`. Rank is 0–100 (100 = best performer). | 1d bars for all universe symbols, last 252+ trading days | `rs_rank: float` per symbol (0.0–100.0) | Must be computed over the full universe (≥ 400 symbols with ≥ 252d of data required); raises `InsufficientUniverseDataError` if fewer than 400 qualify | Approved |
| SRD-SCR-012.003 | FO-SCR-010 | Must | `IndicatorScreener` config shall accept two new optional parameters: `rs_min_percentile: float` (default `0.0`; symbol passes if `rs_rank >= rs_min_percentile`) and `rs_slope_days: int` (default `0`; if > 0, symbol passes only if `rs_line[-1] > rs_line[-rs_slope_days]`). Both filters are applied with AND logic alongside existing indicator filters. Setting both to their defaults (`0`) disables RS filtering entirely, preserving backward compatibility with v1-migrated presets. | screener config dict | updated `ScreenerConfig` schema with new fields | Parameters are optional; absent keys use defaults; unknown keys rejected (SRD-SCR-001.003) | Approved |
| SRD-SCR-012.004 | FO-SCR-010 | Must | A new exception `BenchmarkDataUnavailableError(symbol: str)` shall be defined in `screener/screeners/indicator.py`. Raised when required benchmark 1d bars are absent from `price_1d`. Message: `f"Benchmark data for '{symbol}' is not available in price_1d. Run bootstrap_benchmark() first."` Must propagate to `PresetExecutor`, which catches it, marks the run as failed, and logs the reason. Must not silently return partial results. | missing SPY rows in `price_1d` | `BenchmarkDataUnavailableError` raised | Error must include the symbol name in the message for operability | Approved |
| SRD-SCR-012.005 | FO-SCR-010 | Should | RS rank computation (SRD-SCR-012.002) shall be computed **once per screener run** for the full universe batch using vectorized `numpy`/`pandas` operations, not per-symbol in a loop. The resulting `{symbol: rs_rank}` dict is cached in memory for the duration of the `PresetExecutor` run and reused by all screener calls within that run. | all-symbol 252d 1d bars (pre-loaded from Stage 2 bar cache) | in-memory `dict[str, float]` of RS ranks | Must complete in <2 s for 500 symbols; reuses bars already loaded for Stage 2 — no additional DB reads | Approved |

---

## Section 13: Requirements for FO-SCR-011 — AI-Assisted Stock Ranking (Phase 1)

> Note: SRD numbering here uses the **section index 13**, not the parent FO number. (Section 11 is already used by Performance & Scalability above.)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-013.001 | FO-SCR-011 | Must | `Preset` shall gain two new optional fields: `ai_query: str = ""` (1–500 chars when `enable_llm_ranking=True`; empty otherwise) and `ai_model: str = "claude-haiku-4-5-20251001"`. Both round-trip through `to_dict`/`from_dict`. `validate()` enforces length bounds when AI ranking is enabled. Existing presets without these fields load with defaults (backward compatible). | preset config / JSON | updated `Preset` instance | `ai_query` length validated only when `enable_llm_ranking=True`; `ai_model` accepted as opaque string (no enum) so future model snapshots don't require code changes | Approved |
| SRD-SCR-013.002 | FO-SCR-011 | Must | A `get_candle_data` tool definition (Anthropic `tools` schema) shall be exposed to Claude with input schema: `{symbol: str (required), timeframe: enum["1d","1w"] (required), lookback_bars: int 1–300 (required)}`. The tool description shall instruct the model to use it for examining price action, computing patterns, or assessing momentum before scoring. | none (static schema) | tool definition dict | Schema is provider-agnostic by design (identical structure works for OpenAI function calling) to enable Phase 2 portability | Approved |
| SRD-SCR-013.003 | FO-SCR-011 | Must | `CandleToolExecutor` in `screener/screeners/_tool_executor.py` routes `get_candle_data` tool calls to `DatabaseManager.fetch_bars()`. Constructor: `__init__(db: DatabaseManager, allowed_symbols: set[str], max_calls_per_symbol: int = 3)`. Method: `execute(tool_name: str, tool_input: dict[str, Any]) -> str` — validates `tool_name == "get_candle_data"`, validates `symbol` is in `allowed_symbols`, validates `timeframe ∈ {"1d","1w"}`, validates `lookback_bars ∈ [1, 300]`, increments per-symbol call counter, fetches bars, serialises to pipe-delimited compact text: header line `"SYMBOL TIMEFRAME NBARSbars"`, column header `"DATE\|O\|H\|L\|C\|VOLK"`, one row per bar (volume floor-divided by 1 000 as VOLK). | `tool_name: str`, `tool_input: dict` from provider | compact text string or JSON error string | Tool calls for symbols not in `allowed_symbols` return `{"error": "symbol_not_allowed", ...}`; calls exceeding cap return `{"error": "tool_call_cap_exceeded", ...}`; unknown tool name returns `{"error": "unknown_tool", ...}`; all errors returned to the model (never raised) so the agentic loop can continue | Approved |
| SRD-SCR-013.004 | FO-SCR-011 | Should | The per-symbol tool call cap (default 3) shall be enforced inside `CandleToolExecutor`. When exceeded for a given symbol, subsequent `get_candle_data` calls for that symbol return the `tool_call_cap_exceeded` error JSON. The provider run shall not be aborted — the model receives the error and continues to a final ranking with whatever data it has. | `tool_use` block | JSON error to model, conversation continues | Cap is per-symbol per-run (not global); allows the model to investigate ~7 symbols deeply within a 20-symbol Stage-2 result without runaway loops | Approved |
| SRD-SCR-013.005 | FO-SCR-011 | Must | `CloudAIScreener.apply()` runs a multi-turn agentic loop using the OpenAI-compatible SDK against OpenRouter (`OPENROUTER_BASE`): (1) build system prompt parameterised by `config["ai_query"]`; (2) build initial user message with pre-extracted features in compact table format for all `passing_symbols`; (3) call `client.chat.completions.create(model=config["ai_model"], tools=[GET_CANDLE_DATA_TOOL], messages=...)`; (4) while `choice.finish_reason == "tool_calls"`, route each call (`tc.function.name`, `json.loads(tc.function.arguments)`) through `CandleToolExecutor.execute()`, append assistant + tool messages, re-invoke `completions.create`; (5) on any other `finish_reason`, parse final message content for JSON array `[{symbol, score, reasoning}, ...]`; (6) return `dict[symbol -> (passed: bool, score: float)]` plus side-channels `last_reasoning: dict[str, str]` and `last_transcript: list[AITranscriptTurn]`. Legacy path (empty `ai_query`): single-shot call, no tools, expects JSON object `{symbol: score}`. | `passing_symbols`, features, config (incl. `ai_query`, `ai_model`, `db`), OpenRouter API key from OS keychain | scores dict + reasoning dict + transcript | Loop bounded by `_AGENTIC_MAX_TURNS = 8`; retry on HTTP 429/502/503/504 with delays `(1s, 3s, 7s)`; JSON parse failure → log WARNING and fall back to unranked Stage 2 results; reasoning truncated to ≤50 words | Approved |
| SRD-SCR-013.006 | FO-SCR-011 | Must | `PresetExecutor` shall pass `db: DatabaseManager` and `passing_symbols: set[str]` into the `LLMClaudeScreener.apply()` config dict at Stage 3 entry. `PresetExecutor.__init__()` shall accept the `db` handle (already available; just routed through). The `LLMClaudeScreener` constructs its own `CandleToolExecutor(db, passing_symbols, max_calls_per_symbol=3)` per run — the executor instance is single-use and not cached across runs. | Stage 2 output, executor config | enriched Stage 3 config | No change to existing screeners other than `LLMClaudeScreener`; the legacy hardcoded-prompt path is preserved when `ai_query == ""` for backward compatibility | Approved |
| SRD-SCR-013.007 | FO-SCR-011 | Must | `ScreenerRunResult.results[symbol]` shall gain an `ai_reasoning: str` field (default `""`). For each symbol that received an AI ranking in Stage 3, the field is populated with the model's reasoning string (≤50 words). For symbols that did not pass Stage 2 or for runs without AI ranking, the field is empty. The field round-trips through `ScreenerResultsStorage.save_result` / `load_result` and is included in CSV export. | Stage 3 reasoning dict | updated result JSON | Adding the field is backward-compatible with existing JSON result files: `load_result()` defaults missing keys to `""` | Approved |
| SRD-SCR-013.008 | FO-SCR-011 | Must | GUI: `_PresetBuilderDialog` shall add an `ai_query` `QLineEdit` (height `C.INPUT_H = 28`, max 500 chars, placeholder text "find bullish breakout candidates with strong momentum") inside the existing AI Ranking section, shown only when "Enable AI Ranking" is checked. `_build_preset_from_ui()` writes the line-edit text to `Preset.ai_query`; `_populate_from_preset()` reads it back. The `ScreenerPanel` results table shall add an "AI Reasoning" column showing the first 60 chars of `ai_reasoning` with the full text in `Qt.ItemDataRole.ToolTipRole`. CSV export (`_export_csv`) shall include the new column. | user input, preset state, run result | updated UI state, CSV output | Widget heights use `C.INPUT_H` constant per project convention (no hardcoded pixel heights); column is hidden if no row has non-empty `ai_reasoning` to avoid empty-column noise | Approved |
| SRD-SCR-013.009 | FO-SCR-011 | Should | The tool-augmented ranking prompt asks for optional `entry`, `stop` and `target` prices per symbol; when all three are positive numbers they are kept in `last_plan` and merged into `result.results[sym]["ai_plan"]`. | Stage 3 ranking JSON | `ai_plan` dict | All-or-nothing per symbol; missing or invalid → no `ai_plan`; old result files load unchanged | Implemented |
| SRD-SCR-013.010 | FO-SCR-011 | Must | `Preset` shall gain `ai_provider` (`openrouter` or `claude`, default `openrouter`) that round-trips; the `provider/model` format check on `ai_model` applies only to OpenRouter. | preset JSON | `Preset` | Old presets load as OpenRouter; unknown provider fails `validate()` | Implemented |
| SRD-SCR-013.011 | FO-SCR-011 | Must | When `ai_provider` is `claude`, Stage 3 ranks in one Claude Code CLI request with the features and the query (if any) in the prompt, and returns scores, reasoning and plans as the tool path does. | features, query, model | scores, reasoning, plan, transcript | No tool calls; CLI failure or bad JSON falls back to Stage 2 results; executor passes `ai_provider` | Implemented |

---

## Section 14: Requirements for FO-SCR-012 — AI Transparency Transcript Panel

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-014.001 | FO-SCR-012 | Must | New dataclass `AITranscriptTurn` in `screener/models.py`: fields `role: Literal["system","user","assistant","tool_result"]`, `content: str`, `tool_name: str \| None = None`, `tokens_input: int = 0`, `tokens_output: int = 0`. `to_dict()` / `from_dict()` round-trip with no data loss. `role="tool_result"` entries carry `tool_name` (e.g., `"get_candle_data"`) and `content` = JSON string of the tool result. Non-API turns (`role` in `{"system","user","tool_result"}`) always have `tokens_input=0`, `tokens_output=0`. | conversation turn data | `AITranscriptTurn` instance | `tool_name` required when `role="tool_result"`; `None` otherwise. Unknown `role` values rejected on deserialisation. | Approved |
| SRD-SCR-014.002 | FO-SCR-012 | Must | `ScreenerRunResult` gains new field `ai_transcript: list[AITranscriptTurn]` (default `[]`). `ScreenerResultsStorage.save_result()` / `load_result()` serialise / deserialise the field via each turn's `to_dict()` / `from_dict()`. Backward-compatible: result files written before this feature deserialise with `ai_transcript=[]`. Total run tokens = `sum(t.tokens_input for t in ai_transcript) + sum(t.tokens_output for t in ai_transcript)`. | run execution output | updated `ScreenerRunResult` JSON | The field is always present in newly written files (even as `[]`); absent key in legacy files is silently defaulted to `[]` on load. | Approved |
| SRD-SCR-014.003 | FO-SCR-012 | Must | `LLMClaudeScreener.apply()` shall populate `ai_transcript` during the multi-turn agentic loop: (1) Append system prompt as `role="system"`, `content=system_prompt_str`. (2) Append initial user message as `role="user"`, `content=features_json_str`. (3) After each `messages.create()` call, append the assistant response as `role="assistant"`, `content=full_response_text`, `tokens_input=response.usage.input_tokens`, `tokens_output=response.usage.output_tokens`. (4) For each `tool_use` block in the assistant message, append `role="tool_result"`, `tool_name=block.name`, `content=executor_result_str`. Return the completed transcript via the existing side-channel mechanism (same dict that carries `reasoning`). | Anthropic SDK response, tool executor output | `ai_transcript` appended in-order | Token counts sourced from `response.usage` (Anthropic SDK); for OpenRouter responses the same field path applies. If `response.usage` is absent (provider quirk), default both to `0` and log WARNING. | Approved |
| SRD-SCR-014.004 | FO-SCR-012 | Must | New GUI module `screener/gui/ai_transcript_panel.py` — class `AITranscriptPanel(QWidget)`. Layout: `QVBoxLayout` containing: (a) a token-summary `QLabel` at the top ("Input: X tokens \| Output: Y tokens \| Est. cost: $Z.ZZZZ"), (b) a `QScrollArea` wrapping a `QWidget` that holds one `_TurnBlock` per transcript turn. `_TurnBlock` is a `QFrame` with a bold role label and a read-only `QTextEdit` (word-wrap, `setReadOnly(True)`). `load_transcript(turns, tokens_in, tokens_out, cost_per_1k_in, cost_per_1k_out)` clears and repopulates the panel. `clear()` removes all turn blocks and resets the summary label. | `list[AITranscriptTurn]`, token counts, cost rates | rendered, scrollable widget | Widget heights: each `QTextEdit` capped at 200 px via `setMaximumHeight(200)` with internal scrolling. Summary label is always visible even when scroll area is empty. Module header must carry MD ID once assigned. | Approved |
| SRD-SCR-014.005 | FO-SCR-012 | Must | System-prompt turn block (`role="system"`) shall be **collapsed by default**: `QTextEdit` hidden, replaced by a `QPushButton` labelled "Show system prompt ▼" (`height=C.BTN_H`). Clicking toggles to show the `QTextEdit` (button label → "Hide system prompt ▲") and back. This prevents the large system prompt from dominating the panel on first load. All other turns are expanded by default. | `AITranscriptTurn(role="system", ...)` | collapsible `_TurnBlock` widget | Toggle is purely presentational — stored content is unchanged. Only the system-prompt block collapses; other roles are always expanded. | Approved |
| SRD-SCR-014.006 | FO-SCR-012 | Must | `ScreenerPanel` shall add `AITranscriptPanel` below the results table using a vertical `QSplitter`. Splitter initial sizes: results table 70%, transcript panel 30% (proportional). Panel visibility is controlled exclusively by `_refresh_transcript_visibility()`: show the panel when (a) the active preset has `enable_llm_ranking=True` AND (b) the loaded result's `ai_transcript` is non-empty; hide otherwise. Call `_refresh_transcript_visibility()` after every preset selection change and every result load. | preset config, run result | panel shown/hidden, splitter resized | Do NOT call `setFixedHeight()` on either splitter child — use `setSizes([])` only. Splitter handle is user-draggable. | Approved |
| SRD-SCR-014.007 | FO-SCR-012 | Should | Estimated cost displayed in the token summary bar shall be calculated as: `cost = (tokens_in * cost_per_1k_in + tokens_out * cost_per_1k_out) / 1000`. Rates sourced from `config/settings.py` (`llm_cost_input_per_1k_tokens`, `llm_cost_output_per_1k_tokens`). Formatted as `$X.XXXX` (4 decimal places). If both token counts are 0, display "No token data" instead of "$0.0000". | token counts, cost rates from settings | formatted cost string | Cost is purely informational — no billing integration. Rates are the same configurable values used by `APIUsageTracker` (SRD-SCR-006.007). | Approved |
| SRD-SCR-014.008 | FO-SCR-012 | Should | `CustomAIModel` `@dataclass` in `gui/ai_model_store.py`: fields `tier: str` ("Free"\|"Paid"), `provider: str`, `name: str`, `model_id: str`, `tool_use: bool = True`. `load_custom_models() -> list[CustomAIModel]`: reads `~/.usswing/ai_models.json`; returns `[]` if file missing or JSON-malformed. `save_custom_models(models)`: atomic write via `.tmp` then `Path.replace()`. `all_model_rows() -> list[tuple[str,str,str,str,bool,bool]]`: merges built-in presets from `ALL_MODEL_PRESETS` (tuple fields: tier, provider, name, model_id, tool_use) with custom models; last bool is `is_custom`. `validate_model(model_id, api_key) -> tuple[bool, str]`: sends a 1-token probe to OpenRouter (`max_tokens=1`, timeout 15 s) to confirm accessibility; HTTP 429 treated as valid ("rate-limited by provider — model is valid"). Used by `_CloudAIConfigDialog` to populate the model dropdown and validate new custom entries before saving. | `model_id: str`, `api_key: str` (optional) | `list[CustomAIModel]`; `(ok: bool, message: str)` | Atomic file write prevents partial reads; lazy imports of `_cloud_ai_models.py`, `_api_key_store.py`, and `openai` inside functions to avoid import cycles at module load time | Implemented |

---

## Section 15: Requirements for FO-SCR-013 — Indicator Catalogue and Rule-List Screening

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-015.001 | FO-SCR-013 | Must | `core/indicator_rules` exposes a read-only `CATALOGUE` of `IndicatorSpec` entries with id, name, category, description, params, conditions, unit and availability. | — | `tuple[IndicatorSpec, ...]` | Ids unique; frozen dataclasses; no Qt imports | Implemented |
| SRD-SCR-015.002 | FO-SCR-013 | Must | `ParamSpec` holds key, label, kind (int/float), default, min, max and step for one indicator parameter. | — | `ParamSpec` | Default must lie within min–max | Implemented |
| SRD-SCR-015.003 | FO-SCR-013 | Must | `Category` enum lists Price, Momentum, Trend, Volatility, Volume, Relative strength, Fundamentals, Dividends, Others. | — | enum | Display order = enum order | Implemented |
| SRD-SCR-015.004 | FO-SCR-013 | Must | `Rule` holds indicator id, condition, value, optional upper value, params and enabled flag. | rule fields | frozen `Rule` | Params missing from a rule fall back to catalogue defaults | Implemented |
| SRD-SCR-015.005 | FO-SCR-013 | Must | `Condition` enum supports at least, at most, between, crosses above signal, crosses below signal, price above, price below and is true. | — | enum | Each indicator allows only its listed conditions | Implemented |
| SRD-SCR-015.006 | FO-SCR-013 | Must | `rules_to_config()` writes `{"schema": 2, "rules": [...], "benchmark_symbol": ...}` and `rules_from_config()` reads it back. | rule list / config dict | config dict / rule list | Round trip is lossless | Implemented |
| SRD-SCR-015.007 | FO-SCR-013 | Must | `rules_from_config()` maps a legacy `filters` dict (volatility, rsi, range, breakout, volume, rs_index) to equivalent rules when no `rules` key exists. | legacy config | rule list | Missing sections use legacy defaults; rs_index defaults to off | Implemented |
| SRD-SCR-015.008 | FO-SCR-013 | Must | Indicator series are computed with TA-Lib: Wilder ATR and RSI, EMA, MACD(12,26,9) and PPO(12,26,9). | OHLCV arrays, params | `numpy` series | Satisfies the Wilder constraint of SRD-SCR-002.003 | Implemented |
| SRD-SCR-015.009 | FO-SCR-013 | Must | Conditions compare the last bar's value; "between" is inclusive; crosses compare the last two bars against the signal line. | series, rule | `(passed, value)` | Too few bars for the indicator makes the rule fail | Implemented |
| SRD-SCR-015.010 | FO-SCR-013 | Must | `IndicatorScreener.apply()` evaluates enabled rules per symbol; a symbol passes only if all pass and its score is passed ÷ enabled. | symbols, bars, config | `dict[str, (bool, float)]` | No enabled rules → every symbol passes with score 1.0 | Implemented |
| SRD-SCR-015.011 | FO-SCR-013 | Must | RS Index rules use RS percentile ranks computed once per run, only when an RS rule is enabled. | bars incl. benchmark | rank map | Missing benchmark raises `BenchmarkDataUnavailableError` (SRD-SCR-012.004) | Implemented |
| SRD-SCR-015.012 | FO-SCR-013 | Should | Market Cap rules read per-symbol caps passed from `run_preset(market_caps=...)` through the screener context. | market caps | rule result | Symbol with no stored cap fails the rule | Implemented |
| SRD-SCR-015.013 | FO-SCR-013 | Must | Catalogue release 1 lists Price, ATR %, RSI, Breakout, Volume ratio, RVOL (1 Day), RS Index, EMA(20/50/100/200), Price/EMA(20/50/100), MACD family, PPO family and Market Cap as available. | — | catalogue entries | Daily bars only | Implemented |
| SRD-SCR-015.014 | FO-SCR-013 | Must | RVOL (3/5/10 Min) and Short-Term Volume (3/5/10 Min) are listed unavailable with reason "needs intraday data". | — | catalogue entries | Rules on unavailable or unknown indicators raise `IndicatorRuleError` | Implemented |
| SRD-SCR-015.015 | FO-SCR-013 | Must | `config_summary()` builds the Details-column text from the catalogue, one short label per enabled rule. | config dict | `str` | Works for legacy and rule-list configs | Implemented |
| SRD-SCR-015.016 | FO-SCR-013 | Should | `screen_detailed()` returns each enabled rule's last value keyed by its rule label. | symbols, bars, config | per-symbol value dict | Same rule set as `apply()` | Implemented |
| SRD-SCR-015.017 | FO-SCR-013 | Must | The private `_atr_pct`, `_rsi`, `_volume_ratio` and `_is_breakout` helpers in `indicator.py` are removed in favour of the catalogue. | — | — | Registry id `indicator_composite` unchanged | Implemented |
| SRD-SCR-015.018 | FO-SCR-013 | Must | The catalogue lists Breakdown (N-bar low): true when the close is below the lowest close of the previous N bars. | daily bars, lookback | pass / fail | Lookback 1–252, default 10; mirror of Breakout | Implemented |
| SRD-SCR-015.019 | FO-SCR-013 | Must | RS Index also allows "at most"; with a slope set, at most needs a falling RS line and at least a rising one. | rank, benchmark | pass / fail | Existing at-least rules unchanged | Implemented |

---

## Section 16: Requirements for FO-SCR-014 — Price Action Pattern Catalogue and Rule-List Screening

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-016.001 | FO-SCR-014 | Must | `core/price_patterns` exposes a read-only `PATTERNS` catalogue of `PatternSpec` entries with id, name, short label, category, direction, description, params and minimum bars. | — | `tuple[PatternSpec, ...]` | Ids unique; frozen dataclasses; reuses `ParamSpec`; no Qt imports | Implemented |
| SRD-SCR-016.002 | FO-SCR-014 | Must | `PatternCategory` lists Bullish candles, Bearish candles, Neutral candles, Breakout, Trend, Volatility and Chart shapes; `Direction` lists bullish, bearish and neutral. | — | enums | Display order = enum order | Implemented |
| SRD-SCR-016.003 | FO-SCR-014 | Must | 27 candlestick patterns use TA-Lib `CDL*` functions; entries sharing a two-sided function match by sign (+ bullish, − bearish), all others match any non-zero value. | OHLC arrays | match flag | Pattern list and sign table in DD-SCR-016.003.D01 | Implemented |
| SRD-SCR-016.004 | FO-SCR-014 | Should | Each candlestick pattern has a "within N bars" parameter (1–5, default 1) that matches a signal on any of the last N bars. | rule params | match flag | Default 1 = last bar only | Implemented |
| SRD-SCR-016.005 | FO-SCR-014 | Must | 20 breakout, trend, volatility and chart-shape patterns are computed from daily OHLCV arrays with numpy. | OHLCV arrays, params | match flag | Formulas in DD-SCR-016.005.D01 | Implemented |
| SRD-SCR-016.006 | FO-SCR-014 | Must | Near 52-Week High, Volume Breakout, NR7 and EMA Pullback keep their legacy ids, parameters and results from SRD-SCR-002.007. | OHLCV arrays, params | match flag | Same results as the legacy code on the same bars | Implemented |
| SRD-SCR-016.007 | FO-SCR-014 | Must | `PatternRule` holds pattern id, params and enabled flag; params missing from a rule fall back to catalogue defaults. | rule fields | frozen `PatternRule` | — | Implemented |
| SRD-SCR-016.008 | FO-SCR-014 | Must | `pattern_rules_to_config()` writes `{"schema": 2, "rules": [...], "threshold": ...}` and `pattern_rules_from_config()` reads it back. | rule list, threshold | config dict / rules + threshold | Round trip is lossless | Implemented |
| SRD-SCR-016.009 | FO-SCR-014 | Must | `pattern_rules_from_config()` maps a legacy `patterns` dict to 5 rules when no `rules` key exists; `engulfing` maps to Bullish Engulfing. | legacy config | rule list | Missing sections use legacy defaults; threshold default 0.2 | Implemented |
| SRD-SCR-016.010 | FO-SCR-014 | Must | Unknown pattern ids, bad params and malformed rule lists raise `PatternRuleError`. | config dict | error | Message names the bad item | Implemented |
| SRD-SCR-016.011 | FO-SCR-014 | Must | `evaluate_pattern()` clamps params to their range; too few bars or NaN values give no match. | rule, arrays | `bool` | Warm-up bar counts in DD | Implemented |
| SRD-SCR-016.012 | FO-SCR-014 | Must | `PriceActionScreener.apply()` scores matched ÷ enabled rules and passes symbols whose score ≥ threshold. | symbols, bars, config | `dict[str, (bool, float)]` | Threshold outside 0–1 raises `ScreenerError`; symbols with < 2 bars omitted; no enabled rules → score 0.0 | Implemented |
| SRD-SCR-016.013 | FO-SCR-014 | Should | `screen_detailed()` returns a match flag per enabled rule keyed by the pattern's short label. | symbols, bars, config | per-symbol flag dict | Same rule set as `apply()` | Implemented |
| SRD-SCR-016.014 | FO-SCR-014 | Must | `pattern_config_summary()` builds the Details-column text: threshold plus one short label per enabled rule. | config dict | `str` | Works for legacy and rule-list configs; returns "" on a bad config | Implemented |
| SRD-SCR-016.015 | FO-SCR-014 | Should | `price_action.py` uses only `core/price_patterns` for pattern logic and no longer imports from the analysis tool. | — | — | Registry id `price_action` unchanged | Implemented |
| SRD-SCR-016.016 | FO-SCR-014 | Must | Double Top matches two similar highs and a recent close below the neck; Double Top Pullback matches a recent breakdown followed by a bounce back near the neck. | OHLCV arrays, params | match flag | Bearish chart shapes for sell entries; formulas in DD-SCR-016.005.D01 | Implemented |
| SRD-SCR-016.017 | FO-SCR-014 | Must | Double Bottom matches only when its first close above the neck is within the last N bars (default 5). | OHLCV arrays, params | match flag | Saved rules without the new param use the default | Implemented |
| SRD-SCR-016.018 | FO-SCR-014 | Must | Fib Retracement (Sell) and (Buy) match when the latest bar reaches the set retracement zone of the last swing without any close breaking past the zone's far edge. | OHLCV arrays, params | match flag | Default zone 50–61.8 %, minimum swing 10 %; formulas in DD-SCR-016.005.D01 | Implemented |

Note: Section 16 extends SRD-SCR-002.007 (Approved), which is left unchanged.

---

## Section 17: Requirements for FO-SCR-015 — Accumulation / Distribution Screener

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-017.001 | FO-SCR-015 | Must | `AccDistScreener` is registered as `acc_dist` and implements the `Screener` protocol. | — | registry entry | Name "Accumulation / Distribution" | Implemented |
| SRD-SCR-017.002 | FO-SCR-015 | Must | Config keys and defaults: mode `accumulation`, lookback 20, volume period 20, high factor 1.2, low factor 0.9, minimum move 0.5 %, minimum rally days 3, minimum drop days 3, min score 0.6. | config dict | settings | Missing keys use defaults | Implemented |
| SRD-SCR-017.003 | FO-SCR-015 | Must | Bad mode or a value outside its range raises `ScreenerValidationError` naming the key. | config dict | error | Ranges in DD-SCR-017.002.D01 | Implemented |
| SRD-SCR-017.004 | FO-SCR-015 | Must | Each of the last lookback bars is a rally day, drop day or flat day by close-to-close change versus the minimum move %. | close array | day class | Flat days are not scored | Implemented |
| SRD-SCR-017.005 | FO-SCR-015 | Must | A day's relative volume is its volume ÷ the mean volume of the previous volume-period days. | volume array | ratio per day | Day itself excluded from the mean | Implemented |
| SRD-SCR-017.006 | FO-SCR-015 | Must | Accumulation counts rally days with ratio ≥ high factor and drop days with ratio ≤ low factor; Distribution counts the reverse. | day classes, ratios | match counts | — | Implemented |
| SRD-SCR-017.007 | FO-SCR-015 | Must | Score = mean of rally match % and drop match %, in 0–1. | match counts | `float` | Formula in DD-SCR-017.002.D01 | Implemented |
| SRD-SCR-017.008 | FO-SCR-015 | Must | Up/down volume ratio must be ≥ 1.3 for Accumulation or ≤ 0.8 for Distribution. | volumes, day classes | `bool` | Both limits are settings | Implemented |
| SRD-SCR-017.009 | FO-SCR-015 | Should | Location filter (default on) needs the close within the bottom (Acc) or top (Dist) zone % of the range-period high–low. | OHLC arrays | `bool` | Defaults: 126 bars (6 months), zone 25 % | Implemented |
| SRD-SCR-017.010 | FO-SCR-015 | Should | Close-position check (default on) counts a high-volume rally (Acc) only if it closes in the top 30 % of its candle, and a high-volume drop (Dist) only if it closes in the bottom 30 %. | OHLC arrays | match flag | Zone % is a setting | Implemented |
| SRD-SCR-017.011 | FO-SCR-015 | Must | A symbol passes when score ≥ min score, the volume ratio check passes, minimum rally and drop days are met and enabled filters pass. | checks | `(bool, float)` | Too few bars → symbol omitted | Implemented |
| SRD-SCR-017.012 | FO-SCR-015 | Should | `screen_detailed()` returns rally-volume ×, drop-volume × and up/down ratio per symbol for result columns. | symbols, bars, config | per-symbol dict | Same checks as `apply()` | Implemented |
| SRD-SCR-017.013 | FO-SCR-015 | Must | A settings dialog edits every config key with range-limited inputs and returns the config dict. | config dict | config dict | Frameless; new file, no shared GUI file edits until wiring step | Implemented |

| SRD-SCR-017.014 | FO-SCR-015 | Must | With move rule "own" (default), a day is a rally or drop only if its move is at least move factor (0.5, range 0.1–2.0) × the stock's mean absolute daily % change over the previous volume-period days. | close array | day class | Day itself excluded from the mean; bad rule or factor raises `ScreenerValidationError` | Implemented |
| SRD-SCR-017.015 | FO-SCR-015 | Must | With move rule "fixed", the minimum move % is used as before; a saved config with a minimum move but no move rule reads as "fixed". | config dict | settings | Saved presets give the same results until the user changes the rule | Implemented |
| SRD-SCR-017.016 | FO-SCR-015 | Should | The settings dialog has a Move rule choice ("Stock's own move" / "Fixed %") and enables only the input that rule uses. | config dict | config dict | Reset picks "Stock's own move" | Implemented |

SRD-SCR-017.001–.013 approved by the user on 2026-10-23. | SRD-SCR-017.017 | FO-SCR-015 | Should | The settings dialog shows 4 tabs (Basics, Volume & Pattern, Range Zone & Close Zone, Result) with two settings per row and a side panel that explains the clicked setting for the chosen mode, with an example from the current values. | config dict | config dict | Result tab adds a plain-words summary; settings not in use are greyed out | Implemented |
| SRD-SCR-017.018 | FO-SCR-015 | Should | The dialog title bar shows the mode and a rules level (Wide / Balanced / Strict / Very strict) worked out from the settings in use, with the two strictest settings in its tooltip. | config dict | level label | Default settings read Balanced; a switched-off filter counts as loosest | Implemented |

SRD-SCR-017.014–.016 approved by the user on 2026-11-18 and Implemented. SRD-SCR-017.017–.018 approved by the user on 2026-11-18 and Implemented.

Note: The dialog opens from the screener builder in `gui/screener_panel.py`.

---

## Section 18: Requirements for FO-SCR-016 — AI Ranking Stock Context (Phase 1)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-018.001 | FO-SCR-016 | Must | `Preset` shall gain `ai_context` (a list of `earnings`, `sector`) that round-trips; old presets load with an empty list. | preset JSON | `Preset` | Unknown value fails `validate()` | Implemented |
| SRD-SCR-018.002 | FO-SCR-016 | Must | The next earnings date of each Stage 2 stock shall come from Yahoo Finance, cached once per stock per day. | symbols | date or none | Failed or missing lookup gives no date and a WARNING log; run continues | Implemented |
| SRD-SCR-018.003 | FO-SCR-016 | Must | The earnings level shall be red at 0–5 days to the report, yellow at 6–10, green above 10; red raises an earnings flag. | earnings date, run date | level, flag | Calendar days; no date → no level | Implemented |
| SRD-SCR-018.004 | FO-SCR-016 | Must | Each stock's GICS sector shall map to its sector ETF and be ranked by its 1-month move minus RSP among the 11 sectors; bottom 3 raise a sector flag, top 3 are green. | sector, daily closes | rank, move %, level, flag | 21 trading days from `candles.db`; unmapped sector or missing closes → no sector context | Implemented |
| SRD-SCR-018.005 | FO-SCR-016 | Should | The market regime shall be risk-on when SPY closes above both its 50- and 200-day averages, risk-off below both, otherwise mixed. | SPY daily closes | regime | One value per run; never a per-stock flag | Implemented |
| SRD-SCR-018.006 | FO-SCR-016 | Must | With any context ticked, the ranking prompt shall carry a context line per stock and the regime line, and ask the AI to weigh flags and name them in its reasoning. | context, flags | prompt | Both providers; no context ticked → prompt unchanged | Implemented |
| SRD-SCR-018.007 | FO-SCR-016 | Must | Each result row reaching Stage 3 shall save `ai_context` (levels and values) and `ai_flags` (list of flag names); the run saves the regime. | context, flags | result JSON | Old result files load with no context | Implemented |

## Section 19: Requirements for FO-SCR-017 — AI Ranking News Tone and Web Research (Phase 2)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-019.001 | FO-SCR-017 | Must | `ai_context` shall also accept `news` and `research`; `research` is valid only when `ai_provider` is `claude`. | preset | `Preset` | `validate()` rejects research with OpenRouter | Implemented |
| SRD-SCR-019.002 | FO-SCR-017 | Must | Headlines for each Stage 2 stock shall come from Yahoo Finance: newest 8 from the last 5 days, cached once per stock per day. | symbols | title, source, time, link | Failed lookup gives no headlines and a WARNING log; run continues | Implemented |
| SRD-SCR-019.003 | FO-SCR-017 | Must | Headline titles shall go into the STOCK CONTEXT block and the AI shall return `news_tone` (-1 to +1) per stock that has headlines. | headlines | tone per stock | With any context ticked every path asks for the JSON array format | Implemented |
| SRD-SCR-019.004 | FO-SCR-017 | Must | The news level shall be red at tone ≤ -0.3 (flag "Negative news"), yellow below 0, green at ≥ 0.3, otherwise neutral. | tone | level, flag | No tone → no level | Implemented |
| SRD-SCR-019.005 | FO-SCR-017 | Must | With research ticked, each final pick shall be researched by Claude Code CLI using only web search, 3 at a time, returning a summary of at most 60 words, up to 3 links and any major risk. | final picks | research per stock | 180 s limit per stock; scores and order unchanged | Implemented |
| SRD-SCR-019.006 | FO-SCR-017 | Must | A major risk found by research shall add the flag "Research: <risk>"; a failed research run leaves that stock without research. | research | flag | Run always completes | Implemented |
| SRD-SCR-019.007 | FO-SCR-017 | Must | Results shall save the headlines, `news_tone` and news level in `ai_context`, and research in `ai_research`. | context, research | result JSON | Old results load unchanged | Implemented |

## Section 20: Requirements for FO-SCR-018 — AI Ranking Company Data and Bull vs Bear Review (Phase 3)

| ID | Parent | P | Description | In | Out | Constraints | Status |
|---|---|---|---|---|---|---|---|
| SRD-SCR-020.001 | FO-SCR-018 | Must | `ai_context` shall also accept `surprise`, `fundamentals`, `short`, `analysts` and `review`; `review` is valid only when `ai_provider` is `claude`. | preset | `Preset` | `validate()` rejects review with OpenRouter | Implemented |
| SRD-SCR-020.002 | FO-SCR-018 | Must | For each Stage 2 stock one daily-cached Yahoo lookup shall give the last EPS surprise, revenue growth, profit margin, P/E, debt/equity, short % of float, days to cover and analyst changes. | symbols | company facts | Only ticked kinds are looked up; a failed lookup gives no facts and one WARNING log | Implemented |
| SRD-SCR-020.003 | FO-SCR-018 | Must | The surprise level shall be green above +1%, neutral within ±1% and red below -1% with the flag "EPS miss -N%". | EPS actual, estimate | level, flag | No estimate → no level | Implemented |
| SRD-SCR-020.004 | FO-SCR-018 | Must | Short interest above 20% of float shall be red with the flag "High short interest (N% of float)"; fundamentals shall have no level or flag. | short %, fundamentals | level, flag | Missing values are left out | Implemented |
| SRD-SCR-020.005 | FO-SCR-018 | Must | Analyst changes shall keep the newest 5 from the last 30 days and the average target vs price; any downgrade in the last 7 days is red with the flag "N downgrade(s)", upgrades only is green. | changes, target | level, flag | No changes → neutral | Implemented |
| SRD-SCR-020.006 | FO-SCR-018 | Must | Ticked company facts shall add one line per stock to the STOCK CONTEXT block of the ranking request. | facts | prompt text | Fixed order: earnings, surprise, sector, news, fundamentals, short, analysts | Implemented |
| SRD-SCR-020.007 | FO-SCR-018 | Must | With review ticked, each final pick shall get one Claude Code CLI request with no tools after web research, 3 at a time, holding only price facts, ticked facts, rule flags, headlines and research. | final picks | review request | No AI score, rank, reason, news tone, Query or other stocks; 180 s limit | Implemented |
| SRD-SCR-020.008 | FO-SCR-018 | Must | The review shall return up to 3 bull and 3 bear points, a verdict Long, Short, Wait or Avoid, a confidence and a one-line summary; Wait or Avoid adds the flag "Review: wait" or "Review: avoid". | review reply | review, flag | Scores and order unchanged; a failed or unreadable review is left out | Implemented |
| SRD-SCR-020.009 | FO-SCR-018 | Must | Results shall save the company facts and levels in `ai_context` and the review in `ai_review`, and the transcript shall hold each review request and reply. | facts, review | result JSON, transcript | Old results load unchanged | Implemented |

---

## Summary: Requirement Counts

| Module | FO Count | SRD Count | Status |
|---|---|---|---|
| Preset Model | 1–2 | 001–008 | 8 |
| Screener Architecture | 2 | 001–008 | 8 |
| Execution Pipeline | 3 | 001–008 | 8 |
| Hybrid Modes | 4 | 001–008 | 8 |
| Preset Management | 5 | 001–008 | 8 |
| LLM & Cost | 6 | 001–007 | 7 |
| GUI Builder | 7 | 001–009 | 9 |
| Result Persistence | 8 | 001–005 | 5 |
| Migration | 9 | 001–004 | 4 |
| Error Handling | — | 001–004 | 4 |
| Performance | — | 001–003 | 3 |
| Relative Strength | 10 | 001–005 | 5 |
| AI Stock Ranking (Phase 1) | 11 | 013.001–008 | 8 |
| AI Transparency Transcript | 12 | 014.001–008 | 8 |
| Indicator Catalogue & Rules | 13 | 015.001–019 | 19 |
| Price Action Patterns & Rules | 14 | 016.001–015 | 15 |
| Accumulation / Distribution | 15 | 017.001–013 | 13 |
| AI Ranking Stock Context | 16 | 018.001–007 | 7 |
| AI Ranking News and Research | 17 | 019.001–007 | 7 |
| AI Ranking Company Data and Review | 18 | 020.001–009 | 9 |
| **Totals** | **18 FOs** | **164 SRDs** | — |

**Status:** v2.4.0 Draft — SRD-SCR-004.007 reworded and SRD-SCR-004.009 added (2026-11-03, ISS-SCR-0003; approved by user, Implemented, RN-SCR-2.7.1-20261103): auto-run needs up-to-date candles and skips presets already run on them.
