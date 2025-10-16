from typing import List, Dict, Any
from Config.llm import llm
from Agents.Researcher.prompt import research_prompt
from Agents.Researcher.tools import search_web

def run_research(question: str, max_results: int = 8) -> List[Dict[str, Any]]:
    return search_web(question, max_results=max_results)

def summarize_results(question: str, results: List[Dict[str, Any]]) -> str:
    lines = []
    for i, r in enumerate(results, 1):
        title = (r.get("title") or "(sem titulo)").replace("\n", " ").strip()
        url = (r.get("url") or "").strip()
        content = (r.get("content") or "")[:800].replace("\r", " ").strip()
        lines.append(f"[{i}] {title} - {url}\n{content}\n")
    context = "\n".join(lines)

    prompt = (
        f"{research_prompt}\n\n"
        f"User Question: {question}\n\n"
        f"Search Results:\n{context}\n\n"
        "Write a concise, well-cited answer. Use [n] markers to refer to the sources above. "
        "Keep reasoning internal and reveal only the final answer."
    )
    resp = llm.invoke(prompt)
    return resp.content

