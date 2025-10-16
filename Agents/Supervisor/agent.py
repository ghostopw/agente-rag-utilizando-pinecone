import json
from Config.llm import llm
from Agents.Supervisor.prompt import sup_prompt

def decide_route(question: str) -> str:
    prompt = f"{sup_prompt}\nQuestion: {question}"
    resp = llm.invoke(prompt)
    text = resp.content.strip()
    try:
        data = json.loads(text)
        route = data.get("route", "both")
        if route not in {"memory", "research", "both"}:
            return "both"
        return route
    except Exception:
        # fallback heurístico
        q = question.lower()
        if any(k in q for k in ["atual", "hoje", "agora", "preço", "notícia", "news", "lançamento", "versão"]):
            return "research"
        return "both"
