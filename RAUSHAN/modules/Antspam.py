from RAUSHAN import dev
from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message
from g4f.client import AsyncClient
import asyncio
import re
import random
from config import STICKER

# ================= CONFIG =================

BOT_USERNAME = "TamannaRobot"   # without @
ai = AsyncClient()

# ================= IGNORE CHECKS =================

def is_message_for_someone_else(message: Message):
    # Reply kisi aur ko ho
    if message.reply_to_message:
        replied_user = message.reply_to_message.from_user
        if replied_user and not replied_user.is_self:
            return True

    # Mention kisi aur ka ho
    if message.entities and message.text:
        for entity in message.entities:
            if str(entity.type) == "MessageEntityType.MENTION" or entity.type == "mention":
                mention_text = message.text[entity.offset: entity.offset + entity.length]
                if mention_text.lower() != f"@{BOT_USERNAME.lower()}":
                    return True
    return False


def contains_link(text: str):
    link_pattern = r"(https?://\S+|t\.me/\S+|www\.\S+|\S+\.\w{2,})"
    return bool(re.search(link_pattern, text.lower()))


# ================= MAIN HANDLER =================

@dev.on_message(filters.text & ~filters.regex(r"^[/#]"))
async def smart_bot_handler(client, message: Message):
    text = message.text.strip()

    if not text:
        return

    if is_message_for_someone_else(message):
        return

    if contains_link(text):
        return

    if len(text) < 2:
        return

    await message.reply_chat_action(ChatAction.TYPING)

    try:
        prompt = f"""
Tumhara naam TAMANNA 💖 hai.
Tum ek sweet, friendly ladki ho (Telegram chatbot).

Owner: @l_HEART_BEAT_l
Channel: @UFC_UPDATES

Rules:
- Har msg ka short (1 line) Hindi/Hinglish reply 😊
- Natural emoji use karo 💖🥀
- Reply repeat na ho
- Pyar aur respect se baat karo
- Sad user ko support do

Kabhi AI ya bot hone ka zikr nahi.

User: {text}
Tamanna:
"""

        response = await asyncio.wait_for(
            ai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
            ),
            timeout=15,
        )

        final_answer = (response.choices[0].message.content or "").strip()

        if final_answer:
            await message.reply(final_answer)
        else:
            await message.reply("Hmm... samajh rahi hoon 😊")

    except Exception:
        await message.reply("Thoda sa ruk jao na 🥀")


# ================= STICKER REPLY =================

# Users ke stickers emoji ke hisaab se yaad rakhta hai (restart pe reset)
learned = {}


@dev.on_message(filters.sticker & ~filters.bot)
async def sticker_reply(client, message: Message):
    if is_message_for_someone_else(message):
        return

    sticker = message.sticker
    saved = learned.setdefault(sticker.emoji or "", [])

    # Same emoji wala dusra sticker, warna random
    choices = [s for s in saved if s != sticker.file_id] or STICKER

    if sticker.file_id not in saved:
        saved.append(sticker.file_id)
        del saved[:-20]

    try:
        await message.reply_sticker(random.choice(choices))
    except Exception as e:
        print(f"Sticker reply error: {e}")
