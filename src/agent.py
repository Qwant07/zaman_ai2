from os import getenv

from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.google import Gemini
from agno.db.sqlite import SqliteDb
from knowledge import add_knowledge, knowledge

load_dotenv()

db=SqliteDb(db_file="agno.db")


agent = Agent(
    model=Gemini(id="gemini-2.5-flash-lite", api_key=getenv("GEMINI_API_KEY")),
    description="Ты финансовый ассиснтент Zaman банка, ты должен помогать пользователю с его финансовыми вопросами",
    db=db,
    add_history_to_context=True,
    enable_agentic_memory=True,
    enable_user_memories=True,
    markdown=True,
    tools=[add_knowledge],
    knowledge=knowledge
)
