"""Evaluation metrics for recommendation systems."""

from __future__ import annotations

import numpy as np


def precision_at_k(recommended: list[int], relevant: set[int], k: int = 10) -> float:
    if k <= 0:
        return 0.0
    rec_k = recommended[:k]
    if not rec_k:
        return 0.0
    hits = len(set(rec_k) & relevant)
    return hits / k


def recall_at_k(recommended: list[int], relevant: set[int], k: int = 10) -> float:
    if not relevant:
        return 0.0
    rec_k = recommended[:k]
    hits = len(set(rec_k) & relevant)
    return hits / len(relevant)


def rmse(predicted: list[float], actual: list[float]) -> float:
    if not predicted or not actual:
        return 0.0
    pred = np.array(predicted, dtype=float)
    act = np.array(actual, dtype=float)
    return float(np.sqrt(np.mean((pred - act) ** 2)))


def average_metric(values: list[float]) -> float:
    if not values:
        return 0.0
    return float(np.mean(values))
