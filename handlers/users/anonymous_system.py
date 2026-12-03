"""Anonim xabarlar tizimi.

- Har bir foydalanuvchining DOIMIY havolasi bor (menyuni har ochganda yangisi yaratilmaydi).
- Havola botning haqiqiy username'i bilan yasaladi.
- Yuboruvchi ID'si bazada saqlanadi; shaxsini ko'rsatish faqat oldindan ogohlantirilgan linkda bo'ladi.
- Ikki tomonlama javob: qabul qiluvchi ham, yuboruvchi ham "Javob berish" orqali yozishadi.
- Xabarlar soni bazada hisoblanadi (restartdan keyin ham yo'qolmaydi).
"""
import html
import logging
<<<<<<< HEAD
import re
=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
import secrets
import time
from urllib.parse import quote

from aiogram import F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, CopyTextButton, InlineKeyboardButton, InlineKeyboardMarkup, Message

from data.texts import get_texts
from loader import db, dp

log = logging.getLogger(__name__)
texts = get_texts()

<<<<<<< HEAD
# --- Custom emoji ID lar (matn uchun) ---
E_ONE = "5794182096603847292"      # 1️⃣
E_THREE = "5794031944547178894"    # 3️⃣
E_STATS = "5300766426754227087"    # 📊
E_LOCK = "5413796711715845907"     # 🔒
E_USER = "5314359663238620027"     # 👤

# --- Custom emoji ID lar (tugmalar uchun) ---
BTN_COPY = "5215409994765216011"   # 📋
BTN_SHARE = "5170274625833142175"  # 🔗
BTN_BACK = "5215540531706242540"   # ♻️ Orqaga

=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
_open_limits: dict[int, float] = {}
_send_limits: dict[int, float] = {}

# Menyu tugmalari bosilsa, ular anonim xabar sifatida ketib qolmasin
MENU_TEXTS = {v for lang in texts.values() for v in lang.get("menu", {}).values()} | {
<<<<<<< HEAD
    "✨ AI Studio", "🎲 AI O'yinlar", "💝 Donat", "🤖 AI yordamchi",
    "AI Studio", "AI O'yinlar", "Donat", "AI yordamchi",
    "♻️ Orqaga", "♻️ Back", "♻️ Назад"}
=======
    "✨ AI Studio", "🎲 AI O'yinlar", "💝 Donat", "🤖 AI yordamchi", "♻️ Orqaga", "♻️ Back", "♻️ Назад"}
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4


class AnonimStates(StatesGroup):
    AnonimXabarYuborish = State()
    AnonimJavobQaytarish = State()


<<<<<<< HEAD
def _tg(emoji_id: str, fallback: str) -> str:
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'


def _plain(text: str) -> str:
    """Tugma matnidan boshidagi emojini olib tashlaydi."""
    return re.sub(r"^[^\w]+", "", text).strip()


=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
def is_rate_limited(user_id: int, delay: float = 3) -> bool:
    """Havolani juda tez-tez ochishdan himoya (start.py ishlatadi)."""
    now = time.time()
    if now - _open_limits.get(user_id, 0) < delay:
        return True
    _open_limits[user_id] = now
    return False


def _send_limited(user_id: int, delay: float = 3) -> bool:
    now = time.time()
    if now - _send_limits.get(user_id, 0) < delay:
        return True
    _send_limits[user_id] = now
    return False


def get_or_create_token(user_id: int) -> str:
    token = db.get_anon_token_by_user(user_id)
    if not token:
        token = secrets.token_hex(16)
        db.add_anon_token(token, user_id)
    return token


def decode_anonymous_token(token: str):
    try:
        if token.startswith("anon_"):
            token = token[5:]
        return db.get_anon_user(token)
    except Exception:
        return None


def _not_menu(message: Message) -> bool:
    return not (message.text and (message.text in MENU_TEXTS or message.text.startswith("/")))


def reply_kb(msg_id: int):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Javob berish", callback_data=f"re_an_{msg_id}", style="primary")],
        [InlineKeyboardButton(text="👤 Yuboruvchini ko'rish", callback_data=f"who_an_{msg_id}")],
    ])


<<<<<<< HEAD
@dp.message(F.text.in_(["🕵️ Anonim xabar", "🕵️ Anonymous Msg", "🕵️ Анонимное сообщение",
                        "Anonim xabar", "Anonymous Msg", "Анонимное сообщение"]), StateFilter("*"))
