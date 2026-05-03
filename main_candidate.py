import pandas as pd
from src.preprocessing import clean_text
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity
from src.pdf_reader import extract_text_from_pdf


# TAKE USER INPUT
pdf_path = input("Enter path to Resume PDF: ")
job_desc = input("\nEnter Job Description:\n")

# EXTRACT TEXT FROM PDF
resume_text = extract_text_from_pdf(pdf_path)

if not resume_text:
    print("❌ Could not extract text from PDF. Please check the file.")
    exit()

# CLEAN TEXT
resume_cleaned = clean_text(resume_text)
job_desc_cleaned = clean_text(job_desc)

# SKILL EXTRACTION
job_skills = extract_skills(job_desc_cleaned)
resume_skills = extract_skills(resume_cleaned)

print("\n🔍 Job Skills:", job_skills)
print("📄 Resume Skills:", resume_skills)

# SIMILARITY SCORE
scores = compute_similarity([resume_cleaned], job_desc_cleaned)
similarity_score = scores[0]

# SKILL SCORE
def skill_score(job_skills, resume_skills):
    if not job_skills:
        return 0
    
    intersection = len(set(job_skills) & set(resume_skills))
    
    precision = intersection / len(resume_skills) if resume_skills else 0
    recall = intersection / len(job_skills)
    
    return (precision + recall) / 2

skill_score_value = skill_score(job_skills, resume_skills)

# FINAL SCORE
final_score = 0.7 * similarity_score + 0.3 * skill_score_value

# SKILL GAP
missing_skills = list(set(job_skills) - set(resume_skills))

# OUTPUT
print("\n================ RESULT ================\n")

print(f"📊 Match Score: {final_score:.2f}")
print(f"🔎 Similarity Score: {similarity_score:.2f}")
print(f"🧠 Skill Match Score: {skill_score_value:.2f}")

print("\n✅ Your Skills:")
for skill in resume_skills:
    print(f"✔ {skill}")

print("\n❌ Missing Skills:")
if missing_skills:
    for skill in missing_skills:
        print(f"✘ {skill}")
else:
    print("No missing skills 🎉")