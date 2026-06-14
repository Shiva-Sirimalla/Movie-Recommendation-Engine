"""App-wide constants — tailored for fresher portfolio."""

APP_TITLE = "Movie Recommendation Engine"
DATASET_NAME = "MovieLens 100K"
TAGLINE = "Fresher Portfolio Project · Python · Machine Learning · Streamlit"
VERSION = "1.0.0"

# Roles this project helps you apply for
TARGET_ROLES = [
    "Python Developer (Fresher)",
    "Machine Learning Engineer (Fresher)",
    "Data Analyst (Fresher)",
    "Software Engineer (Fresher)",
    "Data Science Intern",
]

# Skills you can claim after building this project
SKILLS_DEMONSTRATED = {
    "Python": "Core language — OOP, modules, file handling, virtual environments",
    "Machine Learning": "Collaborative filtering, content-based filtering, model evaluation",
    "Data Analysis": "pandas, NumPy, data cleaning, train/test split",
    "Data Visualization": "Plotly charts, radar graphs, interactive dashboards",
    "Web App (Streamlit)": "Multipage UI, session state, caching, user interaction",
    "Software Engineering": "Project structure, unit tests, Git, CI/CD basics",
    "Problem Solving": "End-to-end pipeline from raw data to working product",
}

TECH_STACK = [
    "Python 3.11",
    "Streamlit",
    "scikit-learn",
    "pandas",
    "NumPy",
    "Plotly",
    "pytest",
    "MovieLens 100K",
]

PORTFOLIO_HIGHLIGHTS = [
    "Built complete ML project from scratch — ideal for fresher interviews",
    "4 recommendation algorithms — shows you understand multiple ML approaches",
    "Explainable recommendations — easy to explain to non-technical recruiters",
    "Interactive Streamlit app — proves you can build real tools, not just notebooks",
    "Model evaluation with Precision@10 & Recall@10 — shows ML fundamentals",
    "11 unit tests + GitHub CI — shows code quality awareness",
]

DEMO_USERS = {
    196: "Demo viewer — Action & Sci-Fi fan (try Collaborative algorithm)",
    67: "Demo viewer — Mixed taste (try Hybrid algorithm)",
    1: "Demo viewer — Good for Content-Based algorithm",
}

# Short — for resume with limited space
RESUME_BULLET_SHORT = (
    "Movie Recommendation Engine — Python, scikit-learn, Streamlit | "
    "4 ML algorithms on MovieLens 100K | 23% Precision@10"
)

# Full — for resume projects section
RESUME_BULLET = (
    "Developed a Movie Recommendation Engine using Python and scikit-learn on the "
    "MovieLens 100K dataset (100K ratings, 1,682 movies). Implemented 4 ML algorithms "
    "(Collaborative Filtering, Content-Based, Popularity, Hybrid) achieving 23% "
    "Precision@10. Built an interactive Streamlit web app with explainable AI, "
    "algorithm comparison, and genre taste profiling. Wrote 11 unit tests."
)

# LinkedIn post template
LINKEDIN_POST = """🎬 Just completed my Movie Recommendation Engine project!

Built a full Python ML application that suggests movies based on user preferences.

🔹 Dataset: MovieLens 100K (100,000 ratings)
🔹 Algorithms: Collaborative Filtering, Content-Based, Hybrid
🔹 Tech: Python, scikit-learn, Streamlit, pandas
🔹 Result: 23% Precision@10 on test data

Features: Explainable AI, live ratings, algorithm battle mode, genre radar charts.

Check it out on my GitHub! #Python #MachineLearning #Fresher #Portfolio #DataScience
"""

INTERVIEW_TALKING_POINTS = [
    "This is my end-to-end ML portfolio project built for fresher roles",
    "I used MovieLens 100K — a standard dataset in recommender systems courses",
    "Collaborative filtering finds similar users; content-based uses movie genres",
    "I evaluated models with Precision@10 — collaborative filtering scored best at 23%",
    "I built a Streamlit app so anyone can try it without running code",
    "I wrote unit tests to make sure my code works correctly after changes",
]

FRESHER_INTERVIEW_QA = [
    {
        "q": "What is this project about?",
        "a": "A movie recommendation system that suggests films based on what similar users liked and movie genres. Built with Python for my fresher portfolio.",
    },
    {
        "q": "What technologies did you use?",
        "a": "Python, pandas, scikit-learn for ML, Streamlit for the web UI, and Plotly for charts. No paid APIs — everything runs locally.",
    },
    {
        "q": "What was the hardest part?",
        "a": "Combining multiple algorithms in the hybrid model and making recommendations explainable so users understand why a movie was suggested.",
    },
    {
        "q": "What did you learn?",
        "a": "End-to-end ML workflow: data download, preprocessing, model training, evaluation, and deployment as an interactive app.",
    },
    {
        "q": "How did you test your models?",
        "a": "Held out 20% of each user's ratings as test data. Measured Precision@10 and Recall@10 — how many recommended movies users actually liked.",
    },
]

LEARNING_OUTCOMES = [
    "Understand recommendation system types (collaborative, content, hybrid)",
    "Work with real-world dataset (MovieLens 100K)",
    "Perform train/test split and evaluate ML models",
    "Build interactive web apps with Streamlit",
    "Write clean, tested Python code with proper project structure",
    "Present technical work in a portfolio-friendly way",
]
