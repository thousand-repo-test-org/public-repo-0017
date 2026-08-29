"""Weighted prefix trie for autocomplete suggestions."""

import heapq
from dataclasses import dataclass, field


@dataclass
class _Node:
    children: dict[str, "_Node"] = field(default_factory=dict)
    weight: float | None = None  # None means not a terminal


class Trie:
    def __init__(self):
        self._root = _Node()
        self._size = 0

    def insert(self, word: str, weight: float = 1.0) -> None:
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        if node.weight is None:
            self._size += 1
        node.weight = weight

    def __len__(self) -> int:
        return self._size

    def __contains__(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.weight is not None

    def _find(self, prefix: str) -> _Node | None:
        node = self._root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def suggest(self, prefix: str, limit: int = 10) -> list[str]:
        """Top-`limit` completions for prefix, heaviest first, ties lexicographic."""
        start = self._find(prefix)
        if start is None:
            return []
        results: list[tuple[float, str]] = []
        stack: list[tuple[_Node, str]] = [(start, prefix)]
        while stack:
            node, word = stack.pop()
            if node.weight is not None:
                heapq.heappush(results, (node.weight, word))
                if len(results) > limit:
                    heapq.heappop(results)
            for ch, child in node.children.items():
                stack.append((child, word + ch))
        return [word for _, word in sorted(results, key=lambda r: (-r[0], r[1]))]
