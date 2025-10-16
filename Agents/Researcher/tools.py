
from typing import List, Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

def search_web(query: str, max_results: int = 8) -> List[Dict[str, Any]]:
    """
    Faz busca na web com Tavily e SEMPRE retorna uma lista de dicts:
      [{"title": str, "url": str, "content": str}, ...]
    """
    api_key = os.getenv("TAVILY_API_KEY")
    depth = os.getenv("TAVILY_SEARCH_DEPTH", "advanced")
    n = int(os.getenv("TAVILY_MAX_RESULTS", str(max_results or 8)))

    if not api_key:
        return []

    
    try:
        from tavily import TavilyClient
        client = TavilyClient(api_key=api_key)
        resp = client.search(query=query, search_depth=depth, max_results=n)

        items = resp.get("results", []) if isinstance(resp, dict) else resp
        out: List[Dict[str, Any]] = []
        for r in items:
            if isinstance(r, dict):
                out.append({
                    "title": (r.get("title") or "").strip(),
                    "url": (r.get("url") or "").strip(),
                    "content": (r.get("content") or "").strip(),
                })
            else:
                s = str(r)
                out.append({"title": s[:80], "url": "", "content": s})
        return out

    except Exception:
        
        try:
            from langchain_community.tools.tavily_search import TavilySearchResults
            tool = TavilySearchResults(max_results=n)
            res = tool.invoke({"query": query})
            
            if isinstance(res, str):
                return [{"title": "", "url": "", "content": res}]
            if isinstance(res, list):
                norm = []
                for x in res:
                    if isinstance(x, dict):
                        norm.append({
                            "title": (x.get("title") or "").strip(),
                            "url": (x.get("url") or "").strip(),
                            "content": (x.get("content") or str(x)).strip(),
                        })
                    else:
                        sx = str(x)
                        norm.append({"title": sx[:80], "url": "", "content": sx})
                return norm
            return [{"title": "", "url": "", "content": str(res)}]
        except Exception:
            return []
