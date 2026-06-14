"""Tests for evaluation metrics."""

import pytest

from src.evaluation.metrics import average_metric, precision_at_k, recall_at_k


def test_precision_at_k():
    assert precision_at_k([1, 2, 3], {1, 3, 5}, k=3) == 2 / 3


def test_recall_at_k():
    assert recall_at_k([1, 2, 3], {1, 3, 5, 7}, k=3) == 2 / 4


def test_average_metric_empty():
    assert average_metric([]) == 0.0


def test_average_metric_values():
    assert average_metric([0.2, 0.4]) == pytest.approx(0.3)
