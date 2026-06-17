"""RCA Service — Historical root cause analysis operations."""


class RCAService:
    def search_historical(self, query: str, application_id: str = None, top_k: int = 5) -> list:
        from rag.faiss.search_index import SearchIndex
        search = SearchIndex()
        return search.search(query, top_k)
