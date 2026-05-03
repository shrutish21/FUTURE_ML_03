# 🧠 TalentLens AI – Resume Screening System

<p align="center">
  <img src="assets/talentlens_UI.png" width="85%">
</p>

An AI-powered Resume Screening System that helps **candidates evaluate their resumes** and enables **recruiters to rank multiple candidates** based on job descriptions.

---

## 🚀 Features

### 👤 Candidate Mode

* Upload resume in **PDF format**
* Enter job description
* Get:

  * 📊 Match Score
  * 🔎 Similarity Score
  * 🧠 Skill Match Score
  * ✅ Extracted Skills
  * ❌ Missing Skills
  * 📈 Visual Gauge

---

### 👥 Recruiter Mode

* Upload **multiple resumes**
* Enter job description
* Get:

  * 🏆 Ranked candidates
  * 📊 Score comparison
  * 🔍 Skill gaps
  * 🔥 Top 3 candidates highlight

---

## 📸 Screenshots

### 🏠 UI Overview

![UI](assets/talentlens_UI.png)

---

### 👤 Candidate Mode – Input

![Candidate Input](assets/talentlens_candidate_input.png)

---

### 📊 Candidate Results

![Candidate Output](assets/talentlens_candidate_output.png)

---

### 👥 Recruiter Mode – Input

![Recruiter Input](assets/talentlens_recruiter_input.png)

---

### 🏆 Recruiter Dashboard – Output

![Recruiter Output](assets/talentlens_recruiter_output.png)

---

## 🛠️ Tech Stack

* **Language:** Python
* **Frontend:** Streamlit
* **Libraries:**

  * Scikit-learn (TF-IDF, Cosine Similarity)
  * Pandas, NumPy
  * NLTK (Text Preprocessing)
  * PyPDF2 (PDF Parsing)
  * Plotly (Visualization)

---

## ⚙️ How It Works

### 1️⃣ Resume Parsing

* Extract text from PDF using PyPDF2

### 2️⃣ Text Preprocessing

* Lowercasing
* Stopword removal
* Cleaning special characters

### 3️⃣ Skill Extraction

* Keyword-based skill matching from resume & JD

### 4️⃣ Similarity Calculation

* TF-IDF Vectorization
* Cosine Similarity

### 5️⃣ Skill Match Scoring

Uses precision + recall logic:

```
Score = (Precision + Recall) / 2
```

### 6️⃣ Final Score

```
Final Score = 0.5 × Similarity + 0.5 × Skill Match
```

---

## 📊 Example Output

* Match Score: 65%
* Similarity: 50%
* Skill Match: 100%
* Missing Skills: None

---

## 📁 Project Structure

```
FUTURE_ML_03/
│
├── assets/
│   ├── talentlens_UI.png
│   ├── talentlens_candidate_input.png
│   ├── talentlens_candidate_output.png
│   ├── talentlens_recruiter_input.png
│   └── talentlens_recruiter_output.png
│
├── data/
│   └── raw/
│       ├── resumes.csv
│       └── jobs.csv
│
├── src/
│   ├── preprocessing.py
│   ├── skill_extraction.py
│   ├── similarity.py
│   ├── pdf_reader.py
│
├── streamlit_app.py
├── main_candidate.py
├── main_recruiter.py
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

### 1. Clone Repository

```
git clone https://github.com/your-username/talentlens-ai.git
cd talentlens-ai
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Application

```
streamlit run streamlit_app.py
```

---

## 💡 Use Cases

* Resume screening automation
* Skill gap analysis for students
* Recruiter shortlisting system
* Internship project demonstration

---

## ⚠️ Limitations

* Skill extraction is keyword-based
* Limited understanding of context
* Not optimized for non-technical roles

---

## 🚀 Future Improvements

* spaCy-based skill extraction
* AI-based resume feedback
* LLM integration
* Deployment on cloud
* Support for multiple job domains

---

## 👩‍💻 Author

**Shruti Shinde**
B.Tech – Artificial Intelligence & Machine Learning

---

## ⭐ Support

If you found this useful:

* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share it

---
