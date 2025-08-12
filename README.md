# 🎯 AI-Powered College Recruitment Matcher

> **Bridging the gap between students and recruiters with data-driven matchmaking**  

This project connects **student resumes & skillsets** with **aligned companies** — enabling colleges to reach the right recruiters based on **actual student capabilities** instead of generic placement drives. It uses **semantic analysis, role relevance scoring, and hard filters** to match students to their best-fit job opportunities.  

---

## 🚀 Features

✅ **Resume Parsing & Skill Extraction** – Reads and structures student resumes for precise matching.  
✅ **AI-Driven Role Matching** – Uses semantic similarity to match job descriptions with student skills.  
✅ **Hard Filters** – Filter matches based on location, salary expectations, experience, and more.  
✅ **Company Insights** – Industry classification and recruiter targeting suggestions.  
✅ **Lightweight & Fast** – Runs efficiently without requiring heavy cloud infrastructure.  

---

## 📸 Example Output (Best Case)

### Input
**Student Resume:**  
- Skills: Python, Data Analysis, Machine Learning, SQL, Tableau  
- Location Preference: Bengaluru  
- Expected CTC: 8–12 LPA  

**Job Description:**  
- Role: Data Scientist  
- Required Skills: Python, ML, SQL, Tableau, Statistics  
- Location: Bengaluru  
- Salary: 10 LPA  

---

### Output
```json
{
  "match_score": 94.6,
  "matched_skills": ["Python", "Machine Learning", "SQL", "Tableau"],
  "missing_skills": ["Statistics"],
  "company": "XYZ Analytics Pvt. Ltd.",
  "industry": "Data & AI Solutions",
  "role_relevance": "High",
  "remarks": "Candidate is an excellent fit. Only minor upskilling in Statistics recommended."
}
