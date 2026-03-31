import re
import asyncio
import inspect
import g4f

from pyrogram import filters
from pyrogram.enums import ChatAction, ChatType, ChatMemberStatus
from pyrogram.types import Message
from motor.motor_asyncio import AsyncIOMotorClient

from config import MONGO_URL, OWNER_ID
from RAUSHAN import app as dev

# ================= DATABASE =================

mongo = AsyncIOMotorClient(MONGO_URL)
db = mongo["chatbot_db"]
chatbot = db["chatbot_settings"]

# ================= CONFIG =================

BOT_USERNAME = "TamannaChatRobot"  # without @

# ================= DB FUNCTIONS =================

async def is_chatbot_on(chat_id: int) -> bool:
    data = await chatbot.find_one({"chat_id": chat_id})
    if not data:
        return False
    return data.get("enabled", False)


async def set_chatbot(chat_id: int, value: bool):
    await chatbot.update_one(
        {"chat_id": chat_id},
        {"$set": {"enabled": value}},
        upsert=True
    )


def is_owner(user_id: int) -> bool:
    if isinstance(OWNER_ID, list):
        return user_id in OWNER_ID
    return user_id == OWNER_ID


async def is_admin(chat_id: int, user_id: int) -> bool:
    if is_owner(user_id):
        return True
    try:
        member = await dev.get_chat_member(chat_id, user_id)
        return member.status in [ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER]
    except Exception:
        return False

# ================= HELPERS =================

def contains_link(text: str) -> bool:
    if not text:
        return False
    return bool(re.search(r"(https?://\S+|t\.me/\S+|www\.\S+)", text.lower()))


def is_for_bot(message: Message) -> bool:
    if message.chat.type == ChatType.PRIVATE:
        return True

    if message.reply_to_message and message.reply_to_message.from_user:
        if message.reply_to_message.from_user.is_self:
            return True

    if message.text and f"@{BOT_USERNAME.lower()}" in message.text.lower():
        return True

    return False


def clean_reply(text: str) -> str:
    if not text:
        return "Hmm... samajh rahi hoon 😊"

    text = str(text).strip()

    blocked = [
        "as an ai",
        "i am an ai",
        "i'm an ai",
        "language model",
        "openai",
        "assistant",
        "i am a bot",
        "i'm a bot",
        "artificial intelligence",
        "chatgpt",
    ]

    low = text.lower()
    for bad in blocked:
        if bad in low:
            return "Acha... tum aur batao na 😊"

    lines = [x.strip() for x in text.split("\n") if x.strip()]
    if len(lines) > 2:
        text = "\n".join(lines[:2])

    if len(text) > 200:
        text = text[:200].rsplit(" ", 1)[0] + "..."

    return text


async def generate_g4f_reply(user_text: str) -> str:
    prompt = f"""
Tumhara naam TAMANNA 💖 hai.
Tum ek sweet, emotional, friendly ladki ho.
Reply short, natural, human-like Hinglish/Hindi me do.
Har baar 1 ya 2 line ka reply do.
Kabhi AI, bot, assistant, OpenAI, model ya prompt ka zikr mat karo.
Cute aur normal Telegram chat style me jawab do.

User: {user_text}
Tamanna:
"""

    try:
        if hasattr(g4f, "ChatCompletion"):
            result = g4f.ChatCompletion.create(
                model=getattr(getattr(g4f, "models", object()), "gpt_4", None),
                messages=[{"role": "user", "content": prompt}],
            )

            if inspect.isawaitable(result):
                result = await result

            return clean_reply(result)

    except Exception:
        pass

    return "Thoda wait karo na 🥀"

# ================= TOGGLE COMMAND =================

@dev.on_message(filters.command("chatbot") & ~filters.bot)
async def chatbot_toggle(_, message: Message):
    if not message.from_user:
        return

    if message.chat.type not in [ChatType.GROUP, ChatType.SUPERGROUP, ChatType.PRIVATE]:
        return

    if len(message.command) < 2:
        return await message.reply_text("Use: `/chatbot on` or `/chatbot off`")

    arg = message.command[1].lower()

    if message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
        if not await is_admin(message.chat.id, message.from_user.id):
            return await message.reply_text("❌ Only admins can use this.")

    if arg == "on":
        await set_chatbot(message.chat.id, True)
        return await message.reply_text("✅ Chatbot enabled.")

    if arg == "off":
        await set_chatbot(message.chat.id, False)
        return await message.reply_text("❌ Chatbot disabled.")

    await message.reply_text("Use: `/chatbot on` or `/chatbot off`")

# ================= STATUS COMMAND =================

@dev.on_message(filters.command("chatbotstatus") & ~filters.bot)
async def chatbot_status(_, message: Message):
    enabled = await is_chatbot_on(message.chat.id)
    if enabled:
        return await message.reply_text("✅ Chatbot is enabled here.")
    return await message.reply_text("❌ Chatbot is disabled here.")

# ================= MAIN CHATBOT =================

@dev.on_message(
    filters.text
    & ~filters.bot
    & ~filters.me
    & ~filters.via_bot
    & ~filters.regex(r"^[/#]")
)
async def smart_chat(_, message: Message):
    if not message.from_user or not message.text:
        return

    text = message.text.strip()

    if len(text) < 2:
        return

    if contains_link(text):
        return

    enabled = await is_chatbot_on(message.chat.id)
    if not enabled:
        return

    if message.chat.type in [ChatType.GROUP, ChatType.SUPERGROUP]:
        if not is_for_bot(message):
            return

    try:
        await message.reply_chat_action(ChatAction.TYPING)
    except Exception:
        pass

    await asyncio.sleep(1)

    try:
        reply = await generate_g4f_reply(text)

        if not reply:
            reply = "Hmm... samajh rahi hoon 😊"

        await message.reply_text(reply)

    except Exception:
        await message.reply_text("Thoda wait karo na 🥀")
