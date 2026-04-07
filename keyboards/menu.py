from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📥 Yuklash")],
        [KeyboardButton(text="ℹ️ Bot haqida")],
        [KeyboardButton(text="💎 Premium")],
        [KeyboardButton(text="⚙️ Sozlamalar")]
    ],
    resize_keyboard=True
)