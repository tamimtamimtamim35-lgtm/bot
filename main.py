import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

API_TOKEN = '9030626445:AAFCo0Szm7CqaXOgrPtYJKQz-K0hN71ryf0'
CHANNEL_ID = '@Tamim1Tamim'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def get_main_keyboard():
    keyboard = [
        [InlineKeyboardButton(text="ভিজিট চ্যানেল", url=f"https://t.me/Tamim1Tamim")],
        [InlineKeyboardButton(text="হেল্প", callback_data="help_callback")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "স্বাগতম! নিচে দেওয়া বাটনগুলো ব্যবহার করুন:",
        reply_markup=get_main_keyboard()
    )

@dp.callback_query(F.data == "help_callback")
async def help_callback(callback: types.CallbackQuery):
    await callback.message.answer("এটি একটি বাটন টেস্ট। আপনার যা প্রয়োজন তা জানান!")
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
      
