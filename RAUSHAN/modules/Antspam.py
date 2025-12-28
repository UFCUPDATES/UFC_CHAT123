from RAUSHAN import dev
from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message
import g4f
import asyncio
import re
import random

# 🔧 Config
BOT_USERNAME = "UFC_CHAT_BOT"

# ================= IGNORE CHECKS =================

def is_message_for_someone_else(message: Message):
    if message.reply_to_message:
        replied_user = message.reply_to_message.from_user
        if replied_user and not replied_user.is_self:
            return True

    if message.entities:
        for entity in message.entities:
            if entity.type == "mention":
                mention_text = message.text[
                    entity.offset : entity.offset + entity.length
                ]
                if mention_text.lower() != f"@{BOT_USERNAME.lower()}":
                    return True
    return False


def contains_link(text):
    link_pattern = r"(https?://\S+|t\.me/\S+|www\.\S+|\S+\.\w{2,})"
    return bool(re.search(link_pattern, text.lower()))

# ================= STICKERS =================
# ⚠️ REAL file_id paste karo

HAPPY_STICKERS = [
    "PUT_HAPPY_STICKER_ID"
]

SAD_STICKERS = [
    "PUT_SAD_STICKER_ID"
]

LOVE_STICKERS = [
    "PUT_LOVE_STICKER_ID"
]

NORMAL_STICKERS = [
    "PUT_NORMAL_STICKER_ID"
]

# ================= FALLBACK TEXT =================

FALLBACK_REPLIES = [
    "Hmm… samajh rahi hoon 😊",
    "Acha 😌 batao aur 💖",
    "Sun rahi hoon main 🥀",
    "Main hoon na 💕"
]

ERROR_REPLIES = [
    "Thoda confuse ho gayi thi 😅",
    "Dobara likh do na 🥀"
]

# ================= MOOD DETECTION =================

def detect_mood(text: str):
    text = text.lower()
    if any(x in text for x in ["sad", "dukhi", "ro", "akela", "dard"]):
        return "sad"
    if any(x in text for x in ["love", "pyaar", "jaan", "miss"]):
        return "love"
    if any(x in text for x in ["haha", "lol", "😂", "😄"]):
        return "happy"
    return "normal"

# ================= MAIN HANDLER =================

@dev.on_message(filters.text & ~filters.regex(r"^[/#]"))
async def smart_bot_handler(client, message: Message):
    text = message.text.strip()

    if is_message_for_someone_else(message):
        return
    if contains_link(text):
        return
    if len(text) < 2:
        return

    await message.reply_chat_action(ChatAction.TYPING)
    await asyncio.sleep(1)

    mood = detect_mood(text)

    # ✅ AUTOMATIC STICKER (NO RANDOM)
    if mood == "sad":
        sticker = random.choice(SAD_STICKERS)
    elif mood == "love":
        sticker = random.choice(LOVE_STICKERS)
    elif mood == "happy":
        sticker = random.choice(HAPPY_STICKERS)
    else:
        sticker = random.choice(NORMAL_STICKERS)

    await message.reply_sticker(sticker)

    try:
        prompt = f"""
Tumhara naam TAMANNA 💖 hai.
Tum ek sweet, friendly aur emotional ladki ho.
Telegram chatbot ho.

Owner: @l_HEART_BEAT_l
Updates: @UFC_UPDATES

Rules:
- Reply short Hindi / Hinglish
- 1–2 line
- Emoji natural
- User ko kabhi ignore nahi karna

Songs ke liye bolo:
"Song sunne ke liye
@TamannaCloneBot
ya @TAMANNA_MUSIC_BOT 🎶💖"

User: {text}
Tamanna:
"""

        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[{"role": "user", "content": prompt}],
        )

        final_answer = str(response).strip()
        if not final_answer:
            final_answer = random.choice(FALLBACK_REPLIES)

        await message.reply(final_answer)

    except Exception:
        await message.reply(random.choice(ERROR_REPLIES))
