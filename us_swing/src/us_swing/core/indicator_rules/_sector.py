"""
Module: MD-SCR-015.020.M43 — core/indicator_rules/_sector.py
Parent SRD: SRD-SCR-015.020

Sector rules: the stock's GICS sector is mapped to its sector ETF and compared
with RSP on daily closes up to the screened day. Sector rank and Sector vs RSP %
use the ETF's gain minus RSP's gain over N bars; Sector map box uses the same
trend and momentum as the Dashboard Rotation Map.
"""
from __future__ import annotations

from collections.abc import Mapping

from us_swing.core.market_breadth import Closes, quadrant, rotation_trails
from us_swing.core.stock_context import GICS_TO_ETF, SECTOR_BENCHMARK, SECTOR_ETFS

SECTOR_RANK = "sector_rank"
SECTOR_VS_RSP = "sector_vs_rsp"
SECTOR_BOX = "sector_box"
SECTOR_RULES = (SECTOR_RANK, SECTOR_VS_RSP, SECTOR_BOX)
BOXES = ("leading", "improving", "weakening", "lagging")


def sector_moves(closes: Closes, bars_back: int) -> dict[str, float]:
    """Each sector ETF's gain minus RSP's gain over ``bars_back`` RSP bars, in %."""
    bench = closes.get(SECTOR_BENCHMARK, {})
    days = sorted(day for day, close in bench.items() if close)
    if len(days) <= bars_back:
        return {}
    start, end = days[-1 - bars_back], days[-1]
    bench_move = bench[end] / bench[start] - 1
    moves: dict[str, float] = {}
    for etf, _name in SECTOR_ETFS:
        series = closes.get(etf, {})
        if series.get(start) and series.get(end):
            moves[etf] = (series[end] / series[start] - 1 - bench_move) * 100
    return moves


def sector_ranks(moves: Mapping[str, float]) -> dict[str, float]:
    """Rank 1 for the ETF with the biggest move, then 2, 3 and so on."""
    ordered = sorted(moves, key=lambda etf: -moves[etf])
    return {etf: float(i) for i, etf in enumerate(ordered, start=1)}


def sector_boxes(closes: Closes) -> dict[str, str]:
    """Each sector ETF's Rotation Map box on the last RSP day."""
    _days, trails = rotation_trails(closes, sessions=1)
    return {t.symbol: quadrant(t.trend[-1], t.momentum[-1]) for t in trails}


def sector_table(indicator_id: str, closes: Closes,
                 params: Mapping[str, float]) -> dict[str, float]:
    """Value per sector ETF for one sector rule; a missing ETF has no value."""
    if indicator_id == SECTOR_BOX:
        return {etf: 1.0 if params.get(box, 0.0) >= 0.5 else 0.0
                for etf, box in sector_boxes(closes).items()}
    moves = sector_moves(closes, int(params["lookback"]))
    return sector_ranks(moves) if indicator_id == SECTOR_RANK else moves


def sector_value(table: Mapping[str, float], gics: str | None) -> float | None:
    """The table value for a stock's GICS sector, or None when unknown."""
    etf = GICS_TO_ETF.get(gics or "")
    return None if etf is None else table.get(etf)
