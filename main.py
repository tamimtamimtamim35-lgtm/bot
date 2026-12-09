    import logging
import os
from datetime import datetime, timezone
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ==========================================
# কনফিগারেশন (প্রয়োজন অনুযায়ী পরিবর্তন করুন)
# ==========================================
BOT_TOKEN = (os.getenv("9030626445:AAE1vE___C2AgG2xXT7yt7ABHR_CKWhvFtI") or 9030626445:AAE1vE___C2AgG2xXT7yt7ABHR_CKWhvFtI or "").strip()
OWNER_USER_ID = 7517326894  # এখানে আপনার Telegram User ID বসান
MY_CHANNEL_LINK = "https://t.me/Tamim1Tamim"  # এখানে আপনার চ্যানেলের লিংক বসান

# সংরক্ষিত ফাইল ও চ্যানেলের তথ্য
UPLOADED_FILES: dict[str, dict] = {}
CONNECTED_CHANNELS: list[str] = []


def is_owner(user_id: int | None) -> bool:
    """সার্ভার পর্যায়ে শুধুমাত্র Owner যাচাই করে।"""
    return user_id is not None and int(user_id) == int(OWNER_USER_ID)


async def deny_access_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """অননুমোদিত ইউজারকে Access Denied মেসেজ পাঠায়।"""
    text = "⛔ Access Denied! শুধুমাত্র বটের Owner এই বটটি ব্যবহার করতে পারবেন।"
    if update.callback_query:
        await update.callback_query.answer("Access Denied!", show_alert=True)
        try:
            await update.callback_query.edit_message_text(text)
        except Exception:
            if update.effective_message:
                await update.effective_message.reply_text(text)
    elif update.message:
        await update.message.reply_text(text)


def format_file_size(size_bytes: int | None) -> str:
    """বাইটকে পাঠযোগ্য সাইজে (B, KB, MB, GB) রূপান্তর করে।"""
    if size_bytes is None or size_bytes < 0:
        return "Unknown"
    if size_bytes < 1024:
        return f"{size_bytes} B"
    units = ["KB", "MB", "GB", "TB"]
    size = float(size_bytes)
    for unit in units:
        size /= 1024.0
        if size < 1024.0 or unit == units[-1]:
            return f"{size:.2f} {unit}"
    return f"{size_bytes} B"


def get_channel_url(link: str) -> str:
    """চ্যানেলের লিংক বৈধ https:// URL হিসেবে নিশ্চিত করে।"""
    cleaned = (link or "").strip()
    if cleaned.startswith("@"):
        return f"https://t.me/{cleaned.lstrip('@')}"
    if cleaned.startswith("http://") or cleaned.startswith("https://"):
        return cleaned
    return "https://t.me/YourChannel"


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """মেইন মেনুর সব বাটন তৈরি করে।"""
    keyboard = [
        [
            InlineKeyboardButton("⬆️ Upload File", callback_data="upload"),
            InlineKeyboardButton("📁 My File", callback_data="my_file"),
        ],
        [
            InlineKeyboardButton("+ Add Channel", callback_data="add_channel"),
            InlineKeyboardButton("📢 Channel", url=get_channel_url(MY_CHANNEL_LINK)),
        ],
        [
            InlineKeyboardButton("❓ Help", callback_data="help"),
            InlineKeyboardButton("🔄 Start", callback_data="start_menu"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def back_keyboard() -> InlineKeyboardMarkup:
    """Back ও Start বাটনসহ কিবোর্ড তৈরি করে।"""
    keyboard = [
        [
            InlineKeyboardButton("⬅️ Back", callback_data="back"),
            InlineKeyboardButton("🔄 Start", callback_data="start_menu"),
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def extract_file_info(message) -> dict | None:
    """ছবি, ভিডিও, ডকুমেন্ট, অডিও, ভয়েস বা অ্যানিমেশন থেকে ফাইলের তথ্য বের করে।"""
    if message.document:
        doc = message.document
        return {
            "type": "Document",
            "name": doc.file_name or f"document_{doc.file_unique_id}",
            "size": doc.file_size,
            "file_id": doc.file_id,
            "file_unique_id": doc.file_unique_id,
        }
    if message.photo:
        photo = message.photo[-1]
        return {
            "type": "Photo",
            "name": f"photo_{photo.file_unique_id}.jpg",
            "size": photo.file_size,
            "file_id": photo.file_id,
            "file_unique_id": photo.file_unique_id,
        }
    if message.video:
        vid = message.video
        return {
            "type": "Video",
            "name": vid.file_name or f"video_{vid.file_unique_id}.mp4",
            "size": vid.file_size,
            "file_id": vid.file_id,
            "file_unique_id": vid.file_unique_id,
        }
    if message.audio:
        aud = message.audio
        return {
            "type": "Audio",
            "name": aud.file_name or f"audio_{aud.file_unique_id}.mp3",
            "size": aud.file_size,
            "file_id": aud.file_id,
            "file_unique_id": aud.file_unique_id,
        }
    if message.voice:
        voi = message.voice
        return {
            "type": "Voice",
            "name": f"voice_{voi.file_unique_id}.ogg",
            "size": voi.file_size,
            "file_id": voi.file_id,
            "file_unique_id": voi.file_unique_id,
        }
    if message.animation:
        ani = message.animation
        return {
            "type": "Animation",
            "name": ani.file_name or f"animation_{ani.file_unique_id}.mp4",
            "size": ani.file_size,
            "file_id": ani.file_id,
            "file_unique_id": ani.file_unique_id,
        }
    return None


def build_safe_download_link(bot_username: str | None, file_key: str) -> str:
    """Bot Token প্রকাশ না করে নিরাপদ ডাউনলোড লিংক তৈরি করে।"""
    if bot_username:
        return f"https://t.me/{bot_username}?start=get_{file_key}"
    return f"https://t.me/YourBotUsername?start=get_{file_key}"


async def send_stored_file(update: Update, record: dict) -> None:
    """সংরক্ষিত ফাইলটি তার ধরন অনুযায়ী নিরাপদে ইউজারকে পাঠায়।"""
    if not update.message:
        return

    caption = (
        f"📄 **ফাইলের নাম:** `{record['name']}`\n"
        f"📦 **ফাইলের সাইজ:** {format_file_size(record['size'])}\n"
        f"🗂️ **ধরন:** {record['type']}"
    )
    file_type = record["type"]
    file_id = record["file_id"]

    try:
        if file_type == "Photo":
            await update.message.reply_photo(photo=file_id, caption=caption, parse_mode="Markdown")
        elif file_type == "Video":
            await update.message.reply_video(video=file_id, caption=caption, parse_mode="Markdown")
        elif file_type == "Audio":
            await update.message.reply_audio(audio=file_id, caption=caption, parse_mode="Markdown")
        elif file_type == "Voice":
            await update.message.reply_voice(voice=file_id, caption=caption, parse_mode="Markdown")
        elif file_type == "Animation":
    
