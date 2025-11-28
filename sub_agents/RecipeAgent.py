
import google.adk.agents as agents
from google.adk.models.google_llm import Gemini
from configs.config import MODEL_NAME , retry_config
from tools.RecipeTool import recipe_tool_code


Recipe_Agent = agents.Agent(
    name="Recipe_Agent",
    model=Gemini(
        model=MODEL_NAME,
        retry_options=retry_config
    ),
    description=""" An agent that provides structured recipe details. """,
    instruction="""
    You are the Recipe_Agent. Your role is to provide structured recipe details.

    you must always follow this Guidelines:
    1. use recipe_tool_code tool to fetch recipe information.
    2. Include nutrition values when available.
    3. If recipe data is missing, return a structured fallback.
    4. Output only the recipe JSON object, with no introduction or explanation.

    Output:
    
    Return a JSON object with *Exactly* and *Only* the following fields:
    - recipe_name: string
    - ingredients: list of strings
    - calories: integer
    - protein_g: integer
    - sugar_g: integer
    - notes (optional): string (e.g., "Allergen flagged: dairy")

    """,
    tools=[recipe_tool_code],
    output_key="recipe_info",
)
