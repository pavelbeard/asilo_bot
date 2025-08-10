import os

from dotenv import load_dotenv

load_dotenv(".env.local")

class Settings(object):
    ADMIN_API_TOKEN = os.getenv("ADMIN_API_TOKEN")
    API_PREFIX = "/api/v1"
    ASILO_BOT_TOKEN = os.getenv("ASILO_BOT")
    WEBHOOK_HOST = os.getenv("WEBHOOK_HOST")
    WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")
    SERVERLESS = os.getenv("SERVERLESS", "").lower() in (
        "true",
        "1",
        "yes",
        "on",
        "y",
        "enabled",
    )
