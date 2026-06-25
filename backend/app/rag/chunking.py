import re
from pathlib import Path

import yaml
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

CHUNK_SIZE = 800
CHUNK_OVERLAP = 120

_FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)


def parse_frontmatter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    match = _FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"No YAML frontmatter found in {path}")
    metadata = yaml.safe_load(match.group(1))
    body = match.group(2).strip()
    return metadata, body


def chunk_document(text: str, metadata: dict) -> list[Document]:
    slug = metadata["slug"]
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks = splitter.split_text(text)
    documents = []
    for i, chunk in enumerate(chunks):
        chunk_metadata = {**metadata, "chunk_id": f"{slug}-{i}"}
        documents.append(Document(page_content=chunk, metadata=chunk_metadata))
    return documents
