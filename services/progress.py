import asyncio
from aiogram.types import Message

async def fake_progress(msg: Message):
    m = await msg.answer("Yuklanmoqda: [░░░░░░░░░░]")
    for i in range(1, 11):
        bar = "█" * i + "░" * (10-i)
        await m.edit_text(f"Yuklanmoqda: [{bar}]")
        await asyncio.sleep(0.2)