from fastapi import APIRouter

from config import Settings
from src.v1 import bot_webhook, update_webhooks


router = APIRouter(prefix=Settings.API_PREFIX)

router.include_router(bot_webhook.router)
router.include_router(update_webhooks.router)
