from typing import List, Dict
from app.ranking.ingredient_matcher import compute_match_score

def compute_final_score(candidate: Dict, user_input: Dict) -> float:
    """
    Compute the final score for a candidate. 
    The final score is a weighted sum of the semantic score and the ingredient score.
    The semantic score is the inverse of the distance.
    The ingredient score is the match score between the user ingredients and the recipe ingredients.
    Example:
        candidate = {"id": "1", "metadata": {"ingredients": ["chicken", "rice"]}, "distance": 0.5}
        user_input = {"ingredients": ["chicken", "rice"]}
        compute_final_score(candidate, user_input) -> 0.5
    """
    metadata = candidate.get("metadata", {})
    distance = candidate.get("distance", 1.0)

    user_ingredients = user_input.get("ingredients", [])
    recipe_ingredients = metadata.get("ingredients", [])

    semantic_score = 1 / (1 + distance)

    ingredient_score = compute_match_score(
        user_ingredients,
        recipe_ingredients
    )

    w_semantic = 0.4
    w_ingredient = 0.6

    final_score = (
        w_semantic * semantic_score +
        w_ingredient * ingredient_score
    )

    return final_score

def rank_candidates(candidates: List[Dict], user_input: Dict) -> List[Dict]:
    """
    Rank the candidates based on the final score. 
    The candidates are sorted by the final score in descending order.
    Example:
        candidates = [{"id": "1", "score": 0.5}, {"id": "2", "score": 0.3}]
        user_input = {"ingredients": ["chicken", "rice"]}
        rank_candidates(candidates, user_input) -> [{"id": "1", "score": 0.5}, {"id": "2", "score": 0.3}]
    """
    for candidate in candidates:
        candidate["score"] = compute_final_score(candidate, user_input)

    # sort descending
    ranked = sorted(candidates, key=lambda x: x["score"], reverse=True)

    return ranked