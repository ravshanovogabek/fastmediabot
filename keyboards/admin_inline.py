from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def admin_inline_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="➕ Premium", callback_data="admin_premium"),
                InlineKeyboardButton(text="🚫 Ban", callback_data="admin_ban")
            ],
            [
                InlineKeyboardButton(text="✅ Unban", callback_data="admin_unban"),
                InlineKeyboardButton(text="📊 Stat", callback_data="admin_stats")
            ],
            [
                InlineKeyboardButton(text="💎 Premium list", callback_data="admin_list")
            ],
            [
                InlineKeyboardButton(text="📢 Broadcast", callback_data="admin_broadcast")
            ],
            [
                InlineKeyboardButton(text="❌ Chiqish", callback_data="admin_exit")
            ]
        ]
    )