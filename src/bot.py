from src.handlers import router

from os import getenv

from aiogram import Bot, Dispatcher

async def run_bot():
    dp = Dispatcher()
    bot = Bot(token=getenv("TELEGRAM_BOT_TOKEN"))
    dp.include_router(router)
    await dp.start_polling(bot)