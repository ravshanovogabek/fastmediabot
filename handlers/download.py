import os
import time
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile

from services.downloader import download_media
from services.progress import fake_progress
from services.premium import is_premium
from services.users import get_banned

from keyboards.inline import format_keyboard
from keyboards.menu import main_menu

download_router = Router()

user_links = {}
cooldowns = {}  # 🔥 SPAM PROTECTION

# 🚨 ADMIN BUTTONLAR
ADMIN_BUTTONS = [
    "➕ Premium berish",
    "🚫 Ban qilish",
    "✅ Unban qilish",
    "📊 Statistikani ko‘rish",
    "💎 Premium list",
    "❌ Paneldan chiqish"
]


# 📩 TEXT HANDLER
@download_router.message(F.text)
async def handle_text(msg: Message):
    text = msg.text
    user_id = msg.from_user.id

    # 🚫 ADMIN tugmalarni skip
    if text in ADMIN_BUTTONS:
        return

    # 🚫 BAN CHECK
    if get_banned(user_id):
        await msg.answer("🚫 Siz bloklangansiz!")
        return

    # ⏳ COOLDOWN
    now = time.time()
    if user_id in cooldowns and now - cooldowns[user_id] < 3:
        await msg.answer("⏳ Biroz kuting...")
        return
    cooldowns[user_id] = now

    # ❗ Command skip
    if text.startswith("/"):
        return

    # 📥 START
    if text == "📥 Yuklash":
        user_links[user_id] = None
        await msg.answer("📌 Video linkini yuboring:")
        return

    # ℹ️ ABOUT
    elif text == "ℹ️ Bot haqida":
        await msg.answer(
            "🤖 <b>FastMediaBot</b>\n\n"
            "🎬 360p / 480p / 720p\n"
            "🎵 MP3 yuklash\n\n"
            "📥 Link yuboring 🚀",
            parse_mode="HTML"
        )
        return

    # 💎 PREMIUM
    elif text == "💎 Premium":
        if is_premium(user_id):
            await msg.answer("💎 Siz VIP foydalanuvchisiz 😎")
        else:
            await msg.answer(
                "💎 Premium:\n\n"
                "⚡ Tez yuklash\n"
                "📦 Katta fayllar\n"
                "🚀 Cheklovsiz\n\n"
                "👉 Admin bilan bog‘laning"
            )
        return

    # ⚙️ SETTINGS
    elif text == "⚙️ Sozlamalar":
        await msg.answer("⚙️ Tez orada qo‘shiladi")
        return

    # 🔗 LINK
    if user_id in user_links:

        # ❌ VALIDATION
        if not text.startswith("http"):
            await msg.answer("❌ Iltimos link yuboring!")
            return

        user_links[user_id] = text

        wait = await msg.answer("⏳ Tekshirilmoqda...")
        await fake_progress(msg)

        await wait.edit_text("🎯 Formatni tanlang:")
        await msg.answer("👇 Tanlang:", reply_markup=format_keyboard())
        return


# 🎯 CALLBACK
@download_router.callback_query()
async def handle_format(cb: CallbackQuery):
    user_id = cb.from_user.id
    data = cb.data
    msg = cb.message

    await cb.answer()

    # 🔙 BACK
    if data == "back":
        user_links[user_id] = None
        await msg.answer("🏠 Asosiy menyu", reply_markup=main_menu)
        await msg.delete()
        return

    # 🚫 BAN
    if get_banned(user_id):
        await msg.answer("🚫 Siz bloklangansiz!")
        return

    if user_id not in user_links or not user_links[user_id]:
        await msg.answer("⚠️ Avval link yuboring!")
        return

    url = user_links[user_id]

    # 🎬 FORMAT
    if data == "video_360":
        fmt = "360p"
        title = "360p"
    elif data == "video_480":
        fmt = "480p"
        title = "480p"
    elif data == "video_720":
        fmt = "720p"
        title = "720p"
    elif data == "audio_mp3":
        fmt = "mp3"
        title = "MP3"
    else:
        return

    await msg.delete()

    wait_msg = await msg.answer(f"⏳ <b>{title}</b> yuklanmoqda...", parse_mode="HTML")

    try:
        file_path = await download_media(url, fmt)

        file_size = os.path.getsize(file_path) / (1024 * 1024)
        premium = is_premium(user_id)

        # 🚫 LIMIT
        if not premium and file_size > 20:
            await wait_msg.edit_text("❌ Fayl katta! Premium oling.")
            return

        await wait_msg.edit_text("📤 Yuborilmoqda...")

        file = FSInputFile(file_path)

        if fmt != "mp3" and file_size <= 50:
            await msg.answer_video(file, caption="🎬 @FastMediaBot 🚀")
        else:
            await msg.answer_document(file)

        await msg.answer("🏠 Asosiy menyu", reply_markup=main_menu)

    except Exception:
        await wait_msg.edit_text("❌ Yuklashda xatolik yuz berdi!")

    finally:
        # 🧹 CLEAN
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)

        user_links[user_id] = None