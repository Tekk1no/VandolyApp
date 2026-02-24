import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo
from aiogram.utils.keyboard import ReplyKeyboardBuilder

# Вставь свой токен сюда
TOKEN = "8646634104:AAE0M4mmqO8SAX4kT3hEmsz8E9HxTmCbPjA"
# URL твоего будущего приложения (пока поставим заглушку)
WEB_APP_URL = "https://google.com" 

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    @dp.message(Command("start"))
    async def cmd_start(message: types.Message):
        # Создаем кнопку, которая открывает Web App
        builder = ReplyKeyboardBuilder()
        builder.add(types.KeyboardButton(
            text="Открыть Маркетплейс 🎮",
            web_app=WebAppInfo(url=WEB_APP_URL)
        ))

        await message.answer(
            "Привет! Добро пожаловать в Roblox Trade Hub.\n"
            "Нажми на кнопку ниже, чтобы посмотреть трейды!",
            reply_markup=builder.as_markup(resize_keyboard=True)
        )

    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")