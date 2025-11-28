from google.genai import types
import os
USER_ID = "default_user"
MODEL_NAME = os.getenv("MODEL_NAME")
retry_config = types.HttpRetryOptions(
    attempts=5, 
    exp_base=7, 
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504], 
)