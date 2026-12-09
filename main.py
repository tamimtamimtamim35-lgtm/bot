from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

TOKEN = '9030626445:AAGw4www7pyx3wDnV3kC7tuwPNoWNE32v7Y'
CHANNEL_ID = 7517326894

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            keyboard = [
                [KeyboardButton("⬆️ UPLOAD FILE"), KeyboardButton("📁 MY FILE")],
                [KeyboardButton("+ ADD CHANNEL"), KeyboardButton("— DEL CHANNEL")],
                [KeyboardButton("🗑️ DELETE FILE")],
                [KeyboardButton("📢 BROADCAST"), KeyboardButton("👥 TOTAL USER")],
                [KeyboardButton("🚫 BAN USER"), KeyboardButton("🔄 RE-VERIFY")]
            ]
            reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
            await update.message.reply_text("স্বাগতম! আপনার কাঙ্খিত ফাইলটি নিচে দেওয়া হলো।", reply_markup=reply_markup)
        else:
            await update.message.reply_text("ফাইলটি পেতে আগে আমাদের চ্যানেলে জয়েন করুন!")
    except Exception as e:
        await update.message.reply_text("সদস্যতা যাচাই করতে সমস্যা হচ্ছে।")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "⬆️ UPLOAD FILE":
        await update.message.reply_text("আপনি আপলোড ফাইল বাটন টিপেছেন।")
    elif text == "📁 MY FILE":
        await update.message.reply_text("আপনি মাই ফাইল বাটন টিপেছেন।")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), button_handler))
    application.run_polling()
    
