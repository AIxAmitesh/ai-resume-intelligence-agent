# AI Resume Intelligence Agent

A hybrid AI system that extracts structured information from unstructured resume PDFs using a combination of
rule-based NLP techniques and LLM-based semantic extraction, with strong emphasis on reliability and hallucination control.

---
## 🚀 Features
- PDF resume text extraction
- Deterministic extraction for email and phone numbers
- LLM-assisted extraction for semantic fields (name, skills, experience, location)
- Strict JSON schema enforcement using Pydantic
- Prompt constraints to minimize hallucinations
- Modular, extensible agent-based architecture


---
## 🧠 Architecture Overview
```
PDF Resume
↓
Text Extraction
↓
Text Normalization
↓
Rule-Based Extraction (Email, Phone)
↓
LLM Semantic Extraction
↓
Schema Validation (Pydantic)
↓
Structured JSON Output
```


---
## 🛡 Hallucination Control Strategies
- Deterministic extraction for structured fields
- Strict JSON schema validation
- Prompt constraints with explicit output format
- No inference for missing information
- Mocked LLM during development to ensure reproducibility


---
## 📂 Project Structure
```
ai-resume-intelligence-agent/
│
├── agents/
│ ├── pdf_extractor.py # Extracts raw text from PDF resumes
│ ├── rule_based_extractor.py # Email & phone extraction with normalization
│ ├── llm_extractor.py # LLM-based semantic extraction (mocked)
│ ├── schema.py # Pydantic resume schema
│
├── prompts/
│ └── resume_extraction_prompt.txt
│
├── samples/
│ └── sample_resume.pdf
│
├── main.py
├── requirements.txt
└── .gitignore
```


---
## ▶️ How to Run
1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies:
   ```bash
   pip install -r requirements.txt


---
## ▶️ Run the Pipeline
python main.py


---
## 📄 Sample Output
```json
{
  "name": "Amitesh Singh",
  "email": "amiteshsin99@gmail.com",
  "phone": "9110104038",
  "skills": ["Python", "AI", "NLP"],
  "experience_summary": "Aspiring AI engineer with experience in Python and NLP projects.",
  "location": "India"
}
```


---
## 👤 Author
Amitesh Singh


