from backend.app.db.vector_db import VectorDB
from backend.app.services.embeddings import embed_text
import os


class Retriever:
    def __init__(
        self,
        index_path: str,
        embedding_dim: int = 384
    ):
        self.index_path = index_path
        self.embedding_dim = embedding_dim

        # Initialize Vector DB
        self.vector_db = VectorDB(
            dim=self.embedding_dim,
            index_path=self.index_path
        )

        # Load existing FAISS index
        self.vector_db.load()

    def retrieve(self, query: str, top_k: int = 5):
        """
        Perform semantic retrieval for a user query
        """
        query_embedding = embed_text([query])
        results = self.vector_db.search(query_embedding, top_k=top_k)
        return results