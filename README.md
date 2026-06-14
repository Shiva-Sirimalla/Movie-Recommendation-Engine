# Movie Recommendation Engine

An end-to-end **movie recommendation system** built with Python and Streamlit. Trained on the [MovieLens 100K](https://grouplens.org/datasets/movielens/100k/) dataset with four machine learning algorithms, explainable recommendations, and interactive evaluation dashboards.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat&logo=scikit-learn&logoColor=white" alt="scikit-learn"/>
  <img src="https://img.shields.io/badge/Tests-11%20passing-success?style=flat" alt="Tests"/>
  <img src="https://img.shields.io/badge/License-MIT-blue?style=flat" alt="License"/>
</p>

<p align="center">
  <a href="https://github.com/Shiva-Sirimalla/Movie-Recommendation-Engine"><strong>View on GitHub</strong></a>
</p>

---

## Overview

This project simulates how platforms like Netflix suggest movies to users. It downloads real viewer ratings, trains multiple recommendation models, evaluates their accuracy, and serves personalized movie picks through a web interface — with human-readable explanations for every suggestion.

**Author:** [Shiva Sirimalla](https://github.com/Shiva-Sirimalla)

---

## Features

- **4 ML algorithms** — Popularity, Collaborative Filtering, Content-Based, Hybrid
- **Explainable AI** — every recommendation shows *why* it was picked
- **Algorithm Battle** — compare all models side-by-side for the same user
- **Taste Profile** — interactive genre radar chart per viewer
- **Live ratings** — session ratings instantly influence recommendations
- **Model evaluation** — Precision@10 and Recall@10 on held-out test data
- **CSV export** — download recommendation results
- **Unit tests** — 11 automated tests with GitHub Actions CI

---

## Tech Stack

| Category | Tools |
|----------|-------|
| Language | Python 3.10+ |
| ML | scikit-learn, NumPy, pandas |
| UI | Streamlit, Plotly |
| Data | MovieLens 100K |
| Testing | pytest |
| CI | GitHub Actions |

---

## Dataset

| Property | Value |
|----------|-------|
| Name | MovieLens 100K |
| Ratings | 100,000 |
| Movies | 1,682 |
| Users | 943 |
| Avg rating | 3.53 / 5 |

---

## Model Performance

Evaluated on 19,633 held-out test ratings (liked = rating ≥ 4★).

| Model | Precision@10 | Recall@10 |
|-------|:------------:|:---------:|
| **Collaborative** | **23.1%** | 25.9% |
| **Hybrid** | 23.0% | **26.0%** |
| Popularity | 12.7% | 10.5% |
| Content-Based | 2.7% | 2.7% |

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Git

### Installation

```bash
git clone https://github.com/Shiva-Sirimalla/Movie-Recommendation-Engine.git
cd Movie-Recommendation-Engine
python -m venv venv
```

**Windows**
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Train models

Downloads MovieLens 100K automatically on first run.

```bash
python -m src.train
```

### Run the app

```bash
python run_app.py
```

Open **http://localhost:8501** in your browser.

---

## App Pages

| Page | Description |
|------|-------------|
| **Fresher Portfolio** | Skills, resume bullets, interview Q&A |
| **Home** | Dataset stats and model leaderboard |
| **Rate Movies** | Search, filter, and rate movies live |
| **Smart Recommendations** | Personalized picks with explainable AI |
| **Metrics** | Precision@10 / Recall@10 charts |
| **Algorithm Battle** | Compare 4 models head-to-head |
| **Taste Profile** | Genre radar and movie similarity explorer |

---

## Project Structure

```
Movie-Recommendation-Engine/
├── streamlit_app.py          # App entry point
├── run_app.py                # Launcher script
├── pages/                    # Streamlit UI pages
├── app/                      # Shared UI components
├── src/
│   ├── data/                 # Dataset download & preprocessing
│   ├── models/               # Recommendation algorithms
│   ├── evaluation/           # Ranking metrics
│   ├── explain.py            # Explainable AI engine
│   └── train.py              # Training pipeline
├── tests/                    # Unit tests
├── data/processed/           # Processed datasets & metrics
└── models/                   # Trained model (generated)
```

---

## How It Works

```
MovieLens 100K  →  Preprocess  →  Train 4 Models  →  Evaluate  →  Streamlit UI
                                        ↑
                              Live user ratings
```

| Algorithm | Method |
|-----------|--------|
| **Popularity** | Top-rated movies with minimum rating threshold |
| **Collaborative** | User-based filtering with cosine similarity (k=20) |
| **Content-Based** | TF-IDF genre similarity, rating-weighted |
| **Hybrid** | 70% collaborative + 30% content-based blend |

---

## Development

```bash
pytest                  # Run all tests
python -m src.train     # Retrain models
streamlit run streamlit_app.py
```

---

## Documentation

- [ARCHITECTURE.md](ARCHITECTURE.md) — technical architecture
- [FRESHER_GUIDE.md](FRESHER_GUIDE.md) — interview preparation guide
- [PORTFOLIO.md](PORTFOLIO.md) — how to present this project

---

## License

This project is licensed under the [MIT License](LICENSE).

MovieLens data courtesy of [GroupLens Research](https://grouplens.org/datasets/movielens/100k/).

---

<p align="center">
  Built with Python & Streamlit · <a href="https://github.com/Shiva-Sirimalla/Movie-Recommendation-Engine">Shiva-Sirimalla/Movie-Recommendation-Engine</a>
</p>
