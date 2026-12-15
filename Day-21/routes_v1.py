"""
routes_v1.py  -  /v1: the ORIGINAL synchronous behaviour (your Day 17 endpoints, moved under /v1).

The handlers are plain `def`: FastAPI runs each one in a worker thread (40 by default), and a request
that waits for Groq keeps its thread busy the whole time. This is the baseline V2 is compared with.
"""
import time

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

import pipeline
import rag_core
from dependencies import (AskLimiter, get_col, get_jobs, get_limiter, get_llm, get_settings)
from schemas import AskRequest, AskResponse, ErrorResponse, UploadResponse

router = APIRouter(prefix="/v1", tags=["V1 - synchronous (original)"])

ERRORS = {code: {"model": ErrorResponse} for code in (400, 404, 409, 413, 415, 422, 429, 500, 502, 503)}


@router.post("/upload", response_model=UploadResponse, response_model_exclude_unset=True, responses=ERRORS,
             summary="Upload a PDF or TXT file and index it before replying")
def upload_v1(file: UploadFile = File(...), col=Depends(get_col), jobs=Depends(get_jobs)):
    """Validates, extracts, chunks, embeds and stores the file, then replies. The reply means the document is ready."""
    prepared = pipeline.prepare_upload(file)
    job, created = jobs.claim(prepared.doc_id, prepared.filename, "v1")
    if not created:
        raise HTTPException(409, "This document is already being indexed or deleted right now.")
    try:
        if pipeline.prepare_document_slot(col, prepared) == "complete":
            jobs.finish(job["job_id"])
            return pipeline.duplicate_response(prepared)
        summary = pipeline.run_indexing(col, prepared)
    except Exception as e:
        jobs.fail(job["job_id"], getattr(e, "detail", e))
        raise
    jobs.finish(job["job_id"], **summary)
    return pipeline.upload_response(prepared, summary)


@router.post("/ask", response_model=AskResponse, response_model_exclude_unset=True, responses=ERRORS,
             summary="Ask a question (synchronous)")
def ask_v1(req: AskRequest, col=Depends(get_col), jobs=Depends(get_jobs), llm=Depends(get_llm),
           limiter: AskLimiter = Depends(get_limiter), settings=Depends(get_settings)):
    """Embeds the question, finds the closest chunks, asks the language model, returns answer + sources."""
    question = req.question.strip()
    if not question:
        raise HTTPException(422, "Question cannot be blank.")
    started = time.perf_counter()
    with limiter.sync_slot():
        docs, dists, sources = pipeline.retrieve_sources(col, question, req.top_k, req.doc_id, jobs.active_doc_ids())
        early = pipeline.abstain_reply(question, dists, sources, settings.relevance_threshold, started)
        if early:
            return early
        try:
            answer = llm.ask(question, docs)
        except rag_core.LLMError as e:
            raise HTTPException(e.status, e.message)
    return pipeline.ask_reply(question, answer, False, settings.relevance_threshold, sources, started)
