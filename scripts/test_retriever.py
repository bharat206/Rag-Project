from backend.app.services.retrieval import Retriever

INDEX_PATH = "data/vector_store/index.faiss"

retriever = Retriever(index_path=INDEX_PATH)

query = "What is RAG"

results = retriever.retrieve(query, top_k=3)

print("\nRetrieved Chunks:\n")
for i, chunk in enumerate(results, 1):
    print(f"{i}. {chunk[:200]}\n")
