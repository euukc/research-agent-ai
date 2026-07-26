import os
from dotenv import load_dotenv
from google import genai


load_dotenv()

model = "gemini-2.5-flash"

def get_genai_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set.")
    return genai.Client(api_key=api_key)


