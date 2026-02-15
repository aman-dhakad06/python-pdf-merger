import os

def validate_pdfs(pdf_files):
    for pdf in pdf_files:
        if not os.path.isfile(pdf):
            raise FileNotFoundError(
                f"❌ File not found: {pdf}\n"
                f"👉 Make sure the file exists and the path is correct."
            )

        if not pdf.lower().endswith(".pdf"):
            raise ValueError(
                f"❌ Invalid file type: {pdf}\n"
                f"👉 Only PDF files are allowed."
            )
