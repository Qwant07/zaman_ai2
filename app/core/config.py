import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "YOUR_TOKEN")
    OPENAI_BASE_URL: str = os.getenv("OPENAI_BASE_URL", "url")
    MODEL_NAME: str = "gpt-4o-mini"
    WHISPER_MODEL: str = "whisper-1"
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "YOUR_TOKEN")
    GEMINI_BASE_URL: str = os.getenv("GEMINI_BASE_URL", "url")
    

settings = Settings()
