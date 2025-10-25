from RAUSHAN import dev
from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message
import g4f
import asyncio
import re
import random

# 🔧 Config
BOT_USERNAME = "UFC_CHAT_BOT"  # without @
BOT_OWNER = "@l_HEART_BEAT_l"
BOT_NAME = "TAMANNA"

# Sticker & GIF lists
STICKERS_HAPPY = ["CAACAgIAAxkBAAEBFxxg1b6e2XJ3yOqV7A6J5x7vI3tpQQACJwADVp29Cmh4lF3sF9yVCgQ"]
STICKERS_SAD = ["CAACAgIAAxkBAAEBFxyA1b6lY3JqL9V7A6J5x8vI3tqQQACJwADVp29Cmj9lF3sF9yVCgQ"]
STICKERS_LOVE = ["CAACAgIAAxkBAAEBFxyB1b6mY4KJrL9V7A6J5x9vI3trQQACJwADVp29Cmj0lF3sF9yVCgQ"]

GIFS_HAPPY = ["https://media.giphy.com/media/1zSz5MVwWg5kF1u9vD/giphy.gif"]
GIFS_SAD = ["https://media.giphy.com/media/d2lcHJTG5Tscg/giphy.gif"]
GIFS_LOVE = ["https://media.giphy.com/media/3o6gbbuLW76jkt8vIc/giphy.gif"]

# ❌ Ignore if replying to or mentioning someone else
def is_message_for_someone_else(message: Message):
    if message.reply_to_message:
        replied_user = message.reply_to_message.from_user
        if replied_user and not replied_user.is_self:
            return True
    if message.entities:
        for entity in message.entities:
            if entity.type == "mention":
                mention_text = message.text[entity.offset : entity.offset + entity.length]
                if mention_text.lower() != f"@{BOT_USERNAME.lower()}":
                    return True
    return False

# ❌ Ignore if message contains a link
def contains_link(text):
    link_pattern = r"(https?://\S+|t\.me/\S+|www\.\S+|\S+\.\w{2,})"
    return bool(re.search(link_pattern, text.lower()))

# Pick sticker or GIF based on mood
def pick_media(text):
    text_lower = text.lower()
    if any(word in text_lower for word in ["happy", "smile", "fun", "lol", "hahaha"]):
        return random.choice(STICKERS_HAPPY + GIFS_HAPPY)
    elif any(word in text_lower for word in ["sad", "cry", "tanha", "dard", "miss"]):
        return random.choice(STICKERS_SAD + GIFS_SAD)
    elif any(word in text_lower for word in ["love", "pyaar", "heart", "❤️", "💕"]):
        return random.choice(STICKERS_LOVE + GIFS_LOVE)
    else:
        return random.choice(STICKERS_HAPPY + STICKERS_SAD + STICKERS_LOVE + GIFS_HAPPY + GIFS_SAD + GIFS_LOVE)

# Add friendly emojis
def add_emojis(text):
    emojis = ["😊", "🥰", "😂", "😢", "❤️", "💫", "🥳", "😎"]
    return text + " " + random.choice(emojis)

# ✅ Fully interactive Auto Reply Handler
@dev.on_message(filters.text & ~filters.regex(r"^[/#]"))
async def smart_bot_handler(client, message: Message):
    if is_message_for_someone_else(message):
        return
    if contains_link(message.text):
        return

    # Human-like typing delay
    await message.reply_chat_action(ChatAction.TYPING)
    await asyncio.sleep(random.uniform(1.0, 2.5))

    try:
        prompt = f"""
Tum ek real ladki ho. Har reply chhoti aur friendly Hindi mein do. Sirf 1-2 line likho, repeat na ho. Har message ke liye 2-3 alag reply options do. Thoda emoji bhi add karo. Bot ka naam TAMANNA hai aur owner @l_HEART_BEAT_l hai.

User: {message.text}
Espro:
"""
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[{"role": "user", "content": prompt}],
        )
        final_answers = [line.strip() for line in response.split("\n") if line.strip()]

        if final_answers:
            # Pick random GPT reply + add emoji
            reply_text = add_emojis(random.choice(final_answers))
            # Append bot & owner info
            reply_text += f"\n\n🤖 Bot: {BOT_NAME}\n👤 Owner: {BOT_OWNER}"
            await message.reply(reply_text)

            # Send sticker or GIF
            media = pick_media(message.text)
            if media.startswith("https://"):
                await message.reply_animation(media)
            else:
                await message.reply_sticker(media)

        else:
            await message.reply("😓 Mujhe jawab nahi mila...")

    except Exception as e:
        await message.reply("😓 Error:\n" + str(e))
