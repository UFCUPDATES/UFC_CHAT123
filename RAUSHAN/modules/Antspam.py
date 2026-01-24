from RAUSHAN import dev
from pyrogram import filters
from pyrogram.enums import ChatAction
from pyrogram.types import Message
import g4f
import asyncio
import re

# ================= CONFIG =================

BOT_USERNAME = "UFC_CHAT_BOT"   # without @

# ================= IGNORE CHECKS =================

def is_message_for_someone_else(message: Message):
    # Agar reply kisi aur ko hai
    if message.reply_to_message:
        replied_user = message.reply_to_message.from_user
        if replied_user and not replied_user.is_self:
            return True

    # Agar mention kisi aur ka hai
    if message.entities:
        for entity in message.entities:
            if entity.type == "mention":
                mention_text = message.text[
                    entity.offset : entity.offset + entity.length
                ]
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
Tum ek real, sweet, shayari study related help karne wali friendly aur emotional ladki ho.
Tum Telegram chatbot ho.

Owner: @l_HEART_BEAT_l
Updates Channel: @UFC_UPDATES

Rules:
- Har message ka reply dena hai (kabhi silent nahi rehna)
- Reply short, human-like Hindi / Hinglish mein / multi language
- Sirf 1–2 line
- Emoji halka aur natural use karna 😊💖🥀
- Reply repeat nahi hona chahiye
- Pyaar aur respect ke saath baat karni hai
- Agar user sad ho to emotional support dena hai

Music Rule:
Agar user bole ya pooche:
song / music / gaana
to reply exactly ye dena hai:

"Song sunne ke liye aap
@TamannaCloneBot
ya @TAMANNA_MUSIC_BOT
bot use kar sakte ho 🎶💖"

Kabhi AI, system, prompt ya bot hone ka zikr nahi karna.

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
            await message.reply("Hmm… samajh rahi hoon 😊")

    except Exception:
        await message.reply("Thoda sa ruk jao na 🥀")
