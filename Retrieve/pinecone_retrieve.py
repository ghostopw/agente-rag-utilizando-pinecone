from typing import Dict, Any, List, Optional
from Config.llm import embedding_model
from Config.pinecone_cfg import get_index, PINECONE_NAMESPACE

def search_and_fetch(
    query_text: str,
    top_k: int = 5,
    namespace: Optional[str] = None
) -> Dict[str, Any]:
    index = get_index()
    ns = namespace or PINECONE_NAMESPACE
    q_emb = embedding_model.embed_query(query_text)
    res = index.query(
        vector=q_emb,
        top_k=top_k,
        include_metadata=True,
        namespace=ns
    )
    # Normaliza saída
    matches = []
    for m in res.get("matches", []):
        matches.append({
            "id": m.get("id"),
            "score": m.get("score"),
            "text": (m.get("metadata") or {}).get("text"),
            "source": (m.get("metadata") or {}).get("source"),
            "ts": (m.get("metadata") or {}).get("ts"),
        })
    return {"matches": matches}
