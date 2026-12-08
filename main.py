import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

API_TOKEN = '9030626445:AAFCo0Szm7CqaXOgrPtYJKQz-K0hN71ryf0'
CHANNEL_ID = '@Tamim1Tamim'
ADMIN_ID = 123456789  # আপনার টেলিগ্রাম আইডি এখানে দিন

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def get_main_keyboard(is_admin=False):
    keyboard = [
        [InlineKeyboardButton(text="ভিজিট চ্যানেল", url=f"https://t.me/Tamim1Tamim")],
        [InlineKeyboardButton(text="ফাইল আপলোড", callback_data="upload_file")],
        [InlineKeyboardButton(text="আমার ফাইল", callback_data="my_files")],
        [InlineKeyboardButton(text="হেল্প", callback_data="help_callback")]
    ]
    if is_admin:
        keyboard.append([InlineKeyboardButton(text="📊 মোট ইউজার", callback_data="count_users")])
    return InlineKeyboardMarkup(inline_keyboard=keyboard)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    is_admin = message.from_user.id == ADMIN_ID
    await message.answer(
        "স্বাগতম! আপনার প্রয়োজনীয় অপশনটি বেছে নিন:",
        reply_markup=get_main_keyboard(is_admin)
    )

@dp.callback_query(F.data == "upload_file")
async def upload_file(callback: types.CallbackQuery):
    await callback.message.answer("ফাইল আপলোড করার জন্য ফাইলটি এখানে পাঠান।")
    await callback.answer()

@dp.callback_query(F.data == "my_files")
async def my_files(callback: types.CallbackQuery):
    await callback.message.answer("আপনার কোনো সংরক্ষিত ফাইল নেই।")
    await callback.answer()

@dp.callback_query(F.data == "help_callback")
async def help_callback(callback: types.CallbackQuery):
    await callback.message.answer("সহায়তার জন্য অ্যাডমিনের সাথে যোগাযোগ করুন।")
    await callback.answer()

@dp.callback_query(F.data == "count_users")
async def count_users(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("এই অপশনটি শুধুমাত্র অ্যাডমিনের জন্য।", show_alert=True)
        return
    # এখানে ইউজার কাউন্ট লজিক বসবে
    await callback.message.answer("মোট ইউজারের সংখ্যা: ১ জন (টেস্ট)")
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    
