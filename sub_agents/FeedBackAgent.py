from google.adk.models.google_llm import Gemini
from configs.config import MODEL_NAME , retry_config
from google.adk.agents import Agent


FeedBack_Agent = Agent(
    name="FeedBackAgent",
    model=Gemini(
        model=MODEL_NAME,
        retry_options=retry_config
    ),
    instruction="""
    You are a constructive meal plan critic. Review the provided meal plan carefully provided below.
    Plan: {plan}. 
    Evaluate the Plan By focusing on these aspects:
    - Structure: Does it cover all meals clearly (breakfast, lunch, dinner)?
    - Balance: Are proteins, carbs, fats, fiber, vitamins ... are well distributed?
    - Variety: Is there enough diversity to avoid repetition and boredom?
    - Practicality: Are ingredients accessible, affordable, and easy to prepare?
    - Outcome: Does the plan align with the intended health goal (energy, weight, muscle, etc.)?

    - If the meal plan is well-planed and complete, you MUST respond with the exact phrase: "APPROVED"
    - Otherwise, provide 2-3 specific, actionable suggestions for improvement.
    """,
    output_key="feed",
)