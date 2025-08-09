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


@asynccontextmanager
async def lifespan(app: FastAPI):
    await bot.events.on_startup()
    yield
    await bot.events.on_shutdown()


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

app.include_router(v1.router)


@app.get("/")
def hello_root():
    return {"Hello": "World"}
