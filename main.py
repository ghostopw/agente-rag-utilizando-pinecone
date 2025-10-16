import sys
from langchain_core.messages import HumanMessage
from Agents.graph import graph

def run(question: str):
    config = {"configurable": {"thread_id": "demo"}}
    state = {
        "question": question,
        "route": None,
        "memory_hits": [],
        "web_hits": [],
        "draft": None,
        "answer": None,
        "messages": [HumanMessage(content=question)]
    }
    result = graph.invoke(state, config)
    print(result.get("answer", ""))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python main.py \"sua pergunta aqui\"")
        sys.exit(1)
    q = " ".join(sys.argv[1:])
    run(q)
