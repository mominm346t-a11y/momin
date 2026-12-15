import os
from flask import Flask
from threading import Thread
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@mim1037"

bot = telebot.TeleBot(BOT_TOKEN)
app_flask = Flask(__name__)

@app_flask.route('/')
def home():
    return "Bot is Running 24/7!"

@bot.message_handler(func=lambda m: True, content_types=['text'])
def check_message(message):
    if message.text.startswith('/'):
        return
    try:
        member = bot.get_chat_member(CHANNEL, message.from_user.id)
        if member.status in ["member", "administrator", "creator"]:
            return
    except:
        pass
    try:
        bot.delete_message(message.chat.id, message.message_id)
    except:
        pass
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📢 চ্যানেলে জয়েন করো", url="https://t.me/mim1037"))
    bot.send_message(message.chat.id, "আগে আমাদের চ্যানেলে জয়েন করুন 👇", reply_markup=markup)

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    Thread(target=run_flask, daemon=True).start()
    print("Bot is Running 24/7!")
    bot.infinity_polling()
