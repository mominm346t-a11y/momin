import os
from flask import Flask
from threading import Thread
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@mim1037"

app_flask = Flask(__name__)
@app_flask.route('/')
def home():
    return "Bot is Running 24/7!"

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.effective_user:
        return
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)
        if member.status in ["member", "administrator", "creator"]:
            return
    except:
        pass
    # জয়েন করেনি, তাই মেসেজ ডিলিট + চ্যানেল জয়েন করতে বলো
    try:
        await update.message.delete()
    except:
        pass
    keyboard = [[InlineKeyboardButton("📢 চ্যানেলে জয়েন করো", url="https://t.me/mim1037")]]
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"👋 @{update.effective_user.username or update.effective_user.first_name} আগে আমাদের চ্যানেলে জয়েন করো, তারপর মেসেজ দাও! 👇",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def run_flask():
    app_flask.run(host="0.0.0.0", port=10000)

if __name__ == "__main__":
    Thread(target=run_flask, daemon=True).start()
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))
    print("Bot is Running 24/7!")
    app.run_polling()
