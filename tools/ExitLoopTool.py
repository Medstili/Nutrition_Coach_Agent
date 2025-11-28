def exit_loop():
    """Call this function ONLY when the feed is 'APPROVED', indicating the plan is finished and no more changes are needed."""
    return {"status": "approved", "message": "Plan approved. Exiting refinement loop."}


print("✅ exit_loop function created.")