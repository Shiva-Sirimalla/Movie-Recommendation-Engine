"""Train and evaluate recommendation models."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd

from src.data.loader import DATASET_NAME
from src.data.preprocessor import preprocess_and_save
from src.evaluation.metrics import average_metric, precision_at_k, recall_at_k
from src.models.hybrid import HybridRecommender

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODELS_DIR = PROJECT_ROOT / "models"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
MODEL_PATH = MODELS_DIR / "hybrid_model.pkl"
METRICS_PATH = PROCESSED_DIR / "eval_metrics.json"
METADATA_PATH = PROCESSED_DIR / "dataset_metadata.json"

METHOD_LABELS = {
    "popularity": "Popularity",
    "collaborative": "Collaborative",
    "content": "Content-Based",
    "hybrid": "Hybrid",
}

METHODS = {
    "popularity": "popularity",
    "collaborative": "collaborative",
    "content": "content-based",
    "hybrid": "hybrid",
}


def build_relevant_items(test: pd.DataFrame, min_rating: float = 4.0) -> dict[int, set[int]]:
    liked = test[test["rating"] >= min_rating]
    return {
        int(user_id): set(group["item_id"].astype(int).tolist())
        for user_id, group in liked.groupby("user_id")
    }


def evaluate_model(
    model: HybridRecommender,
    relevant_by_user: dict[int, set[int]],
    k: int = 10,
) -> dict[str, dict[str, float]]:
    results: dict[str, dict[str, float]] = {}

    for method_key, method_name in METHODS.items():
        precisions: list[float] = []
        recalls: list[float] = []

        for user_id, relevant in relevant_by_user.items():
            if not relevant:
                continue
            recommended = model.recommend(user_id, n=k, method=method_name)
            precisions.append(precision_at_k(recommended, relevant, k=k))
            recalls.append(recall_at_k(recommended, relevant, k=k))

        results[method_key] = {
            "label": METHOD_LABELS[method_key],
            f"precision_at_{k}": round(average_metric(precisions), 4),
            f"recall_at_{k}": round(average_metric(recalls), 4),
            "users_evaluated": len(precisions),
        }

    return results


def save_metadata(train: pd.DataFrame, test: pd.DataFrame, movies: pd.DataFrame) -> None:
    metadata = {
        "dataset": DATASET_NAME,
        "trained_at": datetime.now(timezone.utc).isoformat(),
        "users": int(train["user_id"].nunique()),
        "movies": int(movies["item_id"].nunique()),
        "train_ratings": int(len(train)),
        "test_ratings": int(len(test)),
        "total_ratings": int(len(train) + len(test)),
        "avg_rating": round(float(pd.concat([train, test])["rating"].mean()), 2),
    }
    METADATA_PATH.write_text(json.dumps(metadata, indent=2), encoding="utf-8")


def main() -> None:
    print("Loading and preprocessing MovieLens 100K...")
    train, test, movies = preprocess_and_save()

    print(f"Training on {len(train):,} ratings...")
    model = HybridRecommender()
    model.fit(train, movies)

    print("Evaluating models...")
    relevant = build_relevant_items(test)
    metrics = evaluate_model(model, relevant, k=10)

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, MODEL_PATH)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    save_metadata(train, test, movies)

    print(f"Saved model to {MODEL_PATH}")
    print(f"Saved metrics to {METRICS_PATH}")
    print(f"Saved metadata to {METADATA_PATH}")
    for method, scores in metrics.items():
        print(
            f"  {scores['label']}: "
            f"precision@10={scores['precision_at_10']}, "
            f"recall@10={scores['recall_at_10']}"
        )


if __name__ == "__main__":
    main()
