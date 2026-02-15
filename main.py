import argparse
from app.merger import merge_pdfs
from app.validator import validate_pdfs

def main():
    parser = argparse.ArgumentParser(
        description="📄 PDF Merger Tool - Merge multiple PDFs into one"
    )
    parser.add_argument(
        "pdfs",
        nargs="+",
        help="List of PDF files to merge"
    )
    parser.add_argument(
        "-o",
        "--output",
        default="output/merged.pdf",
        help="Output PDF file path"
    )

    args = parser.parse_args()

    validate_pdfs(args.pdfs)
    merge_pdfs(args.pdfs, args.output)

if __name__ == "__main__":
    main()
