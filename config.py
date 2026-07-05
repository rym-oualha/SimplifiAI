"""
Global configuration for SimplifiAI.
Loads environment variables and shared settings.
"""

import os
from dotenv import load_dotenv
from google.genai import types


load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found.\n"
        "Create a .env file with your Gemini API key."
    )

os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

RETRY_OPTIONS = types.HttpRetryOptions(
    attempts=5,
    exp_base=2,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504],
)


DEFAULT_PREFERENCES = {
    "reading_level": "dyslexic",
    "audio_enabled": True,
    "bullet_points": True,
}