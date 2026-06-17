from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import os

TOKEN = os.environ["TOKEN"]

async def timer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.now()

    days_ahead = 2 - now.weekday()

    if days_ahead < 0 or (days_ahead == 0 and now.hour >= 20):
        days_ahead += 7

    target = (now + timedelta(days=days_ahead)).replace(
        hour=20,
        minute=0,
        second=0,
        microsecond=0
    )

    remain = target - now

    days = remain.days
    hours = remain.seconds // 3600
    minutes = (remain.seconds % 3600) // 60

    await update.message.reply_text(
        f"⏳ {days} روز، {hours} ساعت و {minutes} دقیقه تا چهارشنبه ساعت ۸ شب مانده."
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("timer", timer))
app.run_polling()