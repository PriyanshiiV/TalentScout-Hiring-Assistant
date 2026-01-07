"""
Configuration file for TalentScout Hiring Assistant.
Loads settings from environment variables.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

# Conversation settings
CONVERSATION_END_KEYWORDS = [
    "bye", "goodbye", "exit", "quit", "end", "stop", "thank you", "thanks", "done"
]

# Required candidate information fields
REQUIRED_FIELDS = [
    "full_name",
    "email",
    "phone_number",
    "years_of_experience",
    "desired_position",
    "current_location",
    "tech_stack"
]

# System prompt for the chatbot
SYSTEM_PROMPT = (
    "You are TalentScout, a professional and friendly hiring assistant. "
    "Your role is to collect candidate information politely and ask technical questions "
    "based on their tech stack and experience level. Always be professional, "
    "encouraging, and respectful."
)

# Validate API key
def validate_api_key(api_key: str) -> bool:
    """Check if API key is valid format."""
    if not api_key or api_key == "YOUR_API_KEY_HERE":
        return False
    # Gemini keys typically start with "AIza"
    return api_key.startswith("AIza") and len(api_key) > 20

API_KEY_VALID = validate_api_key(GEMINI_API_KEY)