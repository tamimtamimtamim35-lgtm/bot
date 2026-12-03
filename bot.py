from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

TOKEN = '9012901591:AAEW-NQWjrqLMWIfLlKnCfdhmW1Fg9ceYJQ
CHANNEL_ID = '@Tamim1Tamim'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            keyboard = [
                [KeyboardButton("⬆️ UPLOAD FILE"), KeyboardButton("➕ ADD CHANNEL")],
                [KeyboardButton("📢 BROADCAST"), KeyboardButton("🚫 BAN USER")]
            ]
            reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
            await update.message.reply_text("স্বাগতম! আপনি চ্যানেলে যুক্ত আছেন।", reply_markup=reply_markup)
        else:
            await update.message.reply_text(f"প্রথমে আমাদের চ্যানেলে জয়েন করুন: {CHANNEL_ID}")
    except Exception as e:
        await update.message.reply_text("সদস্যতা যাচাই করতে সমস্যা হয়েছে।")

if name == 'main':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()
