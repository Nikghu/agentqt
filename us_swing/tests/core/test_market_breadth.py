"""Tests for core/market_breadth.py (MD-GUI-048.002.M02)."""
from __future__ import annotations

import datetime

import pytest

from us_swing.core.market_breadth import rotation_trails, sector_breadth


def _days(n: int) -> list[str]:
    start = datetime.date(2026, 6, 1)
    return [(start + datetime.timedelta(days=i)).isoformat() for i in range(n)]


def _series(values: list[float]) -> dict[str, float]:
    return dict(zip(_days(len(values)), values, strict=True))


def test_breadth_share_per_sector():
    """UT-GUI-048.002.M02.T01: Breadth is the share of a sector's stocks above their average."""
    rising = [100.0 + i for i in range(30)]
    falling = [200.0 - i for i in range(30)]
    closes = {"RSP": _series([100.0] * 30), "AAA": _series(rising), "BBB": _series(falling),
              "CCC": _series(rising)}
    data = sector_breadth(closes, {"AAA": "XLK", "BBB": "XLK", "CCC": "XLE"}, sessions=5)
    rows = {row.symbol: row for row in data.rows}
    assert data.days == tuple(_days(30)[-5:])
    assert rows["XLK"].shares == (50.0,) * 5 and rows["XLK"].counts == (2,) * 5
    assert rows["XLE"].shares == (100.0,) * 5
    assert len(data.rows) == 11


def test_breadth_short_history_left_out():
    """UT-GUI-048.002.M02.T02: A stock with too few closes is left out; empty sector is None."""
    closes = {"RSP": _series([100.0] * 30), "AAA": _series([100.0 + i for i in range(30)]),
              "NEW": _series([50.0] * 10)}
    data = sector_breadth(closes, {"AAA": "XLK", "NEW": "XLK"}, sessions=3)
    rows = {row.symbol: row for row in data.rows}
    assert rows["XLK"].counts == (1, 1, 1) and rows["XLK"].shares == (100.0,) * 3
    assert rows["XLU"].shares == (None, None, None)
    assert sector_breadth({}, {"AAA": "XLK"}).days == ()


def test_rotation_rising_sector_is_leading():
    """UT-GUI-048.003.M02.T01: A sector speeding up against RSP has trend and momentum > 100."""
    closes = {"RSP": _series([100.0] * 60),
              "XLK": _series([100.0 * 1.0005 ** (i * i) for i in range(60)]),
              "XLF": _series([100.0 * 1.01 ** i for i in range(60)]),
              "XLU": _series([100.0] * 60)}
    days, trails = rotation_trails(closes)
    by = {t.symbol: t for t in trails}
    assert days == tuple(_days(60)[-10:])
    assert set(by) == {"XLK", "XLF", "XLU"}
    assert len(by["XLK"].trend) == len(by["XLK"].momentum) == 10
    assert all(v > 100 for v in by["XLK"].trend + by["XLK"].momentum)
    assert by["XLF"].trend[-1] > 100
    assert by["XLF"].momentum[-1] == pytest.approx(100.0)
    assert by["XLU"].trend[-1] == pytest.approx(100.0)
    assert by["XLU"].momentum[-1] == pytest.approx(100.0)


def test_rotation_too_few_closes():
    """UT-GUI-048.003.M02.T02: Too few closes or no RSP give no trails."""
    closes = {"RSP": _series([100.0] * 60), "XLK": _series([100.0] * 20)}
    assert rotation_trails(closes) == ((), [])
    assert rotation_trails({"XLK": _series([100.0] * 60)}) == ((), [])
