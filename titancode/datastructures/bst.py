from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, Iterable, Iterator, Optional, TypeVar, Callable, List

T = TypeVar("T")


@dataclass
class _Node(Generic[T]):
    key: T
    left: Optional[_Node[T]] = None
    right: Optional[_Node[T]] = None


class BinarySearchTree(Generic[T]):
    def __init__(self, values: Optional[Iterable[T]] = None) -> None:
        self.root: Optional[_Node[T]] = None
        if values is not None:
            for v in values:
                self.insert(v)

    def insert(self, key: T) -> None:
        def _insert(node: Optional[_Node[T]], key: T) -> _Node[T]:
            if node is None:
                return _Node(key)
            if key < node.key:
                node.left = _insert(node.left, key)
            elif key > node.key:
                node.right = _insert(node.right, key)
            return node

        self.root = _insert(self.root, key)

    def contains(self, key: T) -> bool:
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def delete(self, key: T) -> None:
        def _min_value_node(n: _Node[T]) -> _Node[T]:
            current = n
            while current.left is not None:
                current = current.left
            return current

        def _delete(node: Optional[_Node[T]], key: T) -> Optional[_Node[T]]:
            if node is None:
                return None
            if key < node.key:
                node.left = _delete(node.left, key)
            elif key > node.key:
                node.right = _delete(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                temp = _min_value_node(node.right)
                node.key = temp.key
                node.right = _delete(node.right, temp.key)
            return node

        self.root = _delete(self.root, key)

    def inorder(self) -> Iterator[T]:  # pragma: no cover - trivial traversal
        def _in(node: Optional[_Node[T]]):
            if node:
                yield from _in(node.left)
                yield node.key
                yield from _in(node.right)

        yield from _in(self.root)

    def to_list(self) -> List[T]:  # pragma: no cover
        return list(self.inorder())