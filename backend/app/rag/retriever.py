from functools import lru_cache

from langchain_chroma import Chroma
from langchain_core.documents import Document

from app.rag.ingest import CHROMA_DIR, COLLECTION_NAME, get_embeddings


@lru_cache(maxsize=1)
def _get_store() -> Chroma:
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DIR),
    )


def retrieve(query: str, k: int = 4) -> list[Document]:
    return _get_store().similarity_search(query, k=k)


def get_retriever(k: int = 4):
    return _get_store().as_retriever(search_kwargs={"k": k})
