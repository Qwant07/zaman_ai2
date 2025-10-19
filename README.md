# Zamanbank Financial Agent

This is a financial agent bot that uses Google Generative AI and Aiogram to answer user questions.

## Setup

1.  **Install dependencies:**

    ```bash
    uv pip install -e .
    ```

2.  **Set up your API keys:**

    - Open the `.env` file.
    - Replace `YOUR_TELEGRAM_BOT_TOKEN` with your Telegram bot token from BotFather.
    - Replace `YOUR_GOOGLE_API_KEY` with your Google API key from Google AI Studio.

3.  **Run the bot:**

    ```bash
    python src/bot.py
    ```

## Knowledge Base

The bot has a simple in-memory knowledge base in `src/bot.py`. You can add more questions and answers to the `knowledge_base` dictionary.