
import os, time
from dotenv import load_dotenv
import pinecone  

load_dotenv()
pc = pinecone.Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index_name = os.getenv("PINECONE_INDEX_NAME", "agentic_rag_demo")
spec = pinecone.ServerlessSpec(cloud="aws", region="us-east-1")  

existing = [i["name"] for i in pc.list_indexes()]
if index_name not in existing:
    pc.create_index(name=index_name, dimension=1536, metric="cosine", spec=spec)
    print("Criando índice…")
    while True:
        d = pc.describe_index(index_name)
        if d.get("status", {}).get("ready"):
            break
        time.sleep(2)

print("Index pronto:", index_name)
