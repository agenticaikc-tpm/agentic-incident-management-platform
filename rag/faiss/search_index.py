"""Search index — query interface for the vector store."""
from rag.embeddings.embedder import Embedder
from rag.faiss.vector_store import VectorStore


class SearchIndex:
    def __init__(self, index_path: str = "rag/faiss/index.json"):
        self.embedder = Embedder()
        self.store = VectorStore()
        try:
            self.store.load(index_path)
        except Exception:
            pass

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """Search the knowledge base with a natural language query."""
        query_vector = self.embedder.embed_text(query)
        return self.store.search(query_vector, top_k)

    @property
    def index_size(self) -> int:
        return self.store.size
