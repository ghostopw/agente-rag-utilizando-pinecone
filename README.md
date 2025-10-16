# Agentic RAG using Pinecone — PRO (V2)
- Import atualizado para `langchain_core.messages.HumanMessage`.
- Checkpointer robusto (MemorySaver ou fallback SqliteSaver).
- Scripts auxiliares em `scripts/`.

## Quickstart
pip install -r requirements.txt

python scripts/create_index.py
python scripts/ingest_test.py
python main.py "Qual é o melhor framework para agentes em IA?"
