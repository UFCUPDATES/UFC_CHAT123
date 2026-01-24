import asyncio
import threading
from flask import Flask

# ✅ Fix for Python 3.12+ / 3.14: ensure event loop exists before pyrogram import side-effects
try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

from RAUSHAN import LOGGER, AMBOT  # noqa: E402

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running"

def run_flask():
    # ✅ disable reloader, otherwise it spawns extra process and breaks bot
    app.run(host="0.0.0.0", port=8000, debug=False, use_reloader=False)

async def run_bot():
    LOGGER.info("The PURVI CHAT BOT Started.")
    bot = AMBOT()
    await bot.start()
    # keep bot alive
    await asyncio.Event().wait()

def main():
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    asyncio.run(run_bot())

if __name__ == "__main__":
    main()
