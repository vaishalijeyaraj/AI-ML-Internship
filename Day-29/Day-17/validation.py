"""
validation.py  -  everything about getting trustworthy text out of an uploaded file.

Rule: cheapest check first, and every failure is a clear HTTP error, never a crash.
"""
import io
import os

from fastapi import HTTPException
from pypdf import PdfReader

# ---------------- settings ----------------
MAX_FILE_BYTES = 10 * 1024 * 1024     # 10 MB
MAX_PDF_PAGES = 100
READ_PIECE = 1024 * 1024              # read the upload 1 MB at a time
ALLOWED = {".pdf": "pdf", ".txt": "txt"}


def file_type_from_name(filename):
    ext = os.path.splitext(filename or "")[1].lower()
    if ext not in ALLOWED:
        raise HTTPException(415, "Unsupported file type. Only .pdf and .txt files are accepted.")
    return ALLOWED[ext]


def read_bounded(upload):
    """Read the upload in pieces and stop as soon as it is over the limit."""
    if upload.size is not None and upload.size > MAX_FILE_BYTES:
        raise HTTPException(413, f"File too large. Limit is {MAX_FILE_BYTES // (1024 * 1024)} MB.")
    data = bytearray()
    while True:
        piece = upload.file.read(READ_PIECE)
        if not piece:
            break
        data.extend(piece)
        if len(data) > MAX_FILE_BYTES:
            raise HTTPException(413, f"File too large. Limit is {MAX_FILE_BYTES // (1024 * 1024)} MB.")
    if len(data) == 0:
        raise HTTPException(400, "The uploaded file is empty (0 bytes).")
    return bytes(data)


def check_pdf_header(data):
    # A real PDF has %PDF- near the start. This catches a text file renamed .pdf.
    if b"%PDF-" not in data[:1024]:
        raise HTTPException(415, "File is not a real PDF (wrong content), even though it is named .pdf.")


def decode_txt(data):
    if b"\x00" in data[:8192]:
        raise HTTPException(415, "File is binary, not a real text file, even though it is named .txt.")
    try:
        return data.decode("utf-8-sig")       # utf-8-sig also removes a BOM if present
    except UnicodeDecodeError:
        raise HTTPException(422, "Text file is not valid UTF-8. Please re-save it as UTF-8.")


def open_pdf(data):
    try:
        reader = PdfReader(io.BytesIO(data))
        if reader.is_encrypted:
            raise HTTPException(422, "PDF is password-protected. Please upload an unlocked copy.")
        n_pages = len(reader.pages)
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(422, "PDF is corrupted or unreadable.")
    if n_pages > MAX_PDF_PAGES:
        raise HTTPException(413, f"PDF has {n_pages} pages. Limit is {MAX_PDF_PAGES}.")
    return reader


def extract_pdf_pages(reader):
    """Return ({page_no: text}, pages_failed, pages_without_text). One bad page never kills the upload."""
    pages, failed, empty = {}, [], []
    for page_no, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception:
            failed.append(page_no)
            continue
        if text.strip():
            pages[page_no] = text
        else:
            empty.append(page_no)
    return pages, failed, empty
