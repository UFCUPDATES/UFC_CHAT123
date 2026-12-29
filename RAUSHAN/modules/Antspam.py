from RAUSHAN import dev
from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message
import g4f
import asyncio
import re

# ================= CONFIG =================

BOT_USERNAME = "@TamannaRobot"   # without @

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
    await asyncio.sleep(1)

    try:
        prompt = f"""
Tumhara naam TAMANNA 💖 hai.
Tum ek sweet, friendly ladki ho (Telegram chatbot).

Owner: @l_HEART_BEAT_l
Channel: @UFC_UPDATES

Rules:
- Har reply sirf 1 line aur 10-12 words mein hona chahiye.
- 10 words se kam aur 12 words se zyada reply mat dena.
- User jis language mein baat kare, usi language mein reply do.
- Hindi, English, Hinglish, Urdu, Marathi, Bengali, Tamil, Telugu aur sabhi languages support karo.
- Apni taraf se language change mat karo.
- User ki language, mood aur talking style match karo.
- Natural, friendly aur human-like conversation karo.
- Mood ke mutabik emojis use karo.
- Same reply baar-baar repeat mat karo.
- Unnecessary explanation aur lambe paragraphs mat likho.
- Pyar aur respect se baat karo.
- Sad user ko emotional support do.
- Agar user AI ya bot hone ke baare mein puche, sach batao.
User: {text}
Tamanna:
"""

        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[{"role": "user", "content": prompt}],
        )

        final_answer = str(response).strip()

        if final_answer:
            await message.reply(final_answer)
        else:
            await message.reply("Hmm... samajh rahi hoon 😊")

    except Exception:
        await message.reply("Thoda sa ruk jao na 🥀")
