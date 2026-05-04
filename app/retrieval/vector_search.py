from typing import List, Dict, Any

from app.indexing.embedder import Embedder
from app.indexing.chroma_store import ChromaStore

class VectorSearch:
    def __init__(self, embedder: Embedder, store: ChromaStore):
        self.embedder = embedder
        self.store = store

    def collection_count(self) -> int:
        return self.store.count()

    def search(self, query_text: str, n_results: int = 50) -> List[Dict[str, Any]]:
        """
        Search the Chroma store for the most similar documents to the query text.
        Example:
            vector_search = VectorSearch(embedder=Embedder(), store=ChromaStore())
            vector_search.search(query_text="fried rice", n_results=10) -> [{"id": "1", "document": "Recipe: Fried Rice\nDescription: A delicious fried rice with chicken\nTags: Chicken, Rice", "metadata": {"ingredients": ["chicken", "rice"], "tags": ["chicken", "rice"], "name": "fried rice"}, "distance": 0.1}]
        """
        # embed the query text
        query_embedding = self.embedder.embed([query_text])[0]

        # query the Chroma store
        results = self.store.query(
            query_embedding=query_embedding,
            n_results=n_results
        )

        # unpack the results
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]
        ids = results.get("ids", [[]])[0]

        # normalize the results into candidates
        candidates = []
        for i in range(len(documents)):
            candidates.append({
                "id": ids[i] if i < len(ids) else None,
                "document": documents[i],
                "metadata": metadatas[i] if i < len(metadatas) else {}, 
                "distance": distances[i] if i < len(distances) else None,
            })

        return candidates