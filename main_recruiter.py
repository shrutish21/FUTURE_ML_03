import pandas as pd
from src.preprocessing import clean_text
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity

# LOAD DATA
resumes = pd.read_csv("data/raw/resumes.csv")

# select required columns
resumes = resumes[['Category', 'Resume_str']]
resumes.columns = ['Category', 'Resume']

# remove missing values
resumes = resumes.dropna()

# FILTER RELEVANT COLUMNS
resumes_filtered = resumes[resumes['Category'] == 'INFORMATION-TECHNOLOGY'].head(20).copy()

# USER INPUT (JOB DESCRIPTION)
job_desc = input("\nEnter Job Description:\n")

# clean job description
job_desc_cleaned = clean_text(job_desc)

# PREPROCESS RESUMES
resumes_filtered['Cleaned_Resume'] = resumes_filtered['Resume'].apply(clean_text)

# SKILL EXTRACTION
job_skills = extract_skills(job_desc_cleaned)
print("\n🔍 Job Skills:", job_skills)

resumes_filtered['Skills'] = resumes_filtered['Cleaned_Resume'].apply(extract_skills)

# SIMILARITY SCORE
resume_texts = resumes_filtered['Cleaned_Resume'].tolist()
scores = compute_similarity(resume_texts, job_desc_cleaned)

resumes_filtered['Score'] = scores

# SKILL SCORE
def skill_score(job_skills, candidate_skills):
    if not job_skills:
        return 0
    
    intersection = len(set(job_skills) & set(candidate_skills))
    
    precision = intersection / len(candidate_skills) if candidate_skills else 0
    recall = intersection / len(job_skills)
    
    return (precision + recall) / 2

# FINAL SCORE
resumes_filtered['Final_Score'] = (
    0.7 * resumes_filtered['Score'] +
    0.3 * resumes_filtered['Skill_Score']
)

# RANKING
ranked_resumes = resumes_filtered.sort_values(by='Final_Score', ascending=False)

# SKILL GAP
def skill_gap(job_skills, candidate_skills):
    return list(set(job_skills) - set(candidate_skills))

ranked_resumes['Missing_Skills'] = ranked_resumes['Skills'].apply(
    lambda x: skill_gap(job_skills, x)
)

# FINAL OUTPUT
print("\n🏆 TOP CANDIDATES:\n")

for i, row in ranked_resumes.head(5).iterrows():
    print("--------------------------------------------------")
    print(f"Candidate Index: {i}")
    print(f"Final Score: {row['Final_Score']:.3f}")
    print(f"Similarity Score: {row['Score']:.3f}")
    print(f"Skill Score: {row['Skill_Score']:.2f}")
    print(f"Skills: {row['Skills']}")
    print(f"Missing Skills: {row['Missing_Skills']}")