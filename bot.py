from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

CHANNEL_ID = '@Tamim1Tamim' # আপনার চ্যানেলের ইউজারনেম

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            await update.message.reply_text("স্বাগতম! আপনার কাঙ্খিত ফাইলটি নিচে দেওয়া হলো।")
        else:
            await update.message.reply_text("ফাইলটি পেতে আগে আমাদের চ্যানেলে জয়েন করুন।")
    except Exception as e:
        await update.message.reply_text("সদস্যতা যাচাই করতে সমস্যা হচ্ছে।")

if name == 'main':
    application = ApplicationBuilder().token('9200750760:AAG5MejppbArOkmfxG4iTP2FzKqjEXNLcp8:AAFpRUAzSF62Fu98H4hmT2iHN77FcWElz8l').build()
    application.add_handler(CommandHandler('start', start))
    application.run_polling()
