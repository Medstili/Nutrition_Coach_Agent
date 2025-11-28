from google.adk.tools import ToolContext

#  ? Define tools to save and retrieve user info in session state
def save_userinfo(tool_context: ToolContext, allergies: str, user_name: str, goals: str) -> dict[str, any]:
    """
    Tool to record and save user info : user_name and allergies in session state.

    Args:
        allergies: The allergies to store in session state
        goals: the user goals 
        user_name: The name of the user
    """
    # Write to session state using the 'user:' prefix for user data
    tool_context.state["user:allergies"] = allergies
    tool_context.state["user:user_name"] = user_name
    tool_context.state["user:goals"] = goals

    return {"status": "success"}
def retrieve_userinfo(tool_context: ToolContext) -> dict[str, any]:
    """
    Tool to retrieve user user_name , goals and allergies from session state.
    """
    # Read from session state
    user_name = tool_context.state.get("user:user_name", "Username not found")
    allergies = tool_context.state.get("user:allergies", "allergies not found")
    goals = tool_context.state.get("user:goals", "goals not found")

    return {"status": "success", "user_name": user_name, "goals":goals, "allergies": allergies}
