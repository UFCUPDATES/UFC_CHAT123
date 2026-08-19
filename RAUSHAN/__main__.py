import asyncio
import os
import threading
from flask import Flask

# Fix for Python 3.10+ / 3.14 event loop initialization
try:
    loop = asyncio.get_event_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

from RAUSHAN import LOGGER, AMBOT  # noqa: E402

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running"

def run_flask():
    # Dynamic port binding for Heroku/hosting environments
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)

async def run_bot():
    LOGGER.info("The PURVI CHAT BOT Started.")
    bot = AMBOT()
    await bot.start()
    # Keep bot running
    await asyncio.Event().wait()

def main():
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()

    asyncio.run(run_bot())

if __name__ == "__main__":
    main()
    
