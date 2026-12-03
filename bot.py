import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, CallbackQueryHandler

TOKEN = '9108638283:AAEHoM78xml8BVMkdYvyWLBB63MII3xlek4'
CHANNEL_ID = '@Tamim1Tamim'

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Join Channel", url="https://t.me/Tamim1Tamim")],
        [InlineKeyboardButton("Verify Membership", callback_data='verify')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        'ফাইলটি পেতে প্রথমে আমাদের চ্যানেলে জয়েন করুন এবং নিচে ভেরিফাই বাটনে চাপ দিন:',
        reply_markup=reply_markup
    )

async def check_membership(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            await query.edit_message_text(text="ধন্যবাদ! আপনার ভেরিফিকেশন সফল হয়েছে। এই নিন আপনার কাঙ্ক্ষিত ফাইল।")
        else:
            await query.edit_message_text(text="আপনি এখনো চ্যানেলে জয়েন করেননি। দয়া করে জয়েন করে আবার চেষ্টা করুন।")
    except Exception as e:
        await query.edit_message_text(text="ভেরিফিকেশন করতে সমস্যা হচ্ছে। নিশ্চিত করুন বটি চ্যানেলে অ্যাডমিন হিসেবে আছে।")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    
    start_handler = CommandHandler('start', start)
    verify_handler = CallbackQueryHandler(check_membership, pattern='verify')
    
    application.add_handler(start_handler)
    application.add_handler(verify_handler)
    
    application.run_polling()
    
