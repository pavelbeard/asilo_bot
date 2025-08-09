import os


class Settings(object):
    API_PREFIX = "/api/v1"
    ASILO_BOT_TOKEN = os.getenv("ASILO_BOT")
    WEBHOOK_HOST = os.getenv("WEBHOOK_HOST")
    SERVERLESS = os.getenv("SERVERLESS", "").lower() in (
        "true",
        "1",
        "yes",
        "on",
        "y",
        "enabled",
    )
