"""Tests for MD-BKT-001.006.M04 — backtest/downloader.py (fake IB, no TWS)."""
from __future__ import annotations

import asyncio
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

from us_swing.backtest.downloader import BacktestDownloader
from us_swing.backtest.planner import Job
from us_swing.backtest.settings import DownloadState
from us_swing.backtest.store import BacktestStore
from us_swing.broker.pacing import PacingQueue


@dataclass
class _Bar:
    date: Any
    open: float = 10.0
    high: float = 11.0
    low: float = 9.0
    close: float = 10.0
    volume: float = 100.0


Handler = Callable[[str, str], list[_Bar]]


class _FakeIB:
    def __init__(self, handler: Handler, delay: float = 0.0, ib_timeout: float = 60.0,
                 heads: dict[str, datetime] | None = None) -> None:
        self.handler = handler
        self.delay = delay
        self.ib_timeout = ib_timeout
        self.heads = heads or {}
        self.calls: list[tuple[str, str]] = []
        self.head_calls: list[str] = []

    async def reqHeadTimeStampAsync(self, contract: Any, **_: Any) -> datetime | list[Any]:
        self.head_calls.append(contract.symbol)
        return self.heads.get(contract.symbol, [])

    async def reqHistoricalDataAsync(self, contract: Any, **kwargs: Any) -> list[_Bar]:
        self.calls.append((contract.symbol, kwargs["durationStr"]))
        timeout = kwargs.get("timeout", self.ib_timeout)
        if self.delay >= timeout:
            await asyncio.sleep(timeout)
            return []
        await asyncio.sleep(self.delay)
        return self.handler(contract.symbol, kwargs["barSizeSetting"])


def _daily(_symbol: str, _bar_size: str) -> list[_Bar]:
    return [_Bar(date(2025, 1, 2)), _Bar(date(2025, 1, 3))]


def _downloader(tmp_path: Path, jobs: list[Job]) -> BacktestDownloader:
    return BacktestDownloader(
        jobs, BacktestStore(tmp_path),
        pacing=PacingQueue(limit=1000), retry_wait_s=0.0, timeout_s=5.0,
    )


def _job_1d(symbol: str) -> Job:
    return Job(symbol, "1d", date(2025, 1, 1), date(2025, 1, 3), "1 Y")


def test_jobs_saved_with_progress(tmp_path: Path) -> None:
    """UT-BKT-001.006.M04.T01: Each job is saved and progress is emitted per job."""
    dl = _downloader(tmp_path, [_job_1d("AAPL"), _job_1d("MSFT")])
    seen: list[tuple[str, int, int, str]] = []
    dl.progress.connect(lambda *a: seen.append(a))

    ok, _msg = asyncio.run(dl.run_jobs(_FakeIB(_daily)))

    assert ok
    assert [(s[1], s[2]) for s in seen] == [(1, 2), (2, 2)]
    assert len(BacktestStore(tmp_path).read("AAPL", "1d")) == 2
    assert len(BacktestStore(tmp_path).read("MSFT", "1d")) == 2


def test_retry_then_mark_failed(tmp_path: Path) -> None:
    """UT-BKT-001.006.M04.T02: A stock that times out 3 times is marked failed; others run."""
    def handler(symbol: str, bar_size: str) -> list[_Bar]:
        if symbol == "AAPL":
            raise asyncio.TimeoutError
        return _daily(symbol, bar_size)

    jobs = [_job_1d("AAPL"), _job_1d("MSFT"),
            Job("AAPL", "3m", date(2024, 10, 3), date(2025, 1, 3), "3 M")]
    ib = _FakeIB(handler)

    asyncio.run(_downloader(tmp_path, jobs).run_jobs(ib))

    assert [c for c in ib.calls if c[0] == "AAPL"] == [("AAPL", "1 Y")] * 3
    assert DownloadState.load(tmp_path).failed == ["AAPL"]
    assert len(BacktestStore(tmp_path).read("MSFT", "1d")) == 2


def test_empty_window_sets_no_floor(tmp_path: Path) -> None:
    """UT-BKT-001.006.M04.T03: An empty 3m window sets no floor, so it is asked again."""
    store = BacktestStore(tmp_path)
    recent = [_Bar(datetime(2025, 1, 2, 15, 0, tzinfo=timezone.utc))]
    asyncio.run(_downloader(tmp_path, [
        Job("AAPL", "3m", date(2024, 10, 3), date(2025, 1, 3), "3 M"),
    ]).run_jobs(_FakeIB(lambda s, b: recent)))
    assert store.coverage("AAPL", "3m") is not None

    old = Job("AAPL", "3m", date(2024, 7, 3), date(2024, 10, 3), "3 M")
    asyncio.run(_downloader(tmp_path, [old]).run_jobs(_FakeIB(lambda s, b: [])))

    assert DownloadState.load(tmp_path).floors == {}


def test_late_listed_1d_sets_floor(tmp_path: Path) -> None:
    """UT-BKT-001.017.M04.T01: A 1d answer starting well after the asked start sets the floor."""
    job = Job("NEWCO", "1d", date(2024, 1, 1), date(2025, 1, 3), "2 Y")

    asyncio.run(_downloader(tmp_path, [job]).run_jobs(_FakeIB(_daily)))

    assert DownloadState.load(tmp_path).floors == {"NEWCO": date(2025, 1, 2)}


