from typing import Dict, Any
from Ingest.pinecone_ingest import ingest_text
from Retrieve.pinecone_retrieve import search_and_fetch

def add_memory(text: str, source: str = "supervisor") -> int:
    return ingest_text(text=text, source=source)

def search_memory(query: str, top_k: int = 5) -> Dict[str, Any]:
    return search_and_fetch(query_text=query, top_k=top_k)
