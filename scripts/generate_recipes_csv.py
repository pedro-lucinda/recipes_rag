"""Build app/data/raw/recipes_ingredients.csv from the Food.com Kaggle dataset."""

from pathlib import Path

import kagglehub
import pandas as pd

_REPO_ROOT = Path(__file__).resolve().parents[1]
_OUTPUT_PATH = _REPO_ROOT / "app" / "data" / "raw" / "recipes_ingredients.csv"


def main() -> None:
    dataset_path = Path(
        kagglehub.dataset_download("shuyangli94/food-com-recipes-and-user-interactions")
    )
    raw_path = dataset_path / "RAW_recipes.csv"
    if not raw_path.exists():
        raise FileNotFoundError(f"Expected RAW_recipes.csv in {dataset_path}")

    df = pd.read_csv(raw_path)

    out = pd.DataFrame(
        {
            "name": df["name"],
            "description": df["description"].fillna(""),
            "ingredients": df["ingredients"],
            "ingredients_raw": df["ingredients"],
            "tags": df["tags"],
            "steps": df["steps"],
            "servings": pd.NA,
            "serving_size": "",
        }
    )

    _OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(_OUTPUT_PATH, index=False)
    print(f"Wrote {len(out):,} recipes to {_OUTPUT_PATH}")


if __name__ == "__main__":
    main()
