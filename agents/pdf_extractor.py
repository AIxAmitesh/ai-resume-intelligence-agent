import pdfplumber


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts and cleans text from a PDF resume.
    """
    text = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)

    return "\n".join(text).strip()
