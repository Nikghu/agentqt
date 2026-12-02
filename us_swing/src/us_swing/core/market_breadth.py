"""
Module: MD-GUI-048.002.M02 — Market breadth and sector rotation
Parent SRD: SRD-GUI-048.002

Pure calculations behind the Dashboard Market page: the share of each sector's stocks
closing above their 20-day average, and each sector ETF's trend and momentum against
the equal-weight S&P 500 (RSP) for the Rotation Map.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

import numpy as np
import numpy.typing as npt

from us_swing.core.stock_context import SECTOR_BENCHMARK, SECTOR_ETFS

BREADTH_AVERAGE = 20
BREADTH_SESSIONS = 40
SMOOTH = 5
TREND_WINDOW = 20
MOMENTUM_LAG = 5
TRAIL_SESSIONS = 10
CLOSES_NEEDED = BREADTH_SESSIONS + BREADTH_AVERAGE + 10

Closes = Mapping[str, Mapping[str, float]]


@dataclass(frozen=True, slots=True)
class BreadthRow:
    """One sector's breadth per session; ``shares`` is None where no stock was counted."""

    symbol: str
    name: str
    shares: tuple[float | None, ...]
    counts: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class SectorBreadth:
    """Breadth rows over the same sessions (ISO dates, oldest first)."""

    days: tuple[str, ...]
    rows: tuple[BreadthRow, ...]


@dataclass(frozen=True, slots=True)
class RotationTrail:
    """One sector ETF's trend and momentum per session, oldest first."""

    symbol: str
    name: str
    trend: tuple[float, ...]
    momentum: tuple[float, ...]


def quadrant(trend: float, momentum: float) -> str:
    """Rotation Map box for one point: 100 or more counts as the upper or right side."""
    if trend >= 100:
        return "leading" if momentum >= 100 else "weakening"
    return "improving" if momentum >= 100 else "lagging"


def _rolling_mean(values: npt.NDArray[np.float64], window: int) -> npt.NDArray[np.float64]:
    """Mean of each ``window`` values; item ``i`` ends at ``values[i + window - 1]``."""
    return np.asarray(np.convolve(values, np.ones(window) / window, mode="valid"),
                      dtype=np.float64)


def sector_breadth(closes: Closes, sector_of: Mapping[str, str],
                   sessions: int = BREADTH_SESSIONS,
                   average: int = BREADTH_AVERAGE) -> SectorBreadth:
    """Share of each sector's stocks closing above their ``average``-day mean, per session.

    Args:
        closes: Daily closes per symbol, keyed by ISO date.
        sector_of: Stock symbol → sector ETF symbol.
        sessions: Number of RSP sessions to return, newest last.
        average: Days in the moving average; a stock with fewer closes is left out.

    Returns:
        The sessions and one row per sector ETF; no sessions when RSP has no closes.
    """
    days = tuple(sorted(closes.get(SECTOR_BENCHMARK, {}))[-sessions:])
    tally = {etf: {day: [0, 0] for day in days} for etf, _name in SECTOR_ETFS}
    for symbol, etf in sector_of.items():
        series = closes.get(symbol)
        if not series or etf not in tally or len(series) < average:
            continue
        dates = sorted(series)
        values = np.array([series[day] for day in dates], dtype=np.float64)
        means = _rolling_mean(values, average)
        for i in range(average - 1, len(dates)):
            count = tally[etf].get(dates[i])
            if count is not None:
                count[0] += int(values[i] > means[i - average + 1])
                count[1] += 1
    rows = tuple(
        BreadthRow(
            etf, name,
            tuple(100.0 * up / n if n else None for up, n in (tally[etf][d] for d in days)),
            tuple(tally[etf][d][1] for d in days),
        )
        for etf, name in SECTOR_ETFS
    )
    return SectorBreadth(days, rows)


def rotation_trails(closes: Closes, sessions: int = TRAIL_SESSIONS,
                    window: int = TREND_WINDOW,
                    lag: int = MOMENTUM_LAG) -> tuple[tuple[str, ...], list[RotationTrail]]:
    """Trend and momentum of each sector ETF against RSP for the last ``sessions``.

    The ETF ÷ RSP ratio is first smoothed over ``SMOOTH`` sessions. Trend is
    100 × smoothed ratio ÷ its ``window``-session mean; momentum is
    100 × trend ÷ trend ``lag`` sessions before. Both sit near 100.

    Returns:
        RSP's last ``sessions`` dates and the trails; an ETF with too few closes on
        RSP dates is left out, and no trails give no dates.
    """
    bench = closes.get(SECTOR_BENCHMARK, {})
    bench_days = sorted(day for day, close in bench.items() if close)
    need = SMOOTH - 1 + window + lag + sessions - 1
    trails: list[RotationTrail] = []
    for etf, name in SECTOR_ETFS:
        series = closes.get(etf, {})
        dates = [day for day in bench_days if day in series]
        if len(dates) < need:
            continue
        raw = np.array([series[day] / bench[day] for day in dates], dtype=np.float64)
        ratio = _rolling_mean(raw, SMOOTH)
        trend = 100.0 * ratio[window - 1:] / _rolling_mean(ratio, window)
        momentum = 100.0 * trend[lag:] / trend[:-lag]
        trails.append(RotationTrail(
            etf, name,
            tuple(float(v) for v in trend[-sessions:]),
            tuple(float(v) for v in momentum[-sessions:]),
        ))
    return (tuple(bench_days[-sessions:]) if trails else ()), trails
