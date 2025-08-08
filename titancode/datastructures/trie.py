from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, Iterable, List


@dataclass
class _TrieNode:
    children: Dict[str, "_TrieNode"] = field(default_factory=dict)
    is_end: bool = False


class Trie:
    def __init__(self, words: Iterable[str] | None = None) -> None:
        self.root = _TrieNode()
        if words is not None:
            for w in words:
                self.insert(w)

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, _TrieNode())
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True

    def words_with_prefix(self, prefix: str) -> List[str]:
        results: List[str] = []
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return results
            node = node.children[ch]

        def dfs(n: _TrieNode, path: List[str]) -> None:
            if n.is_end:
                results.append(prefix + "".join(path))
            for c, child in n.children.items():
                path.append(c)
                dfs(child, path)
                path.pop()

        dfs(node, [])
        return results