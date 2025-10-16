from typing import List, Dict, Any
from Config.llm import llm
from Agents.Memory.prompt import memory_prompt
from Agents.Memory.tools import search_memory

def run_memory(question: str, top_k: int = 5) -> List[Dict[str, Any]]:
    res = search_memory(question, top_k=top_k)
    return res.get("matches", [])

def summarize_memory_answer(question: str, matches: List[Dict[str, Any]]) -> str:
    if not matches:
        return "Não encontrei informação suficiente na memória. Posso pesquisar na web para complementar."
    context = ""
    for i, m in enumerate(matches, 1):
        src = m.get("source", "mem")
        context += f"[{i}] {src} (score={m.get('score', 0):.3f})\n{m.get('text','')[:800]}\n\n"
    prompt = f"""{memory_prompt}

Pergunta do usuário: {question}

Trechos recuperados da memória:
{context}

Escreva uma resposta objetiva, apenas com base nesses trechos. Se não for suficiente, diga que é incompleto.
"""
    resp = llm.invoke(prompt)
    return resp.content
