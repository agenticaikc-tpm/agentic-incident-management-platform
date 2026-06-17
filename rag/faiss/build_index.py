"""Build index — indexes knowledge base documents into the vector store."""
import os
import json
from rag.embeddings.embedder import Embedder
from rag.faiss.vector_store import VectorStore


def build_knowledge_index(knowledge_base_path: str = "rag/knowledge_base") -> VectorStore:
    """Build a vector index from all knowledge base documents."""
    embedder = Embedder()
    store = VectorStore()

    categories = ["incidents", "rca_documents", "runbooks", "resolutions"]

    for category in categories:
        cat_path = os.path.join(knowledge_base_path, category)
        if not os.path.exists(cat_path):
            continue

        for filename in os.listdir(cat_path):
            filepath = os.path.join(cat_path, filename)
            if not os.path.isfile(filepath):
                continue

            try:
                with open(filepath, "r") as f:
                    if filename.endswith(".json"):
                        data = json.load(f)
                        text = json.dumps(data)
                        title = data.get("title", filename)
                    else:
                        text = f.read()
                        title = filename

                vector = embedder.embed_text(text)
                store.add(vector, {
                    "filename": filename,
                    "category": category,
                    "title": title,
                    "path": filepath,
                    "text_preview": text[:200],
                })
            except Exception as e:
                print(f"Error indexing {filepath}: {e}")

    return store


if __name__ == "__main__":
    store = build_knowledge_index()
    print(f"Indexed {store.size} documents")
    store.save("rag/faiss/index.json")
