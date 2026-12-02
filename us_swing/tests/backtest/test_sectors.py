"""Tests for MD-BKT-002.093.M16 — backtest/steps/sectors.py."""
from __future__ import annotations

from datetime import date, timedelta

import pandas as pd

from us_swing.backtest.spec import SectorFilterSpec
from us_swing.backtest.steps import sectors
from us_swing.core.stock_context import SECTOR_ETFS, SECTOR_SYMBOLS

_DAYS = [date(2025, 1, 1) + timedelta(days=i) for i in range(60)]
_ETFS = [sym for sym, _name in SECTOR_ETFS]
_ALL = SectorFilterSpec(True, longs=("leading",), shorts=("lagging",))


def _closes(paths: dict[str, list[float]], jump_last: str = "") -> dict[str, pd.Series]:
    """RSP flat at 100; each ETF follows ``paths[sym]`` (flat 100 if missing)."""
    out = {"RSP": pd.Series(100.0, index=_DAYS)}
    for sym in _ETFS:
        values = list(paths.get(sym, [100.0] * len(_DAYS)))
        if sym == jump_last:
            values[-1] *= 0.5
        out[sym] = pd.Series(values, index=_DAYS)
    return out


_SPEEDING_UP = [100 * 1.0005 ** (i * i) for i in range(60)]       # leading
_FALLING_FASTER = [100 * 0.9995 ** (i * i) for i in range(60)]   # lagging
_TOPPING = [100 * 1.01 ** min(i, 50) for i in range(60)]         # weakening at the end
_BASING = [100 * 0.99 ** min(i, 50) for i in range(60)]          # improving at the end


def test_boxes_match_rotation_map() -> None:
    """UT-BKT-002.101.M16.T01: Each sector lands in its Rotation Map box; ticked boxes open."""
    closes = _closes({"XLK": _SPEEDING_UP, "XLE": _FALLING_FASTER,
                      "XLF": _TOPPING, "XLU": _BASING})
    spec = SectorFilterSpec(True, longs=("leading", "improving"),
                            shorts=("lagging", "weakening"))

    gate = sectors.sector_gates(closes, [_DAYS[-1]], spec)[_DAYS[-1]]

    assert {"Information Technology", "Utilities"} <= gate.longs
    assert {"Energy", "Financials"} <= gate.shorts
    assert not gate.longs & {"Energy", "Financials"}


def test_uses_previous_closes() -> None:
    """UT-BKT-002.093.M16.T01: A day's box uses closes before it, not the day itself."""
    closes = _closes({"XLK": _SPEEDING_UP}, jump_last="XLK")

    gate = sectors.sector_gates(closes, [_DAYS[-1]], _ALL)[_DAYS[-1]]

    assert "Information Technology" in gate.longs


def test_unticked_box_stays_shut() -> None:
    """UT-BKT-002.101.M16.T02: A side with no ticked boxes gets no sectors."""
    closes = _closes({"XLK": _SPEEDING_UP, "XLE": _FALLING_FASTER})
    spec = SectorFilterSpec(True, longs=("leading",), shorts=())

    gate = sectors.sector_gates(closes, [_DAYS[-1]], spec)[_DAYS[-1]]

    assert "Information Technology" in gate.longs and gate.shorts == frozenset()


def test_too_little_history_gives_no_ranking() -> None:
    """UT-BKT-002.093.M16.T03: A day with too few closes for the map has no boxes."""
    closes = _closes({"XLK": _SPEEDING_UP})

    assert sectors.sector_gates(closes, [_DAYS[20]], _ALL) == {}


def test_missing_symbols() -> None:
    """UT-BKT-002.095.M16.T01: RSP or a sector ETF with no saved data is named."""
    have = {sym: True for sym in SECTOR_SYMBOLS}

    assert sectors.missing_symbols(have) == []
    assert sectors.missing_symbols({**have, "RSP": False, "XLC": False}) == ["RSP", "XLC"]


def test_same_box_as_dashboard_map() -> None:
    """UT-BKT-002.101.M16.T03: The box matches the Dashboard map on the same closes."""
    from us_swing.core.market_breadth import quadrant, rotation_trails

    closes = _closes({"XLK": _SPEEDING_UP, "XLE": _FALLING_FASTER,
                      "XLF": _TOPPING, "XLU": _BASING})
    before = {sym: {d.isoformat(): float(v) for d, v in s.items() if d < _DAYS[-1]}
              for sym, s in closes.items()}
    _days, trails = rotation_trails(before)
    every = SectorFilterSpec(True, longs=("leading", "improving", "weakening", "lagging"))
    in_map = {t.symbol: quadrant(t.trend[-1], t.momentum[-1]) for t in trails}

    assert len(sectors.sector_gates(closes, [_DAYS[-1]], every)[_DAYS[-1]].longs) == 11
    assert [in_map[s] for s in ("XLK", "XLU", "XLF", "XLE")] == [
        "leading", "improving", "weakening", "lagging"]
    for sym in ("XLK", "XLU", "XLF", "XLE"):
        only = SectorFilterSpec(True, longs=(in_map[sym],), shorts=())
        gate = sectors.sector_gates(closes, [_DAYS[-1]], only)[_DAYS[-1]]
        assert sectors.ETF_TO_GICS[sym] in gate.longs


def _steady(moves: dict[str, float]) -> dict[str, pd.Series]:
    """RSP flat; each ETF moves ``moves[sym]`` % a day."""
    return _closes({sym: [100 * (1 + pct / 100) ** i for i in range(len(_DAYS))]
                    for sym, pct in moves.items()})


def test_top_sectors_rank_against_rsp() -> None:
    """UT-BKT-002.103.M16.T01: Top sectors opens the top N for longs and bottom N for shorts."""
    closes = _steady({"XLK": 2, "XLF": 1, "XLE": -2, "XLU": -1})
    spec = SectorFilterSpec(True, method="top", top_n=2, range="1W")

    gate = sectors.sector_gates(closes, [_DAYS[-1]], spec)[_DAYS[-1]]

    assert gate.longs == {"Information Technology", "Financials"}
    assert gate.shorts == {"Energy", "Utilities"}


def test_top_sectors_must_beat_rsp() -> None:
    """UT-BKT-002.103.M16.T02: Must beat RSP keeps longs above RSP and shorts below it."""
    closes = _steady({"XLK": 2, "XLE": -2})
    on = SectorFilterSpec(True, method="top", top_n=3, range="1W", beat_benchmark=True)
    off = SectorFilterSpec(True, method="top", top_n=3, range="1W", beat_benchmark=False)

    gate_on = sectors.sector_gates(closes, [_DAYS[-1]], on)[_DAYS[-1]]
    gate_off = sectors.sector_gates(closes, [_DAYS[-1]], off)[_DAYS[-1]]

    assert (gate_on.longs, gate_on.shorts) == ({"Information Technology"}, {"Energy"})
    assert len(gate_off.longs) == 3 and "Information Technology" in gate_off.longs
    assert sectors.sector_gates(closes, [_DAYS[3]], on) == {}
