"""
Embedder — Text embedding using simple TF-IDF (no external models).
Mock implementation that simulates vector embeddings.
"""
import hashlib
import math
from typing import Union


class Embedder:
    """Simulated text embedder — produces deterministic pseudo-vectors from text."""

    def __init__(self, dimension: int = 128):
        self.dimension = dimension

    def embed_text(self, text: str) -> list[float]:
        """Generate a deterministic pseudo-embedding vector for the given text."""
        # Use hash-based approach for deterministic, consistent vectors
        words = text.lower().split()
        vector = [0.0] * self.dimension

        for i, word in enumerate(words):
            h = int(hashlib.md5(word.encode()).hexdigest(), 16)
            for j in range(self.dimension):
                idx = (h + j * 31) % self.dimension
                vector[idx] += math.sin(h * (j + 1)) * 0.1

        # Normalize
        magnitude = math.sqrt(sum(v * v for v in vector)) or 1.0
        return [v / magnitude for v in vector]

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        """Embed multiple texts."""
        return [self.embed_text(t) for t in texts]

    def similarity(self, vec_a: list[float], vec_b: list[float]) -> float:
        """Compute cosine similarity between two vectors."""
        dot = sum(a * b for a, b in zip(vec_a, vec_b))
        mag_a = math.sqrt(sum(a * a for a in vec_a)) or 1.0
        mag_b = math.sqrt(sum(b * b for b in vec_b)) or 1.0
        return dot / (mag_a * mag_b)
