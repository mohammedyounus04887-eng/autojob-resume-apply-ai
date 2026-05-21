import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    # Add this line right here to catch the key from your .env file:
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "")
    
    MODEL_NAME: str = "gpt-4o-mini"

settings = Settings()