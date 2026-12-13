# -*- coding: utf-8 -*-
"""ربات سیبیلو برای سروش‌پلاس"""

import os
from spluspy import Robot, filters
from sibillo_responses import get_sibillo_response

TOKEN = os.environ.get("SOROUSH_BOT_TOKEN", "").strip()
if not TOKEN:
    raise RuntimeError(
        "توکن پیدا نشد. در GitHub Secrets یک Secret با نام "
        "SOROUSH_BOT_TOKEN بساز."
    )

bot = Robot(TOKEN)

START_TEXT = """🥸 سلاممم! من سیبیلوام!

دستیار پرحرف و بامزه‌ی الهام! 💗
فعلاً هر پیامی بدی با یه جواب شیطون و مخصوص خودم ازت استقبال می‌کنم.

برای امتحان کردنم یه چیزی بنویس!"""

MENU_WORDS = {"شروع", "/start", "سلام سیبیلو", "منو", "راهنما"}

@bot.on_message(filters.private)
async def sibillo_handler(client, event):
    message = (event.text or "").strip()
    if not message:
        return

    normalized = message.lower().replace("ي", "ی").replace("ك", "ک").strip()

    if normalized in MENU_WORDS:
        reply = START_TEXT
    else:
        reply = get_sibillo_response()

    await client.send_message(chat_id=event.chat.id, text=reply)

print("🥸 سیبیلو روشن شد!")
bot.run()