=======
@dp.message(F.text.in_(["🕵️ Anonim xabar", "🕵️ Anonymous Msg", "🕵️ Анонимное сообщение"]), StateFilter("*"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
async def anonymous_menu_handler(message: Message, state: FSMContext):
    await state.clear()
    uid = message.from_user.id
    user = db.select_user_by_id(telegram_id=uid)
    language = user[2] if user else "uz"

    me = await message.bot.me()
    token = get_or_create_token(uid)
    link = f"https://t.me/{me.username}?start=anon_{token}"
    known_link = f"https://t.me/{me.username}?start=known_{token}"
    count = db.count_anon_received(uid)

    text = (
        "🕵️ <b>Anonim xabarlar</b>\n\n"
<<<<<<< HEAD
        f"{_tg(E_ONE, '1️⃣')} <b>Anonim linkni ulashing — yuboruvchining profili ko'rinmaydi.</b>\n"
        f"{_tg(E_THREE, '3️⃣')} <b>Kelgan xabarlarga shu yerda javob berishingiz mumkin.</b>\n\n"
        f"{_tg(E_STATS, '📊')} <b>Sizga kelgan xabarlar: {count}</b>\n\n"
        f"{_tg(E_LOCK, '🔒')} <b>Anonim link:</b>\n<code>{html.escape(link)}</code>\n\n"
        f"{_tg(E_USER, '👤')} <b>Foydalanuvchini ko'rish linki:</b>\n<code>{html.escape(known_link)}</code>"
    )
    share = f"https://t.me/share/url?url={quote(link)}&text={quote('🕵️ Menga anonim xabar yozing!')}"
    back_text = _plain(texts.get(language, {}).get("back_button", "Orqaga")) or "Orqaga"
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Anonim link", copy_text=CopyTextButton(text=link),
                              style="success", icon_custom_emoji_id=BTN_COPY),
         InlineKeyboardButton(text="Ulashish", url=share,
                              style="primary", icon_custom_emoji_id=BTN_SHARE)],
        [InlineKeyboardButton(text="Foydalanuvchini ko'rish", copy_text=CopyTextButton(text=known_link),
                              style="primary", icon_custom_emoji_id=BTN_COPY)],
        [InlineKeyboardButton(text=back_text, callback_data="back_to_menu",
                              style="danger", icon_custom_emoji_id=BTN_BACK)],
=======
        "1️⃣ Anonim linkni ulashing — yuboruvchining profili ko'rinmaydi.\n"
        "3️⃣ Kelgan xabarlarga shu yerda javob berishingiz mumkin.\n\n"
        f"📊 Sizga kelgan xabarlar: <b>{count}</b>\n\n"
        f"🔒 Anonim link:\n<code>{html.escape(link)}</code>\n\n"
        f"👤 Foydalanuvchini ko'rish linki:\n<code>{html.escape(known_link)}</code>"
    )
    share = f"https://t.me/share/url?url={quote(link)}&text={quote('🕵️ Menga anonim xabar yozing!')}"
    back_text = texts.get(language, {}).get("back_button", "♻️ Orqaga")
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📋 Anonim link", copy_text=CopyTextButton(text=link), style="success"),
         InlineKeyboardButton(text="🔗 Ulashish", url=share, style="primary")],
        [InlineKeyboardButton(text="📋 Foydalanuvchini ko'rish",
                              copy_text=CopyTextButton(text=known_link), style="primary")],
        [InlineKeyboardButton(text=back_text, callback_data="back_to_menu", style="danger")],
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    ])
    await message.answer(text, reply_markup=kb, disable_web_page_preview=True)


