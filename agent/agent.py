import sys
import os
from dotenv import load_dotenv

# Add the project root to the Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)
# Load environment variables from .env file
load_dotenv()

import logging , asyncio
from google.adk.agents import SequentialAgent
from google.adk.runners import Runner
from sub_agents.MealPlannerAgent import MealPlannerAgent
from google.adk.sessions import DatabaseSessionService
from google.adk.apps.app import App, EventsCompactionConfig
from sub_agents.LoopAgent import Plan_refiner_loop_agent
from google.genai import types
from configs.config import MODEL_NAME, USER_ID
print("✅ ADK components imported successfully.")


# Clean up any existing database to start fresh
if os.path.exists("my_agent_data.db"):
    os.remove("my_agent_data.db")
print("✅ Cleaned up old database files")

log_dir = "logs"
log_file = "logger.log"
os.makedirs(log_dir, exist_ok=True)
# WARNING: Clean up any previous logs
log_path = os.path.join(log_dir, log_file)
if os.path.exists(log_path):
    os.remove(log_path)
    print(f"🧹 Cleaned up {log_path}")
# Configure logging with DEBUG log level.
logging.basicConfig(
    filename=os.path.join(log_dir, log_file),
    level=logging.DEBUG,
    format="%(filename)s:%(lineno)s %(levelname)s:%(message)s",
)
print("✅ Logging configured")

# Local SQLite file
db_url = "sqlite:///my_agent_data.db"  
# use DatabaseSessionService for persistent storage 
session_service = DatabaseSessionService(db_url=db_url)
# Define the root agent as a SequentialAgent
root_agent = SequentialAgent(
    name="MealPlannerSystemAgentPipLine",
    sub_agents=[MealPlannerAgent, Plan_refiner_loop_agent],
)
print("✅ MealPlannerSystemAgent created.")
# Set up the application with event compaction configuration to reduce memory usage 
root_agent_app_compacting = App(
    name="agent",
    root_agent=root_agent,
    events_compaction_config=EventsCompactionConfig(
        compaction_interval=3,  # Trigger compaction every 3 invocations
        overlap_size=1,  # Keep 1 previous turn for context
    ),
)
# Create the runner to execute the app with session management
runner = Runner(
    app=root_agent_app_compacting,    
    session_service=session_service, # * Use the session service to manage conversations
)
# Define helper functions that will be reused throughout the file
async def run_session(
    runner_instance: Runner,
    user_queries: list[str] | str = None,
    session_name: str = "default",
):
    print(f"\n ### Session: {session_name}")

    # Get app name from the Runner
    app_name = runner_instance.app_name

    # Attempt to create a new session or retrieve an existing one
    try:
        session = await session_service.create_session(
            app_name=app_name, user_id=USER_ID, session_id=session_name
        )
    except:
        session = await session_service.get_session(
            app_name=app_name, user_id=USER_ID, session_id=session_name
        )

    # Process queries if provided
    if user_queries:
        # Convert single query to list for uniform processing
        if type(user_queries) == str:
            user_queries = [user_queries]

        # Process each query in the list sequentially
        for query in user_queries:
            print(f"\nUser > {query}")

            # Convert the query string to the ADK Content format
            query = types.Content(role="user", parts=[types.Part(text=query)])

            # Stream the agent's response asynchronously
            async for event in runner_instance.run_async(
                user_id=USER_ID, session_id=session.id, new_message=query
            ):
                # Check if the event contains valid content
                if event.content and event.content.parts:
                    # Filter out empty or "None" responses before printing
                    if (
                        event.content.parts[0].text != "None"
                        and event.content.parts[0].text
                    ):
                        print(f"{MODEL_NAME} > ", event.content.parts[0].text)
    else:
        print("No queries!")
print("✅ Helper functions defined.")

async def main():
    await run_session(
        runner_instance=runner,
        user_queries=" Hello Im mohamed Create a weekly meal plan , I'am allergic to peanuts and gluten. The plan should focus on high-protein, low-sugar meals.",
        session_name="user_mohamed_001"
    )

asyncio.run(main())  # comment this if you are using adk web 