from backend.app.services.ingestion import load_pdf, recursive_chunk_text
from backend.app.services.embeddings import embed_text
from backend.app.db.vector_db import VectorDB

VECTOR_PATH = "data/vector_store/index.faiss"
PDF_PATH = "data/uploads/sample.pdf"

# 1. Load & chunk document
text = load_pdf(PDF_PATH)
chunks = recursive_chunk_text(text)

print(f"Total chunks created: {len(chunks)}")

# 2. Generate embeddings
embeddings = embed_text(chunks)

# 3. Create FAISS DB
vector_db = VectorDB(
    dim=embeddings.shape[1],
    index_path=VECTOR_PATH
)

vector_db.add(embeddings, chunks)
vector_db.save()

print("FAISS index saved successfully")

# 4. Test retrieval
query = "Who is Virat Kohli?"
query_embedding = embed_text([query])

results = vector_db.search(query_embedding, top_k=3)

print("\nTop retrieved chunks:\n")
for i, r in enumerate(results, 1):
    print(f"{i}. {r[:200]}\n")
