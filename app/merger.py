from PyPDF2 import PdfMerger
from app.logger import get_logger

logger = get_logger()

def merge_pdfs(pdf_files, output_path):
    merger = PdfMerger()

    try:
        for pdf in pdf_files:
            logger.info(f"Adding file: {pdf}")
            merger.append(pdf)

        merger.write(output_path)
        merger.close()

        logger.info(f"Merged PDF saved at: {output_path}")
        print(f"✅ PDF successfully merged → {output_path}")

    except Exception as e:
        logger.error(f"Error during merge: {e}")
        print("❌ Failed to merge PDFs")
