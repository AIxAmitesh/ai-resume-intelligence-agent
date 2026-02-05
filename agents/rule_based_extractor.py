import re
from typing import Optional


def normalize_text(text: str) -> str:
    """
    Fixes common PDF extraction artifacts:
    - Joins broken email usernames
    - Joins split phone numbers
    """

    # Join broken email usernames: "a mitesh@gmail.com" → "amitesh@gmail.com"
    text = re.sub(
        r"\b([a-zA-Z])\s+([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})",
        r"\1\2",
        text
    )

    # Join split phone numbers: "9 110104038" → "9110104038"
    text = re.sub(r"(\d)\s+(\d{9})", r"\1\2", text)

    return text


def extract_email(text: str) -> Optional[str]:
    text = normalize_text(text)

    match = re.search(
        r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b",
        text
    )
    return match.group(0) if match else None


def extract_phone(text: str) -> Optional[str]:
    text = normalize_text(text)

    match = re.search(r"\b[6-9]\d{9}\b", text)
    return match.group(0) if match else None

def extract_email_phone(text: str) -> dict:
    """
    Extracts email and phone using deterministic regex-based logic.
    """

    return {
        "email": extract_email(text),
        "phone": extract_phone(text)
    }

