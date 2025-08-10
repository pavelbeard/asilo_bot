from typing import List, Optional
from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse
from pydantic import BaseModel

import bot
from config import Settings

router = APIRouter()


class SetWebhookPayload(BaseModel):
    url: Optional[str] = None
    allowed_updates: Optional[List[str]] = None
    drop_pending_updates: bool = True


@router.post("/webhook/set")
async def set_webhook(
    authorization: str = Header(..., alias="Authorization"),
    payload: SetWebhookPayload = SetWebhookPayload(),
):
    token = authorization.split(" ")[-1] if authorization else None
    if token != Settings.ADMIN_API_TOKEN:
        return JSONResponse({"message": "Unauthorized"}, status_code=401)

    webhook_url = payload.url or bot.WEBHOOK_URL
    try:
        ok = await bot.client.set_webhook(
            url=webhook_url,
            allowed_updates=payload.allowed_updates or bot.ALLOWED_UPDATES,
            drop_pending_updates=payload.drop_pending_updates,
            secret_token=Settings.WEBHOOK_SECRET,
        )
    except Exception as e:
        return JSONResponse(
            {"message": f"Failed to set webhook: {str(e)}"}, status_code=500
        )

    return JSONResponse(
        {"ok": ok, "url": webhook_url},
        status_code=200,
    )


@router.delete("/webhook/delete")
async def delete_webhook(
    authorization: str = Header(..., alias="Authorization"),
    drop_pending_updates: bool = True,
):
    token = authorization.split(" ")[-1] if authorization else None
    if token != Settings.ADMIN_API_TOKEN:
        return JSONResponse({"message": "Unauthorized"}, status_code=401)

    try:
        ok = await bot.client.delete_webhook(drop_pending_updates=drop_pending_updates)
    except Exception as e:
        return JSONResponse(
            {"message": f"Failed to delete webhook: {str(e)}"}, status_code=500
        )

    return JSONResponse({"ok": ok}, status_code=200)

