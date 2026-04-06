import faiss
import numpy as np

class VectorStore:
    def __init__(self):
        self.index = None
        self.texts = []

    def add(self, embeddings, texts):
        dim = len(embeddings[0])
        self.index = faiss.IndexFlatL2(dim)

        self.index.add(np.array(embeddings))
        self.texts = texts

    def search(self, query_embedding, k=3):
        distances, indices = self.index.search(
            np.array([query_embedding]), k
        )
        return [self.texts[i] for i in indices[0]]