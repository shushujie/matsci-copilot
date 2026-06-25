from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

from app.rag.chain import generate_answer
from app.rag.session_store import append_turn, get_history

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    sources: list = []
    tools_called: list = []
    candidates: list = []
    limitations: list = []


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    session_id = request.session_id or "default"
    history = get_history(session_id)

    try:
        result = generate_answer(request.message, history)
    except Exception as exc:
        return ChatResponse(
            answer=(
                "Sorry, I couldn't generate a grounded answer right now. "
                f"({exc})"
            ),
            limitations=[
                "RAG pipeline failed — check that ANTHROPIC_API_KEY and OPENAI_API_KEY are set "
                "and that the corpus has been ingested (python -m app.rag.ingest)."
            ],
        )

    append_turn(session_id, "user", request.message)
    append_turn(session_id, "assistant", result["answer"])

    return ChatResponse(
        answer=result["answer"],
        sources=result["sources"],
        tools_called=["rag_retriever"],
        limitations=[
            "Answer is grounded only in a small curated corpus (~14 documents); "
            "no live Materials Project data or ML predictions are used yet."
        ],
    )
