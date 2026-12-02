"""Tests for the UserStreamDataSourceProtocol structural port."""

import asyncio
from typing import Any

from user_stream_tracker import (
    UserStreamDataSourceProtocol,
    UserStreamTracker,
    UserStreamTrackerDataSource,
)


class _Subclassed(UserStreamTrackerDataSource):
    pass


class _DuckSource:
    """Does not import or subclass anything from the package."""

    def __init__(self) -> None:
        self.stop_calls = 0

    @property
    def last_recv_time(self) -> float:
        return 42.5

    async def listen_for_user_stream(self, output: asyncio.Queue[Any]) -> None:
        output.put_nowait({"duck": 1})
        await asyncio.Event().wait()

    async def stop(self) -> None:
        self.stop_calls += 1


class _NoStop:
    @property
    def last_recv_time(self) -> float:
        return 0.0

    async def listen_for_user_stream(self, output: asyncio.Queue[Any]) -> None:
        return None


def test_data_source_subclass_satisfies_protocol() -> None:
    assert isinstance(_Subclassed(), UserStreamDataSourceProtocol)


def test_duck_typed_source_satisfies_protocol() -> None:
    assert isinstance(_DuckSource(), UserStreamDataSourceProtocol)


def test_object_missing_stop_is_not_instance() -> None:
    assert not isinstance(_NoStop(), UserStreamDataSourceProtocol)


async def test_duck_typed_source_works_with_tracker() -> None:
    source = _DuckSource()
    tracker = UserStreamTracker(source)
    assert tracker.data_source is source

    start_task = asyncio.ensure_future(tracker.start())
    message = await asyncio.wait_for(tracker.user_stream.get(), timeout=1)
    assert message == {"duck": 1}
    assert tracker.last_recv_time == 42.5
    # start() stops any previous state first
    assert source.stop_calls == 1

    await tracker.stop()
    assert source.stop_calls == 2
    start_task.cancel()
    await asyncio.gather(start_task, return_exceptions=True)
