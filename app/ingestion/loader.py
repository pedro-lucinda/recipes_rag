from pathlib import Path

import pandas as pd

_APP_ROOT = Path(__file__).resolve().parents[1]


def load_recipes():
    return pd.read_csv(_APP_ROOT / "data" / "raw" / "recipes_ingredients.csv")
