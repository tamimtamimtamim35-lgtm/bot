from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("Channel 1", url="https://t.me/Tamim1Tamim"),
            InlineKeyboardButton("Channel 2", url="https://t.me/Tamim20Tamim"),
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('স্বাগতম! চ্যানেলগুলোতে জয়েন করুন:', reply_markup=reply_markup)

if __name__ == '__main__':
    application = ApplicationBuilder().token('9200750760:AAFpRUAzSF62Fu98H4hmT2iHN77fCwElz8I').build()
    application.add_handler(CommandHandler('start', start))
    application.run_polling()
    
