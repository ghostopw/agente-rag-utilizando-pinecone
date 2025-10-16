import uuid
import time
from typing import Iterable, List, Dict, Any, Optional

from Config.llm import embedding_model
from Config.pinecone_cfg import get_index, PINECONE_NAMESPACE

# Chunking
from langchain.text_splitter import RecursiveCharacterTextSplitter

def _to_chunks(text: str, chunk_size: int = 800, chunk_overlap: int = 120) -> List[str]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_text(text)

def ingest_text(
    text: str,
    source: str = "manual",
    metadata: Optional[Dict[str, Any]] = None,
    namespace: Optional[str] = None,
) -> int:
    """Faz embed e upsert de um texto (com chunking) no Pinecone.
    Retorna a quantidade de chunks inseridos.
    """
    ns = namespace or PINECONE_NAMESPACE
    index = get_index()
    chunks = _to_chunks(text)
    vectors = []
    for ch in chunks:
        emb = embedding_model.embed_query(ch)
        meta = {"text": ch, "source": source, "ts": int(time.time())}
        if metadata:
            meta.update(metadata)
        vectors.append((str(uuid.uuid4()), emb, meta))
    if vectors:
        index.upsert(vectors=vectors, namespace=ns)
    return len(vectors)
