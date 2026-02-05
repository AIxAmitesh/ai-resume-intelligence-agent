from agents.pdf_extractor import extract_text_from_pdf
from agents.rule_based_extractor import extract_email, extract_phone
from agents.schema import ResumeSchema
from agents.llm_extractor import mock_llm_extract

if __name__ == "__main__":
    resume_text = extract_text_from_pdf("samples/sample_resume.pdf")

    llm_data = mock_llm_extract(resume_text)

    resume = ResumeSchema(
        name=llm_data.get("name"),
        skills=llm_data.get("skills", []),
        experience_summary=llm_data.get("experience_summary"),
        location=llm_data.get("location"),
        email=extract_email(resume_text),
        phone=extract_phone(resume_text),
    )

    print("===== FINAL RESUME JSON =====")
    print(resume.model_dump())

    # resume_data = ResumeSchema(
    #     email=extract_email(resume_text),
    #     phone=extract_phone(resume_text),
    # )

    # print("===== STRUCTURED RESUME JSON =====")
    # print(resume_data.model_dump())