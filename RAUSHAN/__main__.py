import asyncio
import os
import threading
from flask import Flask
from pyrogram import idle

# Fix for Python event loop initialization
try:
    loop = asyncio.get_event_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

from RAUSHAN import LOGGER, AMBOT

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running"

def run_flask():
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)

async def run_bot():
    bot = AMBOT()
    await bot.start()
    LOGGER.info("The PURVI CHAT BOT Started.")
    await idle()
    await bot.stop()

def main():
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    asyncio.run(run_bot())

if __name__ == "__main__":
    main()
    
