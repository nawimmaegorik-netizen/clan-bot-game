import asyncio
import json
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

user_state = load_data()

CHATS = {
    "войни": "https://t.me/+SxbEw83l5whkYTdi",
    "фармери": "https://t.me/+4qNl5I1mysIyODI6",
    "разведка": "https://t.me/+JpKbtPk8n843MTFi"
}

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⚔ Войни")],
        [KeyboardButton(text="🌾 Фармери")],
        [KeyboardButton(text="🕵️ Разведка")]
    ],
    resize_keyboard=True
)

confirm = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Да"), KeyboardButton(text="Нет")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Выбери фракцию:", reply_markup=menu)

@dp.message()
async def handler(message: types.Message):
    uid = str(message.from_user.id)
    text = (message.text or "").strip()

    roles = {
        "⚔ Войни": "войни",
        "🌾 Фармери": "фармери",
        "🕵️ Разведка": "разведка"
    }

    if user_state.get(uid) == "done":
        await message.answer("Ты уже получил доступ 👍")
        return

    if text in roles:
        user_state[uid] = roles[text]
        save_data(user_state)

        await message.answer(
            f"Ты выбрал: {text}\nПодтвердить?",
            reply_markup=confirm
        )
        return

    if text == "Нет":
        user_state.pop(uid, None)
        save_data(user_state)

        await message.answer("Ок 👍 выбери заново:", reply_markup=menu)
        return

    if text == "Да":
        role = user_state.get(uid)

        if not role:
            await message.answer("Сначала нажми /start")
            return

        await message.answer(
            f"Вот твой чат:\n{CHATS[role]}",
            reply_markup=ReplyKeyboardRemove()
        )

        user_state[uid] = "done"
        save_data(user_state)
        return

    await message.answer("Нажми /start и выбери фракцию 👇")

async def main():
    print("БОТ ЗАПУЩЕН")
    await dp.start_polling(bot)

asyncio.run(main())
