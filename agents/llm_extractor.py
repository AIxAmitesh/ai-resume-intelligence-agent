import json
from typing import Dict


def mock_llm_extract(resume_text: str) -> Dict:
    """
    Mock LLM response for development & testing.
    This will be replaced by a real LLM call.
    """
    return {
        "name": "Amitesh Singh",
        "skills": ["Python", "AI", "NLP"],
        "experience_summary": "Aspiring AI engineer with experience in Python and NLP projects.",
        "location": "India"
    }
