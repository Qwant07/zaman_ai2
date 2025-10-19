# app/services/openai_api.py
import os
from typing import List, Optional
from app.core.config import settings
from pathlib import Path
import sys

AGENT_PATH = Path(__file__).resolve().parent.parent.parent / "src"
sys.path.append(str(AGENT_PATH))
from agent import agent

SYSTEM_PROMPT = (
    "You are a helpful financial assistant for a user of Zaman Bank. "
    "You help them set savings goals, analyze spending, "
    "and recommend halal banking products in a friendly, conversational tone."
)

def ask_gpt(
    user_id: Optional[int],
    user_message: str,
    history: Optional[List[dict]] = None,
    temperature: float = 0.7,
    max_tokens: int = 512,
) -> str:
    """
    Sends the user message to the Zaman AI agent (from zaman_agent2)
    and returns the response text.
    """

    try:
        # Собираем текст запроса — можно добавить системный промпт
        prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}"

        # Запускаем агента (то же, что используется в Telegram-боте)
        result = agent.run(prompt, session_id=user_id or "default", user_id=user_id or "default")

        # Возвращаем текст ответа
        return result.content

    except Exception as e:
        print(f"Error while calling agent: {e}")
        return "⚠️ Sorry, I encountered an internal error while generating a response."


def transcribe_audio(file) -> str:
    
    try:
        from groq import Groq  # если ты используешь groq для аудио
        client = Groq(api_key=settings.GROQ_API_KEY)

        audio_file = file.file
        response = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3-turbo",
            response_format="text",
            temperature=0.0
        )
        return response

    except Exception as e:
        print(f"Error in transcription: {e}")
        return ""
