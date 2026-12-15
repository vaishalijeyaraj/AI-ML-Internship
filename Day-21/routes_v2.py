"""
routes_v2.py  -  /v2: the ASYNCHRONOUS version. Same RAG logic (pipeline.py / rag_core.py), different execution.

/v2/ask
  * async def: while Groq answers, the event loop serves other requests (AsyncGroq + await).
  * the short blocking work (embedding + Chroma search, about 16 ms) goes to a worker thread with
    run_in_threadpool, so it can never freeze the event loop.
/v2/upload
  * does the quick checks, replies "202 accepted" with a job ID, and indexes AFTER the reply (background task).
  * GET /v2/jobs/{job_id} shows processing / completed / failed.
Intentional contract change vs V1: V2 upload replies BEFORE the document is searchable.
"""
import logging

from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
import time

import pipeline
import rag_core
import validation as V
from dependencies import AskLimiter, get_col, get_jobs, get_limiter, get_llm, get_settings
from jobs import JobRegistry
from schemas import (AskRequest, AskResponse, ErrorResponse, JobAccepted, JobStatus, UploadResponse)

logger = logging.getLogger("rag.jobs")
router = APIRouter(prefix="/v2", tags=["V2 - asynchronous"])

ERRORS = {code: {"model": ErrorResponse} for code in (400, 404, 409, 413, 415, 422, 429, 500, 502, 503)}


@router.post("/ask", response_model=AskResponse, response_model_exclude_unset=True, responses=ERRORS,
             summary="Ask a question (asynchronous)")
async def ask_v2(req: AskRequest, col=Depends(get_col), jobs: JobRegistry = Depends(get_jobs),
                 llm=Depends(get_llm), limiter: AskLimiter = Depends(get_limiter), settings=Depends(get_settings)):
    """Same answer and format as /v1/ask; the server can handle many more waiting requests at once."""
    question = req.question.strip()
    if not question:
        raise HTTPException(422, "Question cannot be blank.")
    started = time.perf_counter()
    async with limiter.async_slot():
        docs, dists, sources = await run_in_threadpool(
            pipeline.retrieve_sources, col, question, req.top_k, req.doc_id, jobs.active_doc_ids())
        early = pipeline.abstain_reply(question, dists, sources, settings.relevance_threshold, started)
        if early:
            return early
        try:
            answer = await llm.ask_async(question, docs)
        except rag_core.LLMError as e:
            raise HTTPException(e.status, e.message)
    return pipeline.ask_reply(question, answer, False, settings.relevance_threshold, sources, started)


def index_job(col, jobs, job_id, prepared, reader):
    """The background job. A plain `def`, so Starlette runs it in a worker thread, not on the event loop."""
    try:
        summary = pipeline.run_indexing(col, prepared, reader)
        jobs.finish(job_id, **summary)
    except HTTPException as e:
        jobs.fail(job_id, e.detail)
    except Exception:
        logger.exception("Indexing job %s failed", job_id)
        jobs.fail(job_id, "Indexing failed unexpectedly. Nothing from this upload was kept.")


@router.post("/upload", response_model=None,
             responses={200: {"model": UploadResponse, "description": "Already indexed (duplicate file)."},
                        202: {"model": JobAccepted, "description": "Accepted: indexing continues in the background."},
                        **ERRORS},
             summary="Upload a PDF or TXT file; indexing continues in the background")
async def upload_v2(background_tasks: BackgroundTasks, file: UploadFile = File(...),
                    col=Depends(get_col), jobs: JobRegistry = Depends(get_jobs)):
    """Quick checks happen now (type, size, content, password, corruption, page count, blank text file).
    Text extraction, chunking, embedding and storing happen after the reply. Poll the job to see the result.
    A scanned PDF with no text is only discovered during extraction, so it shows up as a failed job."""
    prepared = await run_in_threadpool(pipeline.prepare_upload, file)
    pipeline.check_text_file_not_blank(prepared)

    job, created = jobs.claim(prepared.doc_id, prepared.filename, "v2")
    if not created and job["api_version"] == "delete":
        raise HTTPException(409, "That document is being deleted right now. Try again in a moment.")
    if not created:                                   # same file already being indexed: hand back that job
        return JSONResponse(status_code=202, content=_accepted(job, duplicate=True,
                            message="This file is already being indexed."))
    try:
        if await run_in_threadpool(pipeline.prepare_document_slot, col, prepared) == "complete":
            jobs.finish(job["job_id"])
            return JSONResponse(status_code=200, content=pipeline.duplicate_response(prepared))
        reader = None
        if prepared.file_type == "pdf":               # password / corruption / page-count errors are reported now
            reader = await run_in_threadpool(V.open_pdf, prepared.data)
    except Exception as e:
        jobs.fail(job["job_id"], getattr(e, "detail", e))
        raise

    background_tasks.add_task(index_job, col, jobs, job["job_id"], prepared, reader)
    return JSONResponse(status_code=202, background=background_tasks,
                        content=_accepted(job, duplicate=False, message="Accepted. Indexing continues in the background."))


def _accepted(job, duplicate, message):
    return {"message": message, "job_id": job["job_id"], "doc_id": job["doc_id"], "filename": job["filename"],
            "status": job["status"], "status_url": f"/v2/jobs/{job['job_id']}", "duplicate": duplicate}


@router.get("/jobs/{job_id}", response_model=JobStatus, responses=ERRORS, summary="Check an upload job")
async def job_status(job_id: str, jobs: JobRegistry = Depends(get_jobs)):
    """processing -> completed or failed. Job records are kept in memory and are lost when the server restarts."""
    record = jobs.get(job_id)
    if record is None:
        raise HTTPException(404, "Unknown job ID. (Job records are lost when the server restarts.)")
    return record
