from typing import List, Dict

from app.ranking.scorer import rank_candidates


class Reranker:
    """
    Reranks retrieved candidates using scoring logic.

    Responsibilities:
    - compute final score per candidate
    - sort candidates
    - return top K results
    """

    def __init__(
        self,
        top_k: int = 5,
        min_score_threshold: float = 0.0,
    ):
        self.top_k = top_k
        self.min_score_threshold = min_score_threshold

    def rerank(self, candidates: List[Dict], user_input: Dict) -> List[Dict]:
        """
        Rerank the candidates based on the final score. 
        The candidates are sorted by the final score in descending order.
        The top K candidates are returned.
        Example:
            candidates = [{"id": "1", "score": 0.5}, {"id": "2", "score": 0.3}]
            user_input = {"ingredients": ["chicken", "rice"]}
            rerank(candidates, user_input) -> [{"id": "1", "score": 0.5}, {"id": "2", "score": 0.3}] -> [{"id": "1", "score": 0.5}, {"id": "2", "score": 0.3}]
        """
        if not candidates:
            return []

        ranked = rank_candidates(candidates, user_input)

        # apply threshold
        if self.min_score_threshold > 0:
            ranked = [
                c for c in ranked
                if c["score"] >= self.min_score_threshold
            ]

        return ranked[:self.top_k]