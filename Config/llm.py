import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY ausente no .env")

# Modelo de chat (corrigido: parâmetro 'model' ao invés de 'name')
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0.2,
)

# Embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-small",
    dimensions=1536
)
