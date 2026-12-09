from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from telegram.ext import (
    ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters)

TOKEN = '9030626445:AAH7mR53u3u37wLTAhQBqk4fNMPQNagCvwE'
CHANNEL_ID = '@Tamim1Tamim' # আপনার চ্যানেলের ইউজারনেম
OWNER_ID = 7517326894# আপনার টেলিগ্রাম আইডি

async def is_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=update.effective_user.id)
        return member.status in ['member', 'administrator', 'creator']
    except Exception:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_member(update, context):
        await update.message.reply_text("ফাইলটি পেতে আগে আমাদের চ্যানেলে জয়েন করুন!")
        return

    keyboard = [
        [KeyboardButton("⬆️ UPLOAD FILE"), KeyboardButton("📁 MY FILE")],
        [KeyboardButton("+ ADD CHANNEL"), KeyboardButton("— DEL CHANNEL")],
        [KeyboardButton("🗑️ DELETE FILE")],
        [KeyboardButton("📢 BROADCAST"), KeyboardButton("👥 TOTAL USER")],
        [KeyboardButton("🚫 BAN USER"), KeyboardButton("🔄 RE-VERIFY")]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "স্বাগতম! আপনার কাঙ্খিত ফাইলটি নিচে দেওয়া হলো।", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    # মালিকানাধীন চেক
    if user_id != OWNER_ID:
        return

    if not await is_member(update, context):
        await update.message.reply_text(
            "এই ফিচারটি ব্যবহার করতে প্রথমে আমাদের চ্যানেলে জয়েন করুন!")
        return

    text = update.message.text
    if text == "⬆️ UPLOAD FILE":
        await update.message.reply_text(
            "ফাইল আপলোড করুন। ফাইলটি প্রসেস করে লিঙ্ক দেওয়া হবে।")
    elif text == "📁 MY FILE":
        await update.message.reply_text(
            "আপনার সংরক্ষিত ফাইলগুলোর তালিকা এখানে দেখানো হবে।")
    elif text == "+ ADD CHANNEL":
        await update.message.reply_text(
            "চ্যানেল যোগ করার প্রক্রিয়া চালু হয়েছে।")
    elif text == "— DEL CHANNEL":
        await update.message.reply_text(
            "চ্যানেল ডিলিট করার প্রক্রিয়া চালু হয়েছে।")
    elif text == "🗑️ DELETE FILE":
        await update.message.reply_text(
            "ফাইল ডিলিট করার জন্য ফাইলের আইডি পাঠান।")
    elif text == "📢 BROADCAST":
        await update.message.reply_text(
            "ব্রডকাস্ট মেসেজটি লিখুন।")
    elif text == "👥 TOTAL USER":
        await update.message.reply_text(
            "বট ব্যবহারকারী মোট সদস্যের সংখ্যা।")
    elif text == "🚫 BAN USER":
        await update.message.reply_text(
            "ব্যান করার জন্য ইউজারের আইডি পাঠান।")
    elif text == "🔄 RE-VERIFY":
        await update.message.reply_text(
            "আপনার সদস্য পদ নতুন করে যাচাই করা হয়েছে।")

async def file_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.effective_user.id != OWNER_ID:
        return

    await update.message.reply_text(
        "ফাইলটি সফলভাবে গ্রহণ করা হয়েছে! ফাইল লিঙ্ক: [সংরক্ষিত ফাইল]")

if name == 'main':
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), button_handler))
    application.add_handler(MessageHandler(filters.PHOTO | filters.Document.ALL | filters.VIDEO, file_handler))
    application.run_polling()
