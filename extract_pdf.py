import argparse
from pathlib import Path

import pdfplumber


def extract_text_from_pdf(pdf_path: Path) -> str:
    """Extract all readable text from a PDF file."""
    text_parts = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text()
            if page_text:
                text_parts.append(f'--- Page {page_number} ---')
                text_parts.append(page_text)

    return '\n\n'.join(text_parts)


def save_text(text: str, output_path: Path) -> None:
    """Save extracted text to a UTF-8 encoded file."""
    output_path.write_text(text, encoding='utf-8')


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Extract text from a PDF file and save it to a text file.'
    )
    parser.add_argument(
        'pdf',
        nargs='?',
        default='Atividade_React_Catalogo_de_Filmes_com_links.pdf',
        help='Path to the PDF file to extract.',
    )
    parser.add_argument(
        '-o',
        '--output',
        default='pdf_text.txt',
        help='Path for the output text file.',
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    pdf_path = Path(args.pdf).expanduser().resolve()
    output_path = Path(args.output).expanduser().resolve()

    if not pdf_path.exists():
        print(f'Error: PDF file not found: {pdf_path}')
        return 1

    try:
        extracted_text = extract_text_from_pdf(pdf_path)
    except Exception as error:
        print(f'Error extracting text from PDF: {error}')
        return 1

    if not extracted_text:
        print(f'Warning: No text was extracted from {pdf_path}')
        extracted_text = ''

    try:
        save_text(extracted_text, output_path)
    except OSError as error:
        print(f'Error saving output file: {error}')
        return 1

    print(f'Extraction completed. Text saved to {output_path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
