"""Module: MD-SCR-003.001.M10 — screener/executor.py
Parent SRD: SRD-SCR-003.001–008, SRD-SCR-013.006, SRD-SCR-013.007, SRD-SCR-004.009,
            SRD-SCR-020.002, SRD-SCR-020.007 – SRD-SCR-020.009

PresetExecutor — orchestrates the 3-stage screening pipeline:
  Stage 1: PreFilter (price > $5, volume > 1 M)
  Stage 2: Parallel screener execution (composite or weighted logic)
  Stage 3: Optional LLM ranking via CloudAIScreener (AI tool-augmented
           when ``preset.ai_query`` is non-empty)
"""
from __future__ import annotations

import concurrent.futures
import logging
import time
from collections.abc import Mapping, Sequence
from datetime import date, datetime, timezone
from typing import Any, Callable, Final

from us_swing.core.stock_context import (
    COMPANY_KINDS,
    CompanyFacts,
    CompanyLookup,
    EarningsLookup,
    Headline,
    NewsLookup,
    Research,
    ReviewRun,
    apply_news_tone,
    build_context,
    context_text,
    price_line,
    research_picks,
    review_facts,
    review_picks,
)
from us_swing.screener.base import ScreenerExecutionError
from us_swing.screener.preset import GroupLogic, Preset, PresetType
from us_swing.screener.registry import ScreenerRegistry
from us_swing.screener.storage import AITranscriptTurn, ScreenerResultsStorage, ScreenerRunResult
from us_swing.screener.utils import PreFilter

_log = logging.getLogger(__name__)

# Stage 3 input cap: the AI analyses at most _AI_MAX_INPUT stocks per run.
# When more pass Stage 2, only the top _AI_TOP_BY_CAP by market cap are sent.
_AI_MAX_INPUT: Final[int] = 20
_AI_TOP_BY_CAP: Final[int] = 10


