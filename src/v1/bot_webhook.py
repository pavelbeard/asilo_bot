from aiogram import types
from fastapi import APIRouter, Response

import bot

router = APIRouter()


@router.post(bot.WEBHOOK_PATH)
async def bot_webhook(update: dict):
    tg_update = types.Update(**update)
    await bot.dp.feed_raw_update(bot=bot.client, update=tg_update)
    return Response(status_code=200)
