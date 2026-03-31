from os import getenv
from dotenv import load_dotenv

load_dotenv()

API_ID = int(getenv("API_ID", "0"))
API_HASH = getenv("API_HASH", "")
BOT_TOKEN = getenv("BOT_TOKEN", "")
OWNER_ID = int(getenv("OWNER_ID", "8195333063"))

MONGO_URL = getenv("MONGO_URL", None)
MONGO_DB_URI = MONGO_URL

SUPPORT_GRP = getenv("SUPPORT_GRP", "https://t.me/TamannaUpdate")
UPDATE_CHNL = getenv("UPDATE_CHNL", "https://t.me/TamannaSupport")
OWNER_USERNAME = getenv("OWNER_USERNAME", "l_HEART_BEAT_l")

# Random Start Images
IMG = [
    "https://files.catbox.moe/n5nj81.jpg",
    "https://files.catbox.moe/v1s2j0.jpg",
    "https://files.catbox.moe/mbcwp7.jpg",
    "https://files.catbox.moe/rsvy3l.jpg",
    "https://files.catbox.moe/n5nj81.jpg",
    "https://files.catbox.moe/v1s2j0.jpg",
    "https://files.catbox.moe/rsvy3l.jpg",
    "https://files.catbox.moe/n5nj81.jpg",
    "https://files.catbox.moe/rsvy3l.jpg",
    "https://files.catbox.moe/rsvy3l.jpg",
    "https://files.catbox.moe/rsvy3l.jpg",
    "https://files.catbox.moe/v1s2j0.jpg",
    "https://files.catbox.moe/rsvy3l.jpg",
    "https://files.catbox.moe/mbcwp7.jpg",
    "https://files.catbox.moe/v1s2j0.jpg",
    "https://files.catbox.moe/n5nj81.jpg",
]

# Random Stickers
STICKER = [
    "CAACAgUAAxkBAAEBVQlomyMVxIgWqJlXt8A3qXM1A2F0SQAC8hcAApMo2FTM-votZN5grR4E",
    "CAACAgUAAxkBAAEBVQJomyLjzGn6HBR0qg00U_Z5KuFPhAACrRcAAiWZ2VQe8gd5Mo6vPR4E",
    "CAACAgUAAxkBAAEBVPpomyLIlh2RagaaYEF8gEis4Q17IwACgBYAApDK2VTv_3S15PHWIB4E",
]

EMOJIOS = [
    "🎲",
    "🔥",
    "⚡️",
    "⛈",
    "🌩",
    "🌦",
    "☀️",
    "💫",
    "🐳",
    "🦑",
]
