

import heapq
from typing import Any, List, Tuple


class PriorityQueue:

    def __init__(self) -> None:
        self._heap: List[Tuple[float, int, Any]] = []
        self._counter = 0

    def push(self, priority: float, item: Any) -> None:
        heapq.heappush(
            self._heap,
            (priority, self._counter, item)
        )
        self._counter += 1

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("Cannot pop from an empty priority queue.")

        _, _, item = heapq.heappop(self._heap)
        return item

    def is_empty(self) -> bool:
        return len(self._heap) == 0

    def size(self) -> int:
        return len(self._heap)

    def clear(self) -> None:
        self._heap.clear()
        self._counter = 0