class PresetExecutor:
    """Orchestrates the 3-stage screening pipeline for a single preset run.

    Dependencies are injectable to facilitate unit testing:
      - ``preset_manager``: must expose ``load_preset(preset_id, user_id) -> Preset``
      - ``db``:             must expose ``fetch_bars(symbols) -> dict[str, list]``
      - ``app_service``:    must expose ``get_universe_symbols() -> list[str]``
      - ``storage``:        ScreenerResultsStorage (defaults to prod path)
      - ``registry``:       ScreenerRegistry instance (defaults to global singleton)

    ``on_complete`` — optional callback invoked with the ScreenerRunResult after
    every successful run.

    ``notify`` — optional ``(level, message)`` callback for user-facing messages
    (e.g. the GUI log panel). Used to surface pipeline notices that would
    otherwise only reach the log file.
    """

    def __init__(
        self,
        db: Any = None,
        app_service: Any = None,
        preset_manager: Any = None,
        storage: ScreenerResultsStorage | None = None,
        registry: ScreenerRegistry | None = None,
        max_workers: int = 4,
        notify: Callable[[str, str], None] | None = None,
        earnings_lookup: Callable[[list[str], date], Mapping[str, date | None]] | None = None,
        news_lookup: Callable[[list[str], datetime], Mapping[str, Sequence[Headline]]]
        | None = None,
        research_runner: Callable[[list[str], str, date], Mapping[str, Research]] | None = None,
        company_lookup: Callable[[list[str], list[str], date], Mapping[str, CompanyFacts]]
        | None = None,
        review_runner: Callable[[Mapping[str, str], str], Mapping[str, ReviewRun]]
        | None = None,
    ) -> None:
        self._db = db  # Any: duck-typed — must expose fetch_bars(symbols) -> dict
        self._earnings_lookup = earnings_lookup
        self._news_lookup = news_lookup
        self._research_runner = research_runner
        self._company_lookup = company_lookup
        self._review_runner = review_runner
        self._app_service = app_service
        self._preset_manager = preset_manager
        self._storage = storage
        self._registry = registry
        self._max_workers = max_workers
        self._notify = notify
        self.on_complete: Callable[[ScreenerRunResult], None] | None = None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def run_preset(
        self,
        preset_id: str,
        user_id: str,
        manual: bool = True,
        *,
        symbols: list[str] | None = None,
        bars: dict[str, list[Any]] | None = None,
        preset: Preset | None = None,
        market_caps: dict[str, float] | None = None,
        candle_date: str | None = None,
        sectors: Mapping[str, str] | None = None,
        context_closes: Mapping[str, Mapping[str, float]] | None = None,
    ) -> ScreenerRunResult:
        """Execute a preset and persist the result.

        Args:
            preset_id: Identifier of the preset to run.
            user_id:   Requesting user — checked against preset permissions.
            manual:    True for on-demand runs, False for scheduled triggers.
            symbols:   Override universe symbols (useful in tests).
            bars:      Override bar data (useful in tests).
            preset:    Inject a Preset directly, bypassing preset_manager.
            market_caps: Per-symbol market cap (USD), used to pick the top
                         symbols when Stage 3 exceeds its input cap.
            candle_date: Last daily candle date of the screened data
                         ("YYYY-MM-DD"), saved with the result.
            sectors: Symbol → GICS sector, for the AI sector context.
            context_closes: Daily closes of the sector ETFs, RSP and SPY keyed by
                            ISO date, for the AI sector and market context.

        Returns:
            ScreenerRunResult with only the passing symbols.

        Raises:
            PresetAccessDenied: if the user lacks access to the preset.
            ScreenerExecutionError: on unrecoverable pipeline failures.
        """
        # --- Load preset ---------------------------------------------------
        if preset is None:
            if self._preset_manager is None:
                raise ScreenerExecutionError(
                    "preset_manager is required when no preset is provided."
                )
            preset = self._preset_manager.load_preset(preset_id, user_id)

        # --- Universe + bars -----------------------------------------------
        if symbols is None:
            symbols = (
                self._app_service.get_universe_symbols()
                if self._app_service is not None
                else []
            )
        if bars is None:
            bars = (
                self._db.fetch_bars(symbols) if self._db is not None else {}
            )

        combined = self.screen(preset, symbols, bars, market_caps, sectors)

        # --- Stage 3: LLM ranking (optional) ------------------------------
        ai_transcript: list[AITranscriptTurn] = []
        if preset.enable_llm_ranking:
            combined, ai_transcript = self._run_stage3(
                preset, combined, bars, market_caps, sectors, context_closes,
            )

        # --- Enrich passing symbols with per-filter details ----------------
        registry = self._get_registry()
        all_refs = (
            [r for g in preset.groups for r in g.screeners if r.enabled]
            if preset.preset_type == PresetType.COMPOSITE
            else [r for r in preset.screeners if r.enabled]
        )
        passing_syms = [s for s, d in combined.items() if d.get("passed", False)]
        if passing_syms:
            for ref in all_refs:
                try:
                    screener = registry.get(ref.screener_id)
                    if hasattr(screener, "screen_detailed"):
                        detail_map = screener.screen_detailed(
                            passing_syms, bars,
                            {**ref.config, "market_caps": market_caps or {},
                             "sectors": sectors or {}},
                        )
                        for sym, det in detail_map.items():
                            if sym in combined:
                                existing = dict(combined[sym].get("details", {}))
                                existing.update(det)
                                combined[sym] = {**combined[sym], "details": existing}
                except Exception as exc:  # noqa: BLE001
                    _log.debug("screen_detailed failed for %s: %s", ref.screener_id, exc)

        # --- Build result (passing symbols only) ---------------------------
        passed = {
            sym: data
            for sym, data in combined.items()
            if data.get("passed", False)
        }
        result = ScreenerRunResult(
            preset_id=preset_id,
            run_timestamp=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            execution_mode="manual" if manual else "scheduled",
            results=passed,
            ai_transcript=ai_transcript,
            candle_date=candle_date,
        )

        # --- Persist + notify ----------------------------------------------
        self._get_storage().save_result(result, preset_id)
        if self.on_complete is not None:
            self.on_complete(result)

        return result

    def screen(
        self,
        preset: Preset,
        symbols: list[str],
        bars: dict[str, list[Any]],
        market_caps: dict[str, float] | None = None,
        sectors: Mapping[str, str] | None = None,
    ) -> dict[str, dict[str, Any]]:
        """Run the rule stages only: pre-filter, screeners and group/weight logic.

        No AI stage and nothing is saved. Used by ``run_preset`` and by the
        backtest replay (SRD-BKT-002.011), so both share one code path.

        Returns:
            ``{symbol: {"passed": bool, "score": float, ...}}`` for symbols that
            pass the pre-filter.
        """
        t0 = time.perf_counter()
        filtered = PreFilter().apply(symbols, bars)
        _log.debug(
            "Stage 1 pre-filter: %d/%d symbols in %.0f ms",
            len(filtered),
            len(symbols),
            (time.perf_counter() - t0) * 1000,
        )
        stage2 = self._run_stage2(preset, filtered, bars, market_caps, sectors)
        return self._combine_results(preset, stage2, filtered)

    # ------------------------------------------------------------------
    # Stage 2 — parallel screener execution
    # ------------------------------------------------------------------

    def _run_stage2(
        self,
        preset: Preset,
        symbols: list[str],
        bars: dict[str, list[Any]],
        market_caps: dict[str, float] | None = None,
        sectors: Mapping[str, str] | None = None,
    ) -> dict[str, dict[str, tuple[bool, float]]]:
        """Call every enabled screener and collect per-symbol (passed, score).

        ``market_caps`` and ``sectors`` are passed to each screener as
        ``config["market_caps"]`` (SRD-SCR-015.012) and ``config["sectors"]``
        (SRD-SCR-015.021); screeners that do not use them ignore the keys.

        Returns:
            ``{screener_id: {symbol: (passed, score)}}``
        """
        registry = self._get_registry()

        # Collect unique enabled screener refs
        if preset.preset_type == PresetType.COMPOSITE:
            refs = [
                ref
                for group in preset.groups
                for ref in group.screeners
                if ref.enabled
            ]
        else:  # WEIGHTED
            refs = [r for r in preset.screeners if r.enabled]

        seen: set[str] = set()
        unique_refs = []
        for ref in refs:
            if ref.screener_id not in seen:
                seen.add(ref.screener_id)
                unique_refs.append(ref)

        if not unique_refs:
            return {}

        results: dict[str, dict[str, tuple[bool, float]]] = {}

        # All screeners run in ThreadPoolExecutor. asyncio.run() would raise
        # RuntimeError if an event loop is already running, and screener.apply()
        # is synchronous in every implementation, so asyncio provides no benefit.
        def _apply(ref: Any) -> tuple[str, dict[str, tuple[bool, float]]]:
            screener = registry.get(ref.screener_id)
            config = {**ref.config, "market_caps": market_caps or {},
                      "sectors": sectors or {}}
            return ref.screener_id, screener.apply(symbols, bars, config)

        with concurrent.futures.ThreadPoolExecutor(
            max_workers=self._max_workers
        ) as pool:
            for sid, res in pool.map(_apply, unique_refs):
                results[sid] = res

        return results

    # ------------------------------------------------------------------
    # Combine results per preset type
    # ------------------------------------------------------------------

    def _combine_results(
        self,
        preset: Preset,
        stage2: dict[str, dict[str, tuple[bool, float]]],
        symbols: list[str],
    ) -> dict[str, dict[str, Any]]:
        if preset.preset_type == PresetType.COMPOSITE:
            return self._composite_logic(preset, stage2, symbols)
        return self._weighted_logic(preset, stage2, symbols)

    def _composite_logic(
        self,
        preset: Preset,
        stage2: dict[str, dict[str, tuple[bool, float]]],
        symbols: list[str],
    ) -> dict[str, dict[str, Any]]:
        """Symbol passes if ANY group passes (groups are OR-ed together).

        Within each group, screeners are AND-ed (GroupLogic.AND) or OR-ed
        (GroupLogic.OR) according to the group's ``logic`` attribute.
        """
        combined: dict[str, dict[str, Any]] = {}
        for sym in symbols:
            matching_groups: list[str] = []
            for group in preset.groups:
                enabled_refs = [r for r in group.screeners if r.enabled]
                if not enabled_refs:
                    continue
                if group.logic == GroupLogic.AND:
                    group_pass = all(
                        stage2.get(r.screener_id, {}).get(sym, (False, 0.0))[0]
                        for r in enabled_refs
                    )
                else:  # OR
                    group_pass = any(
                        stage2.get(r.screener_id, {}).get(sym, (False, 0.0))[0]
                        for r in enabled_refs
                    )
                if group_pass:
                    matching_groups.append(group.group_id)

            passed = len(matching_groups) > 0
            score = len(matching_groups) / max(len(preset.groups), 1)
            combined[sym] = {
                "passed": passed,
                "score": score,
                "matching_groups": matching_groups,
            }
        return combined

    def _weighted_logic(
        self,
        preset: Preset,
        stage2: dict[str, dict[str, tuple[bool, float]]],
        symbols: list[str],
    ) -> dict[str, dict[str, Any]]:
        """Score = Σ(score_i × weight_i) / Σ(weights) for enabled screeners."""
        threshold = preset.threshold if preset.threshold is not None else 0.5
        enabled = [r for r in preset.screeners if r.enabled and r.weight is not None]
        total_weight = sum(float(r.weight) for r in enabled)  # type: ignore[arg-type]  # narrowed to non-None by list comprehension guard above

        combined: dict[str, dict[str, Any]] = {}
        for sym in symbols:
            if total_weight == 0.0:
                combined[sym] = {"passed": False, "score": 0.0}
                continue
            weighted_sum = sum(
                stage2.get(r.screener_id, {}).get(sym, (False, 0.0))[1]
                * float(r.weight)  # type: ignore[arg-type]  # narrowed to non-None by list comprehension guard above
                for r in enabled
            )
            score = weighted_sum / total_weight
            combined[sym] = {"passed": score >= threshold, "score": score}
        return combined

    # ------------------------------------------------------------------
    # Stage 3 — LLM ranking
    # ------------------------------------------------------------------

    def _run_stage3(
        self,
        preset: Preset,
        combined: dict[str, dict[str, Any]],
        bars: dict[str, list[Any]],
        market_caps: dict[str, float] | None = None,
        sectors: Mapping[str, str] | None = None,
        context_closes: Mapping[str, Mapping[str, float]] | None = None,
    ) -> tuple[dict[str, dict[str, Any]], list[AITranscriptTurn]]:
        """Re-rank Stage 2 passing symbols with CloudAIScreener.

        Returns (merged_combined, ai_transcript). On any error falls back to
        Stage 2 results with an empty transcript and logs a WARNING.

        Input cap: the AI analyses at most ``_AI_MAX_INPUT`` stocks. When more
        pass Stage 2, only the top ``_AI_TOP_BY_CAP`` by market cap are sent;
        the rest are dropped from the passing set.
        """
        registry = self._get_registry()
        result = dict(combined)
        passing = [sym for sym, d in result.items() if d.get("passed", False)]
        if not passing:
            return result, []

        if len(passing) > _AI_MAX_INPUT:
            caps = market_caps or {}
            passing = sorted(
                passing, key=lambda s: caps.get(s, 0.0), reverse=True,
            )[:_AI_TOP_BY_CAP]
            kept = set(passing)
            for sym, d in result.items():
                if d.get("passed", False) and sym not in kept:
                    result[sym] = {**d, "passed": False}
            notice = (
                f"[Screener] Stage 3 does not support more than {_AI_MAX_INPUT} "
                f"stocks for analysis — showing the top {_AI_TOP_BY_CAP} by market cap"
            )
            _log.warning(notice)
            if self._notify is not None:
                self._notify("WARNING", notice)

        llm = registry.get("llm_claude_ranking")
        top_n: int = preset.top_n or len(passing)
        llm_config: dict[str, Any] = {
            "top_n":            top_n,
            "ai_query":         preset.ai_query,
            "ai_model":         preset.ai_model,
            "ai_provider":      preset.ai_provider,
            "db":               self._db,
            "passing_symbols":  set(passing),
        }
        contexts: dict[str, Any] = {}
        if preset.ai_context:
            contexts, regime = self._stock_context(
                preset, passing, sectors or {}, context_closes or {},
            )
            llm_config["ai_context_text"] = context_text(contexts, regime)
        try:
            ranked = llm.apply(passing, bars, llm_config)
        except Exception as exc:
            _log.warning(
                "Stage 3 LLM error (%s) — falling back to Stage 2 results.",
                type(exc).__name__,
            )
            raw_transcript = getattr(llm, "last_transcript", None)
            partial: list[AITranscriptTurn] = (
                raw_transcript if isinstance(raw_transcript, list) else []
            )
            return result, partial

        # Capture side-channels (SRD-SCR-013.007, SRD-SCR-014.003).
        raw_reasoning = getattr(llm, "last_reasoning", None)
        reasoning: dict[str, str] = raw_reasoning if isinstance(raw_reasoning, dict) else {}
        raw_plan = getattr(llm, "last_plan", None)
        plans: dict[str, dict[str, float]] = raw_plan if isinstance(raw_plan, dict) else {}
        raw_transcript = getattr(llm, "last_transcript", None)
        transcript: list[AITranscriptTurn] = (
            raw_transcript if isinstance(raw_transcript, list) else []
        )
        raw_tone = getattr(llm, "last_news_tone", None)
        tones: dict[str, float] = raw_tone if isinstance(raw_tone, dict) else {}

        # Merge ranked scores back into result
        for sym, (passed, score) in ranked.items():
            if sym in result:
                result[sym] = {
                    **result[sym],
                    "score":        score,
                    "passed":       passed,
                    "ai_reasoning": reasoning.get(sym, ""),
                }
                if sym in plans:
                    result[sym]["ai_plan"] = plans[sym]
                if sym in contexts:
                    ctx = apply_news_tone(contexts[sym], tones.get(sym))
                    result[sym]["ai_context"] = ctx.to_dict()
                    result[sym]["ai_flags"] = list(ctx.flags)
        # Keep only top-N passing symbols
        ranked_passing = sorted(
            [sym for sym, d in result.items() if d.get("passed", False)],
            key=lambda s: result[s]["score"],
            reverse=True,
        )[:top_n]
        for sym in list(result.keys()):
            if result[sym].get("passed", False) and sym not in ranked_passing:
                result[sym] = {**result[sym], "passed": False}
        claude = preset.ai_provider == "claude" and bool(ranked_passing)
        research: Mapping[str, Research] = {}
        if "research" in preset.ai_context and claude:
            research = self._add_research(preset, ranked_passing, result, transcript)
        if "review" in preset.ai_context and claude:
            facts = {
                sym: review_facts(sym, date.today(), _price_text(bars.get(sym, [])),
                                  contexts.get(sym), research.get(sym))
                for sym in ranked_passing
            }
            self._add_review(preset, facts, result, transcript)
        return result, transcript

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _stock_context(
        self,
        preset: Preset,
        passing: list[str],
        sectors: Mapping[str, str],
        closes: Mapping[str, Mapping[str, float]],
    ) -> tuple[dict[str, Any], str]:
        """Earnings, sector and market context for the Stage 3 stocks (SRD-SCR-018.002–.007)."""
        today = date.today()
        earnings: Mapping[str, date | None] = {}
        if "earnings" in preset.ai_context:
            lookup = self._earnings_lookup or EarningsLookup().next_dates
            earnings = lookup(passing, today)
        headlines: Mapping[str, Sequence[Headline]] = {}
        if "news" in preset.ai_context:
            news_lookup = self._news_lookup or NewsLookup().headlines
            headlines = news_lookup(passing, datetime.now(timezone.utc))
        company: Mapping[str, CompanyFacts] = {}
        company_kinds = [kind for kind in preset.ai_context if kind in COMPANY_KINDS]
        if company_kinds:
            company_lookup = self._company_lookup or CompanyLookup().facts
            company = company_lookup(passing, company_kinds, today)
        return build_context(passing, preset.ai_context, sectors, closes, earnings, today,
                             headlines=headlines, company=company)

    def _add_research(
        self,
        preset: Preset,
        picks: list[str],
        result: dict[str, dict[str, Any]],
        transcript: list[AITranscriptTurn],
    ) -> Mapping[str, Research]:
        """Web research for the final picks; a major risk adds a flag (SRD-SCR-019.005–.007)."""
        _log.info("[Screener] Web research for %d stock(s) started", len(picks))
        runner = self._research_runner or research_picks
        found = runner(picks, preset.ai_model, date.today())
        for sym, research in found.items():
            if sym not in result:
                continue
            result[sym]["ai_research"] = research.to_dict()
            if research.risk:
                flags = list(result[sym].get("ai_flags", []))
                result[sym]["ai_flags"] = [*flags, f"Research: {research.risk}"]
        transcript.append(AITranscriptTurn(
            role="system",
            content=f"Web research done for {len(found)} of {len(picks)} stock(s).",
        ))
        return found

    def _add_review(
        self,
        preset: Preset,
        facts: Mapping[str, str],
        result: dict[str, dict[str, Any]],
        transcript: list[AITranscriptTurn],
    ) -> None:
        """Blind bull vs bear review; Wait or Avoid adds a flag (SRD-SCR-020.007–.009)."""
        _log.info("[Screener] Bull vs bear review for %d stock(s) started", len(facts))
        runner = self._review_runner or review_picks
        runs = runner(facts, preset.ai_model)
        for sym, run in runs.items():
            transcript.append(AITranscriptTurn(
                role="user", content=f"Bull vs bear · {sym}\n{run.facts}",
            ))
            transcript.append(AITranscriptTurn(
                role="assistant", content=run.reply,
                response_time_ms=int(run.seconds * 1000),
            ))
            if run.review is None or sym not in result:
                continue
            result[sym]["ai_review"] = run.review.to_dict()
            if run.review.verdict in ("Wait", "Avoid"):
                flags = list(result[sym].get("ai_flags", []))
                result[sym]["ai_flags"] = [*flags, f"Review: {run.review.verdict.lower()}"]

    def _get_registry(self) -> ScreenerRegistry:
        return self._registry if self._registry is not None else ScreenerRegistry()

    def _get_storage(self) -> ScreenerResultsStorage:
        return self._storage if self._storage is not None else ScreenerResultsStorage()


def _price_text(bars: Sequence[Any]) -> str:
    """Price line for the review from Stage 3 daily bars."""
    return price_line([b.close for b in bars], [b.high for b in bars], [b.low for b in bars])
