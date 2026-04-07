from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from keyboards.menu import main_menu
from services.users import add_user  # ✅ foydalanuvchi qo‘shish

start_router = Router()

@start_router.message(CommandStart())
async def start_cmd(msg: Message):
    user_id = msg.from_user.id
    add_user(user_id)  # foydalanuvchini users.json ga qo‘shadi ✅

    text = (
        "👋 <b>Assalomu alaykum!</b>\n\n"
        "🎬 <b>FastMediaBot</b> — video va musiqalarni\n"
        "⚡ tez va oson yuklab beruvchi bot!\n\n"

        "🚀 <b>Imkoniyatlar:</b>\n"
        "• YouTube / TikTok / Instagram yuklash\n"
        "• 🎬 360p / 480p / 720p formatlar\n"
        "• 🎵 MP3 (faqat audio)\n\n"

        "📌 <b>Qanday ishlaydi?</b>\n"
        "1. 📥 Yuklash tugmasini bosing\n"
        "2. Video link yuboring\n"
        "3. Formatni tanlang\n\n"

        "👇 <b>Boshlash uchun pastdagi tugmani bosing!</b>"
    )

    await msg.answer(
        text,
        reply_markup=main_menu,
        parse_mode="HTML"
    )