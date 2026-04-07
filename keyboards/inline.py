from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def format_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎬 360p", callback_data="video_360"),
                InlineKeyboardButton(text="🎬 480p", callback_data="video_480"),
            ],
            [
                InlineKeyboardButton(text="🎬 720p", callback_data="video_720"),
            ],
            [
                InlineKeyboardButton(text="🎵 MP3", callback_data="audio_mp3"),
            ],
            [
                InlineKeyboardButton(text="🔙 Orqaga", callback_data="back"),
            ],
        ]
    )