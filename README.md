# 💜 SmartTrack
### Find Your Path. Build Your Future.

**SmartTrack** is an AI-powered career track recommendation platform designed to help Computer Science students discover the technical fields that best match their skills, interests, and working preferences.

Instead of choosing a technical specialization randomly, SmartTrack uses a Machine Learning model to analyze students' profiles and recommend their **Top 3 most suitable technical tracks**, helping them make more informed learning decisions.

---

## 🎯 Problem Statement

Computer Science students often struggle to choose the right technical specialization because they may not fully understand their interests, strengths, or the skills required in different fields.

SmartTrack aims to simplify this decision-making process by providing personalized, data-driven recommendations and practical learning guidance.

## ✨ Key Features

- **Personalized Track Recommendation:** An interactive questionnaire that evaluates students' skills, interests, experience, and work preferences.
- **Top 3 Track Matches:** A Machine Learning model ranks the three most suitable technical tracks for each student.
- **Personalized Dashboard:** Displays the best-fit track, alternative recommendations, interest highlights, and relevant skills to explore.
- **Learning Roadmaps:** Structured learning paths with recommended steps and practical challenges.
- **Study Resources:** Curated learning materials and educational resources for different technical tracks.
- **Mini Tests:** Short quizzes to help students test and reinforce their understanding.
- **Progress Tracking:** Track learning progress through roadmap completion.

## 🧠 Supported Technical Tracks

SmartTrack currently covers 10 technical specializations:

| Track | Description |
|---|---|
| AI & Machine Learning | Intelligent systems and predictive models |
| Data Analysis | Data exploration and visualization |
| Cybersecurity | System protection and security |
| Full-Stack Development | Frontend and backend development |
| Mobile Development | Mobile application development |
| Embedded Systems | Software-hardware integration |
| Game Development | Interactive games and experiences |
| Cloud & DevOps | Deployment and infrastructure |
| Blockchain Development | Distributed systems and smart contracts |
| UI/UX Design | User experience and interface design |

## ⚙️ How It Works

1. **Build Your Profile:** Students answer questions about their technical experience, skills, interests, and preferred working style.
2. **Process Your Answers:** The collected responses are transformed into the feature format expected by the trained ML model.
3. **Generate Recommendations:** The model predicts and ranks the most suitable technical tracks.
4. **Explore Your Results:** Students receive their top three matches and can explore learning roadmaps, resources, and mini tests.

## 🤖 Machine Learning Approach

SmartTrack uses a supervised Machine Learning approach to predict suitable technical tracks based on student profile features.

The recommendation pipeline includes:

- Student profile feature collection.
- Data preprocessing and feature preparation.
- Model training and evaluation.
- Prediction using the trained model.
- Ranking tracks based on model scores.

**Dataset Note:** The current model was developed using a simulated student dataset. The recommendations are intended for educational exploration and should not be considered definitive career assessments.

## 🛠️ Tech Stack

- **Python** – Main programming language.
- **Pandas & NumPy** – Data manipulation and preprocessing.
- **Scikit-learn** – Machine Learning model development.
- **Joblib** – Model serialization and loading.
- **Streamlit** – Interactive web application.

## 📂 Project Structure

```text
SmartTrack/
│
├── app.py
├── courses.py
├── questions.py
├── smarttrack_recommender.py
│
├── smarttrack_analysis.ipynb
├── smarttrack_dataset.csv
├── smarttrack_model.joblib
├── smarttrack_bundle.joblib
│
├── requirements.txt
├── README.md
│
└── .streamlit/
    └── config.toml
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/shrouk-elmahallawy/Smarttrack-ml-project.git
```

### 2. Navigate to the Project Directory

```bash
cd Smarttrack-ml-project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🌐 Live Demo

Try SmartTrack here:

**[https://smarttrack-ml-project-rb6b3z2rh8fjun3hejp3in.streamlit.app/]**

## ⚠️ Important Note

SmartTrack is an educational decision-support tool. Its recommendations are based on a simulated dataset and should be used as guidance for exploring technical fields, not as a guarantee of future career success.

## 👩‍💻 Project Contributors

- **SHROUK MEDHAT ELMAHALLAWY**
- **SAMAR HAMAM MOHAMED**
---

**SmartTrack — Discover. Learn. Grow. 💜**
