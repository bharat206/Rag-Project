import faiss
import numpy as np
import pickle
import os


class VectorDB:
    def __init__(self, dim: int, index_path: str):
        self.dim = dim
        self.index_path = index_path
        self.index = faiss.IndexFlatL2(dim)
        self.text_chunks = []

    def add(self, embeddings: np.ndarray, chunks: list[str]):
        self.index.add(embeddings)
        self.text_chunks.extend(chunks)

    def search(self, query_embedding: np.ndarray, top_k: int = 5):
        _, indices = self.index.search(query_embedding, top_k)
        return [self.text_chunks[i] for i in indices[0]]

    def save(self):
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)
        with open(self.index_path + ".pkl", "wb") as f:
            pickle.dump(self.text_chunks, f)

    def load(self):
        self.index = faiss.read_index(self.index_path)
        with open(self.index_path + ".pkl", "rb") as f:
            self.text_chunks = pickle.load(f)
