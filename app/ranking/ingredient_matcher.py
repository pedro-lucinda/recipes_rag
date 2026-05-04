from typing import Dict, List


def _ingredient_token_matches(user_token: str, recipe_line: str) -> bool:
    u = user_token.strip().lower()
    r = recipe_line.strip().lower()
    if not u or not r:
        return False
    return u in r or r in u


def ingredient_matcher(user_input: Dict, candidate: Dict) -> float:
    """
    Match the user input ingredients to the candidate ingredients.
    Example:
        user_input = {"ingredients": ["chicken", "rice"]}
        candidate = {"ingredients": ["chicken", "rice"]}
        ingredient_matcher(user_input, candidate) -> 1.0
    """
    if not user_input or not candidate:
        return 0.0

    user_ingredients = [str(i).strip().lower() for i in user_input.get("ingredients", [])]
    recipe_ingredients = [str(i).strip().lower() for i in candidate.get("ingredients", [])]

    return compute_match_score(user_ingredients, recipe_ingredients)


def compute_match_score(
    user_ingredients: List[str],
    recipe_ingredients: List[str],
) -> float:
    """
    Compute the match score between the user ingredients and the recipe ingredients.
    Example:
        user_ingredients = ["chicken", "rice"]
        recipe_ingredients = ["chicken", "rice"]
        compute_match_score(user_ingredients, recipe_ingredients) -> 1.0
    """

    if not user_ingredients:
        return 0.0

    user_tokens = [str(i).strip().lower() for i in user_ingredients if str(i).strip()]
    recipe_lines = [str(i).strip().lower() for i in recipe_ingredients if str(i).strip()]
    if not recipe_lines:
        return 0.0

    matched = 0

    for user_ing in user_tokens:
        for recipe_ing in recipe_lines:
            if _ingredient_token_matches(user_ing, recipe_ing):
                matched += 1
                break

    return matched / len(user_tokens)
