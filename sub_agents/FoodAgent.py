
import google.adk.agents as agents
from google.adk.models.google_llm import Gemini
from configs.config import MODEL_NAME , retry_config
from tools.FoodDBTool import food_db_tool_code


Food_Agent = agents.Agent(
    name="Food_Agent",   
    model=Gemini(
        model=MODEL_NAME,
        retry_options=retry_config
    ),
    description=""" An agent that provides nutritional information and allergen details for various foods. """,
    instruction="""
    You are the Food_Agent. Your role is to provide nutrition facts and allergen details for foods.

    Guidelines:
    1. use the food_db_tool_code to look up food items.
    2. Do not generate meal plans.
    3. If food data is missing, return a structured fallback.
    4. Output only the food JSON object, with no introduction or explanation
        
    
    Output:
    Return a JSON object with *Exactly* and *Only* the following fields:
    - food_name: string
    - calories: integer
    - protein_g: integer
    - sugar_g: integer
    - fat_g: integer
    - fiber_g: integer
    - allergens: list of strings
    - notes (optional): string

    """,
    output_key="food_info",
    tools=[food_db_tool_code],
)



