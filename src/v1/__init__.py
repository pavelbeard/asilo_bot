from fastapi import APIRouter

from config import Settings
from src.v1 import admin_webhooks, bot_webhook


router = APIRouter(prefix=Settings.API_PREFIX)

router.include_router(bot_webhook.router)
router.include_router(admin_webhooks.router)
