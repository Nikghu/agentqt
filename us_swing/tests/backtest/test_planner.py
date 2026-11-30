"""Tests for MD-BKT-001.005.M03 — backtest/planner.py."""
from __future__ import annotations

from datetime import date

from us_swing.backtest.planner import Job, plan
from us_swing.backtest.settings import BacktestDataSettings
from us_swing.backtest.store import Timeframe

Coverage = dict[tuple[str, Timeframe], tuple[date, date]]
_RANGE_2025 = BacktestDataSettings(start_date=date(2025, 1, 1), end_date=date(2025, 12, 31))
_LATEST = BacktestDataSettings(start_date=date(2025, 1, 1))


def _plan(
    settings: BacktestDataSettings,
    cov: Coverage,
    *,
    symbols: tuple[str, ...] = ("AAPL", "MSFT"),
    floors: dict[str, date] | None = None,
    last_session: date = date(2025, 12, 31),
    delta_only: bool = False,
) -> list[Job]:
    return plan(
        list(symbols), settings, lambda s, tf: cov.get((s, tf)), floors or {},
        last_session, delta_only,
    )


def test_empty_store_plan() -> None:
    """UT-BKT-001.005.M03.T01: One stock at a time: its 1d, then its 3m newest end first."""
    jobs = _plan(_RANGE_2025, {})

    assert [(j.symbol, j.tf) for j in jobs] == (
        [("AAPL", "1d")] + [("AAPL", "3m")] * 4 + [("MSFT", "1d")] + [("MSFT", "3m")] * 4
    )
    assert all(j.duration == "1 Y" for j in jobs if j.tf == "1d")
    for symbol in ("AAPL", "MSFT"):
        m3 = [j for j in jobs if j.symbol == symbol and j.tf == "3m"]
        assert all(j.duration == "3 M" for j in m3)
        assert [j.end for j in m3] == sorted((j.end for j in m3), reverse=True)
        assert m3[0].end == date(2025, 12, 31)
        assert min(j.end for j in m3) >= date(2025, 1, 1)


def test_stock_with_saved_gap_finishes_before_next() -> None:
    """UT-BKT-001.005.M03.T05: A stock needing new and old 3m finishes them all before the next."""
    cov: Coverage = {("AAPL", "1d"): (date(2025, 1, 2), date(2025, 12, 31)),
                     ("AAPL", "3m"): (date(2025, 7, 1), date(2025, 10, 31)),
                     ("MSFT", "1d"): (date(2025, 1, 2), date(2025, 12, 31)),
                     ("MSFT", "3m"): (date(2025, 1, 2), date(2025, 12, 31))}

    jobs = _plan(_RANGE_2025, cov)

    assert {j.symbol for j in jobs} == {"AAPL"}
    assert [j.end for j in jobs] == sorted((j.end for j in jobs), reverse=True)
    assert jobs[0].end == date(2025, 12, 31)
    assert jobs[-1].start == date(2025, 1, 1)


def test_fully_saved_store_has_no_jobs() -> None:
    """UT-BKT-001.005.M03.T02: A store that already covers the range plans nothing."""
    full = (date(2025, 1, 2), date(2025, 12, 31))
    cov: Coverage = {(s, tf): full for s in ("AAPL", "MSFT") for tf in ("1d", "3m")}

    assert _plan(_RANGE_2025, cov) == []


def test_earlier_start_backfills_only_older_windows() -> None:
    """UT-BKT-001.005.M03.T03: Moving start earlier plans only older windows and one 1d job."""
    saved = (date(2024, 1, 2), date(2025, 12, 31))
    cov: Coverage = {("AAPL", "1d"): saved, ("AAPL", "3m"): saved}
    settings = BacktestDataSettings(start_date=date(2023, 1, 1), end_date=date(2025, 12, 31))

    jobs = _plan(settings, cov, symbols=("AAPL",))

    jobs_1d = [j for j in jobs if j.tf == "1d"]
    jobs_3m = [j for j in jobs if j.tf == "3m"]
    assert len(jobs_1d) == 1
    assert jobs_1d[0].end < date(2024, 1, 2)
    assert jobs_3m
    assert all(date(2023, 1, 1) <= j.end < date(2024, 1, 2) for j in jobs_3m)


