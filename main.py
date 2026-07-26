import os
import sys
import json
import random
import traceback

print("=== Starting bot script ===", flush=True)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
if not BOT_TOKEN:
    print("FATAL: BOT_TOKEN environment variable is missing!", flush=True)
    sys.exit(1)
else:
    print("BOT_TOKEN loaded, length:", len(BOT_TOKEN), flush=True)

import telebot
from telebot import types

FIREBASE_DB_URL = "https://planet-2fdf2-default-rtdb.firebaseio.com"
firebase_ready = False

try:
    import firebase_admin
    from firebase_admin import credentials, db

    firebase_cred_json = os.environ.get("FIREBASE_CRED_JSON")
    if not firebase_cred_json:
        print("WARNING: FIREBASE_CRED_JSON is missing, Firebase features disabled.", flush=True)
    else:
        cred_dict = json.loads(firebase_cred_json)
        cred = credentials.Certificate(cred_dict)
        firebase_admin.initialize_app(cred, {"databaseURL": FIREBASE_DB_URL})
        firebase_ready = True
        print("Firebase initialized successfully.", flush=True)
except Exception as e:
    print("ERROR initializing Firebase:", str(e), flush=True)
    traceback.print_exc()

GAME_URL = "https://w-pang-mr.github.io/Snake-game/"  # لینک بازی خودت رو اینجا بذار

bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(
        text="🪐 باز کردن بازی",
        web_app=types.WebAppInfo(url=GAME_URL)
    ))
    bot.send_message(
        message.chat.id,
        "سلام! به بازی سیاره‌خور خوش اومدی 🪐\nبرای شروع بازی روی دکمه‌ی زیر بزن:",
        reply_markup=markup
    )


print("=== Bot setup complete, starting polling ===", flush=True)

try:
    bot.infinity_polling()
except Exception as e:
    print("FATAL: polling crashed:", str(e), flush=True)
    traceback.print_exc()
