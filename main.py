from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, CallbackQueryHandler, filters
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

TOKEN = 'from telegram Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, CallbackQueryHandler, filters,
)

TOKEN = (
    "9030626445:AAGjEFUWu5vqN6qSQspbXXQiPzNh_puPJVo"
)
CHANNEL_ID = "@Tamim1Tamim"
OWNER_ID = 7517326894


async def is_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    try:
        member = await context.bot.get_chat_member(
            chat_id=CHANNEL_ID, user_id=update.effective_user.id
        )
        return member.status in [
            "member",
            "administrator",
            "creator",
        ]
    except Exception:
        return False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton(
                "⬆️ UPLOAD FILE", callback_data="upload"
            )
        ],
        [
            InlineKeyboardButton(
                "+ ADD CHANNEL", callback_data="add_channel"
            )
        ],
        [
            InlineKeyboardButton(
                "📂 MY FILE", callback_data="my_file"
            )
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "স্বাগতম! আপনার কাঙ্ক্ষিত ফাইলটি নিচে দেওয়া হলো।",
        reply_markup=reply_markup,
    )


async def button_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if not await is_member(update, context):
        await query.edit_message_text(
            f"এই ফিচারটি ব্যবহার করতে প্রথমে আমাদের চ্যানেলে জয়েন করুন: ({CHANNEL_ID})"
        )
        return

    if query.data == "upload":
        await query.edit_message_text(
            "ফাইল আপলোড করুন। ফাইলটি প্রসেস করে লিংক দেওয়া হবে।"
        )
    elif query.data == "add_channel":
        await query.edit_message_text(
            "চ্যানেল যোগ করার প্রক্রিয়া চালু হয়েছে। অনুগ্রহ করে আপনার চ্যানেলের ইউজারনেম পাঠান (যেমন: @ChannelUsername)"
        )
    elif query.data == "my_file":
        await query.edit_message_text(
            "এখনো কোনো ফাইল প্রসেস করা হয়নি।"
        )


async def handle_document(
    update: Update, context: ContextTypes.DEFAULT_TYPE
):
    if not await is_member(update, context):
        await update.message.reply_text(
            f"এই ফিচারটি ব্যবহার করতে প্রথমে আমাদের চ্যানেলে জয়েন করুন: ({CHANNEL_ID})"
        )
        return

    file_unique_id = update.message.document.file_unique_id
    await update.message.reply_text(
        f"ফাইলটি সফলভাবে প্রসেস করা হয়েছে!\nআপনার ফাইল আইডি: {file_unique_id}"
    )


if __name__ == "__main__":
    application = (
        ApplicationBuilder().token(TOKEN).build()
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        CallbackQueryHandler(button_handler)
    )
    application.add_handler(
        MessageHandler(
            filters.Document.ALL & ~filters.COMMAND,
            handle_document,
        )
    )

    application.run_polling()
    ' 
CHANNEL_ID = '@Tamim1Tamim' 
OWNER_ID = 7517326894 

async def is_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=update.effective_user.id)
        return member.status in ['member', 'administrator', 'creator']
    except Exception:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("⬆️ UPLOAD FILE", callback_data="upload")],
        [InlineKeyboardButton("+ ADD CHANNEL", callback_data="add_channel")],
        [InlineKeyboardButton("📂 MY FILE", callback_data="my_file")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("স্বাগতম! আপনার কাঙ্ক্ষিত ফাইলটি নিচে দেওয়া হলো।", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if not await is_member(update, context):
        await query.edit_message_text(f"এই ফিচারটি ব্যবহার করতে প্রথমে আমাদের চ্যানেলে জয়েন করুন: ({CHANNEL_ID})")
        return

    if query.data == "upload":
        await query.edit_message_text("ফাইল আপলোড করুন। ফাইলটি প্রসেস করে লিংক দেওয়া হবে।")
    elif query.data == "add_channel":
        await query.edit_message_text("চ্যানেল যোগ করার প্রক্রিয়া চালু হয়েছে। অনুগ্রহ করে আপনার চ্যানেলের ইউজারনেম পাঠান (যেমন: @ChannelUsername)")
    elif query.data == "my_file":
        await query.edit_message_text("এখনো কোনো ফাইল প্রসেস করা হয়নি।")

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_member(update, context):
        await update.message.reply_text(f"এই ফিচারটি ব্যবহার করতে প্রথমে আমাদের চ্যানেলে জয়েন করুন: ({CHANNEL_ID})")
        return

    file_unique_id = update.message.document.file_unique_id
    await update.message.reply_text(f"ফাইলটি সফলভাবে প্রসেস করা হয়েছে!\\nআপনার ফাইল আইডি: {file_unique_id}")

if name == 'main':
    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.Document.ALL & ~filters.COMMAND, handle_document))

    application.run_polling()
