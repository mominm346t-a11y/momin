import os, time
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

def delete_after(msg, seconds=7):
    time.sleep(seconds)
    try:
        bot.delete_message(msg.chat.id, msg.message_id)
    except:
        pass

@bot.message_handler(func=lambda m: True, content_types=['text'])
def check_message(message):
    if message.text.startswith('/'):
        return
    if message.from_user.is_bot:
        return
    try:
        admin = bot.get_chat_member(message.chat.id, message.from_user.id)
        if admin.status in ["administrator", "creator"]:
            return
    except:
        pass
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
    sent = bot.send_message(message.chat.id, "আগে আমাদের চ্যানেলে জয়েন করুন 👇", reply_markup=markup)
    Thread(target=delete_after, args=(sent, 7), daemon=True).start()

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app_flask.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    Thread(target=run_flask, daemon=True).start()
    print("Bot is Running 24/7!")
    bot.infinity_polling()
