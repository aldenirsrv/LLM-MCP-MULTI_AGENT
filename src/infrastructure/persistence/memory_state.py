from collections import defaultdict


class MemoryState:
    def __init__(self) -> None:
        self._store: dict[str, dict] = defaultdict(dict)


    def get(self, sid: str) -> dict:
        return self._store[sid]


    def set(self, sid: str, value: dict) -> None:
        self._store[sid] = value


state = MemoryState()