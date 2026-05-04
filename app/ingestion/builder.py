from app.ingestion.normalizer import normalize_steps, normalize_ingredients, normalize_tags, normalize_servings
import pandas as pd

"""
Build a record from a row of a pandas dataframe.
Example:
    row = pd.Series({
        "name": "Chicken Fried Rice",
        "description": "A delicious fried rice with chicken",
        "ingredients": "['Chicken', 'Rice']",
        "tags": "['Chicken', 'Rice']",
        "steps": ["Step 1: Cook the chicken", "Step 2: Cook the rice"],
        "servings": "1",
        "serving_size": "1 cup",
    })
    build_record(row) -> ("Recipe: ...", {"ingredients": [...], "tags": [...], "name": "...", ... optional keys if non-empty ...})
"""
def build_record(row: pd.Series) -> tuple[str, dict]:
    name = str(row.get("name", "")).strip()
    description = str(row.get("description", ""))
    
    ingredients = normalize_ingredients(row.get("ingredients", ""))
    ingredients_raw = normalize_ingredients(row.get("ingredients_raw", ""))
    if not ingredients and ingredients_raw:
        ingredients = ingredients_raw

    tags = normalize_tags(row.get("tags", ""))
    steps = normalize_steps(row.get("steps", []))
    servings = normalize_servings(row.get("servings", 0))
    raw_serving_size = row.get("serving_size", "")
    if pd.isna(raw_serving_size):
        serving_size = ""
    else:
        serving_size = str(raw_serving_size).strip()
    if serving_size.lower() == "nan":
        serving_size = ""

    content = (
    f"Recipe: {name}\n"
    f"Description: {description.strip()}\n"
    f"Tags: {', '.join(tags)}"
    )

    metadata = {"name": name}

    if ingredients:
        metadata["ingredients"] = ingredients

    if tags:
        metadata["tags"] = tags

    if ingredients_raw:
        metadata["ingredients_raw"] = ingredients_raw

    if steps:
        metadata["steps"] = steps

    if servings:
        metadata["servings"] = servings

    if serving_size:
        metadata["serving_size"] = serving_size

    return content, metadata
