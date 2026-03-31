from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.database import get_db
from src.models import RAGLog
from src.schemas import AskRequest, AskResponse
from src.search import RAGSearch


router = APIRouter(prefix="/api", tags=["rag"])


@lru_cache
def get_rag_search() -> RAGSearch:
    return RAGSearch()


@router.post("/ask", response_model=AskResponse)
def ask_question(payload: AskRequest, db: Session = Depends(get_db)) -> AskResponse:
    try:
        rag_search = get_rag_search()
        answer = rag_search.search_and_summarize(payload.question, top_k=payload.top_k)

        rag_log = RAGLog(
            question=payload.question,
            answer=answer,
            top_k=payload.top_k,
        )
        db.add(rag_log)
        db.commit()
        db.refresh(rag_log)
        return AskResponse.model_validate(rag_log)
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to save RAG log.") from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
