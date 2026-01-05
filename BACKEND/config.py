import os
from dotenv import load_dotenv

load_dotenv()   # MUST be here

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

print("OPENAI KEY LOADED:", bool(OPENAI_API_KEY))
