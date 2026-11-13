from __future__ import annotations

from collections import defaultdict
from typing import Any, Awaitable, Callable, DefaultDict, List

EventHandler = Callable[[dict[str, Any]], Awaitable[None] | None]


class EventBus:
    def __init__(self) -> None:
        self._subscribers: DefaultDict[str, List[EventHandler]] = defaultdict(list)

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        self._subscribers[event_name].append(handler)

    async def publish(self, event_name: str, payload: dict[str, Any]) -> None:
        for handler in self._subscribers.get(event_name, []):
            result = handler(payload)
            if isinstance(result, Awaitable):
                await result


event_bus = EventBus()
