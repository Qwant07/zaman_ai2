from aiogram import F, Router
from aiogram.types import Message
import requests
from os import getenv
from dotenv import load_dotenv
from tempfile import NamedTemporaryFile
from groq import Groq

load_dotenv()
router = Router()
groq_client = Groq(api_key=getenv("GROQ_API_KEY"))

# 🔗 URL твоего FastAPI (замени на свой ngrok URL)
BACKEND_URL = "https://hypertragically-separatory-violette.ngrok-free.dev/chat/"

# ---------- TEXT ----------
@router.message(F.text)
async def handle_text(message: Message) -> None:
    user_id = message.from_user.id
    user_text = message.text.strip()

    try:
        res = requests.post(
            BACKEND_URL,
            json={"message": user_text},
            headers={"Content-Type": "application/json"},
            timeout=30,
        )

        if res.status_code == 200:
            data = res.json()
            reply = data.get("reply", "🤖 Не удалось получить ответ.")
        else:
            reply = f"⚠️ Ошибка сервера: {res.status_code}"

    except Exception as e:
        print("❌ Ошибка при запросе к backend:", e)
        reply = "😞 Не удалось связаться с AI-сервером."

    await message.reply(reply)


# ---------- AUDIO ----------
@router.message(F.voice | F.audio)
async def handle_audio(message: Message, bot) -> None:
    user_id = message.from_user.id
    tg_file = await bot.get_file(message.voice.file_id if message.voice else message.audio.file_id)
    raw_data = (await bot.download_file(tg_file.file_path)).read()

    with NamedTemporaryFile(suffix=".ogg") as tmp:
        tmp.write(raw_data)
        tmp.flush()
        transcription = groq_client.audio.transcriptions.create(
            file=tmp,
            model="whisper-large-v3-turbo",
            response_format="text",
            temperature=0.0
        )

    # Отправляем распознанный текст в FastAPI
    try:
        res = requests.post(
            BACKEND_URL,
            json={"message": transcription},
            headers={"Content-Type": "application/json"},
            timeout=30,
        )

        if res.status_code == 200:
            data = res.json()
            reply = data.get("reply", "🤖 Не удалось получить ответ.")
        else:
            reply = f"⚠️ Ошибка сервера: {res.status_code}"

    except Exception as e:
        print("❌ Ошибка при запросе к backend:", e)
        reply = "😞 Не удалось связаться с AI-сервером."

    await message.reply(reply)