from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

TOKEN = '8493962502:AAHT_YR4sbumlZTh0iDnhvpBuhS4GOoOHFQ'
CHANNEL_ID = '@Tamim1Tamim'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            keyboard = [
                [KeyboardButton("⬆️ UPLOAD FILE"), KeyboardButton("📁 MY FILE")],
                [KeyboardButton("➕ ADD CHANNEL"), KeyboardButton("➖ DEL CHANNEL")],
                [KeyboardButton("🗑️ DELETE FILE")],
                [KeyboardButton("📢 BROADCAST"), KeyboardButton("👥 TOTAL USER")],
                [KeyboardButton("🚫 BAN USER"), KeyboardButton("🔄 RE-VERIFY")]
            ]
            reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
            await update.message.reply_text("স্বাগতম! আপনার কাঙ্ক্ষিত ফাইলটি নিচে দেওয়া হলো।", reply_markup=reply_markup)
        else:
            await update.message.reply_text("ফাইলটি পেতে আগে আমাদের চ্যানেলে জয়েন করুন!")
    except Exception as e:
        await update.message.reply_text("সদস্যতা যাচাই করতে সমস্যা হচ্ছে।")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.run_polling()
        
