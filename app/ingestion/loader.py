from pathlib import Path

import pandas as pd

_REPO_ROOT = Path(__file__).resolve().parents[1]


def load_recipes():
    return pd.read_csv(_REPO_ROOT / "app" / "data" / "raw" / "recipes_ingredients.csv")
