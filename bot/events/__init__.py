import logging

import bot
from aiogram import types

from config import Settings

logger = logging.getLogger(__name__)


async def on_startup():
    logger.info("Bot is starting up...")
    await bot.client.set_my_commands(
        [types.BotCommand(command="/start", description="Start the bot")]
    )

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
    if Settings.SERVERLESS is True:
        await bot.client.delete_webhook()

    await bot.client.close()
    await bot.client.session.close()
    logger.info("Bot shutdown complete.")
