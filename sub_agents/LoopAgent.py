from .FeedBackAgent import FeedBack_Agent
from .RefinerAgent import Refiner_Agent
from google.adk.agents import LoopAgent


# Define the LoopAgent that uses FeedBack_Agent and Refiner_Agent as sub-agents to iteratively refine a plan. 
Plan_refiner_loop_agent = LoopAgent(
    name="Plan_refiner_loop_agent",
    sub_agents=[FeedBack_Agent, Refiner_Agent],
    max_iterations=2,  # Prevents infinite loops
)
