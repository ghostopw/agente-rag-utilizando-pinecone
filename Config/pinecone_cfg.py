import os
from dotenv import load_dotenv
import pinecone  

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
PINECONE_HOST = os.getenv("PINECONE_HOST")  
PINECONE_NAMESPACE = os.getenv("PINECONE_NAMESPACE", "default")

if not PINECONE_API_KEY:
    raise RuntimeError("PINECONE_API_KEY ausente no .env")

pc = pinecone.Pinecone(api_key=PINECONE_API_KEY)

def get_index():
    
    if PINECONE_INDEX_NAME:
        return pc.Index(PINECONE_INDEX_NAME)
    
    if PINECONE_HOST:
        return pc.Index(host=PINECONE_HOST)
    raise RuntimeError("Configure PINECONE_INDEX_NAME ou PINECONE_HOST no .env")
