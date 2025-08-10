import logging
import sys

# Ensure the bot directory is in the Python path
from contextlib import asynccontextmanager

from fastapi import FastAPI

import bot
import bot.events
from src import v1

sys.path.append(".")
sys.path.append("bot")
sys.path.append("src")

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for FastAPI to handle startup and shutdown events."""
    
    logger.info("Starting up the bot...")
    
    await bot.events.on_startup()
    yield
    await bot.events.on_shutdown()


app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)

app.include_router(v1.router)

@app.get("/")
def hello_root():
    return {"Hello": "World"}
