import logging
import traceback

from aiogram.types import Update
from fastapi import APIRouter, Request, Response
from fastapi.responses import JSONResponse

import bot

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post(bot.WEBHOOK_PATH)
async def bot_webhook(request: Request):
    if (
        request.headers.get("X-Telegram-Bot-Api-Secret-Token")
        != bot.Settings.WEBHOOK_SECRET
    ):
        return Response(status_code=403)

    try:
        body = await request.json()
        update = Update.model_validate(body, context={"bot": bot.client})
        logger.info("Processing update id=%s", body.get("update_id"))
        await bot.dp.feed_update(bot=bot.client, update=update)
        logger.info("Processed update id=%s", body.get("update_id"))
        return Response(status_code=200)
    except Exception:
        traceback.print_exc()
        logger.exception("Webhook processing failed")
        return JSONResponse({"error": "Failed to process webhook"}, status_code=500)
