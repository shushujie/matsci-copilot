from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list = []
    tools_called: list = []
    candidates: list = []
    limitations: list = []


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return ChatResponse(
        answer=(
            f"You asked: \"{request.message}\"\n\n"
            "This is a Phase 0 stub — the web app is running but AI features are not connected yet. "
            "RAG, Materials Project search, and ML prediction are coming in Phases 1–3."
        ),
        limitations=["Phase 0 stub. No AI or data tools are connected."],
    )
