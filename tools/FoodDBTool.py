from data.data import FOODS
from typing import Optional

def food_db_tool_code(query: Optional[str] = None) -> list[dict]:
    """
    Fetch food database information from API or static data.
    - query: specific single food name
    """
    results: list[dict] = []

    # ? Case 1: Specific food lookup
    if query:
        food = FOODS.get(query.lower())
        if food:
            results.append({"food_name": query, **food})
            return results
        results.append({"food_name": query, "notes": "Food not found"})
        return results

    # ? Case 3: Default — return top N foods
    for name, food in list(FOODS.items()):
        results.append({"food_name": name, **food})
    return results