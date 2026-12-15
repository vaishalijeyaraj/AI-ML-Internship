"""
pipeline.py  -  the steps V1 and V2 SHARE, so both do exactly the same thing and differ only in how
they are run (inline in a thread for V1, awaited / in the background for V2).

Nothing here is async: these are ordinary blocking functions. V2 calls them through
run_in_threadpool or a background task; V1 calls them directly.
"""
import hashlib
import time
from dataclasses import dataclass
from datetime import datetime, timezone

from fastapi import HTTPException

import rag_core
import validation as V

NO_TEXT_MESSAGE = "No extractable text found (scanned or image-only PDF, or a blank text file)."


# ---------------- upload ----------------
@dataclass
class Prepared:
    filename: str
    file_type: str
    data: bytes
    text: str | None        # decoded text for .txt files
    file_hash: str
    doc_id: str


def prepare_upload(file):
    """Cheap checks first: type, size, content. Raises HTTPException (400/413/415/422) on a bad file."""
    file_type = V.file_type_from_name(file.filename)
    data = V.read_bounded(file)
    text = None
    if file_type == "pdf":
        V.check_pdf_header(data)
    else:
        text = V.decode_txt(data)
    file_hash = hashlib.sha256(data).hexdigest()
    return Prepared(file.filename, file_type, data, text, file_hash, file_hash[:12])


def check_text_file_not_blank(prepared):
    if prepared.file_type == "txt" and not rag_core.clean_text(prepared.text):
        raise HTTPException(422, NO_TEXT_MESSAGE)


def extract_pieces(prepared, reader=None):
    """Return (pieces, n_pages, pages_failed, pages_empty); pieces = [(page_or_None, cleaned_text)]."""
    pages_failed, pages_empty, n_pages, pieces = [], [], None, []
    if prepared.file_type == "pdf":
        reader = reader or V.open_pdf(prepared.data)
        n_pages = len(reader.pages)
        page_text, pages_failed, pages_empty = V.extract_pdf_pages(reader)
        for page_no, raw in page_text.items():
            pieces.append((page_no, rag_core.clean_text(raw)))
    else:
        pieces.append((None, rag_core.clean_text(prepared.text)))
    if not any(t for _, t in pieces):
        raise HTTPException(422, NO_TEXT_MESSAGE)
    return pieces, n_pages, pages_failed, pages_empty


def build_chunks(prepared, pieces):
    """Chunk each page (chunks never cross a page) and attach metadata. Same as Day 17."""
    uploaded_at = datetime.now(timezone.utc).isoformat()
    ids, docs, metas = [], [], []
    for page_no, page_clean in pieces:
        for chunk in rag_core.chunk_text(page_clean, rag_core.CHUNK_SIZE, rag_core.OVERLAP_RATIO):
            meta = {"doc_id": prepared.doc_id, "filename": prepared.filename, "file_type": prepared.file_type,
                    "chunk_index": len(ids), "file_hash": prepared.file_hash, "uploaded_at": uploaded_at}
            if page_no is not None:
                meta["page"] = page_no
            ids.append(f"{prepared.doc_id}-{len(ids)}")
            docs.append(chunk)
            metas.append(meta)
    for m in metas:
        m["chunk_total"] = len(ids)
    return ids, docs, metas


def run_indexing(col, prepared, reader=None):
    """Extract -> chunk -> embed -> store. The slow part of an upload. Returns a summary dict."""
    pieces, n_pages, failed, empty = extract_pieces(prepared, reader)
    ids, docs, metas = build_chunks(prepared, pieces)
    try:
        rag_core.add_chunks(col, ids, docs, metas)          # rolls back its own chunks on failure
    except Exception:
        raise HTTPException(500, "Indexing failed. Nothing from this upload was kept.")
    return {"chunks": len(ids), "pages": n_pages, "pages_failed": failed, "pages_without_text": empty}


def duplicate_response(prepared):
    return {"message": "Duplicate file, already indexed.", "doc_id": prepared.doc_id,
            "filename": prepared.filename, "duplicate": True}


def upload_response(prepared, summary):
    out = {"message": "Uploaded and indexed.", "doc_id": prepared.doc_id, "filename": prepared.filename,
           "file_type": prepared.file_type, "chunks": summary["chunks"], "duplicate": False}
    if prepared.file_type == "pdf":
        out.update({"pages": summary["pages"], "pages_failed": summary["pages_failed"],
                    "pages_without_text": summary["pages_without_text"]})
        if summary["pages_failed"] or summary["pages_without_text"]:
            out["message"] = "Indexed with warnings: some pages could not be read or had no text."
    return out


def prepare_document_slot(col, prepared):
    """Before indexing: 'complete' -> already stored; 'partial' -> clear leftovers of a cut-off upload."""
    status = rag_core.doc_status(col, prepared.doc_id)
    if status == "partial":
        col.delete(where={"doc_id": prepared.doc_id})
    return status


# ---------------- questions ----------------
def retrieve_sources(col, question, top_k, doc_id, active_doc_ids):
    """Embed the question and search. Documents still being indexed are hidden.
    Blocking (embedding + database): V1 calls it directly, V2 through run_in_threadpool."""
    if doc_id and doc_id in active_doc_ids:
        raise HTTPException(409, "That document is still being indexed. Check its job status and try again.")
    if col.count() == 0:
        raise HTTPException(404, "No documents uploaded yet. Upload a PDF or TXT file first.")
    docs, metas, dists = rag_core.retrieve(col, question, top_k, doc_id, exclude=active_doc_ids)
    if not docs:
        if doc_id:
            raise HTTPException(404, "No indexed document found for that doc_id.")
        raise HTTPException(404, "No finished documents available yet. Wait for indexing to complete.")
    sources = []
    for text, m, dist in zip(docs, metas, dists):
        s = {"filename": m["filename"], "file_type": m["file_type"], "chunk_index": m["chunk_index"],
             "distance": round(dist, 3), "text": text}
        if "page" in m:
            s["page"] = m["page"]
        sources.append(s)
    return docs, dists, sources


def ask_reply(question, answer, abstained, threshold, sources, started):
    return {"question": question, "answer": answer, "abstained": abstained, "threshold": threshold,
            "sources": sources, "latency_s": round(time.perf_counter() - started, 2)}


def abstain_reply(question, dists, sources, threshold, started):
    """If a relevance threshold is set and the closest chunk is farther than it, skip the LLM."""
    if threshold is not None and dists[0] > threshold:
        return ask_reply(question, "I don't know. The document does not seem to contain relevant "
                         "information for this question.", True, threshold, sources, started)
    return None
