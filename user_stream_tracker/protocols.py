"""Consumer-owned ports for the user stream tracker."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Protocol, runtime_checkable

if TYPE_CHECKING:
    import asyncio


@runtime_checkable
class UserStreamDataSourceProtocol(Protocol):
    """Structural port that ``UserStreamTracker`` consumes.

    Implementers need not import or subclass anything; any object with these
    members satisfies the port. ``UserStreamTrackerDataSource`` is one such
    implementation.

    Contract:

    * ``listen_for_user_stream`` runs until cancelled and never returns on its
      own (``UserStreamTracker.start()`` awaits it). It must re-raise
      ``asyncio.CancelledError`` and must survive reconnects.
    * ``stop`` is async, idempotent, and safe to call before the first listen
      (``UserStreamTracker.start()`` calls it too). It must not close a socket
      the data source does not own.
    * ``last_recv_time`` is float epoch seconds: 0 before the first message
      and while disconnected (consumers test ``> 0`` for readiness).
    * Messages are put on the output queue with ``put_nowait`` as raw exchange
      payloads.
    """

    @property
    def last_recv_time(self) -> float:
        """Epoch seconds of the last received message; 0 if none/disconnected."""
        ...

    async def listen_for_user_stream(self, output: asyncio.Queue[Any]) -> None:
        """Feed raw exchange payloads into ``output`` until cancelled."""
        ...

    async def stop(self) -> None:
        """Release resources owned by the data source; idempotent."""
        ...
