"""
schemas.py

Pydantic models used by the FastAPI application.
"""

from typing import List, Optional
from pydantic import BaseModel, Field


# ==========================================================
# Request Models
# ==========================================================

class ChatRequest(BaseModel):
    """
    Incoming chat request.
    """

    question: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="User's question about a government scheme."
    )


# ==========================================================
# Response Models
# ==========================================================

class Source(BaseModel):
    """
    Source document information.
    """

    scheme: Optional[str] = None
    file: Optional[str] = None
    page: Optional[int] = None
    source_type: str = "pdf"
    title: Optional[str] = None
    link: Optional[str] = None


class ChatResponse(BaseModel):
    """
    Chat response returned to the frontend.
    """

    question: str
    answer: str
    sources: List[Source]
    mode: str = "pdf"
    external_links: List[Source] = []


# ==========================================================
# Health Check
# ==========================================================

class HealthResponse(BaseModel):
    """
    API health status.
    """

    status: str
    message: str