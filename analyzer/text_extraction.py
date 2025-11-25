from typing import Optional
from PyPDF2 import PdfReader


def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    pages_text = []
    for page in reader.pages:
        page_text: Optional[str] = page.extract_text()
        if page_text:
            pages_text.append(page_text)
    return "\n".join(pages_text)
