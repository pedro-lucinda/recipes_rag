import ast
import math
import warnings
from typing import Any

"""
Parse a string or object to a list.

Example:
    "['chicken', 'rice']" -> ['chicken', 'rice']
    ['chicken', 'rice'] -> ['chicken', 'rice']
    None -> []
    'chicken, rice' -> ['chicken', 'rice']
    'chicken' -> ['chicken']
    'chicken' -> ['chicken']
"""
def _coerce_list_strings(value: object) -> list[str]:
    if not isinstance(value, (list, tuple)):
        return []
    out: list[str] = []
    for item in value:
        if item is None:
            continue
        if isinstance(item, float) and math.isnan(item):
            continue
        s = str(item).strip()
        if s and s.lower() != "nan":
            out.append(s)
    return out


def parse_list_field(x: object) -> list[str]:
    if isinstance(x, list):
        return _coerce_list_strings(x)

    if isinstance(x, str):
        s = x.strip()
        if not s or s.lower() == "nan":
            return []
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)
            try:
                parsed: Any = ast.literal_eval(s)
            except (ValueError, SyntaxError, TypeError):
                return []
        if isinstance(parsed, (list, tuple)):
            return _coerce_list_strings(parsed)
        return []

    if isinstance(x, float) and math.isnan(x):
        return []

    return []

"""
Normalize a name.
Example:
    "Chicken Fried Rice" -> "chicken fried rice"
"""
def normalize_name(name: str) -> str:
    return name.strip().lower()

def parse_list(list_to_parse: object) -> list[str]:
    items = parse_list_field(list_to_parse)

    normalized = []

    for item in items:
        normalized.append(normalize_name(str(item)))
    return list(set(normalized))

def normalize_ingredients(raw_ingredients: list[str]) -> list[str]:
    return parse_list(raw_ingredients)

def normalize_tags(raw_tags: list[str]) -> list[str]:
    return parse_list(raw_tags)

def normalize_steps(raw_steps: list[str]) -> list[str]:
    return parse_list(raw_steps)

def normalize_servings(raw_servings: object) -> int:
    if raw_servings is None:
        return 0
    if isinstance(raw_servings, float) and math.isnan(raw_servings):
        return 0
    try:
        n = float(raw_servings)
    except (TypeError, ValueError):
        return 0
    if math.isnan(n):
        return 0
    return int(n)