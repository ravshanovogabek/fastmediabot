from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from config import SUPER_ADMIN
from services.users import set_premium, ban_user, unban_user, get_all_users
from keyboards.menu import main_menu
from keyboards.admin_inline import admin_inline_keyboard

admin_router = Router()


# 🔥 STATES
class AdminState(StatesGroup):
    premium = State()
    ban = State()
    unban = State()
    broadcast = State()


def is_admin(uid):
    return uid == SUPER_ADMIN


# 🚀 ADMIN PANEL
@admin_router.message(Command("admin"))
async def admin_panel(msg: Message):
    if not is_admin(msg.from_user.id):
        return await msg.answer("❌ Siz admin emassiz")

    await msg.answer("🛠 Admin panel", reply_markup=admin_inline_keyboard())


# 🎯 CALLBACK HANDLER
@admin_router.callback_query(F.data.startswith("admin_"))
async def admin_callbacks(cb: CallbackQuery, state: FSMContext):
    if not is_admin(cb.from_user.id):
        return await cb.answer("❌ Ruxsat yo‘q", show_alert=True)

    action = cb.data

    # ➕ PREMIUM
    if action == "admin_premium":
        await state.set_state(AdminState.premium)
        await cb.message.answer("🆔 User ID va kun yubor:\nMasalan: 123456789 30")

    # 🚫 BAN
    elif action == "admin_ban":
        await state.set_state(AdminState.ban)
        await cb.message.answer("🆔 User ID yubor:")

    # ✅ UNBAN
    elif action == "admin_unban":
        await state.set_state(AdminState.unban)
        await cb.message.answer("🆔 User ID yubor:")

    # 📊 STAT
    elif action == "admin_stats":
        users = get_all_users()

        total = len(users)
        premium = sum(1 for u in users.values() if u.get("premium"))
        banned = sum(1 for u in users.values() if u.get("banned"))

        await cb.message.answer(
            f"📊 Statistika\n\n👤 {total}\n💎 {premium}\n🚫 {banned}"
        )

    # 💎 PREMIUM LIST
    elif action == "admin_list":
        users = get_all_users()
        lines = [f"{uid} → {u['premium']}" for uid, u in users.items() if u.get("premium")]

        if lines:
            await cb.message.answer("💎 Premiumlar:\n" + "\n".join(lines))
        else:
            await cb.message.answer("❌ Premium yo‘q")

    # 📢 BROADCAST
    elif action == "admin_broadcast":
        await state.set_state(AdminState.broadcast)
        await cb.message.answer("📢 Yubormoqchi bo‘lgan xabaringizni yozing:")

    # ❌ EXIT
    elif action == "admin_exit":
        await state.clear()
        await cb.message.answer("👋 Chiqildi", reply_markup=main_menu)

    await cb.answer()


# 🔥 FSM HANDLERS

# ➕ PREMIUM
@admin_router.message(AdminState.premium)
async def premium_set(msg: Message, state: FSMContext):
    try:
        uid, days = msg.text.split()
        set_premium(int(uid), int(days))

        await msg.answer("💎 Premium berildi", reply_markup=admin_inline_keyboard())
        await state.clear()
    except:
        await msg.answer("❌ Format xato! (user_id kun)")


# 🚫 BAN
@admin_router.message(AdminState.ban)
async def ban_set(msg: Message, state: FSMContext):
    try:
        uid = int(msg.text)
        ban_user(uid)

        await msg.answer("🚫 Ban qilindi", reply_markup=admin_inline_keyboard())
        await state.clear()
    except:
        await msg.answer("❌ Xato ID")


# ✅ UNBAN
@admin_router.message(AdminState.unban)
async def unban_set(msg: Message, state: FSMContext):
    try:
        uid = int(msg.text)
        unban_user(uid)

        await msg.answer("✅ Unban qilindi", reply_markup=admin_inline_keyboard())
        await state.clear()
    except:
        await msg.answer("❌ Xato ID")


# 📢 BROADCAST
@admin_router.message(AdminState.broadcast)
async def broadcast_send(msg: Message, state: FSMContext, bot: Bot):
    users = get_all_users()

    success = 0
    failed = 0

    for uid in users:
        try:
            await bot.send_message(uid, msg.text)
            success += 1
        except:
            failed += 1

    await msg.answer(
        f"📢 Xabar yuborildi!\n\n"
        f"✅ Yuborildi: {success}\n"
        f"❌ Xato: {failed}",
        reply_markup=admin_inline_keyboard()
    )

    await state.clear()