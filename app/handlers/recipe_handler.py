from typing import Dict

from app.services.recipe_service import RecipeService


class RecipeHandler:
    def __init__(self, recipe_service: RecipeService):
        self.recipe_service = recipe_service

    def handle(self, user_input: Dict) -> Dict:
        results = self.recipe_service.get_recipes(user_input)

        if not results:
            if self.recipe_service.collection_count() == 0:
                return {
                    "status": "no_index",
                    "indexed_documents": 0,
                    "message": (
                        "The recipe index is empty. Call GET /ingest first to load the CSV into Chroma "
                        "(this calls the embedding API and may take a long time for the full dataset)."
                    ),
                }
            return {
                "status": "no_results",
                "message": "No recipes matched this request. Try broader ingredients or a shorter query.",
            }

        formatted = [self._format_recipe(r) for r in results]

        return {
            "status": "success",
            "count": len(formatted),
            "recipes": formatted
        }

    def _format_recipe(self, candidate: Dict) -> Dict:
        metadata = candidate.get("metadata", {})

        return {
            "name": metadata.get("name"),
            "ingredients": metadata.get("ingredients_raw"),
            "steps": metadata.get("steps"),
            "servings": metadata.get("servings"),
            "score": round(candidate.get("score", 0), 3),
        }