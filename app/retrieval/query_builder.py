"""
Build a query from user input.
Example:
    user_input = {"ingredients": ["chicken", "rice"], "preferences": ["quick", "healthy"], "query": "fried rice"}
    build_query(user_input) -> "chicken rice quick healthy fried rice recipe"
"""
def build_query(user_input: dict) -> str:
    ingredients = user_input.get("ingredients", [])
    preferences = user_input.get("preferences", [])
    query = user_input.get("query", "")

    words = []

    if isinstance(ingredients, list):
        words.extend(ingredients)

    if isinstance(preferences, list):
        words.extend(preferences)

    if query:
        words.append(query)

    # remove duplicates while preserving order
    words = list(dict.fromkeys([w.strip().lower() for w in words if w]))

    words.append("recipe")

    return " ".join(words)