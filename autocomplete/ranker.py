"""Blend static weights with recency for suggestion ranking."""

import time

from .trie import Trie


class RecencyRanker:
    def __init__(self, trie: Trie, half_life_seconds: float = 86400.0):
        self.trie = trie
        self.half_life = half_life_seconds
        self._last_used: dict[str, float] = {}

    def record_use(self, word: str) -> None:
        self._last_used[word] = time.time()
        self.trie.insert(word, self._score(word))

    def _score(self, word: str) -> float:
        last = self._last_used.get(word)
        if last is None:
            return 1.0
        age = max(0.0, time.time() - last)
        return 1.0 + 2.0 ** (-age / self.half_life)

    def suggest(self, prefix: str, limit: int = 10) -> list[str]:
        return self.trie.suggest(prefix, limit)
