# Movie Recommendation Engine — Architecture

## System overview

```
MovieLens 100K (raw)
        │
        ▼
  src/data/loader.py          Download & parse u.data + u.item
        │
        ▼
  src/data/preprocessor.py    Clean, per-user 80/20 train/test split
        │
        ▼
  src/train.py                Fit 4 models, evaluate, save artifacts
        │
        ├── models/hybrid_model.pkl
        ├── data/processed/eval_metrics.json
        └── data/processed/dataset_metadata.json
        │
        ▼
  streamlit_app.py + pages/   Interactive UI with 7 views
```

## Algorithms

### 1. Popularity (`src/models/popularity.py`)
- Ranks movies by weighted average rating (Bayesian-style smoothing)
- Minimum 5 ratings threshold
- Cold-start fallback for new users

### 2. Collaborative Filtering (`src/models/collaborative.py`)
- User-based CF with cosine similarity
- k=20 nearest neighbors
- Weighted rating prediction from similar viewers

### 3. Content-Based (`src/models/content_based.py`)
- TF-IDF vectorization of movie genres
- Cosine similarity between genre profiles
- Rating-weighted aggregation (higher stars = stronger signal)

### 4. Hybrid (`src/models/hybrid.py`)
- 70% collaborative + 30% content-based (tuned for MovieLens 100K)
- Normalized score blending
- Session rating overlay for live personalization

## Explainability (`src/explain.py`)
- Genre overlap with user's highly-rated movies
- Algorithm-specific reasoning (CF vs content vs popularity)
- Confidence scores

## Evaluation (`src/evaluation/metrics.py`)
- Precision@10 and Recall@10 on held-out test ratings
- Relevant items = test ratings with score >= 4.0
- Per-user evaluation averaged across 926 viewers

## UI pages

| Page | Purpose |
|------|---------|
| Project Showcase | Portfolio presentation for recruiters |
| Home | Stats, leaderboard, top movies |
| Rate Movies | Live rating input |
| Smart Recommendations | Explainable picks + CSV export |
| Metrics | Evaluation charts |
| Algorithm Battle | 4-model side-by-side comparison |
| Taste Profile | Genre radar + similarity explorer |
