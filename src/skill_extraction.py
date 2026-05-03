import re

skills_list = [
    "python", "java", "c++", "c programming", "javascript", "html", "css",
    "machine learning", "deep learning", "data science",
    "data analysis", "nlp", "tensorflow", "pandas", "numpy",
    "sql", "mysql", "mongodb",
    "excel", "power bi", "tableau", "aws", "azure", "docker",
    "software development", "engineering", "web development",
    "backend", "frontend", "api", "cloud", "linux"
]

def extract_skills(text):
    found_skills = []
    
    # tokenize words properly
    words = set(re.findall(r'\b\w+\b', text.lower()))
    
    for skill in skills_list:
        # handle multi-word skills separately
        if " " in skill:
            if skill in text:
                found_skills.append(skill)
        else:
            # exact word match only
            if skill in words:
                found_skills.append(skill)
    
    return list(set(found_skills))