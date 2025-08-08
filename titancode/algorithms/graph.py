from __future__ import annotations
from collections import deque
from typing import Deque, Dict, Hashable, Iterable, List, Optional, Set, Tuple

Graph = Dict[Hashable, List[Tuple[Hashable, float]]]


def bfs(graph: Graph, start: Hashable) -> List[Hashable]:
    visited: Set[Hashable] = set([start])
    order: List[Hashable] = []
    q: Deque[Hashable] = deque([start])
    while q:
        u = q.popleft()
        order.append(u)
        for v, _ in graph.get(u, []):
            if v not in visited:
                visited.add(v)
                q.append(v)
    return order


def dfs(graph: Graph, start: Hashable) -> List[Hashable]:
    visited: Set[Hashable] = set()
    order: List[Hashable] = []

    def _dfs(u: Hashable) -> None:
        visited.add(u)
        order.append(u)
        for v, _ in graph.get(u, []):
            if v not in visited:
                _dfs(v)

    _dfs(start)
    return order


def dijkstra(graph: Graph, start: Hashable) -> Dict[Hashable, float]:
    import heapq

    dist: Dict[Hashable, float] = {start: 0.0}
    pq: List[Tuple[float, Hashable]] = [(0.0, start)]
    visited: Set[Hashable] = set()

    while pq:
        d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        for v, w in graph.get(u, []):
            nd = d + w
            if v not in dist or nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def topological_sort(graph: Dict[Hashable, List[Hashable]]) -> List[Hashable]:
    in_degree: Dict[Hashable, int] = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            in_degree[v] = in_degree.get(v, 0) + 1
    q: Deque[Hashable] = deque([u for u, d in in_degree.items() if d == 0])
    order: List[Hashable] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, []):
            in_degree[v] -= 1
            if in_degree[v] == 0:
                q.append(v)
    if len(order) != len(in_degree):
        raise ValueError("graph has cycles")
    return order