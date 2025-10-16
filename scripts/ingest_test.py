from Ingest.pinecone_ingest import ingest_text
n = ingest_text("LangGraph é ótimo para workflows de agentes. CrewAI e LangChain Agents também são populares.", source="nota_teste")
print("Chunks inseridos:", n)