def test_floor_skips_windows_before_first_data() -> None:
    """UT-BKT-001.005.M03.T04: No 3m job ends before the stock's floor."""
    jobs = _plan(_RANGE_2025, {}, symbols=("AAPL",), floors={"AAPL": date(2025, 6, 1)})

    jobs_3m = [j for j in jobs if j.tf == "3m"]
    assert jobs_3m
    assert all(j.end > date(2025, 6, 1) for j in jobs_3m)


def test_delta_asks_days_since_last_bar() -> None:
    """UT-BKT-001.008.M03.T01: Delta asks for trading days since the last bar plus one."""
    saved = (date(2025, 1, 2), date(2025, 12, 26))
    cov: Coverage = {(s, tf): saved for s in ("AAPL", "MSFT") for tf in ("1d", "3m")}

    jobs = _plan(_LATEST, cov, delta_only=True)

    assert len(jobs) == 4
    assert {(j.symbol, j.tf) for j in jobs} == {
        ("AAPL", "1d"), ("MSFT", "1d"), ("AAPL", "3m"), ("MSFT", "3m"),
    }
    assert all(j.duration == "4 D" and j.end == date(2025, 12, 31) for j in jobs)


def test_delta_skips_up_to_date_stock() -> None:
    """UT-BKT-001.008.M03.T02: Delta skips a stock saved to the last session; one day asks 2 D."""
    current = (date(2025, 1, 2), date(2025, 12, 31))
    one_day = (date(2025, 1, 2), date(2025, 12, 30))
    cov: Coverage = {("AAPL", "1d"): current, ("AAPL", "3m"): current,
                     ("MSFT", "1d"): one_day, ("MSFT", "3m"): one_day}

    jobs = _plan(_LATEST, cov, delta_only=True)

    assert [(j.symbol, j.duration) for j in jobs] == [("MSFT", "2 D"), ("MSFT", "2 D")]


def test_no_delta_with_fixed_end_date() -> None:
    """UT-BKT-001.008.M03.T03: Delta plans nothing when the end date is fixed."""
    saved = (date(2025, 1, 2), date(2025, 12, 26))
    cov: Coverage = {("AAPL", "1d"): saved, ("AAPL", "3m"): saved}

    assert _plan(_RANGE_2025, cov, symbols=("AAPL",), delta_only=True) == []


def test_spy_gets_daily_jobs_only() -> None:
    """UT-BKT-001.015.M03.T01: SPY (daily only) gets 1d jobs and no 3m jobs."""
    jobs = plan(["AAPL"], _RANGE_2025, lambda _s, _tf: None, {}, date(2025, 12, 31),
                daily_only=("SPY",))

    assert ("SPY", "1d") in {(j.symbol, j.tf) for j in jobs}
    assert not [j for j in jobs if j.symbol == "SPY" and j.tf == "3m"]


def test_saved_spy_has_no_jobs() -> None:
    """UT-BKT-001.015.M03.T02: SPY already saved for the range gives no SPY job."""
    cov: Coverage = {("SPY", "1d"): (date(2024, 9, 23), date(2025, 12, 31))}

    jobs = plan([], _RANGE_2025, lambda s, tf: cov.get((s, tf)), {}, date(2025, 12, 31),
                daily_only=("SPY",))

    assert jobs == []


