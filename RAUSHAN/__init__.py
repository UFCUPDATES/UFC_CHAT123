import asyncio
import logging
import time

# Pyrogram import hone se pehle loop set karna
try:
    asyncio.get_event_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

from motor.motor_asyncio import AsyncIOMotorClient as MongoCli
from pyrogram import Client

import config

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

# Helpers aur inline modules ke liye global variables
BOT_USERNAME = getattr(config, "BOT_USERNAME", "TamannaChatRobot")
BOT_NAME = "⏤꯭꯭⃜🦋꯭꯭‌𝐓𝝰‌𝗺꯭‌𝝰‌𝝶𝝶𝝰‌ـﮩ𝆺꯭𝅥𒐕꯭꯭꯭🌼꯭࿐ ｡"
BOT_ID = None

# Global dev client
dev = Client(
    "Dev",
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
)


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
        global BOT_USERNAME, BOT_NAME, BOT_ID
        await super().start()
        get_me = await self.get_me()

        self.id = get_me.id
        self.name = get_me.first_name
        self.username = get_me.username
        self.mention = get_me.mention

        BOT_ID = get_me.id
        BOT_NAME = get_me.first_name
        BOT_USERNAME = get_me.username

        LOGGER.info(f"✅ Bot Started: @{self.username} ({self.id})")

    async def stop(self):
        await super().stop()
        LOGGER.info("🛑 Bot Stopped")
        
