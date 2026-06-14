# 🎬 Movie Recommendation Engine

> **Fresher Portfolio Project** — A complete Python ML application built to help you land entry-level roles in Python Development, Machine Learning, and Data Analysis.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Fresher](https://img.shields.io/badge/Level-Fresher%20%2F%20Entry-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![Tests](https://img.shields.io/badge/Tests-11%20passing-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Why this project for fresher roles?

Most fresher portfolios have calculators or to-do apps. **This project shows:**

- You can work with **real datasets** (MovieLens 100K)
- You understand **machine learning basics** (4 algorithms)
- You can build **interactive applications** (Streamlit)
- You write **tested, structured code** (11 unit tests)
- You can **explain your work** (Explainable AI + portfolio page)

### Roles this fits

| Role | What this project proves |
|------|-------------------------|
| **Python Developer (Fresher)** | Python, project structure, APIs, testing |
| **ML Engineer (Fresher)** | Algorithms, evaluation, scikit-learn |
| **Data Analyst (Fresher)** | pandas, visualization, data pipeline |
| **Software Engineer (Fresher)** | End-to-end product, CI, documentation |

---

## Resume bullet (copy-paste)

> Developed a Movie Recommendation Engine using Python and scikit-learn on the MovieLens 100K dataset (100K ratings, 1,682 movies). Implemented 4 ML algorithms (Collaborative Filtering, Content-Based, Popularity, Hybrid) achieving 23% Precision@10. Built an interactive Streamlit web app with explainable AI, algorithm comparison, and genre taste profiling. Wrote 11 unit tests.

---

## Quick start

```powershell
cd E:\recommendation-engine
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.train
python run_app.py
```

Open **http://localhost:8501** → Go to **Fresher Portfolio** page first

---

## App walkthrough

| Page | Use in interview |
|------|-----------------|
| **Fresher Portfolio** | Skills, resume bullets, interview Q&A |
| **Home** | Project overview + model leaderboard |
| **Rate Movies** | Show live personalization |
| **Smart Recommendations** | Explainable AI demo |
| **Metrics** | ML evaluation charts |
| **Algorithm Battle** | Compare 4 models live |
| **Taste Profile** | Genre radar visualization |

---

## Skills you'll demonstrate

- **Python** — modules, OOP, virtual environments
- **Machine Learning** — collaborative filtering, TF-IDF, hybrid models
- **Data Analysis** — pandas, cleaning, train/test split
- **Visualization** — Plotly bar charts, radar charts
- **Web Development** — Streamlit multipage app
- **Software Engineering** — tests, Git, CI/CD, documentation

---

## Project structure

```
recommendation-engine/
├── streamlit_app.py       # Start here
├── pages/                 # 7 app pages
├── app/                   # UI helpers + fresher constants
├── src/                   # ML pipeline (data, models, train)
├── tests/                 # 11 unit tests
├── FRESHER_GUIDE.md       # Complete fresher interview guide
├── PORTFOLIO.md           # How to present in interviews
└── ARCHITECTURE.md        # Technical details
```

---

## Model results (mention in interviews)

| Algorithm | Precision@10 | Best for |
|-----------|-------------|----------|
| Collaborative | **23.1%** | Similar users |
| Hybrid | 23.0% | Balanced picks |
| Popularity | 12.7% | New users |
| Content-Based | 2.7% | Genre matching |

---

## Fresher interview tips

Read **[FRESHER_GUIDE.md](FRESHER_GUIDE.md)** for:
- 30-second elevator pitch
- HR vs technical interview scripts
- Common questions & answers
- LinkedIn post template
- GitHub + Streamlit Cloud deployment

---

## Development

```powershell
pytest                  # Run tests
python -m src.train     # Train models
python run_app.py       # Launch app
```

---

## License

MIT — see [LICENSE](LICENSE)
