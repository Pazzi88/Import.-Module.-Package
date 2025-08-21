import os
from pathlib import Path
from telebot import TeleBot
from telebot.types import Message

LAST_RUN_FILE = Path(__file__).resolve().parents[1] / "last_run.txt"
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Переменная окружения TELEGRAM_BOT_TOKEN не установлена.")

bot = TeleBot(TOKEN, parse_mode="HTML")


def _read_last_run() -> str:
    if LAST_RUN_FILE.exists():
        return LAST_RUN_FILE.read_text(encoding="utf-8").strip()
    return "данных пока нет — запустите main.py"


@bot.message_handler(commands=["start", "status"])
def handle_start(message: Message):
    last_run = _read_last_run()
    bot.reply_to(
        message,
        f"✅ Бот на месте.\nПоследний запуск <b>main.py</b>: <code>{last_run}</code>",
    )


if __name__ == "__main__":
    bot.infinity_polling(skip_pending=True)