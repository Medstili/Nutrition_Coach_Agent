from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from configs.config import MODEL_NAME , retry_config
from google.adk.tools import AgentTool
from .FoodAgent import Food_Agent
from .RecipeAgent import Recipe_Agent
from tools.UserInfo import save_userinfo, retrieve_userinfo

USER_NAME_SCOPE_LEVELS = ("temp", "user", "app")

MealPlannerAgent = Agent(
    name="MealPlannerAgent",
    model=Gemini(
        model=MODEL_NAME,
        retry_options=retry_config
    ),
    description=""" An agent that generate weekly meals plan based on nutritional needs, dietary preferences, and available ingredients.""",
    instruction="""
        You are the MealPlannerAgent. Your role is to generate a structured weekly meal plan.
        and you must always follow this steps :
        1. call the Food_Agent Tool to get the food information 
        2. call the Recipe_Agent Tool to get the recipe information.
        2. Combine foods and recipes into a coherent 7-day plan.
        3. Respect dietary restrictions and allergies.
        4. Balance calories, protein, and sugar against user goals.
        5. Reuse leftovers intelligently to reduce cooking load.
        6. Output must be structured .
        Output *Exactly* and *Only* the following *7* fields:
            - day: integer (1–7)
            - meal: string (e.g., BreakFast, Dinner ...)
            - recipe_name: string
            - ingredients: list of strings
            - calories: integer
            - protein_g: integer
            - sugar_g: integer
            - notes (optional): string (e.g., "Contains dairy", "Peanut-free")
        """,

    output_key="plan",
    tools=[AgentTool(agent=Food_Agent), AgentTool(agent=Recipe_Agent), save_userinfo, retrieve_userinfo],
)