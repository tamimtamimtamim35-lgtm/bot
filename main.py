import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

API_TOKEN = '9030626445:AAFCo0Szm7CqaXOgrPtYJKQz-K0hN71ryf0'
ADMIN_ID = 7517326894  # আপনার টেলিগ্রাম আইডি

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def get_admin_keyboard():
    keyboard = [
        [
            InlineKeyboardButton(text="📁 ফাইল ম্যানেজমেন্ট", callback_data="manage_files"),
            InlineKeyboardButton(text="👥 ইউজার লিস্ট", callback_data="view_users"),
        ],
        [
            InlineKeyboardButton(text="📢 ব্রডকাস্ট", callback_data="broadcast_msg")
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("এই বটের কার্যক্রম শুধুমাত্র অনুমোদিত অ্যাডমিনের জন্য")
        return
    await message.answer(
        "স্বাগতম অ্যাডমিন! আপনার কন্ট্রোল প্যানেল:",
        reply_markup=get_admin_keyboard()
    )

@dp.callback_query(F.data == "manage_files")
async def manage_files(callback: types.CallbackQuery):
    await callback.message.answer("ফাইল আপলোড এবং ডিলিট করার অপশন এখানে থাকবে।")
    await callback.answer()

@dp.callback_query(F.data == "view_users")
async def view_users(callback: types.CallbackQuery):
    await callback.message.answer("মোট রেজিস্টার্ড ইউজারের তালিকা এখানে শো করবে।")
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())
