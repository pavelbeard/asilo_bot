from fastapi import APIRouter
from fastapi.responses import JSONResponse

import bot
from config import Settings

router = APIRouter()


@router.get("/update_webhooks")
async def update_webhooks(token: str):
    if token != Settings.ASILO_BOT_TOKEN:
        return JSONResponse({"message": "Unauthorized"}, status_code=401)

    try:
        ok = await bot.client.set_webhook(
            url=bot.WEBHOOK_URL, allowed_updates=bot.ALLOWED_UPDATES
        )
    except Exception as e:
        return JSONResponse(
            {"message": f"Failed to update webhook: {str(e)}"}, status_code=500
        )

    return JSONResponse(
        {"message": "Webhook updated successfully" + f" (ok: {ok})"},
        status_code=200,
    )
