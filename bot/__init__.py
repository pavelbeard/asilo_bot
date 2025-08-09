import logging
from urllib.parse import urljoin

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from bot.handlers.main import router as bot_router

from config import Settings

WEBHOOK_PATH = f"/bot/{Settings.ASILO_BOT_TOKEN}"
WEBHOOK_URL = urljoin(Settings.WEBHOOK_HOST, WEBHOOK_PATH)
ALLOWED_UPDATES = ["message", "callback_query", "inline_query"]

logging.basicConfig(
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S",
    format="[%(asctime)s] [%(name)s] [%(levelname)s] ==> %(message)s",
)

client = Bot(
    token=Settings.ASILO_BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)

dp = Dispatcher()
dp.include_router(bot_router)
