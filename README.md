# 📄 Resume Analyzer

A Python command-line tool that reads a resume PDF, finds the technical skills in it, and compares them with a job description. It tells you **which skills match, which are missing, and an overall match score**, so you can tailor a resume before applying.

## ✨ What it does
1. **Extracts text** from a PDF resume (PyPDF2)
2. **Finds skills** using spaCy tokenization plus a curated list of 45+ IT skills (Python, SQL, Docker, Azure, REST API, CI/CD...)
3. **Finds the skills the job asks for** in the job description, using the same skill list
4. **Scores the match** and lists matched and missing skills

## 🖥️ Example
```
=== RESULTS ===
Match score: 6 / 10 (60.0%)

Matched keywords (present in both resume skills & job description):
  - docker
  - git
  - mongodb
  - python
  - react
  - rest api

Missing / suggested keywords (appear in job but not resume skills):
  - azure
  - ci/cd
  - java
  - postgresql
```

## ▶️ How to Run
```bash
git clone https://github.com/samhadd-ad/resume-analyzer.git
cd resume-analyzer
pip install -r requirements.txt
python -m spacy download en_core_web_sm

python -m analyzer.main --resume path/to/resume.pdf --job path/to/job_description.txt
```

## 📁 Project Structure
```
analyzer/
├── main.py              # command-line entry point
├── text_extraction.py   # PDF → text
├── skill_extractor.py   # finds skills in text (spaCy + skill list)
└── scoring.py           # compares resume skills with job skills
```

## 🛠️ Recent Fixes
- **Scoring bug:** the job description was split into *every* word, so filler words like "and" or "the" counted as "missing skills" and the score was always very low. Job descriptions are now scanned with the same skill list as the resume.
- **Skills with symbols:** skills like `ci/cd`, `node.js` and `c#` are now detected correctly.

## 🔮 Next Steps
- Use an LLM API to extract skills from any wording, not just a fixed list (e.g. "built pipelines in Databricks")
- Weight required vs. "nice to have" skills
- Add a simple Streamlit interface

## 🧰 Tech
Python · PyPDF2 · spaCy
