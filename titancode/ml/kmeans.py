from __future__ import annotations
from typing import List, Sequence, Tuple


class KMeans:
    def __init__(self, n_clusters: int, max_iter: int = 100) -> None:
        if n_clusters <= 0:
            raise ValueError("n_clusters must be positive")
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.centroids: List[List[float]] = []

    def fit(self, X: Sequence[Sequence[float]]) -> None:
        if len(X) < self.n_clusters:
            raise ValueError("n_clusters cannot exceed number of samples")
        # Initialize centroids using the first k points for determinism
        self.centroids = [list(row) for row in X[: self.n_clusters]]
        for _ in range(self.max_iter):
            labels = [self._closest_centroid(row) for row in X]
            new_centroids = [[0.0 for _ in self.centroids[0]] for _ in range(self.n_clusters)]
            counts = [0] * self.n_clusters
            for row, label in zip(X, labels):
                counts[label] += 1
                for j, val in enumerate(row):
                    new_centroids[label][j] += val
            for i in range(self.n_clusters):
                if counts[i] > 0:
                    new_centroids[i] = [v / counts[i] for v in new_centroids[i]]
                else:
                    new_centroids[i] = self.centroids[i]
            if self._converged(self.centroids, new_centroids):
                self.centroids = new_centroids
                break
            self.centroids = new_centroids

    def predict(self, X: Sequence[Sequence[float]]) -> List[int]:
        if not self.centroids:
            raise RuntimeError("Model is not fitted")
        return [self._closest_centroid(row) for row in X]

    def _closest_centroid(self, row: Sequence[float]) -> int:
        best_idx = 0
        best_dist = float("inf")
        for i, c in enumerate(self.centroids):
            d = self._squared_distance(row, c)
            if d < best_dist:
                best_dist = d
                best_idx = i
        return best_idx

    @staticmethod
    def _squared_distance(a: Sequence[float], b: Sequence[float]) -> float:
        return sum((x - y) ** 2 for x, y in zip(a, b))

    @staticmethod
    def _converged(old: Sequence[Sequence[float]], new: Sequence[Sequence[float]]) -> bool:
        for a, b in zip(old, new):
            if any(abs(x - y) > 1e-9 for x, y in zip(a, b)):
                return False
        return True