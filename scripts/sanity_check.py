import os
from dotenv import load_dotenv
load_dotenv()
required=["OPENAI_API_KEY","PINECONE_API_KEY","PINECONE_INDEX_NAME","PINECONE_NAMESPACE","TAVILY_API_KEY"]
print({k: bool(os.getenv(k)) for k in required})
try:
    from langgraph.graph import StateGraph, END
    print("LangGraph OK")
except Exception as e:
    print("LangGraph ERROR:", e)
try:
    import langchain_openai, langchain_community
    from langchain_core.messages import HumanMessage
    print("LangChain OK")
except Exception as e:
    print("LangChain ERROR:", e)
try:
    import pinecone; print("Pinecone OK")
except Exception as e:
    print("Pinecone ERROR:", e)
try:
    import tavily; print("Tavily OK")
except Exception as e:
    print("Tavily ERROR:", e)