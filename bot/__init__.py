import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode

from bot.handlers.main import router as bot_router
from config import Settings

WEBHOOK_PATH = "/bot/webhook"
WEBHOOK_URL = f"{Settings.WEBHOOK_HOST.rstrip('/')}{Settings.API_PREFIX}{WEBHOOK_PATH}"
ALLOWED_UPDATES = ["message", "callback_query", "inline_query"]

logging.basicConfig(
    level=logging.INFO,
    datefmt="%Y-%m-%d %H:%M:%S",
    format="[%(asctime)s] [%(name)s] [%(levelname)s] ==> %(message)s",
)

session = AiohttpSession()
client = Bot(
    token=Settings.ASILO_BOT_TOKEN,
    session=session,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)

dp = Dispatcher()
dp.include_router(bot_router)
