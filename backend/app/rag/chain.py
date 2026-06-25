from typing import Optional

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from app.rag.retriever import retrieve

MODEL_NAME = "claude-haiku-4-5-20251001"

SYSTEM_PROMPT = """You are a materials science AI assistant.
Ground answers in retrieved context or tool results only.
Label predicted values as predictions. Label database values as database values.
Never claim a material is experimentally validated unless the source says so.
Always include limitations."""


def _format_context(docs) -> str:
    blocks = []
    for i, doc in enumerate(docs, start=1):
        blocks.append(f"[{i}] {doc.metadata.get('title', 'Untitled')}\n{doc.page_content}")
    return "\n\n".join(blocks)


def _docs_to_sources(docs) -> list[dict]:
    return [
        {
            "title": doc.metadata.get("title"),
            "url": doc.metadata.get("url"),
            "chunk_id": doc.metadata.get("chunk_id"),
            "section": doc.metadata.get("section"),
        }
        for doc in docs
    ]


def _history_to_messages(history: list[dict]):
    messages = []
    for turn in history:
        if turn["role"] == "user":
            messages.append(HumanMessage(content=turn["content"]))
        elif turn["role"] == "assistant":
            messages.append(AIMessage(content=turn["content"]))
    return messages


def generate_answer(message: str, history: Optional[list] = None) -> dict:
    history = history or []
    docs = retrieve(message)

    context_block = _format_context(docs) if docs else "No relevant context was retrieved."
    human_content = (
        f"Retrieved context:\n{context_block}\n\n"
        f"Question: {message}\n\n"
        "Cite retrieved context using its bracketed number (e.g. [1]) when used. "
        "If the retrieved context does not contain enough information to answer, say so explicitly."
    )

    model = ChatAnthropic(model=MODEL_NAME, temperature=0)
    messages = (
        [SystemMessage(content=SYSTEM_PROMPT)]
        + _history_to_messages(history)
        + [HumanMessage(content=human_content)]
    )
    response = model.invoke(messages)

    return {
        "answer": response.content,
        "sources": _docs_to_sources(docs),
    }
