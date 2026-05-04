from typing import Dict, List

from app.retrieval.pipeline import RetrievalPipeline
from app.ranking.reranker import Reranker


class RecipeService:
    def __init__(
        self,
        retrieval_pipeline: RetrievalPipeline,
        reranker: Reranker,
    ):
        self.retrieval = retrieval_pipeline
        self.reranker = reranker

    def collection_count(self) -> int:
        return self.retrieval.collection_count()

    def get_recipes(
        self,
        user_input: Dict,
        n_candidates: int = 50,
    ) -> List[Dict]:
        """
        End-to-end recipe retrieval.

        Flow:
        user_input → retrieval → rerank → top recipes
        """

        # retrieve candidates
        candidates = self.retrieval.retrieve(
            user_input=user_input,
            n_candidates=n_candidates,
        )
        print(candidates)

        if not candidates:
            return []

        # rerank
        top_recipes = self.reranker.rerank(
            candidates=candidates,
            user_input=user_input,
        )

        return top_recipes