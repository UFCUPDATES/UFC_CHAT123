import re
import asyncio
import g4f

from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message

from motor.motor_asyncio import AsyncIOMotorClient
from config import MONGO_DB_URI
from VILLAIN import app as dev

# ================= DATABASE =================

mongo = AsyncIOMotorClient(MONGO_DB_URI)
db = mongo["chatbot_db"]
chatbot = db["chatbot"]

# ================= CONFIG =================

BOT_USERNAME = "TamannaCloneBot"

# ================= DB FUNCTIONS =================

async def is_chatbot_on(chat_id: int):
    data = await chatbot.find_one({"chat_id": chat_id})
    return data and data.get("enabled", False)

async def set_chatbot(chat_id: int, value: bool):
    await chatbot.update_one(
        {"chat_id": chat_id},
        {"$set": {"enabled": value}},
        upsert=True
    )

# ================= COMMAND =================

@dev.on_message(filters.command("chatbot") & filters.group)
async def chatbot_toggle(_, message: Message):
    if len(message.command) < 2:
        return await message.reply("Use: /chatbot on | off")

    arg = message.command[1].lower()

    if arg == "on":
        await set_chatbot(message.chat.id, True)
        return await message.reply("✅ Chatbot Enabled 💖")

    elif arg == "off":
        await set_chatbot(message.chat.id, False)
        return await message.reply("❌ Chatbot Disabled 📴")

    else:
        return await message.reply("Use: /chatbot on | off")

# ================= FILTER =================

def contains_link(text: str):
    return bool(re.search(r"(https?://|t\.me/|www\.)", text.lower()))

def ignore_message(message: Message):
    if message.reply_to_message:
        user = message.reply_to_message.from_user
        if user and not user.is_self:
            return True
    return False

# ================= MAIN CHATBOT =================

@dev.on_message(
    filters.text
    & ~filters.bot
    & ~filters.regex(r"^[/#]")
)
async def smart_chat(_, message: Message):

    # ❌ OFF hai to reply nahi
    if not await is_chatbot_on(message.chat.id):
        return

    if not message.text:
        return

    text = message.text.strip()

    if ignore_message(message):
        return

    if contains_link(text):
        return

    if len(text) < 2:
        return

    await message.reply_chat_action(ChatAction.TYPING)
    await asyncio.sleep(1)

    try:
        prompt = f"""
Tumhara naam TAMANNA 💖 hai.
Tum ek sweet, emotional, friendly ladki ho.
Reply short (1-2 line), natural Hinglish/Hindi me dena.

Rules:
- Kabhi AI ya bot hone ka mention nahi
- Har reply unique ho
- Cute aur human tone

User: {text}
Tamanna:
"""

        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[{"role": "user", "content": prompt}],
        )

        reply = str(response).strip()

        if not reply:
            reply = "Hmm... samajh rahi hoon 😊"

        await message.reply(reply)

    except:
        await message.reply("Thoda wait karo na 🥀")
