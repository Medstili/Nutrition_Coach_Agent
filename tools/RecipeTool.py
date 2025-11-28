from data.data import RECIPES
from typing import Optional
def recipe_tool_code(query: Optional[str] = None, filter_tag: Optional[str] = None, limit: int = 10) -> list[dict]:
    """
    Provide recipe information.
    - query: specific recipe name
    - filter_tag: category filter (e.g., 'vegetarian')
    - limit: max number of results
    """
    results: list[dict] = []

    # ? Case 1: Specific recipe lookup
    if query:
        for recipe in RECIPES:
            if recipe["name"].lower() == query.lower():
                return [recipe]
        return [{"recipe_name": query, "notes": "Recipe not found"}]

    # ? Case 2: Filtered subset (example: vegetarian recipes without meat/dairy)
    if filter_tag == "vegetarian":
        for recipe in RECIPES:
            if not any(ingredient in ["meat", "chicken", "fish"] for ingredient in recipe["ingredients"]):
                results.append(recipe)
        return results

    # ? Case 3: Default — return top N recipes
    return RECIPES[:limit]