import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from agents.schema import ResumeSchema

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_with_llm(text: str, retries: int = 2) -> dict:
    prompt = f"""
You are an AI assistant extracting structured information from resumes.

STRICT RULES:
- Output ONLY valid JSON
- Follow the schema exactly
- Do NOT guess or hallucinate
- Use null for missing values

Schema:
{{
  "name": string | null,
  "skills": list[string] | null,
  "experience_summary": string | null,
  "location": string | null
}}

Resume Text:
{text}
"""

    for attempt in range(retries + 1):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You extract resume data with high precision."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        raw_output = response.choices[0].message.content.strip()

        try:
            parsed = json.loads(raw_output)
            validated = ResumeSchema(**parsed)
            return validated.dict()
        except Exception:
            if attempt == retries:
                raise ValueError("LLM output could not be validated")
            continue