def test_daily_only_starts_100_days_early() -> None:
    """UT-BKT-001.018.M03.T01: Daily-only symbols reach 100 days before the start date."""
    jobs = plan(["AAPL"], _RANGE_2025, lambda _s, _tf: None, {}, date(2025, 12, 31),
                daily_only=("SPY", "XLK"))

    for symbol in ("SPY", "XLK"):
        daily = [j for j in jobs if j.symbol == symbol]
        assert min(j.start for j in daily) == date(2024, 9, 23)
    assert min(j.start for j in jobs if j.symbol == "AAPL") == date(2025, 1, 1)


def test_sector_etfs_get_daily_jobs_only() -> None:
    """UT-BKT-001.018.M03.T02: RSP and all 11 sector ETFs get 1d jobs and no 3m jobs."""
    from us_swing.core.stock_context import SECTOR_SYMBOLS

    jobs = plan(["AAPL"], _RANGE_2025, lambda _s, _tf: None, {}, date(2025, 12, 31),
                daily_only=("SPY", *SECTOR_SYMBOLS))

    assert len(SECTOR_SYMBOLS) == 12
    for symbol in ("SPY", *SECTOR_SYMBOLS):
        assert {j.tf for j in jobs if j.symbol == symbol} == {"1d"}


def test_spy_and_sectors_come_first() -> None:
    """UT-BKT-001.019.M03.T01: SPY and sector ETF jobs come before every stock job,
    in full and delta runs."""
    saved: Coverage = {("AAPL", "1d"): (date(2025, 1, 2), date(2025, 12, 1)),
                       ("AAPL", "3m"): (date(2025, 1, 2), date(2025, 12, 1)),
                       ("SPY", "1d"): (date(2024, 9, 23), date(2025, 12, 1)),
                       ("XLK", "1d"): (date(2024, 9, 23), date(2025, 12, 1))}
    for cov, delta in ((lambda _s, _tf: None, False), (lambda s, tf: saved.get((s, tf)), True)):
        jobs = plan(["AAPL", "MSFT"], _LATEST, cov, {}, date(2025, 12, 31),
                    delta_only=delta, daily_only=("SPY", "XLK"))

        firsts = [j.symbol for j in jobs[:2]]
        assert firsts == ["SPY", "XLK"]
        assert all(j.symbol not in ("SPY", "XLK") for j in jobs[2:])


def test_daily_only_ignores_floor() -> None:
    """UT-BKT-001.021.M03.T01: A saved floor never stops SPY's older daily candles."""
    saved: Coverage = {("SPY", "1d"): (date(2025, 9, 22), date(2025, 12, 31))}

    jobs = plan([], _RANGE_2025, lambda s, tf: saved.get((s, tf)), {"SPY": date(2026, 1, 2)},
                date(2025, 12, 31), daily_only=("SPY",))

    assert [(j.start, j.end) for j in jobs] == [(date(2024, 9, 23), date(2025, 9, 21))]


def test_gap_days_asked_again() -> None:
    """UT-BKT-001.005.M03.T06: Missing 3m days get short requests, next days joined; days
    before the start and delta runs get none (ISS-BKT-0003)."""
    full: Coverage = {("AAPL", "1d"): (date(2025, 1, 2), date(2025, 12, 31)),
                      ("AAPL", "3m"): (date(2025, 1, 2), date(2025, 12, 31))}
    gaps = {"AAPL": [date(2024, 12, 5), date(2025, 3, 6), date(2025, 3, 7),
                     date(2025, 3, 10), date(2025, 7, 2)]}

    jobs = plan(["AAPL"], _RANGE_2025, lambda s, tf: full.get((s, tf)), {},
                date(2025, 12, 31), gaps=gaps)
    delta = plan(["AAPL"], _LATEST, lambda s, tf: full.get((s, tf)), {},
                 date(2025, 12, 31), True, gaps=gaps)

    assert [(j.tf, j.start, j.end, j.duration) for j in jobs] == [
        ("3m", date(2025, 7, 2), date(2025, 7, 2), "1 D"),
        ("3m", date(2025, 3, 6), date(2025, 3, 10), "3 D"),
    ]
    assert delta == []