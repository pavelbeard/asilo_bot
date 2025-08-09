import asyncio
import logging


logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

if __name__ == "__main__":
    import sys
    
    sys.path.append(".")
    
    import bot
    logger.info("Bot started.")
    
    asyncio.run(bot.dp.start_polling(bot.client, allowed_updates=bot.ALLOWED_UPDATES))
