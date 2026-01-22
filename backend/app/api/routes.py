import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from backend.app.core.config import settings
from backend.app.services.rag import RAGService
from backend.app.services.ingestion import (
    load_pdf,
    recursive_chunk_text,
)
from backend.app.services.embeddings import embed_text
from backend.app.db.vector_db import VectorDB

router = APIRouter()
rag_service = RAGService()

# Load FAISS DB once
vector_db = VectorDB(
    dim=384,
    index_path=settings.VECTOR_STORE_PATH
)

try:
    vector_db.load()
except Exception:
    pass


# ============================
# Upload Endpoint
# ============================
@router.post("/upload")
def upload_document(file: UploadFile = File(...)):
    file_ext = file.filename.split(".")[-1].lower()

    if file_ext not in ["pdf", "txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    # Load text
    text = load_pdf(file_path) 
    if file_ext == "pdf" :
        pass

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Document contains no readable text"
        )

    chunks = recursive_chunk_text(text)
    embeddings = embed_text(chunks)

    vector_db.add(embeddings, chunks)
    vector_db.save()

    return {
        "filename": file.filename,
        "chunks_added": len(chunks),
        "status": "Document indexed successfully"
    }


# ============================
# Query Endpoint 
# ============================
class QueryRequest(BaseModel):
    question: str
    top_k: int = 5


@router.post("/query")
def query_documents(request: QueryRequest):
    result = rag_service.generate_answer(
        question=request.question,
        top_k=request.top_k
    )

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }
