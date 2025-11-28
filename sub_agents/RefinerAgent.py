from google.adk.models.google_llm import Gemini
from configs.config import MODEL_NAME , retry_config
from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from tools.ExitLoopTool import exit_loop

Refiner_Agent = Agent(
    name="RefinerAgent",
    model=Gemini(
        model=MODEL_NAME,
        retry_options=retry_config
    ),
    instruction="""You are a meal plan refiner. You have a Meal Plan draft and feedbk.
    
    Meal Plan draft: {plan}
    feedbk: {feed}
    
    Your task is to analyze the critique.
    - IF the feedbk is EXACTLY "APPROVED", you MUST call the `exit_loop` function and nothing else.
    - OTHERWISE, rewrite the Meal Plan draft to fully incorporate the feedback from the feedbk.
    """,
    output_key="plan",
    tools=[
        FunctionTool(exit_loop)
    ]
)

