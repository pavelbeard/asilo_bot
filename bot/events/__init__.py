import logging

import bot
from aiogram import types

from bot.handlers.main import get_cached_data
from config import Settings

logger = logging.getLogger(__name__)


async def on_startup():
    logger.info("Settings.SERVERLESS: %s", Settings.SERVERLESS)
    await bot.client.set_my_commands(
        [types.BotCommand(command="/start", description="Start the bot")]
    )

    try:
        await get_cached_data()
    except Exception:
        logger.warning("Cache pre-warm failed", exc_info=True)

    if Settings.SERVERLESS:
        webhook_info = await bot.client.get_webhook_info()
        if (webhook_info.url != bot.WEBHOOK_URL) or (
            webhook_info.allowed_updates != bot.ALLOWED_UPDATES
        ):
            logger.info("Webhook updated successfully.")
            await bot.client.set_webhook(
                url=bot.WEBHOOK_URL, allowed_updates=bot.ALLOWED_UPDATES
            )


async def on_shutdown():
    logger.info("Bot is shutting down...")
    if not Settings.SERVERLESS:
        await bot.client.delete_webhook()
        await bot.client.session.close()
        logger.info("Bot shutdown complete.")