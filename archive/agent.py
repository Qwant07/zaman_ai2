from os import getenv

from dotenv import load_dotenv

from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

load_dotenv()

provider = GoogleProvider(api_key=getenv("GEMINI_API_KEY"))
model = GoogleModel('gemini-2.5-flash-lite', provider=provider)
agent = Agent(model, instructions="unswer tiny")