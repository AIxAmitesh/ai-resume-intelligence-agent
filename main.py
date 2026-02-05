from agents.pdf_extractor import extract_text_from_pdf
from agents.rule_based_extractor import extract_email_phone
from agents.llm_extractor import extract_with_llm

def main():
    text = extract_text_from_pdf("samples/sample_resume.pdf")

    rule_data = extract_email_phone(text)
    llm_data = extract_with_llm(text)

    final_output = {
        **rule_data,
        **llm_data
    }

    print("\n===== FINAL OUTPUT =====")
    for k, v in final_output.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
