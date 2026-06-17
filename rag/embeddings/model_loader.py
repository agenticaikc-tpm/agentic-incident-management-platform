"""Model loader — manages embedding model lifecycle (mock)."""


class ModelLoader:
    """Mock model loader — returns the simulated embedder."""

    _instance = None

    def __init__(self, model_name: str = "mock-embedder-v1"):
        self.model_name = model_name
        self.loaded = False

    def load(self):
        """Simulate model loading."""
        self.loaded = True
        return self

    def get_embedder(self):
        from rag.embeddings.embedder import Embedder
        if not self.loaded:
            self.load()
        return Embedder()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
            cls._instance.load()
        return cls._instance
