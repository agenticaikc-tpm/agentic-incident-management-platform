"""
Vector Store — Simple in-memory vector store (replaces FAISS for mock).
"""
import json
import os
import math
from typing import Optional


class VectorStore:
    """Simple in-memory vector store with cosine similarity search."""

    def __init__(self):
        self.vectors: list[list[float]] = []
        self.metadata: list[dict] = []

    def add(self, vector: list[float], meta: dict):
        """Add a vector with metadata."""
        self.vectors.append(vector)
        self.metadata.append(meta)

    def add_batch(self, vectors: list[list[float]], metas: list[dict]):
        """Add multiple vectors with metadata."""
        self.vectors.extend(vectors)
        self.metadata.extend(metas)

    def search(self, query_vector: list[float], top_k: int = 5) -> list[dict]:
        """Search for the most similar vectors."""
        if not self.vectors:
            return []

        scores = []
        for i, vec in enumerate(self.vectors):
            score = self._cosine_similarity(query_vector, vec)
            scores.append((score, i))

        scores.sort(reverse=True)
        results = []
        for score, idx in scores[:top_k]:
            results.append({
                "score": round(score, 4),
                "metadata": self.metadata[idx],
                "index": idx,
            })

        return results

    def _cosine_similarity(self, a: list[float], b: list[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        mag_a = math.sqrt(sum(x * x for x in a)) or 1.0
        mag_b = math.sqrt(sum(x * x for x in b)) or 1.0
        return dot / (mag_a * mag_b)

    def save(self, path: str):
        """Save the vector store to disk."""
        os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
        data = {"vectors": self.vectors, "metadata": self.metadata}
        with open(path, "w") as f:
            json.dump(data, f)

    def load(self, path: str):
        """Load the vector store from disk."""
        if os.path.exists(path):
            with open(path, "r") as f:
                data = json.load(f)
            self.vectors = data.get("vectors", [])
            self.metadata = data.get("metadata", [])

    @property
    def size(self) -> int:
        return len(self.vectors)
