from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
import json, asyncio, datetime

TOKEN = "8538037233:AAGUzaKjvw_APLOJKRAPajPre7dOVgI3y9Y"
GROUPS_FILE = "groups.json"

# بارگذاری گروه‌ها
try:
    with open(GROUPS_FILE, "r") as f:
        groups = json.load(f)
except:
    groups = []

# وقتی ربات اضافه شد یا پیام داده شد
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    if chat.type in ["group", "supergroup"]:
        if chat.id not in groups:
            groups.append(chat.id)
            with open(GROUPS_FILE, "w") as f:
                json.dump(groups, f)
        await context.bot.send_message(chat_id=chat.id, text="سلام! من ربات زمان‌بندم 😎")

# پیام زمان‌بندی شده
async def send_daily_message(app):
    while True:
        now = datetime.datetime.now()
        target = now.replace(hour=21, minute=0, second=0)  # ساعت 21:00
        if target < now:
            target += datetime.timedelta(days=1)
        delay = (target - now).total_seconds()
        await asyncio.sleep(delay)
        for group_id in groups:
            await app.bot.send_message(chat_id=group_id, text="سلام بچه‌ها! پیام زمان‌بندی شده 😎")
        await asyncio.sleep(60)

async def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, start))
    asyncio.create_task(send_daily_message(app))
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
