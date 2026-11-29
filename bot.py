from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # এখানে আপনার চ্যানেলের নাম এবং লিংক দিন
    keyboard = [
        [
            InlineKeyboardButton("Channel 1", url="https://t.me/Tamim1Tamim"),
            InlineKeyboardButton("Channel 2", url="https://t.me/Tamim20Tamim")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('স্বাগতম! চ্যানেলগুলোতে জয়েন করুন:', reply_markup=reply_markup)

if name == 'main':
    # '9200750760:AAFpRUAzSF62Fu98H4hmT2iHN77fCwElz8I' এর জায়গায় আপনার বোটের টোকেনটি বসান
    application = ApplicationBuilder().token('YOUR_BOT_TOKEN').build()
    application.add_handler(CommandHandler('start', start))
    application.run_polling()
  
