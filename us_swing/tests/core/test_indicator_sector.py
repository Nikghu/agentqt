"""Unit tests: MD-SCR-015.020.M43 — core/indicator_rules/_sector.py and the sector rules."""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np

from us_swing.core.indicator_rules import (
    Condition,
    Rule,
    RuleContext,
    evaluate_rule,
    settings_summary,
)
from us_swing.core.indicator_rules._sector import sector_boxes, sector_moves, sector_ranks
from us_swing.core.market_breadth import quadrant, rotation_trails
from us_swing.core.stock_context import SECTOR_ETFS

from .conftest import arrays_from_close

_DAYS = [(date(2025, 1, 1) + timedelta(days=i)).isoformat() for i in range(60)]
_ETFS = [sym for sym, _name in SECTOR_ETFS]
_SPEEDING_UP = [100 * 1.0005 ** (i * i) for i in range(60)]       # leading
_FALLING_FASTER = [100 * 0.9995 ** (i * i) for i in range(60)]   # lagging
_TOPPING = [100 * 1.01 ** min(i, 50) for i in range(60)]         # weakening at the end
_BASING = [100 * 0.99 ** min(i, 50) for i in range(60)]          # improving at the end
_SECTORS = {"AAPL": "Information Technology", "JPM": "Financials", "XOM": "Energy",
            "NEE": "Utilities", "ZZZ": "Unknown"}
_ARRAYS = arrays_from_close(np.linspace(10, 20, 60))


def _closes(paths: dict[str, list[float]]) -> dict[str, dict[str, float]]:
    """RSP flat at 100; each ETF follows ``paths[sym]`` (flat 100 if missing)."""
    out = {"RSP": dict.fromkeys(_DAYS, 100.0)}
    for sym in _ETFS:
        out[sym] = dict(zip(_DAYS, paths.get(sym, [100.0] * 60), strict=True))
    return out


def _steady(moves: dict[str, float]) -> dict[str, dict[str, float]]:
    return _closes({s: [100 * (1 + pct / 100) ** i for i in range(60)] for s, pct in moves.items()})


def _passes(rule: Rule, closes: dict[str, dict[str, float]]) -> set[str]:
    ctx = RuleContext(sectors=_SECTORS, sector_closes=closes)
    return {s for s in _SECTORS if evaluate_rule(rule, s, _ARRAYS, ctx)[0]}


def test_moves_and_ranks() -> None:
    """UT-SCR-015.020.M43.T01: Moves are ETF gain minus RSP gain; rank 1 is the strongest."""
    moves = sector_moves(_steady({"XLK": 2, "XLF": 1, "XLE": -2}), 5)
    ranks = sector_ranks(moves)

    assert round(moves["XLK"], 2) == round((1.02 ** 5 - 1) * 100, 2)
    assert (ranks["XLK"], ranks["XLF"], ranks["XLE"]) == (1.0, 2.0, 11.0)
    assert sector_moves(_steady({}), 60) == {}


def test_sector_rank_rule() -> None:
    """UT-SCR-015.020.M26.T01: Sector rank at most 2 passes the top 2; at least 10 the bottom 2."""
    closes = _steady({"XLK": 2, "XLF": 1, "XLE": -2, "XLU": -1})

    top = Rule("sector_rank", Condition.AT_MOST, 2.0, params={"lookback": 5})
    bottom = Rule("sector_rank", Condition.AT_LEAST, 10.0, params={"lookback": 5})

    assert _passes(top, closes) == {"AAPL", "JPM"}
    assert _passes(bottom, closes) == {"XOM", "NEE"}


def test_sector_vs_rsp_rule() -> None:
    """UT-SCR-015.020.M26.T02: Sector vs RSP at least 0 keeps sectors beating RSP."""
    closes = _steady({"XLK": 2, "XLE": -2})

    beat = Rule("sector_vs_rsp", Condition.AT_LEAST, 0.5, params={"lookback": 5})
    trail = Rule("sector_vs_rsp", Condition.AT_MOST, -0.5, params={"lookback": 5})

    assert _passes(beat, closes) == {"AAPL"}
    assert _passes(trail, closes) == {"XOM"}


def test_sector_box_rule_matches_map() -> None:
    """UT-SCR-015.020.M26.T03: Sector map box passes ticked boxes, same box as the Dashboard map."""
    closes = _closes({"XLK": _SPEEDING_UP, "XLE": _FALLING_FASTER,
                      "XLF": _TOPPING, "XLU": _BASING})
    _days, trails = rotation_trails(closes)
    in_map = {t.symbol: quadrant(t.trend[-1], t.momentum[-1]) for t in trails}
    longs = Rule("sector_box", Condition.IS_TRUE,
                 params={"leading": 1, "improving": 1, "weakening": 0, "lagging": 0})

    assert [in_map[s] for s in ("XLK", "XLU", "XLF", "XLE")] == [
        "leading", "improving", "weakening", "lagging"]
    assert {s: sector_boxes(closes)[s] for s in in_map} == in_map
    assert _passes(longs, closes) >= {"AAPL", "NEE"}
    assert not _passes(longs, closes) & {"JPM", "XOM", "ZZZ"}
    assert settings_summary(longs) == "Leading, Improving"


def test_unknown_sector_or_no_data_fails() -> None:
    """UT-SCR-015.020.M26.T04: Unknown sector, or too few closes, fails with no value."""
    rule = Rule("sector_rank", Condition.AT_MOST, 11.0, params={"lookback": 5})
    ctx = RuleContext(sectors=_SECTORS, sector_closes=_steady({"XLK": 1}))
    empty = RuleContext(sectors=_SECTORS)

    assert evaluate_rule(rule, "ZZZ", _ARRAYS, ctx) == (False, None)
    assert evaluate_rule(rule, "AAPL", _ARRAYS, empty) == (False, None)
