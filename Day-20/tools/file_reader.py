from pathlib import Path

DATA_FOLDER = (Path(__file__).resolve().parent.parent / "data").resolve()
ALLOWED = {".txt", ".md", ".csv", ".pdf"}
MAX_CHARS = 6000  # keeps the text sent to Groq small


def file_reader(file_name):
    if not isinstance(file_name, str) or not file_name:
        return {"ok": False, "error": "file_name is required"}
    try:
        path = (DATA_FOLDER / file_name).resolve()
        # Blocks tricks like ../.env
        if not path.is_relative_to(DATA_FOLDER):
            return {"ok": False, "error": "Only files in the data folder can be read"}
        if path.suffix.lower() not in ALLOWED:
            return {"ok": False, "error": "Only txt, md, csv and pdf files are supported"}
        if not path.is_file():
            return {"ok": False, "error": "File not found"}

        if path.suffix.lower() == ".pdf":
            from pypdf import PdfReader
            text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
        else:
            text = path.read_text(encoding="utf-8")

        if not text.strip():
            return {"ok": False, "error": "No readable text in this file"}
        if path.suffix.lower() == ".csv":
            # Preview only, so totals cannot be worked out from the raw text
            lines = text.splitlines()
            if len(lines) > 4:
                text = "\n".join(lines[:4]) + (
                    f"\n[CSV preview: 3 of {len(lines) - 1} data rows. "
                    "Use data_analyzer for totals or comparisons.]"
                )
        if len(text) > MAX_CHARS:
            text = text[:MAX_CHARS] + "\n[File cut off: only the first part was read]"
        return {"ok": True, "result": text}
    except Exception as error:
        return {"ok": False, "error": f"Could not read the file ({type(error).__name__})"}
