from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=1000, description="User query for RAG search")
    top_k: int = Field(default=3, ge=1, le=10, description="Number of relevant chunks to retrieve")


class AskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    question: str
    answer: str
    top_k: int
    created_at: datetime