def test_short_answer_for_old_stock_sets_no_floor(tmp_path: Path) -> None:
    """UT-BKT-001.021.M04.T01: A short 1d answer for a stock IBKR shows trading before the
    asked start sets no floor, so the older days are asked again."""
    job = Job("ODFL", "1d", date(2024, 1, 1), date(2025, 1, 3), "2 Y")
    ib = _FakeIB(_daily, heads={"ODFL": datetime(1991, 10, 24, tzinfo=timezone.utc)})

    asyncio.run(_downloader(tmp_path, [job]).run_jobs(ib))

    assert DownloadState.load(tmp_path).floors == {}


def test_slow_empty_answer_is_timeout(tmp_path: Path) -> None:
    """UT-BKT-001.006.M04.T04: An empty answer after the timeout is retried, not a floor."""
    store = BacktestStore(tmp_path)
    recent = [_Bar(datetime(2025, 1, 2, 15, 0, tzinfo=timezone.utc))]
    asyncio.run(_downloader(tmp_path, [
        Job("AAPL", "3m", date(2024, 10, 3), date(2025, 1, 3), "3 M"),
    ]).run_jobs(_FakeIB(lambda s, b: recent)))

    old = Job("AAPL", "3m", date(2024, 7, 3), date(2024, 10, 3), "3 M")
    ib = _FakeIB(lambda s, b: recent, delay=0.1, ib_timeout=0.01)
    dl = BacktestDownloader([old], store, retry_wait_s=0.0, timeout_s=0.03)
    asyncio.run(dl.run_jobs(ib))

    state = DownloadState.load(tmp_path)
    assert len(ib.calls) == 3
    assert state.floors == {}
    assert state.failed == ["AAPL"]


def test_stop_ends_after_current_job(tmp_path: Path) -> None:
    """UT-BKT-001.007.M04.T01: A stop during job 1 saves it and skips the rest."""
    jobs = [_job_1d("AAPL"), _job_1d("MSFT"), _job_1d("NVDA")]
    dl = _downloader(tmp_path, jobs)

    def handler(symbol: str, bar_size: str) -> list[_Bar]:
        dl.request_stop()
        return _daily(symbol, bar_size)

    ib = _FakeIB(handler)
    asyncio.run(dl.run_jobs(ib))

    assert [c[0] for c in ib.calls] == ["AAPL"]
    assert len(BacktestStore(tmp_path).read("AAPL", "1d")) == 2
    assert BacktestStore(tmp_path).read("MSFT", "1d").empty


def test_stopped_run_not_reported_complete(tmp_path: Path) -> None:
    """UT-BKT-001.007.M04.T02: A stopped run returns ok False with message Stopped."""
    dl = _downloader(tmp_path, [_job_1d("AAPL"), _job_1d("MSFT"), _job_1d("NVDA")])

    def handler(symbol: str, bar_size: str) -> list[_Bar]:
        dl.request_stop()
        return _daily(symbol, bar_size)

    assert asyncio.run(dl.run_jobs(_FakeIB(handler))) == (False, "Stopped")


def test_first_trade_saved_and_older_jobs_skipped(tmp_path: Path) -> None:
    """UT-BKT-001.020.M04.T01: IBKR's first trade date is asked once and saved; a request that
    ends before it is not sent (ISS-BKT-0005)."""
    jobs = [Job("PLTR", "3m", date(2020, 10, 1), date(2020, 12, 31), "3 M"),
            Job("PLTR", "3m", date(2020, 7, 1), date(2020, 9, 29), "3 M"),
            Job("PLTR", "3m", date(2020, 4, 1), date(2020, 6, 30), "3 M")]
    ib = _FakeIB(lambda s, b: [], heads={"PLTR": datetime(2020, 9, 30, 13, 30,
                                                          tzinfo=timezone.utc)})

    asyncio.run(_downloader(tmp_path, jobs).run_jobs(ib))

    assert ib.head_calls == ["PLTR"]
    assert ib.calls == [("PLTR", "3 M")]
    assert DownloadState.load(tmp_path).first_trade == {"PLTR": date(2020, 9, 30)}


def test_no_first_trade_answer_keeps_jobs(tmp_path: Path) -> None:
    """UT-BKT-001.020.M04.T02: No first trade answer saves nothing and sends every job; a
    delta run does not ask (ISS-BKT-0005)."""
    jobs = [Job("AAPL", "3m", date(2020, 7, 1), date(2020, 9, 29), "3 M"),
            Job("AAPL", "3m", date(2020, 4, 1), date(2020, 6, 30), "3 M")]
    ib = _FakeIB(lambda s, b: [])

    asyncio.run(_downloader(tmp_path, jobs).run_jobs(ib))

    assert ib.head_calls == ["AAPL"] and len(ib.calls) == 2
    assert DownloadState.load(tmp_path).first_trade == {}

    delta_ib = _FakeIB(lambda s, b: [])
    delta = BacktestDownloader(jobs, BacktestStore(tmp_path), pacing=PacingQueue(limit=1000),
                               retry_wait_s=0.0, timeout_s=5.0, delta=True)
    asyncio.run(delta.run_jobs(delta_ib))
    assert delta_ib.head_calls == []
