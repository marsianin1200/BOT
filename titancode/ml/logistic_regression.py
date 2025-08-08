from __future__ import annotations
import math
from typing import List, Sequence


class LogisticRegression:
    def __init__(self, learning_rate: float = 0.1, iterations: int = 2000) -> None:
        self.learning_rate = learning_rate
        self.iterations = iterations
        self.weights: List[float] = []
        self.bias: float = 0.0

    def fit(self, X: Sequence[Sequence[float]], y: Sequence[int]) -> None:
        n_samples = len(X)
        n_features = len(X[0]) if n_samples > 0 else 0
        self.weights = [0.0] * n_features
        self.bias = 0.0
        lr = self.learning_rate
        for _ in range(self.iterations):
            dw = [0.0] * n_features
            db = 0.0
            for i in range(n_samples):
                y_pred = self._sigmoid(self._linear(X[i]))
                error = y_pred - y[i]
                for j in range(n_features):
                    dw[j] += error * X[i][j]
                db += error
            for j in range(n_features):
                self.weights[j] -= lr * (dw[j] / n_samples)
            self.bias -= lr * (db / n_samples)

    def predict_proba(self, X: Sequence[Sequence[float]]) -> List[float]:
        return [self._sigmoid(self._linear(row)) for row in X]

    def predict(self, X: Sequence[Sequence[float]]) -> List[int]:
        return [1 if p >= 0.5 else 0 for p in self.predict_proba(X)]

    def _linear(self, row: Sequence[float]) -> float:
        return sum(w * x for w, x in zip(self.weights, row)) + self.bias

    @staticmethod
    def _sigmoid(z: float) -> float:
        if z >= 0:
            ez = math.exp(-z)
            return 1 / (1 + ez)
        else:
            ez = math.exp(z)
            return ez / (1 + ez)