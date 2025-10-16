from typing import Dict, Any, List
from langgraph.graph import StateGraph, END

try:
    from langgraph.checkpoint.memory import MemorySaver
    Saver = MemorySaver
    saver_kwargs = {}
except Exception:
    try:
        from langgraph.checkpoint.sqlite import SqliteSaver
        Saver = SqliteSaver
        saver_kwargs = {"db_path": "checkpoints.db"}
    except Exception:
        Saver = None
        saver_kwargs = {}

from Agents.state import State
from Agents.Supervisor.agent import decide_route
from Agents.Memory.agent import run_memory, summarize_memory_answer
from Agents.Researcher.agent import run_research, summarize_results
from Agents.Memory.tools import add_memory

def router(state: State) -> State:
    q = state["question"]
    route = decide_route(q)
    state["route"] = route
    return state

def memory_node(state: State) -> State:
    q = state["question"]
    hits = run_memory(q, top_k=5)
    state["memory_hits"] = hits
    return state

def research_node(state: State) -> State:
    q = state["question"]
    hits = run_research(q, max_results=8)
    state["web_hits"] = hits
    return state

def synthesize(state: State) -> State:
    q = state["question"]
    route = state.get("route", "both")
    mem = state.get("memory_hits", [])
    web = state.get("web_hits", [])

    mem_answer = summarize_memory_answer(q, mem) if mem is not None else ""
    web_answer = summarize_results(q, web) if web is not None else ""

    pieces: List[str] = []
    if route in ("both", "memory") and mem:
        pieces.append("**Da memória:**\n" + mem_answer)
    if route in ("both", "research") and web:
        pieces.append("**Da web:**\n" + web_answer)

    final = "\n\n".join(pieces).strip() or "Não foi possível responder com as fontes disponíveis."
    state["answer"] = final

    if web:
        try:
            snippet = web_answer[:800]
            if snippet:
                add_memory(snippet, source="web_synthesis")
        except Exception:
            pass

    return state

def build_graph():
    g = StateGraph(State)
    g.add_node("router", router)
    g.add_node("memory_node", memory_node)
    g.add_node("research_node", research_node)
    g.add_node("synthesize", synthesize)

    g.set_entry_point("router")

    def route_selector(state: State) -> str:
        return state.get("route") or "both"

    g.add_conditional_edges(
        "router",
        route_selector,
        {
            "memory": "memory_node",
            "research": "research_node",
            "both": "memory_node",
        },
    )

    def after_memory(state: State) -> str:
        if (state.get("route") or "both") == "both":
            return "research_node"
        return "synthesize"

    g.add_conditional_edges("memory_node", after_memory, {
        "research_node": "research_node",
        "synthesize": "synthesize",
    })

    g.add_edge("research_node", "synthesize")
    g.add_edge("synthesize", END)

    if Saver is not None:
        try:
            memory = Saver(**saver_kwargs)
            compiled = g.compile(checkpointer=memory)
        except Exception:
            compiled = g.compile()
    else:
        compiled = g.compile()

    return compiled

graph = build_graph()
