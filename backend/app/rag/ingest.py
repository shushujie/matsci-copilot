from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

from app.rag.chunking import chunk_document, parse_frontmatter

CORPUS_DIR = Path(__file__).parent / "corpus"
CHROMA_DIR = Path(__file__).resolve().parents[2] / "chroma_db"
COLLECTION_NAME = "matsci_corpus"
EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSIONS = 512


def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=EMBEDDING_MODEL, dimensions=EMBEDDING_DIMENSIONS)


def ingest() -> None:
    load_dotenv()

    documents = []
    for path in sorted(CORPUS_DIR.glob("*.md")):
        metadata, body = parse_frontmatter(path)
        metadata["slug"] = path.stem
        documents.extend(chunk_document(body, metadata))

    if not documents:
        print(f"No documents found in {CORPUS_DIR}")
        return

    ids = [doc.metadata["chunk_id"] for doc in documents]

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DIR),
    )
    existing = store.get(ids=ids)
    if existing["ids"]:
        store.delete(ids=existing["ids"])
    store.add_documents(documents=documents, ids=ids)

    doc_count = len({doc.metadata["slug"] for doc in documents})
    print(f"Ingested {doc_count} documents into {len(documents)} chunks at {CHROMA_DIR}")


if __name__ == "__main__":
    ingest()
