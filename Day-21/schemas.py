"""
schemas.py  -  request and response shapes (Pydantic). They validate the data and
also produce the API documentation shown at /docs.

Optional fields that are left out of a reply (for example `page` on a .txt source) stay out:
routes use response_model_exclude_unset=True, as the Day 17 API behaved.
"""
from typing import List, Optional

from pydantic import BaseModel, Field

TOP_K_DEFAULT = 3


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=1000, description="The question to answer.")
    doc_id: Optional[str] = Field(None, description="Ask one document only.")
    top_k: int = Field(TOP_K_DEFAULT, ge=1, le=10, description="How many chunks to retrieve.")


class Source(BaseModel):
    filename: str
    file_type: str
    chunk_index: int
    distance: float = Field(..., description="Cosine distance: lower means closer to the question.")
    text: str
    page: Optional[int] = Field(None, description="PDF page number (not present for .txt files).")


class AskResponse(BaseModel):
    question: str
    answer: str
    abstained: bool
    threshold: Optional[float] = None
    sources: List[Source]
    latency_s: float


class UploadResponse(BaseModel):
    message: str
    doc_id: str
    filename: str
    file_type: Optional[str] = None
    chunks: Optional[int] = None
    duplicate: bool
    pages: Optional[int] = None
    pages_failed: Optional[List[int]] = None
    pages_without_text: Optional[List[int]] = None


class JobAccepted(BaseModel):
    message: str
    job_id: str
    doc_id: str
    filename: str
    status: str
    status_url: str
    duplicate: bool = Field(False, description="True when the same file is already being indexed: this is that job.")


class JobStatus(BaseModel):
    job_id: str
    doc_id: str
    filename: str
    status: str = Field(..., description="processing | completed | failed")
    api_version: str
    created_at: str
    finished_at: Optional[str] = None
    duration_s: Optional[float] = None
    chunks: Optional[int] = None
    pages: Optional[int] = None
    pages_failed: Optional[List[int]] = None
    pages_without_text: Optional[List[int]] = None
    error: Optional[str] = None


class HealthResponse(BaseModel):
    status: str
    indexed_chunks: int


class DocumentInfo(BaseModel):
    doc_id: str
    filename: str
    file_type: str
    uploaded_at: str
    chunks: int


class DocumentsResponse(BaseModel):
    count: int
    documents: List[DocumentInfo]


class DeleteResponse(BaseModel):
    message: str
    doc_id: str


class ErrorResponse(BaseModel):
    """Every error uses this shape, in V1 and V2."""
    detail: str
    request_id: Optional[str] = None
    errors: Optional[List[dict]] = Field(None, description="Only on 422: one entry per invalid field.")