@dp.message(AnonimStates.AnonimXabarYuborish, _not_menu)
async def handle_anon_message_delivery(message: Message, state: FSMContext):
    data = await state.get_data()
    token = data.get("anon_token")
    reveal_identity = bool(data.get("reveal_identity"))
    target_id = decode_anonymous_token(token) if token else None
    if not target_id:
        await state.clear()
        return await message.answer("❌ Bu anonim havola yaroqsiz.")

    if message.document and (message.document.file_name or "").lower().endswith((".zip", ".apk", ".exe")):
        return await message.answer("❌ Bunday fayllarni yuborib bo'lmaydi.")
    if _send_limited(message.from_user.id):
        return await message.answer("⏱ Biroz kuting, juda tez yozyapsiz.")

    msg_id = db.add_anon_message(message.from_user.id, target_id, identity_revealed=reveal_identity)
    try:
        notice = ("📨 <b>Sizga xabar keldi. Yuboruvchi profili ko'rinadi:</b>"
                  if reveal_identity else "📨 <b>Sizga yangi anonim xabar keldi:</b>")
        await message.bot.send_message(target_id, notice)
        await message.copy_to(chat_id=target_id, reply_markup=reply_kb(msg_id))
        if reveal_identity:
            await message.answer("✅ Xabaringiz yuborildi.\n✍️ Yana yozishingiz mumkin.")
        else:
            await message.answer("✅ Anonim xabaringiz yuborildi!\n\n✍️ Yana anonim xabar yuborish uchun xabaringizni yozing.")
    except Exception as e:
        log.warning("Anonim xabar yuborilmadi (%s): %s", target_id, e)
        await state.clear()
        await message.answer("❌ Xabar yetkazilmadi — qabul qiluvchi botni bloklagan bo'lishi mumkin.")


@dp.callback_query(F.data.startswith("who_an_"))
async def reveal_anon_sender(callback: CallbackQuery):
    try:
        row = db.get_anon_message_identity(int(callback.data[7:]))
    except ValueError:
        row = None
    if not row or callback.from_user.id != row[1]:
        return await callback.answer("❌ Bu xabar sizga yuborilmagan", show_alert=True)
    sender_id, _, identity_revealed = row
    if not identity_revealed:
        return await callback.answer("🔒 Bu xabar anonim yuborilgan. Yuboruvchining profili ko'rinmaydi.", show_alert=True)

    sender = db.select_user_by_id(telegram_id=sender_id)
    name = sender[0] if sender and sender[0] else "Telegram foydalanuvchisi"
    try:
        chat = await callback.bot.get_chat(sender_id)
        name = chat.full_name or name
    except Exception:
        pass
    await callback.message.answer(
        f"👤 Xabar yuboruvchi: <a href=\"tg://user?id={sender_id}\">{html.escape(name)}</a>",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[[
            InlineKeyboardButton(text="👤 Profilni ochish", url=f"tg://user?id={sender_id}")
        ]]))
    await callback.answer()


@dp.callback_query(F.data.startswith("re_an_"))
async def start_anon_reply(callback: CallbackQuery, state: FSMContext):
    try:
        row = db.get_anon_message(int(callback.data[6:]))
    except ValueError:
        row = None
    if not row or callback.from_user.id not in row:
        return await callback.answer("❌ Bu xabarga javob berib bo'lmaydi", show_alert=True)
    sender_id, target_id = row
    other = sender_id if callback.from_user.id == target_id else target_id
    await state.set_state(AnonimStates.AnonimJavobQaytarish)
    await state.update_data(reply_target_id=other)
    await callback.message.answer("🕵️ <b>Javobingizni yozing</b> (matn, rasm, ovoz — hammasi bo'ladi):")
    await callback.answer()


@dp.message(AnonimStates.AnonimJavobQaytarish, _not_menu)
async def deliver_anon_reply(message: Message, state: FSMContext):
    target_id = (await state.get_data()).get("reply_target_id")
    await state.clear()
    if not target_id:
        return
    msg_id = db.add_anon_message(message.from_user.id, int(target_id))
    try:
        await message.bot.send_message(int(target_id), "🗣 <b>Anonim javob keldi:</b>")
        await message.copy_to(chat_id=int(target_id), reply_markup=reply_kb(msg_id))
        await message.answer("✅ Javob yuborildi!")
    except Exception as e:
        log.warning("Anonim javob yuborilmadi (%s): %s", target_id, e)
        await message.answer("❌ Javob yetkazilmadi.")


@dp.callback_query(F.data.startswith("cp_an_"))
async def copy_anon_link_old(callback: CallbackQuery):
    """Eski xabarlardagi 'Nusxalash' tugmasi uchun."""
    me = await callback.bot.me()
    link = f"https://t.me/{me.username}?start=anon_{callback.data[6:]}"
    await callback.message.answer(f"📋 Havolangiz:\n\n<code>{html.escape(link)}</code>")
<<<<<<< HEAD
    await callback.answer()
=======
    await callback.answer()
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
