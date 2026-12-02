import streamlit as st
import pandas as pd
import numpy as np
import joblib
import html
import random
from pathlib import Path

try:
    from questions import QUIZ
except ImportError:
    QUIZ = {}

try:
    from courses import ROADMAP_COURSES, RESOURCES, LENGTH
except ImportError:
    ROADMAP_COURSES, RESOURCES, LENGTH = {}, {}, {}

# =========================================================
# SmartTrack | Personalized Technical Learning Platform
# =========================================================

st.set_page_config(
    page_title="SmartTrack | Find your path",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL_PATH = Path(__file__).with_name("smarttrack_model.joblib")

# ------------------------- Styling ------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root { color-scheme: light; }

html, body, [class*="css"], .stApp {
    font-family: 'DM Sans', 'Segoe UI', Tahoma, sans-serif;
}

/* ---------- Background ---------- */
.stApp {
    background:
        radial-gradient(900px 420px at 95% -5%, #EADFFB 0%, rgba(234,223,251,0) 60%),
        radial-gradient(700px 380px at -5% 15%, #F3E8FF 0%, rgba(243,232,255,0) 55%),
        #FBFAFE;
    color: #29243A;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2rem; max-width: 1150px; }

/* ---------- Text: always dark & readable on the light background ---------- */
.stApp p, .stApp li, .stApp label, .stApp span, .stApp small,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stWidgetLabel"] *,
.stApp [data-testid="stCaptionContainer"] *,
.stApp [data-testid="stCheckbox"] *,
.stApp [data-testid="stRadio"] label * {
    color: #2E2840;
}
.stApp [data-testid="stCaptionContainer"] *, .stApp .stCaption { color: #6B607A !important; }
h1, h2, h3, h4, .stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: #392A56 !important; font-weight: 800; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F3EDFB 0%, #EAE1F7 100%);
    border-right: 1px solid #E2D7F1;
}
[data-testid="stSidebar"] * { color: #2E2840; }
[data-testid="stSidebar"] h1 { color: #392A56 !important; }
[data-testid="stSidebar"] [role="radiogroup"] { gap: 4px; }
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 9px 12px; border-radius: 12px; transition: all .15s ease;
    border: 1px solid transparent;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover { background: #E3D8F5; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #FFFFFF; border-color: #D9C9ED; box-shadow: 0 2px 8px rgba(118,84,166,.12);
}

/* ---------- Hero ---------- */
.stApp .hero {
    background: linear-gradient(120deg, #7654A6 0%, #9A74D0 60%, #B592E6 100%);
    border-radius: 26px; padding: 34px 38px; margin-bottom: 26px;
    box-shadow: 0 14px 34px rgba(118,84,166,.25);
    position: relative; overflow: hidden;
}
.stApp .hero::after {
    content: ""; position: absolute; right: -60px; top: -60px; width: 220px; height: 220px;
    border-radius: 50%; background: rgba(255,255,255,.12);
}
.stApp .hero h1 { color: #FFFFFF !important; font-size: 2.3rem; margin: 6px 0 10px 0; }
.stApp .hero p  { color: #F4ECFF !important; font-size: 1.05rem; margin: 0; max-width: 680px; }
.stApp .hero .eyebrow { color: #E6D8FF !important; }
.eyebrow { color: #8566B2; font-size: .78rem; letter-spacing: .12em; font-weight: 800; text-transform: uppercase; }

/* ---------- Cards ---------- */
.panel, .soft, .metric, .track-card {
    background: #FFFFFF; border: 1px solid #E9E2F3; border-radius: 20px;
    box-shadow: 0 4px 16px rgba(80,55,120,.07);
}
.panel { padding: 20px 22px; margin: 10px 0; }
.soft  { background: #F4EFFB; border-color: #E3D8F2; padding: 16px 18px; margin: 12px 0; color: #3B3150; box-shadow: none; }
.soft b { color: #392A56; }
.metric { padding: 18px; min-height: 105px; }
.metric .num { color: #694A9C; font-size: 1.9rem; font-weight: 800; }
.metric .cap { color: #6B607A; font-size: .85rem; }
.track-card { padding: 20px; margin: 8px 0; transition: transform .15s ease, box-shadow .15s ease; height: 100%; }
.track-card:hover { transform: translateY(-3px); box-shadow: 0 10px 26px rgba(118,84,166,.16); }
.stApp .track-card h3 { color: #493465 !important; margin: 6px 0 6px 0; }
.stApp .track-card h2 { margin: 6px 0; }
.stApp .track-card p, .stApp .track-card div { color: #4A4060; }
.small-muted { color: #6B607A !important; font-size: .92rem; line-height: 1.5; }

/* ---------- Inputs ---------- */
[data-baseweb="select"] > div, [data-baseweb="input"] > div {
    background: #FFFFFF !important; border: 1px solid #DCCFEE !important;
    border-radius: 12px !important; color: #2E2840 !important;
}
[data-baseweb="select"] * { color: #2E2840 !important; }
[data-baseweb="popover"] ul, [data-baseweb="popover"] li, [data-baseweb="menu"] {
    background: #FFFFFF !important; color: #2E2840 !important;
}
[data-baseweb="popover"] li:hover { background: #F1E9FB !important; }
[data-testid="stExpander"] {
    background: #FFFFFF; border: 1px solid #E9E2F3 !important; border-radius: 16px;
    box-shadow: 0 3px 12px rgba(80,55,120,.06);
}
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * { color: #392A56 !important; font-weight: 700; }
[data-testid="stExpander"] details > div { color: #2E2840; }
[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px; border-color: #E9E2F3; background: #FFFFFF; }
[data-testid="stForm"] { background: #FFFFFF; border: 1px solid #E9E2F3; border-radius: 22px; padding: 26px; box-shadow: 0 6px 20px rgba(80,55,120,.07); }

/* Alerts (info / success / error) */
[data-testid="stAlert"] { border-radius: 14px; }
[data-testid="stAlert"] * { color: #2E2840 !important; }

/* Metrics */
[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E9E2F3; border-radius: 16px; padding: 14px 16px;
    box-shadow: 0 3px 12px rgba(80,55,120,.06);
}
[data-testid="stMetricLabel"] * { color: #6B607A !important; }
[data-testid="stMetricValue"] * { color: #694A9C !important; font-weight: 800; }

/* ---------- Buttons ---------- */
div.stButton > button, div[data-testid="stFormSubmitButton"] button {
    border-radius: 14px; border: none; background: linear-gradient(135deg, #7654A6, #9266C9);
    font-weight: 700; padding: .65rem 1.2rem; box-shadow: 0 6px 16px rgba(118,84,166,.28);
    transition: transform .12s ease, box-shadow .12s ease;
}
div.stButton > button *, div[data-testid="stFormSubmitButton"] button * { color: #FFFFFF !important; }
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px); box-shadow: 0 10px 22px rgba(118,84,166,.35);
}

/* ---------- Progress & misc ---------- */
.stProgress > div > div { background: #E9E0F6; border-radius: 99px; }
.stProgress > div > div > div > div { background: linear-gradient(90deg, #8A6BB7, #B592E6); border-radius: 99px; }
hr { border-color: #E6DFF1; }
/* ---------- Top match banner ---------- */
.stApp .top-match {
    background: linear-gradient(135deg, #FFFFFF 0%, #F5EEFF 100%);
    border: 2px solid #C9B0EC; border-radius: 24px; padding: 28px 32px; margin: 8px 0 18px 0;
    box-shadow: 0 12px 30px rgba(118,84,166,.18);
}
.stApp .top-match h2 { color: #392A56 !important; font-size: 1.9rem; margin: 6px 0 10px 0; }
.stApp .top-match p { color: #4A4060 !important; font-size: 1.05rem; margin: 0; line-height: 1.6; }
/* ---------- Resource cards ---------- */
.res-card {
    background: #FFFFFF; border: 1px solid #E9E2F3; border-radius: 16px; padding: 16px 18px; margin: 8px 0;
    box-shadow: 0 3px 12px rgba(80,55,120,.06); display: flex; justify-content: space-between; align-items: center; gap: 12px;
}
.res-card a { color: #6A47A0 !important; font-weight: 700; text-decoration: none; font-size: 1.02rem; }
.res-card a:hover { text-decoration: underline; }
.pill { display: inline-block; background: #F1E9FB; color: #5B3F8C !important; border-radius: 99px; padding: 3px 11px; font-size: .78rem; font-weight: 700; margin-right: 6px; }
/* ---------- Equal-height card grid ---------- */
.card-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; align-items: stretch; margin: 8px 0 20px 0; }
.card-grid.two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.card-grid .track-card { margin: 0; height: auto; }
@media (max-width: 800px) { .card-grid, .card-grid.two { grid-template-columns: 1fr; } }

/* ---------- Roadmap timeline ---------- */
.timeline { margin: 14px 0 18px 0; }
.tl-item { display: flex; gap: 18px; position: relative; padding-bottom: 18px; }
.tl-item:not(:last-child)::before {
    content: ""; position: absolute; left: 19px; top: 42px; bottom: -4px; width: 3px; background: #D9C9ED; border-radius: 2px;
}
.stApp .tl-dot {
    flex: 0 0 40px; height: 40px; border-radius: 50%; background: #FFFFFF; border: 3px solid #9A74D0;
    color: #6A47A0 !important; font-weight: 800; display: flex; align-items: center; justify-content: center; z-index: 1;
}
.stApp .tl-item.done .tl-dot { background: #7654A6; border-color: #7654A6; color: #FFFFFF !important; }
.tl-body {
    flex: 1; background: #FFFFFF; border: 1px solid #E9E2F3; border-radius: 16px; padding: 14px 18px;
    box-shadow: 0 3px 12px rgba(80,55,120,.06);
}
.stApp .tl-body h4 { margin: 0 0 4px 0; font-size: 1.05rem; }
.tl-body .tl-desc { color: #4A4060; font-size: .95rem; line-height: 1.5; }
.tl-body .tl-task { background: #F4EFFB; border-radius: 10px; padding: 8px 12px; margin-top: 8px; font-size: .9rem; color: #3B3150; }
.tl-item.done .tl-body { border-color: #C9B0EC; background: #FBF8FF; }

/* ---------- Sidebar navigation: purple pills instead of radio dots ---------- */
[data-testid="stSidebar"] label[data-baseweb="radio"] > div:first-child { display: none; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { border-left: 4px solid #7654A6; font-weight: 700; }
/* ---------- Course cards ---------- */
.tl-by { color: #6B607A; font-size: .88rem; margin-bottom: 6px; }
.tl-meta { margin: 10px 0 4px 0; }
.pill.en { background: #E8EEFB; color: #2F4C9A !important; }
.pill.ar { background: #E4F4F0; color: #1F6F63 !important; }
.stApp a.course-btn {
    display: inline-block; background: linear-gradient(135deg, #7654A6, #9266C9); color: #FFFFFF !important;
    padding: 7px 15px; border-radius: 10px; font-weight: 700; font-size: .88rem; text-decoration: none !important;
    margin: 8px 8px 0 0; box-shadow: 0 4px 10px rgba(118,84,166,.25);
}
.stApp a.course-btn.alt { background: #F1E9FB; color: #5B3F8C !important; border: 1px solid #D9C9ED; box-shadow: none; }
.stApp a.course-btn:hover { filter: brightness(1.06); }
.stApp .tl-item.finish .tl-dot { background: #F4EFFB; border-color: #C9B0EC; font-size: 1.15rem; }
.tl-item.start .tl-body { border-color: #C9B0EC; }
</style>
""", unsafe_allow_html=True)

# Make sliders/checkboxes purple even if .streamlit/config.toml is not found
if str(st.get_option("theme.primaryColor") or "").lower() != "#7654a6":
    st.markdown("""
    <style>
    [data-baseweb="slider"], [data-testid="stCheckbox"], [data-baseweb="radio"] { filter: hue-rotate(265deg) saturate(.8); }
    </style>
    """, unsafe_allow_html=True)

# ------------------------- Model loading -----------------
def patch_sklearn_compat(est):
    """Lets a model saved with a newer scikit-learn run on an older one."""
    from sklearn.linear_model import LogisticRegression
    if isinstance(est, LogisticRegression) and not hasattr(est, "multi_class"):
        est.multi_class = "auto"
    for _, step in getattr(est, "steps", []):
        patch_sklearn_compat(step)
    for sub in ("estimator", "base_estimator", "best_estimator_"):
        if hasattr(est, sub):
            patch_sklearn_compat(getattr(est, sub))

@st.cache_resource
def load_artifact(path_string):
    artifact = joblib.load(path_string)
    if not isinstance(artifact, dict) or "model" not in artifact or "feature_columns" not in artifact:
        raise ValueError("The saved file does not contain the expected SmartTrack model artifact.")
    return artifact

if not MODEL_PATH.exists():
    st.error("I couldn't find smarttrack_model.joblib.")
    st.info("Place smarttrack_model.joblib in the same folder as app.py, then run the app again.")
    st.stop()

try:
    artifact = load_artifact(str(MODEL_PATH))
    model = artifact["model"]
    patch_sklearn_compat(model)
    FEATURE_COLUMNS = artifact["feature_columns"]
    CATEGORICAL_OPTIONS = artifact.get("categorical_options", {})
except Exception as exc:
    st.error("The model file could not be loaded.")
    st.code(str(exc))
    st.info("Make sure smarttrack_model.joblib was created by the final notebook cell and that your environment has compatible scikit-learn and joblib versions.")
    st.stop()

# ------------------------- Feature schema ----------------
NUMERIC_FIELDS = {
    "programming_experience_months": ("Programming experience", "How many months have you been learning or practicing programming?", 0, 60, 0, 1, "months"),
    "weekly_learning_hours": ("Weekly learning time", "About how many hours can you spend learning each week?", 0, 40, 5, 1, "hours"),
    "projects_completed": ("Completed projects", "How many programming or technical projects have you completed?", 0, 10, 0, 1, "projects"),
    "python_skill_level_1_5": ("Python", "How comfortable are you with Python?", 1, 5, 2, 1, "level"),
    "sql_skill_level_1_5": ("SQL", "How comfortable are you with SQL?", 1, 5, 1, 1, "level"),
    "git_version_control_comfort_1_5": ("Git & version control", "How comfortable are you using Git or version control?", 1, 5, 2, 1, "level"),
    "debugging_patience_1_5": ("Debugging patience", "How patient are you when finding and fixing a bug?", 1, 5, 3, 1, "level"),
    "comfort_with_ambiguous_tasks_1_5": ("Comfort with open-ended tasks", "How comfortable are you when a task has no obvious solution?", 1, 5, 3, 1, "level"),
    "documentation_habit_1_5": ("Documentation habit", "How often do you document your work or write clear notes?", 1, 5, 3, 1, "level"),
    "math_problem_persistence_1_5": ("Math persistence", "How willing are you to work through challenging math problems?", 1, 5, 3, 1, "level"),
    "visual_detail_attention_1_5": ("Visual attention to detail", "How much do you notice small visual differences and details?", 1, 5, 3, 1, "level"),
    "system_thinking_1_5": ("Systems thinking", "How much do you enjoy understanding how different parts work together?", 1, 5, 3, 1, "level"),
    "pattern_spotting_1_5": ("Pattern spotting", "How easily do you notice patterns in information or behavior?", 1, 5, 3, 1, "level"),
    "risk_investigation_interest_1_5": ("Risk investigation", "How interested are you in investigating risks and suspicious activity?", 1, 5, 3, 1, "interest"),
    "interaction_design_interest_1_5": ("Interaction design", "How interested are you in designing easy and enjoyable user experiences?", 1, 5, 3, 1, "interest"),
    "real_time_feedback_interest_1_5": ("Real-time feedback", "How much do you enjoy seeing immediate results from your work?", 1, 5, 3, 1, "interest"),
    "automation_interest_1_5": ("Automation", "How interested are you in automating repetitive tasks?", 1, 5, 3, 1, "interest"),
    "data_quality_interest_1_5": ("Data quality", "How interested are you in cleaning, checking, and improving data?", 1, 5, 3, 1, "interest"),
    "model_experiment_interest_1_5": ("Model experimentation", "How interested are you in experimenting with models and intelligent systems?", 1, 5, 3, 1, "interest"),
    "visual_storytelling_interest_1_5": ("Visual storytelling", "How interested are you in communicating ideas through visuals and design?", 1, 5, 3, 1, "interest"),
    "hardware_tinkering_interest_1_5": ("Hardware tinkering", "How interested are you in building, testing, or working with physical devices?", 1, 5, 3, 1, "interest"),
    "application_building_interest_1_5": ("Application building", "How interested are you in building applications people can use?", 1, 5, 3, 1, "interest"),
    "security_ethics_interest_1_5": ("Security & ethics", "How interested are you in protecting systems and thinking about digital safety?", 1, 5, 3, 1, "interest"),
    "long_term_maintenance_comfort_1_5": ("Long-term maintenance", "How comfortable are you improving and maintaining a system over time?", 1, 5, 3, 1, "level"),
    "creative_constraint_interest_1_5": ("Creative problem-solving", "How interested are you in solving problems within creative or technical constraints?", 1, 5, 3, 1, "interest"),
}

CATEGORICAL_FIELDS = {
    "collaboration_preference": ("Collaboration preference", "Which working style feels most natural to you?"),
    "preferred_learning_mode": ("Preferred learning mode", "How do you prefer to learn something new?"),
    "preferred_feedback_type": ("Preferred feedback type", "What kind of result or feedback motivates you most?"),
    "task_switching_preference": ("Task switching", "How do you prefer to organize your tasks?"),
}

VALUE_LABELS = {
    "balanced": "A balance of teamwork and independent work",
    "highly_collaborative": "Working closely with a team",
    "mostly_independent": "Working independently",
    "build_projects": "Building projects",
    "experimentation": "Experimenting and exploring",
    "guided_exercises": "Guided exercises",
    "read_documentation": "Reading documentation",
    "visual_examples": "Visual examples",
    "creative_expression": "Creative expression",
    "deep_system_understanding": "Understanding how systems work",
    "measurable_evidence": "Measurable results and evidence",
    "quick_visible_result": "Quick, visible results",
    "reliability_and_safety": "Reliability and safety",
    "mix_of_tasks": "A mix of different tasks",
    "prefer_one_deep_task": "One deep task at a time",
    "short_varied_tasks": "Short, varied tasks",
}

# Friendly text for the ten target labels in the notebook.
TRACKS = {
    "ai-ml": {
        "name": "AI & Machine Learning", "emoji": "🧠",
        "summary": "Build systems that learn from data, recognize patterns, and make predictions.",
        "skills": ["Python", "Statistics & mathematics", "Data preparation", "Machine learning", "Model evaluation"],
        "roadmap": [
            ("Python foundations", "Practice functions, data structures, and writing clean Python code.", "Write a small program that analyzes a list of numbers."),
            ("Data handling", "Learn NumPy and pandas for exploring and preparing datasets.", "Load a CSV file, inspect it, and handle missing values."),
            ("Statistics & visualization", "Study distributions, correlation, probability, and visual storytelling.", "Explore a dataset and explain three patterns you find."),
            ("Machine learning basics", "Learn train/test split, preprocessing, classification, and evaluation.", "Train a simple classification model and evaluate it."),
            ("Mini project", "Build a small end-to-end prediction project and explain its limitations.", "Publish a notebook with a clear README.")
        ],
        "challenge": ("Iris classification", "Use a beginner-friendly flower dataset to predict a flower species. Compare at least two models and report accuracy and a confusion matrix.")
    },
    "data-analysis": {
        "name": "Data Analysis", "emoji": "📊",
        "summary": "Turn raw data into useful insights through cleaning, analysis, and visualization.",
        "skills": ["Excel", "SQL", "Python / pandas", "Data visualization", "Analytical thinking"],
        "roadmap": [
            ("Spreadsheet skills", "Practice formulas, sorting, filtering, pivot tables, and charts.", "Create a short sales summary using a spreadsheet."),
            ("SQL foundations", "Learn SELECT, WHERE, GROUP BY, JOIN, and subqueries.", "Answer five business questions using SQL."),
            ("Python for analysis", "Use pandas to clean, transform, and summarize data.", "Clean a messy CSV and document your decisions."),
            ("Visualization", "Learn to choose suitable charts and build a clear dashboard.", "Create a dashboard with three useful insights."),
            ("Portfolio project", "Complete an analysis from question to recommendation.", "Publish your analysis with visuals and conclusions.")
        ],
        "challenge": ("Find the story in a dataset", "Choose a public dataset, ask three questions, clean the data, create two charts, and write three evidence-based insights.")
    },
    "cybersecurity": {
        "name": "Cybersecurity", "emoji": "🛡️",
        "summary": "Understand how systems can be protected, tested, and monitored safely.",
        "skills": ["Networking", "Linux", "Security fundamentals", "Scripting", "Risk analysis"],
        "roadmap": [
            ("Computer networks", "Learn IP addresses, DNS, HTTP, ports, and basic network concepts.", "Draw how a browser request reaches a website."),
            ("Linux basics", "Practice files, permissions, processes, and shell commands.", "Complete a beginner Linux command-line lab."),
            ("Security foundations", "Study confidentiality, integrity, availability, and common threats.", "Create a safe threat-model checklist for a sample app."),
            ("Defensive tools", "Explore logs, basic monitoring, and secure configuration.", "Review sample logs and identify unusual events."),
            ("Ethical practice", "Use legal training labs and document findings responsibly.", "Complete a beginner CTF challenge in an authorized lab.")
        ],
        "challenge": ("Spot the suspicious sign-in", "Review a provided or self-created sample login log. Identify unusual times, repeated failures, and explain what additional evidence you would need.")
    },
    "full-stack": {
        "name": "Full-Stack Development", "emoji": "🌐",
        "summary": "Create complete web applications, from the user interface to the server and database.",
        "skills": ["HTML & CSS", "JavaScript", "Backend development", "Databases", "APIs"],
        "roadmap": [
            ("Web foundations", "Learn how browsers, HTML, CSS, and JavaScript work together.", "Build a responsive personal profile page."),
            ("JavaScript", "Practice variables, functions, arrays, objects, and asynchronous code.", "Build an interactive task list."),
            ("Backend basics", "Learn routing, requests, validation, and server-side logic.", "Create a small API with two endpoints."),
            ("Databases", "Practice relational database design and SQL queries.", "Connect your API to a small database."),
            ("Full application", "Connect frontend, backend, and database; test and deploy.", "Build and deploy a small CRUD application.")
        ],
        "challenge": ("Build a mini task manager", "Create a task manager that can add, edit, complete, and delete tasks. Store tasks persistently and validate user input.")
    },
    "mobile": {
        "name": "Mobile Development", "emoji": "📱",
        "summary": "Design and build applications for phones and tablets.",
        "skills": ["Programming fundamentals", "Mobile UI", "State management", "APIs", "App testing"],
        "roadmap": [
            ("Programming foundations", "Strengthen variables, functions, OOP, and debugging.", "Build a small console-based tracker."),
            ("Mobile environment", "Choose a mobile framework and understand its project structure.", "Run a starter app on an emulator."),
            ("UI components", "Practice layouts, navigation, forms, and responsive screens.", "Build a two-screen notes interface."),
            ("Data & APIs", "Learn local storage and how to consume an API.", "Display data from a public API."),
            ("Mobile project", "Build, test, and prepare a complete small application.", "Create a polished habit tracker.")
        ],
        "challenge": ("Design a habit tracker", "Create a simple mobile screen that lets users add habits, mark daily completion, and view a weekly progress summary.")
    },
    "embedded": {
        "name": "Embedded Systems", "emoji": "🔌",
        "summary": "Connect software with hardware to control devices and interact with the physical world.",
        "skills": ["C / C++", "Electronics basics", "Microcontrollers", "Sensors", "Debugging"],
        "roadmap": [
            ("C / C++ foundations", "Practice variables, pointers, arrays, functions, and memory concepts.", "Write a small program that reads and processes sensor-like values."),
            ("Electronics basics", "Understand voltage, current, resistors, and simple circuits.", "Sketch a basic LED circuit and explain its components."),
            ("Microcontrollers", "Explore GPIO, inputs, outputs, and microcontroller structure.", "Blink an LED using a beginner board or simulator."),
            ("Sensors & communication", "Learn how sensors provide data and devices communicate.", "Read a simulated sensor value and react to a threshold."),
            ("Device project", "Combine hardware input, logic, and output in a small project.", "Build a temperature-alert prototype.")
        ],
        "challenge": ("Smart temperature alert", "Simulate a temperature sensor. Write logic that turns on a warning when the temperature passes a chosen threshold.")
    },
    "game-dev": {
        "name": "Game Development", "emoji": "🎮",
        "summary": "Create interactive experiences by combining programming, design, and storytelling.",
        "skills": ["Programming", "Game engine basics", "Game physics", "UI & interaction", "Level design"],
        "roadmap": [
            ("Programming basics", "Practice variables, conditions, loops, functions, and object-oriented concepts.", "Code a simple guessing game."),
            ("Game engine", "Explore scenes, objects, components, and the editor.", "Create a scene with a controllable character."),
            ("Game mechanics", "Learn input, collisions, physics, and game state.", "Add movement and one interactive object."),
            ("Game design", "Practice level flow, feedback, difficulty, and player goals.", "Design a short level on paper before building it."),
            ("Playable prototype", "Combine mechanics, UI, sound, and testing.", "Publish a small playable prototype.")
        ],
        "challenge": ("One-room game", "Create a tiny game with one room, one clear goal, one obstacle, and feedback when the player succeeds.")
    },
    "cloud-devops": {
        "name": "Cloud & DevOps", "emoji": "☁️",
        "summary": "Learn how applications are packaged, deployed, monitored, and operated reliably.",
        "skills": ["Linux", "Networking", "Git", "Containers", "CI/CD"],
        "roadmap": [
            ("Linux & command line", "Practice files, permissions, processes, and shell commands.", "Write a short script to organize sample files."),
            ("Networking", "Understand DNS, HTTP, ports, and how services communicate.", "Trace the steps involved in opening a website."),
            ("Git workflows", "Practice branches, commits, merges, and collaboration.", "Use branches to manage a small project."),
            ("Containers", "Learn images, containers, and basic Docker workflows.", "Containerize a simple web application."),
            ("Automation & deployment", "Explore CI/CD, environment variables, and monitoring.", "Create a basic automated test-and-build workflow.")
        ],
        "challenge": ("Package a tiny app", "Take a small application, write a Dockerfile, build an image, run a container, and document the commands.")
    },
    "blockchain": {
        "name": "Blockchain Development", "emoji": "⛓️",
        "summary": "Explore distributed systems, cryptographic concepts, and smart-contract applications.",
        "skills": ["Programming", "Cryptography basics", "Distributed systems", "Smart contracts", "Testing"],
        "roadmap": [
            ("Programming foundations", "Strengthen one language and practice data structures.", "Implement a simple key-value record system."),
            ("Core concepts", "Learn blocks, hashes, transactions, and distributed ledgers.", "Create a small diagram showing how blocks link together."),
            ("Cryptography basics", "Understand hashing, public/private keys, and digital signatures.", "Experiment with hashing sample text locally."),
            ("Smart contracts", "Explore contract structure and a beginner development environment.", "Write a simple educational contract in a test environment."),
            ("Safe prototype", "Test edge cases and learn common contract security concerns.", "Build a small testnet-only demo and document risks.")
        ],
        "challenge": ("Understand a hash chain", "Create a toy chain of three records where each record stores the previous record's hash. Change one record and observe what happens.")
    },
    "ui-ux": {
        "name": "UI/UX Design", "emoji": "🎨",
        "summary": "Understand users and design digital experiences that are clear, useful, and enjoyable.",
        "skills": ["User research", "Information architecture", "Wireframing", "Visual design", "Usability testing"],
        "roadmap": [
            ("Design foundations", "Learn hierarchy, contrast, spacing, typography, and color.", "Redesign a simple screen using clear visual hierarchy."),
            ("Understand users", "Practice user goals, personas, and basic research methods.", "Interview one person about a small everyday task."),
            ("User flows & wireframes", "Map steps and sketch low-fidelity screens.", "Create a user flow and three wireframes."),
            ("Visual interface", "Build a consistent design system and polished screens.", "Create a small mobile app interface in a design tool."),
            ("Usability testing", "Test with people, observe friction, and improve the design.", "Run a short usability test and summarize findings.")
        ],
        "challenge": ("Improve a confusing screen", "Choose a screen that feels difficult to use. Identify three usability problems, redesign it, and explain how each change helps users.")
    },
}


# ------------------------- Question helpers --------------
def friendly_value(value):
    value = str(value)
    return VALUE_LABELS.get(value, value.replace("_", " ").capitalize())

def rating_question(label, help_text, default=3):
    return st.select_slider(
        label,
        options=[1, 2, 3, 4, 5],
        value=default,
        format_func=lambda x: {1: "1 · Just starting", 2: "2 · Beginner", 3: "3 · Comfortable", 4: "4 · Strong", 5: "5 · Very strong"}[x],
        help=help_text
    )

LEVEL_LABELS = {1: "1 · Just starting", 2: "2 · Beginner", 3: "3 · Comfortable", 4: "4 · Strong", 5: "5 · Very strong"}
INTEREST_LABELS = {1: "1 · Not interested", 2: "2 · Slightly", 3: "3 · Curious", 4: "4 · Interested", 5: "5 · Very interested"}

STEP_TITLES = [
    ("Your starting point", "A quick picture of your current experience. Be honest: this is a starting point, not an exam."),
    ("How you think and work", "Rate how much each sentence sounds like you."),
    ("Your work style", "Choose the options that sound closest to you."),
    ("What are you curious about?", "Rate your interest, not your current skill. You can be interested in something you have never tried."),
]
STEP_FIELDS = [
    ["programming_experience_months", "weekly_learning_hours", "projects_completed",
     "python_skill_level_1_5", "sql_skill_level_1_5", "git_version_control_comfort_1_5"],
    ["debugging_patience_1_5", "comfort_with_ambiguous_tasks_1_5", "documentation_habit_1_5",
     "math_problem_persistence_1_5", "visual_detail_attention_1_5", "system_thinking_1_5",
     "pattern_spotting_1_5", "long_term_maintenance_comfort_1_5"],
    list(CATEGORICAL_FIELDS.keys()),
    ["risk_investigation_interest_1_5", "interaction_design_interest_1_5", "real_time_feedback_interest_1_5",
     "automation_interest_1_5", "data_quality_interest_1_5", "model_experiment_interest_1_5",
     "visual_storytelling_interest_1_5", "hardware_tinkering_interest_1_5", "application_building_interest_1_5",
     "security_ethics_interest_1_5", "creative_constraint_interest_1_5"],
]

def _answer_store():
    return st.session_state.setdefault("_ans", {})

def _seed(key, default):
    """Keeps answers alive when the person moves between steps."""
    store = _answer_store()
    widget_key = f"w_{key}"
    if widget_key not in st.session_state:
        st.session_state[widget_key] = store.get(key, default)
    return widget_key, store

def render_field(key):
    store = _answer_store()
    if key in NUMERIC_FIELDS:
        label, question, lo, hi, default, step, unit = NUMERIC_FIELDS[key]
        widget_key, store = _seed(key, default)
        if unit in ("level", "interest"):
            labels = LEVEL_LABELS if unit == "level" else INTEREST_LABELS
            value = st.select_slider(question, options=[1, 2, 3, 4, 5], key=widget_key, format_func=lambda x, labels=labels: labels[x])
        else:
            value = st.slider(f"{question}", lo, hi, key=widget_key)
    else:
        label, question = CATEGORICAL_FIELDS[key]
        options = CATEGORICAL_OPTIONS.get(key, [])
        if not options:
            st.error(f"No saved options were found for {key} in the model artifact.")
            st.stop()
        widget_key, store = _seed(key, options[0])
        if st.session_state[widget_key] not in options:
            st.session_state[widget_key] = options[0]
        value = st.selectbox(question, options=options, key=widget_key, format_func=friendly_value)
    store[key] = value

def render_step(step):
    keys = STEP_FIELDS[step]
    if step == 2:
        for key in keys:
            render_field(key)
    elif step == 0:
        a, b, c = st.columns(3)
        for col, key in zip((a, b, c), keys[:3]):
            with col:
                render_field(key)
        st.markdown("**How comfortable are you with these tools?**")
        for key in keys[3:]:
            render_field(key)
    else:
        left, right = st.columns(2)
        for i, key in enumerate(keys):
            with (left if i % 2 == 0 else right):
                render_field(key)

def default_answer(col):
    if col in NUMERIC_FIELDS:
        return NUMERIC_FIELDS[col][4]
    return (CATEGORICAL_OPTIONS.get(col) or [None])[0]

# ------------------------- Learning content --------------
def get_track_info(track):
    return TRACKS.get(track, {
        "name": track.replace("-", " ").title(), "emoji": "✨",
        "summary": "Explore this technical area and learn what it involves.",
        "skills": ["Programming foundations", "Problem solving", "Practice projects"],
        "roadmap": [],
        "challenge": ("Explore the track", "Find a beginner project and describe what you would like to learn.")
    })

def top_profile_interests(answers, limit=4):
    labels = {
        "risk_investigation_interest_1_5": "Risk investigation",
        "interaction_design_interest_1_5": "Interaction design",
        "real_time_feedback_interest_1_5": "Real-time feedback",
        "automation_interest_1_5": "Automation",
        "data_quality_interest_1_5": "Data quality",
        "model_experiment_interest_1_5": "Model experimentation",
        "visual_storytelling_interest_1_5": "Visual storytelling",
        "hardware_tinkering_interest_1_5": "Hardware tinkering",
        "application_building_interest_1_5": "Application building",
        "security_ethics_interest_1_5": "Security & ethics",
        "creative_constraint_interest_1_5": "Creative problem-solving",
    }
    ranked = sorted(labels.items(), key=lambda item: answers.get(item[0], 0), reverse=True)
    return [(labels[k], answers[k]) for k, _ in ranked[:limit]]

def reset_progress():
    st.session_state.completed_steps = {}


ROADMAP_SH = {
    "ai-ml": "https://roadmap.sh/ai-data-scientist",
    "data-analysis": "https://roadmap.sh/data-analyst",
    "cybersecurity": "https://roadmap.sh/cyber-security",
    "full-stack": "https://roadmap.sh/full-stack",
    "mobile": "https://roadmap.sh/android",
    "game-dev": "https://roadmap.sh/game-developer",
    "cloud-devops": "https://roadmap.sh/devops",
    "blockchain": "https://roadmap.sh/blockchain",
    "ui-ux": "https://roadmap.sh/ux-design",
}

def track_picker(key):
    """Selectbox of tracks. The student's best match comes first and is selected by default."""
    options = list(TRACKS.keys())
    best = None
    if "recommendations" in st.session_state:
        preferred = [r["track"] for r in st.session_state.recommendations]
        best = preferred[0]
        options = preferred + [x for x in options if x not in preferred]
    default = st.session_state.get("active_track", options[0])
    if default not in options:
        default = options[0]
    def label(x):
        t = get_track_info(x)
        return f'{t["emoji"]} {t["name"]}' + ("  ·  your best match" if x == best else "")
    choice = st.selectbox("Choose a track", options, index=options.index(default), key=key, format_func=label)
    st.session_state["active_track"] = choice
    return choice

def build_quiz(track, previous=None):
    bank = QUIZ.get(track, [])
    used = (previous or {}).get("ids", [])
    pool = [i for i in range(len(bank)) if i not in used] or list(range(len(bank)))
    ids = random.sample(pool, min(3, len(pool)))
    items = []
    for i in ids:
        question, correct, wrong, why = bank[i]
        options = [correct] + list(wrong)
        random.shuffle(options)
        items.append({"q": question, "options": options, "correct": correct, "why": why})
    return {"ids": ids, "items": items, "submitted": False, "answers": [], "round": (previous or {}).get("round", 0) + 1}

# ------------------------- Sidebar -----------------------
if "_goto" in st.session_state:
    st.session_state["page"] = st.session_state.pop("_goto")

with st.sidebar:
    st.markdown("# 💜 SmartTrack")
    st.caption("Discover. Learn. Grow.")
    page = st.radio(
        "Navigate",
        ["Home", "Find my track", "My dashboard", "Learning roadmap", "Study resources", "Mini test", "About the model"],
        label_visibility="collapsed",
        key="page"
    )
    st.divider()
    st.markdown("**Your learning journey**")
    if "recommendations" in st.session_state:
        st.success("Your profile is ready")
        st.caption("Your recommendations are saved in this session.")
    else:
        st.info("Complete the track finder to unlock your personalized learning space.")
    st.divider()
    st.caption("SmartTrack is an educational guide. Your results are suggestions, not fixed labels.")

# ------------------------- Home --------------------------
if page == "Home":
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">Your learning journey starts here</div>
      <h1>Find your path. Build your future.</h1>
      <p>Discover technical tracks that fit your interests, explore the skills behind them, and turn curiosity into a learning plan.</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("### More than a recommendation")
    items = [
        ("🧭", "Discover your direction", "Answer a few questions about your skills, interests, and work style."),
        ("🪄", "Understand your next step", "See your best-fit track and the skills it needs."),
        ("🌱", "Keep growing", "Follow a roadmap, study from trusted resources, and test yourself."),
    ]
    cards = "".join(
        f'<div class="track-card"><div style="font-size:1.8rem">{e}</div><h3>{t}</h3><div class="small-muted">{d}</div></div>'
        for e, t, d in items
    )
    st.markdown(f'<div class="card-grid">{cards}</div>', unsafe_allow_html=True)
    st.markdown("### How it works")
    st.markdown("""
    1. **Tell us about yourself** — no right or wrong answers.
    2. **Get your top 3 matches** — generated by the trained SmartTrack ML pipeline.
    3. **Explore and learn** — compare paths, follow a roadmap, and try a challenge.
    """)
    st.markdown('<div class="soft"><b>A quick note:</b> SmartTrack was trained on a simulated student dataset. Its results are useful for exploration, but they are not a guarantee of future success or a substitute for trying the field yourself.</div>', unsafe_allow_html=True)
    if st.button("Start finding my track", use_container_width=True):
        st.session_state["_goto"] = "Find my track"
        st.rerun()

# ------------------------- Find my track -----------------
elif page == "Find my track":
    st.markdown("<div class='hero'><div class='eyebrow'>Track finder</div><h1>Let's get to know you.</h1><p>Four short steps. There are no perfect answers, just your honest preferences.</p></div>", unsafe_allow_html=True)
    total_steps = len(STEP_TITLES)
    step = min(st.session_state.get("q_step", 0), total_steps - 1)
    title, caption = STEP_TITLES[step]
    st.progress((step + 1) / total_steps)
    st.markdown(f"### Step {step + 1} of {total_steps} · {title}")
    st.caption(caption)
    with st.container(border=True):
        render_step(step)

    finish = False
    back_col, _, next_col = st.columns([1, 2, 1])
    with back_col:
        if step > 0 and st.button("← Back", use_container_width=True):
            st.session_state["q_step"] = step - 1
            st.rerun()
    with next_col:
        if step < total_steps - 1:
            if st.button("Next →", use_container_width=True):
                st.session_state["q_step"] = step + 1
                st.rerun()
        else:
            finish = st.button("✨ Find my matches", use_container_width=True)

    if finish:
        try:
            store = _answer_store()
            answers = {col: store.get(col, default_answer(col)) for col in FEATURE_COLUMNS}
            row = pd.DataFrame([{col: answers[col] for col in FEATURE_COLUMNS}], columns=FEATURE_COLUMNS)
            probabilities = model.predict_proba(row)[0]
            classes = model.classes_
            order = np.argsort(probabilities)[::-1][:3]
            st.session_state.answers = answers
            st.session_state.recommendations = [
                {"track": str(classes[i]), "score": float(probabilities[i] * 100)} for i in order
            ]
            st.session_state.completed_steps = st.session_state.get("completed_steps", {})
            st.session_state["_goto"] = "My dashboard"
            st.rerun()
        except Exception as exc:
            st.error("Something went wrong while generating your recommendation.")
            st.code(str(exc))
            st.caption("Check that the saved model and app use the same feature columns and compatible package versions.")

# ------------------------- Dashboard ---------------------
elif page == "My dashboard":
    st.markdown('<div class="hero"><div class="eyebrow">Your results</div><h1>My dashboard</h1><p>Your best-fit track and what to do next.</p></div>', unsafe_allow_html=True)
    if "recommendations" not in st.session_state:
        st.info("Your dashboard will appear after you complete the Track Finder.")
        st.stop()
    recs = st.session_state.recommendations
    answers = st.session_state.answers
    info = get_track_info(recs[0]["track"])
    gap = recs[0]["score"] - (recs[1]["score"] if len(recs) > 1 else 0)
    strength = "Strong match" if gap >= 15 else "Good match" if gap >= 6 else "Promising match"
    st.markdown(
        f'<div class="top-match"><div class="eyebrow">{strength}</div>'
        f'<div style="font-size:2.4rem">{info["emoji"]}</div>'
        f'<h2>Your best-fit track is {info["name"]}</h2>'
        f'<p>Based on your answers, <b>{info["name"]}</b> is the path that fits your skills and interests the most right now. {info["summary"]}</p></div>',
        unsafe_allow_html=True
    )
    st.caption("Next: open **Learning roadmap**, **Study resources** or **Mini test** from the menu on the left.")

    st.markdown("### Also worth exploring")
    labels = ["Runner-up", "Third choice"]
    cards = ""
    for rec, label in zip(recs[1:], labels):
        t = get_track_info(rec["track"])
        cards += (f'<div class="track-card"><div class="eyebrow">{label}</div><div style="font-size:1.8rem">{t["emoji"]}</div>'
                  f'<h3>{t["name"]}</h3><div class="small-muted">{t["summary"]}</div></div>')
    st.markdown(f'<div class="card-grid two">{cards}</div>', unsafe_allow_html=True)

    st.markdown("### Your interest highlights")
    interests = top_profile_interests(answers)
    cols = st.columns(len(interests))
    for col, (label, value) in zip(cols, interests):
        with col:
            st.metric(label, f"{value}/5")

    st.markdown("### Skills to explore")
    st.markdown("".join(f'<span class="pill">{html.escape(s)}</span>' for s in info["skills"]), unsafe_allow_html=True)

    with st.expander("How was this calculated?"):
        for rec in recs:
            t = get_track_info(rec["track"])
            st.markdown(f'**{t["emoji"]} {t["name"]}** · {rec["score"]:.1f}% model score')
            st.progress(min(max(rec["score"] / 100, 0), 1))
        st.caption("These are the model's raw scores spread across all tracks, so they are naturally smaller than 100%. What matters is the ranking. Results are suggestions, not a measure of your ability.")

    if st.button("Retake the finder"):
        for key in ["answers", "recommendations"]:
            st.session_state.pop(key, None)
        st.session_state["q_step"] = 0
        st.session_state["_goto"] = "Find my track"
        st.rerun()

# ------------------------- Roadmap -----------------------
elif page == "Learning roadmap":
    st.markdown('<div class="hero"><div class="eyebrow">Your path</div><h1>Learning roadmap</h1><p>The most important courses for your track, in the order to take them. Mark each one when you finish it.</p></div>', unsafe_allow_html=True)
    selected_track = track_picker("pick_roadmap")
    info = get_track_info(selected_track)
    courses = ROADMAP_COURSES.get(selected_track, [])
    st.markdown(f"## {info['emoji']} {info['name']}")
    if not courses:
        st.error("The course list was not found. Place courses.py in the same folder as app.py.")
    else:
        done = [bool(st.session_state.get(f"rm_{selected_track}_{i}", False)) for i in range(len(courses))]
        weekly = st.session_state.get("answers", {}).get("weekly_learning_hours", 5) or 5
        remaining_hours = sum(LENGTH[c["length"]][1] for c, d in zip(courses, done) if not d)
        weeks = -(-remaining_hours // max(int(weekly), 1))
        st.progress(sum(done) / len(courses))
        if remaining_hours:
            st.caption(f"{sum(done)} of {len(courses)} courses completed  ·  about {weeks} weeks left at {int(weekly)} hours per week (rough estimate)")
        else:
            st.caption("You completed every course on this roadmap. Well done!")

        esc = html.escape
        items_html = ""
        for i, c in enumerate(courses):
            length_label = LENGTH[c["length"]][0]
            stage = esc(c["stage"]) + ("  ·  Start here" if i == 0 else "")
            buttons = f'<a class="course-btn" href="{esc(c["url"])}" target="_blank" rel="noopener noreferrer">Open course ↗</a>'
            if c["ar"]:
                buttons += f'<a class="course-btn alt" href="{esc(c["ar"][1])}" target="_blank" rel="noopener noreferrer">🌍 Arabic: {esc(c["ar"][0])} ↗</a>'
            classes = "tl-item" + (" done" if done[i] else "") + (" start" if i == 0 else "")
            items_html += (
                f'<div class="{classes}"><div class="tl-dot">{"✓" if done[i] else i + 1}</div>'
                f'<div class="tl-body"><div class="eyebrow">{stage}</div>'
                f'<h4>{esc(c["title"])}</h4><div class="tl-by">by {esc(c["provider"])}</div>'
                f'<div class="tl-desc">{esc(c["learn"])}</div>'
                f'<div class="tl-meta"><span class="pill en">English</span><span class="pill">{esc(c["kind"])}</span>'
                f'<span class="pill">{esc(c["level"])}</span><span class="pill">{esc(length_label)}</span></div>'
                f'{buttons}</div></div>'
            )
        challenge = info.get("challenge")
        if challenge:
            items_html += (
                f'<div class="tl-item finish"><div class="tl-dot">🏁</div><div class="tl-body">'
                f'<div class="eyebrow">Finish line</div><h4>Build it: {esc(challenge[0])}</h4>'
                f'<div class="tl-desc">{esc(challenge[1])}</div></div></div>'
            )
        st.markdown(f'<div class="timeline">{items_html}</div>', unsafe_allow_html=True)

        st.markdown("#### Mark your progress")
        cols = st.columns(len(courses))
        for i, col in enumerate(cols):
            with col:
                st.checkbox(f"Course {i + 1}", key=f"rm_{selected_track}_{i}")
        if selected_track in ROADMAP_SH:
            st.caption(f"Compare with the community roadmap on [roadmap.sh]({ROADMAP_SH[selected_track]}) ↗. Course lengths are approximate.")
        else:
            st.caption("Course lengths are approximate.")

# ------------------------- Study resources --------------
elif page == "Study resources":
    st.markdown('<div class="hero"><div class="eyebrow">Keep learning</div><h1>Study resources</h1><p>YouTube channels in Arabic and English, plus docs and practice sites for your track.</p></div>', unsafe_allow_html=True)
    selected = track_picker("pick_resources")
    info = get_track_info(selected)
    st.markdown(f"## {info['emoji']} {info['name']}")
    language = st.radio("Language", ["All", "Arabic", "English"], horizontal=True, key="res_lang")
    items = [r for r in RESOURCES.get(selected, []) if language == "All" or r["lang"] == language]
    items.sort(key=lambda r: (r["lang"] != "Arabic",))

    def resource_cards(group):
        for r in group:
            lang_class = "ar" if r["lang"] == "Arabic" else "en"
            st.markdown(
                f'<div class="res-card"><div><a href="{html.escape(r["url"])}" target="_blank" rel="noopener noreferrer">{html.escape(r["name"])} ↗</a>'
                f'<div class="small-muted" style="margin-top:4px">{html.escape(r["note"])}</div></div>'
                f'<div><span class="pill {lang_class}">{r["lang"]}</span><span class="pill">{html.escape(r["kind"])}</span>'
                f'<span class="pill">{html.escape(r["level"])}</span></div></div>',
                unsafe_allow_html=True
            )

    videos = [r for r in items if r["kind"].startswith("YouTube")]
    others = [r for r in items if not r["kind"].startswith("YouTube")]
    if not items:
        st.info("No resources match this filter yet.")
    if videos:
        st.markdown("### 🎬 YouTube channels")
        resource_cards(videos)
    if others:
        st.markdown("### 📚 Courses, docs and practice")
        resource_cards(others)
    st.caption("Websites and channels change over time. Items marked \"YouTube search\" open the best Arabic results for that topic.")

# ------------------------- Mini test ---------------------
elif page == "Mini test":
    st.markdown('<div class="hero"><div class="eyebrow">Test yourself</div><h1>Mini test</h1><p>Three interview-style questions on your track. Answer them, then see the correct answers.</p></div>', unsafe_allow_html=True)
    if not QUIZ:
        st.error("The question bank was not found. Place questions.py in the same folder as app.py.")
        st.stop()
    selected = track_picker("pick_quiz")
    info = get_track_info(selected)
    bank_size = len(QUIZ.get(selected, []))
    st.markdown(f"## {info['emoji']} {info['name']}")
    if bank_size == 0:
        st.info("Questions for this track will be added soon.")
        st.stop()
    state_key = f"quiz_{selected}"
    if state_key not in st.session_state:
        st.session_state[state_key] = build_quiz(selected)
    quiz = st.session_state[state_key]

    def new_questions():
        st.session_state[state_key] = build_quiz(selected, st.session_state.get(state_key))

    st.caption(f"3 random questions from a bank of {bank_size}. Each new test picks different ones.")

    if not quiz["submitted"]:
        with st.form(f"quiz_form_{selected}_{quiz['round']}"):
            picks = []
            for n, item in enumerate(quiz["items"]):
                picks.append(st.radio(f"{n + 1}. {item['q']}", item["options"], index=None, key=f"qz_{selected}_{quiz['round']}_{n}"))
                st.write("")
            submitted = st.form_submit_button("Check my answers", use_container_width=True)
        if submitted:
            if any(p is None for p in picks):
                st.warning("Please answer all 3 questions first.")
            else:
                quiz["answers"] = picks
                quiz["submitted"] = True
                st.rerun()
        st.button("🔄 Different questions", on_click=new_questions)
    else:
        score = sum(a == item["correct"] for a, item in zip(quiz["answers"], quiz["items"]))
        message = {3: "Excellent! You got everything right.", 2: "Good job! Review the one you missed.", 1: "A start. Read the explanations below and try again.", 0: "Do not worry. Study the explanations below and try again."}[score]
        st.markdown(f'<div class="top-match"><div class="eyebrow">Your result</div><h2>{score} out of 3</h2><p>{message}</p></div>', unsafe_allow_html=True)
        for n, (answer, item) in enumerate(zip(quiz["answers"], quiz["items"])):
            st.markdown(f"**{n + 1}. {item['q']}**")
            if answer == item["correct"]:
                st.success(f"Correct: {item['correct']}")
            else:
                st.error(f"Your answer: {answer}")
                st.info(f"Correct answer: {item['correct']}")
            st.caption(item["why"])
        st.button("🔄 Try 3 new questions", on_click=new_questions, use_container_width=True)

# ------------------------- About the model --------------
elif page == "About the model":
    st.markdown('<div class="hero"><div class="eyebrow">Transparency</div><h1>About the model</h1><p>How SmartTrack produces its suggestions, and what it can and cannot tell you.</p></div>', unsafe_allow_html=True)
    final_step = model.steps[-1][1] if hasattr(model, "steps") else model
    n_tracks = len(getattr(model, "classes_", []))
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="metric"><div class="num">{n_tracks}</div><div class="cap">Technical tracks</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric"><div class="num">{len(FEATURE_COLUMNS)}</div><div class="cap">Questions used as input</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric"><div class="num" style="font-size:1.15rem">{type(final_step).__name__}</div><div class="cap">Classifier</div></div>', unsafe_allow_html=True)
    st.markdown("### How it works")
    st.markdown("""
    1. Your answers are turned into numbers and passed through the same preprocessing pipeline used during training.
    2. The classifier gives a score to every track. Because there are several tracks, the scores are shared between them, so a top score well below 100% is normal.
    3. SmartTrack shows your best-fit track first, then the next closest ones. The **ranking** matters more than the size of any single number.
    """)
    st.markdown("### Limits to keep in mind")
    st.markdown('<div class="soft">The model was trained on a <b>simulated</b> student dataset. It is a useful guide for exploration, not a prediction of your future success. Trying a mini challenge in a track is the best way to check whether it suits you.</div>', unsafe_allow_html=True)

# ------------------------- Footer ------------------------
st.markdown("---")
st.caption("SmartTrack · Built for exploration and continuous learning. Your path can change as you learn.")
