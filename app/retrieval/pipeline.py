from typing import List, Dict

from app.retrieval.query_builder import build_query
from app.retrieval.vector_search import VectorSearch

class RetrievalPipeline:
    def __init__(self, vector_search: VectorSearch):
        self.vector_search = vector_search

    def collection_count(self) -> int:
        return self.vector_search.collection_count()

    def retrieve(self, user_input: Dict, n_candidates: int = 50) -> List[Dict]:
        """
        Retrieve candidates from the vector search.
        Args:
            user_input: Dict - the user input
            n_candidates: int - the number of candidates to return
        Returns:
            List[Dict] - the candidates sorted by distance (closest to farthest)
        """

        # build query
        query_text = build_query(user_input)
        print("query_text", query_text)

        # vector search
        candidates = self.vector_search.search(
            query_text=query_text,
            n_results=n_candidates
        )

        return candidates