import fitz

def extract_pdf_text(pdf_bytes: bytes) -> str:
    """Extract selectable text from every page of an uploaded PDF."""
    if not pdf_bytes:
        raise ValueError("The uploaded file is empty.")
    pages = []
    with fitz.open(stream=pdf_bytes, filetype="pdf") as document:
        for page in document:
            pages.append(page.get_text("text"))
    return "\n".join(pages).strip()
