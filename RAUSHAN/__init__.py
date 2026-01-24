import asyncio
import importlib
import logging
import re
import sys
import time

# ✅ Fix for Python 3.12+ / 3.14 where no default event loop exists
try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

from motor.motor_asyncio import AsyncIOMotorClient as MongoCli
from pyrogram import Client

import config
from RAUSHAN.modules import all_modules

logging.basicConfig(
    format="[%(asctime)s - %(levelname)s] - %(name)s - %(message)s",
    datefmt="%d-%b-%y %H:%M:%S",
    handlers=[logging.FileHandler("log.txt"), logging.StreamHandler()],
    level=logging.INFO,
)
logging.getLogger("pyrogram").setLevel(logging.ERROR)
LOGGER = logging.getLogger(__name__)

boot = time.time()
mongo = MongoCli(config.MONGO_URL)
db = mongo.Anonymous

OWNER = config.OWNER_ID


class AMBOT(Client):
    def __init__(self):
        super().__init__(
            name="AMBOT",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=config.BOT_TOKEN,
            plugins=dict(root="RAUSHAN.modules"),
        )

    async def start(self):
        await super().start()
        get_me = await self.get_me()
        self.id = get_me.id
        self.name = get_me.mention
        self.username = get_me.username
        LOGGER.info(f"✅ Bot Started: @{self.username} ({self.id})")

    async def stop(self):
        await super().stop()
        LOGGER.info("🛑 Bot Stopped")


async def main():
    # ✅ Use async context manager instead of dev.start() at top-level
    async with Client(
        "Dev",
        bot_token=config.BOT_TOKEN,
        api_id=config.API_ID,
        api_hash=config.API_HASH,
    ) as dev:
        x = await dev.get_me()

        BOT_ID = config.BOT_TOKEN.split(":")[0]
        BOT_NAME = x.first_name + (x.last_name or "")
        BOT_USERNAME = x.username
        BOT_MENTION = x.mention
        BOT_DC_ID = x.dc_id

        LOGGER.info(
            f"✅ Loaded Bot Info: {BOT_NAME} | @{BOT_USERNAME} | DC: {BOT_DC_ID}"
        )

    # ✅ Start main bot (plugins will load)
    app = AMBOT()
    await app.start()

    # Keep running
    await asyncio.Event().wait()


if __name__ == "__main__":
    asyncio.run(main())
