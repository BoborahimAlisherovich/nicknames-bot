"""Stikerlar bo'limi - admin boshqaradigan tizim.

FOYDALANUVCHI uchun:
- ⭐ Stikerlar: admin to'plagan umumiy kolleksiya - stikerni bosing, darhol yuboriladi
- 📦 Paketlar: bot paketlari (paket ichidan stiker tanlash)
- 🌍 Telegram trend paketlari: t.me/addstickers linklar (bir bosishda o'rnatish)

ADMIN uchun (faqat admin qo'shadi/o'chiradi):
- ⭐ Stikerlar ichida "➕ Stiker qo'shish" tugmasi yoki /stadd_shared buyrug'i
  → botga stikerlar yuboriladi (forward qilsa ham bo'ladi) → /stshdone yoki
  "✅ Bajarildi" tugmasi bilan yakunlanadi
- 🗑 O'chirish tugmasi - kolleksiyadan stiker olib tashlash
- /stpack <nomi>          yangi paket yaratish
- /stpacks                paketlar ro'yxati
- /stadd <id>             paketga stiker qo'shish rejimi
- /stdelpack <id>         paketni o'chirish
"""
import html
import logging

from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import StateFilter
from aiogram import F
from loader import dp, db, bot
from data.texts import get_texts
from filterss.admin import IsBotAdminFilter
from data.config import ADMINS
from data.buttons import icon_button, styled_text

logger = logging.getLogger(__name__)
texts = get_texts()

<<<<<<< HEAD
# ---------------- Premium emoji ID lar ----------------
E_OK = "5262880537416054812"        # ✅ "Mavzular va stikerlar" tugmasi
E_BACK = "5215540531706242540"      # ⬅️ Orqaga tugmalari
E_STAR = "5471901288448924312"      # ⭐️ "Bot paketlari" sarlavhasi

# Bo'lim: (nomi, oddiy emoji, premium emoji ID)
CATEGORY_UI = {
    "love": ("Sevgi", "❤️", "5253478042256308885"),
    "funny": ("Kulgili", "😂", "5472363852131736400"),
    "money": ("Pul va omad", "🤑", "5472212780952066876"),
    "mood": ("Yaxshi kayfiyat", "🌈", "6330332892912161618"),
    "top": ("Eng sara", "🏆", "5301230519445398206"),
}

=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
# Tekshirilgan (real mavjud) Telegram paketlari - static ro'yxat
# Mashhur Telegram paketlari (nomzodlar). Bot ishga tushganda har biri
# getStickerSet bilan TEKSHIRILADI - mavjud bo'lmaganlari ro'yxatga chiqmaydi.
STATIC_PACKS = [{"name": n, "title": t} for n, t in [
    ("UtyaDuck", "🦆 Utya Duck"), ("UtyaWinter", "❄️ Utya Winter"), ("UtyaNewYear", "🎄 Utya New Year"),
    ("UtyaHalloween", "🎃 Utya Halloween"), ("UtyaBirthday", "🎂 Utya Birthday"), ("UtyaAghori", "😎 Utya Aghori"),
    ("UtyaDuckFull", "🦆 Utya Full"), ("HotCherry", "🍒 Hot Cherry"), ("PepoCrypto", "🐸 Pepo Crypto"),
    ("AnimatedEmojies", "✨ Animated Emoji"), ("EmojiAnimations", "🎬 Emoji Animations"), ("TgCat", "🐱 Telegram Cat"),
    ("Animals", "🐾 Animals"), ("ChristmasDuck", "🎅 Christmas Duck"), ("DuckDuck", "🦆 Duck Duck"),
    ("Pepe", "🐸 Pepe"), ("PepeTheFrog", "🐸 Pepe the Frog"), ("FroggyFrog", "🐸 Froggy"), ("SadPepe", "😢 Sad Pepe"),
    ("CuteCats", "😺 Cute Cats"), ("Cats", "🐈 Cats"), ("Catsss", "🐈 Catsss"), ("MemeCats", "😹 Meme Cats"),
    ("Doge", "🐕 Doge"), ("DogeMemes", "🐕 Doge Memes"), ("ShibaInu", "🐶 Shiba Inu"), ("Corgi", "🐶 Corgi"),
    ("Panda", "🐼 Panda"), ("BearBrown", "🐻 Brown Bear"), ("Bunny", "🐰 Bunny"), ("Penguin", "🐧 Penguin"),
    ("Hamster", "🐹 Hamster"), ("Bobr", "🦫 Bobr"), ("MrBean", "🤵 Mr Bean"), ("Shrek", "🟢 Shrek"),
    ("SpongeBob", "🧽 SpongeBob"), ("Minions", "💛 Minions"), ("Pikachu", "⚡ Pikachu"), ("Pokemon", "🔴 Pokemon"),
    ("Naruto", "🍥 Naruto"), ("OnePiece", "🏴‍☠️ One Piece"), ("Anime", "🌸 Anime"), ("Memes", "😂 Memes"),
    ("Mems", "😂 Mems"), ("Uzbek", "🇺🇿 Uzbek"), ("UzbekMemes", "🇺🇿 Uzbek Memes"), ("Love", "❤️ Love"),
    ("Hearts", "💖 Hearts"), ("Kolobok", "🟡 Kolobok"), ("Smileys", "🙂 Smileys"), ("Emoji", "😀 Emoji"),
    ("LoveCatsEmoji", "😻 Love Cats Emoji"), ("plushie_vk", "🦉 Plusha the Owl"),
    ("ruffy_vk", "🐶 Lovely Ruffi Puppy"), ("Dog_724c3_by_TgEmodziBot", "🐶 White Dog"),
    ("DMJDuckXemoji", "🦆 Telegram Duck X"), ("ARFworld", "🦭 Sappy Seals"),
    ("tigerpersik_vk", "🐯 Baby Tiger Persik"),
]]

# Ommaga ochiq Telegram setlaridan tanlangan, oilaviy va kundalik suhbatga mos
# katalog. Set nomlari ishga tushishda Telegram Bot API orqali tekshiriladi.
# Qiymat: (bo'lim, botdagi nom, premiummi).
CURATED_STICKER_IMPORTS = {
    "UtyaDuck": ("mood", "Utya o'rdak", False),
    "UtyaWinter": ("mood", "Qishki Utya", False),
    "UtyaNewYear": ("mood", "Yangi yil", False),
    "UtyaBirthday": ("mood", "Tug'ilgan kun", False),
    "UtyaDuckFull": ("top", "Utya — to'liq to'plam", True),
    "ChristmasDuck": ("mood", "Bayram o'rdaklari", False),
    "DuckDuck": ("funny", "O'rdaklar", False),
    "Animals": ("top", "Hayvonlar", False),
    "CuteCats": ("mood", "Yoqimtoy mushuklar", False),
    "Cats": ("funny", "Mushuklar", False),
    "Catsss": ("mood", "Mushuklar kayfiyati", False),
    "Doge": ("funny", "Doge", False),
    "ShibaInu": ("mood", "Shiba Inu", False),
    "Corgi": ("mood", "Korgi", False),
    "Panda": ("mood", "Panda", False),
    "BearBrown": ("mood", "Ayiqchalar", False),
    "Bunny": ("mood", "Quyonchalar", False),
    "Penguin": ("funny", "Pingvinlar", False),
    "Hamster": ("mood", "Xomyaklar", False),
    "Bobr": ("funny", "Qunduz", False),
    "TgCat": ("top", "Telegram mushugi", True),
    "Love": ("love", "Sevgi", False),
    "Hearts": ("love", "Yurakchalar premium", True),
    "Smileys": ("mood", "Tabassumlar", False),
    "Emoji": ("mood", "Kundalik emoji", False),
    "AnimatedEmojies": ("mood", "Harakatli emoji", False),
    "EmojiAnimations": ("mood", "Emoji animatsiyalari", False),
    "Kolobok": ("funny", "Kolobok", False),
    "UtyaHalloween": ("top", "Utya bayramona", False),
    "LoveCatsEmoji": ("love", "Sevib qolgan mushuklar", False),
    "plushie_vk": ("mood", "Plusha boyo'g'li", False),
    "ruffy_vk": ("love", "Ruffy kuchukcha", False),
    "Dog_724c3_by_TgEmodziBot": ("mood", "Oq kuchukcha", False),
    "DMJDuckXemoji": ("funny", "Duck X", False),
    "ARFworld": ("mood", "Sappy Seals", False),
    "tigerpersik_vk": ("top", "Baby Tiger Persik", False),
}

_verified_cache: dict = {"at": 0.0, "packs": []}


async def verified_packs() -> list[dict]:
    """Haqiqatan mavjud paketlar (6 soat keshlanadi). Sarlavha Telegram'dan olinadi."""
    import asyncio
    import time as _t
    if _verified_cache["packs"] and _t.time() - _verified_cache["at"] < 6 * 3600:
        return _verified_cache["packs"]
    sem = asyncio.Semaphore(8)

    async def check(p):
        async with sem:
            try:
                st = await bot.get_sticker_set(p["name"])
                return {"name": st.name, "title": p["title"], "count": len(st.stickers), "set": st}
            except Exception:
                return None

    res = [r for r in await asyncio.gather(*(check(p) for p in STATIC_PACKS)) if r]
    _verified_cache.update(at=_t.time(), packs=res)
    return res


async def import_curated_stickers() -> tuple[int, int]:
    """Import public packs and return (sticker count, sticker count with emoji labels)."""
    verified = {pack["name"]: pack for pack in await verified_packs()}
    for source_name, (category, title, is_premium) in CURATED_STICKER_IMPORTS.items():
        source = verified.get(source_name)
        if not source:
            continue
        pack_row = db.get_sticker_pack_by_source(source_name)
        if not pack_row:
            db.add_sticker_pack(title, 0, category, is_premium, source_name)
            pack_row = db.get_sticker_pack_by_source(source_name)
        if not pack_row:
            continue
        sticker_rows = []
        for sticker in source["set"].stickers:
            if getattr(sticker, "type", "regular") != "regular":
                continue
            sticker_rows.append((sticker.file_id, sticker.emoji or title))
        db.add_pack_stickers_bulk(pack_row[0], sticker_rows)

    count = emoji_count = 0
    for source_name in CURATED_STICKER_IMPORTS:
        pack_row = db.get_sticker_pack_by_source(source_name)
        if not pack_row:
            continue
        pack_id, pack_title = pack_row[0], pack_row[1]
        count += db.count_pack_stickers(pack_id)[0]
        emoji_count += db.count_pack_sticker_emojis(pack_id, pack_title)[0]
    logger.info("Curated sticker catalog ready: %s stickers, %s with emoji labels", count, emoji_count)
    if count < 500:
        logger.warning("Curated catalog has %s stickers; at least 500 requires more verified public packs", count)
    return count, emoji_count


@dp.startup()
async def _import_curated_stickers():
    try:
        await import_curated_stickers()
    except Exception:
        logger.exception("Could not import curated public sticker packs")


ST_PER_PAGE = 10


class StickerAdminStates(StatesGroup):
    AddingSticker = State()   # admin paketga stiker qo'shyapti
    CreatingPack = State()    # admin yangi paket nomini kiritmoqda
    AddingShared = State()    # admin umumiy kolleksiyaga stiker qo'shyapti


STICKER_CATEGORIES = {
    "love": "❤️ Sevgi",
    "funny": "😂 Kulgili",
    "money": "💸 Pul va omad",
    "mood": "🌈 Yaxshi kayfiyat",
    "top": "🏆 Eng sara",
}


def _lang(user_id) -> str:
    user = db.select_user_by_id(telegram_id=user_id)
    return user[2] if user else "uz"


<<<<<<< HEAD
def _back_button(callback_data: str, user_id: int = 0) -> InlineKeyboardButton:
    """Premium ⬅️ emojili "Orqaga" tugmasi (emoji tugma matnida emas, icon sifatida chiqadi)."""
    language = _lang(user_id) if user_id else "uz"
    return InlineKeyboardButton(
        text="Orqaga" if language == "uz" else "Back",
        callback_data=callback_data,
        icon_custom_emoji_id=E_BACK,
    )


def _back_btn(callback_target: str, language: str):
    return InlineKeyboardButton(
        text="Orqaga" if language == "uz" else "Back",
        callback_data=callback_target,
        icon_custom_emoji_id=E_BACK,
    )


@dp.message(F.text.in_(["Mashhur Stikerlar", "🔥 Popular Stickers", "🔥 Популярные стикеры"]), StateFilter("*"))
=======
def _back_btn(callback_target: str, language: str):
    return InlineKeyboardButton(
        text="♻️ Orqaga" if language == "uz" else "♻️ Back",
        callback_data=callback_target
    )


@dp.message(F.text.in_(["🔥 Mashhur Stikerlar", "🔥 Popular Stickers", "🔥 Популярные стикеры"]), StateFilter("*"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
async def stickers_menu(message: Message, state: FSMContext):
    await state.clear()
    await _show_stickers_main(message, message.from_user.id)


async def _show_stickers_main(message, user_id: int):
    language = _lang(user_id)
    packs = db.get_sticker_packs()

    markup = InlineKeyboardBuilder()
    if packs:
<<<<<<< HEAD
        markup.row(InlineKeyboardButton(
            text=f"Mavzular va stikerlar ({len(packs)} paket)",
            callback_data="stpack_list",
            icon_custom_emoji_id=E_OK,
        ))
    else:
        markup.row(InlineKeyboardButton(text="📦 Stikerlar tez orada qo'shiladi", callback_data="stpack_list"))
    markup.row(_back_button("back_to_menu", user_id))

    is_admin = user_id in ADMINS
    text = (
        "<tg-emoji emoji-id='5472423702501006989'>🔥</tg-emoji> <b>Stikerlar</b>\n\n"
        "<tg-emoji emoji-id='5334754611796388000'>📦</tg-emoji> <b>Mavzular bo'yicha tanlangan stikerlar</b>\n"
        "<tg-emoji emoji-id='5472308571607670099'>❤️</tg-emoji> Sevgi · "
        "<tg-emoji emoji-id='5472363852131736400'>😂</tg-emoji> Kulgili · "
        "<tg-emoji emoji-id='5300881596302269462'>💸</tg-emoji> Pul va omad · "
        "<tg-emoji emoji-id='5409109841538994759'>🌈</tg-emoji> Yaxshi kayfiyat · "
        "<tg-emoji emoji-id='5454082031778572181'>🏆</tg-emoji> Eng sara\n"
        "Premium paketlar<tg-emoji emoji-id='5346309121794659890'></tg-emoji>\n"
    )
    if is_admin:
        text += ("\n<tg-emoji emoji-id='5226648085932840189'></tg-emoji>")
=======
        markup.row(icon_button(
            styled_text("packs", f"Mavzular va stikerlar ({len(packs)} paket)"),
            callback_data="stpack_list",
            style_key="packs",
        ))
    else:
        markup.row(InlineKeyboardButton(text="📦 Stikerlar tez orada qo'shiladi", callback_data="stpack_list"))
    markup.row(icon_button(
        "♻️ Orqaga" if language == "uz" else "♻️ Back",
        callback_data="back_to_menu",
        style_key="back",
    ))

    is_admin = user_id in ADMINS
    text = (
        "🔥 <b>Stikerlar</b>\n\n"
        "📦 <b>Mavzular bo'yicha tanlangan stikerlar</b>\n"
        "❤️ Sevgi · 😂 Kulgili · 💸 Pul va omad · 🌈 Yaxshi kayfiyat · 🏆 Eng sara\n"
        "Premium paketlar boshqalarga 10 ⭐, adminlarga bepul.\n"
    )
    if is_admin:
        text += ("\n👑 <i>Admin: yangi bo'lim/paket yaratish: "
                 "<code>/stpack love premium Sevgi stikerlari</code></i>")
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    if isinstance(message, CallbackQuery):
        try:
            await message.message.delete()
        except Exception:
            pass
        await message.message.answer(text, parse_mode="HTML", reply_markup=markup.as_markup())
        await message.answer()
    else:
        await message.answer(text, parse_mode="HTML", reply_markup=markup.as_markup())


# ---------------- Bot paketlari (DB) ----------------

@dp.callback_query(F.data == "stpack_list")
async def sticker_packs_list(callback: CallbackQuery):
    markup = InlineKeyboardBuilder()
    is_admin = callback.from_user.id in ADMINS
<<<<<<< HEAD
    for category, (name, _fallback, icon_id) in CATEGORY_UI.items():
=======
    for category, label in STICKER_CATEGORIES.items():
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        packs = [pack for pack in db.get_sticker_packs_by_category(category) if pack[2] > 0 or is_admin]
        count = sum(row[2] for row in packs)
        suffix = f" ({len(packs)} paket · {count} stiker)" if packs else ""
        markup.row(InlineKeyboardButton(
<<<<<<< HEAD
            text=f"{name}{suffix}",
            callback_data=f"stcat_{category}",
            icon_custom_emoji_id=icon_id,
        ))
    markup.row(_back_button("st_menu", callback.from_user.id))

    text = f"<tg-emoji emoji-id='{E_STAR}'>⭐️</tg-emoji> <b>Bot paketlari</b> - tanlang:"
    try:
        await callback.message.edit_text(
            text,
=======
            text=f"{label}{suffix}",
            callback_data=f"stcat_{category}"
        ))
    markup.row(icon_button("♻️ Orqaga", callback_data="st_menu", style_key="back"))

    try:
        await callback.message.edit_text(
            "⭐ <b>Bot paketlari</b> - tanlang:",
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
            parse_mode="HTML",
            reply_markup=markup.as_markup()
        )
    except Exception:
        await callback.message.answer(
<<<<<<< HEAD
            text,
=======
            "⭐ <b>Bot paketlari</b> - tanlang:",
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
            parse_mode="HTML",
            reply_markup=markup.as_markup()
        )
    await callback.answer()


@dp.callback_query(F.data.startswith("stcat_"))
async def sticker_category(callback: CallbackQuery):
    category = callback.data.removeprefix("stcat_")
    is_admin = callback.from_user.id in ADMINS
    packs = [pack for pack in db.get_sticker_packs_by_category(category) if pack[2] > 0 or is_admin]
    markup = InlineKeyboardBuilder()
    from data import paywall
    for pack_id, title, count, is_premium in packs:
        crown = "👑 " if is_premium else ""
        lock = " · 10 ⭐" if is_premium and not paywall.has(callback.from_user.id, "stickers_all") else ""
        markup.row(InlineKeyboardButton(text=f"{crown}{title} ({count} ta){lock}", callback_data=f"stpk_{pack_id}"))
<<<<<<< HEAD
    markup.row(_back_button("stpack_list", callback.from_user.id))

    ui = CATEGORY_UI.get(category)
    if ui:
        name, fallback, icon_id = ui
        heading = f"<tg-emoji emoji-id='{icon_id}'>{fallback}</tg-emoji> <b>{html.escape(name)}</b>"
    else:
        heading = "<b>Stikerlar</b>"
    await callback.message.edit_text(f"{heading}\n\nPaketni tanlang:",
=======
    markup.row(icon_button("♻️ Orqaga", callback_data="stpack_list", style_key="back"))
    label = STICKER_CATEGORIES.get(category, "Stikerlar")
    await callback.message.edit_text(f"<b>{html.escape(label)}</b>\n\nPaketni tanlang:",
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
                                     parse_mode="HTML", reply_markup=markup.as_markup())
    await callback.answer()


@dp.callback_query(F.data == "st_menu")
async def stickers_main_callback(callback: CallbackQuery):
    await _show_stickers_main(callback, callback.from_user.id)


@dp.callback_query(F.data.startswith("stpk_"))
async def open_sticker_pack(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    parts = callback.data.split("_")
    pack_id = int(parts[1])
    page = int(parts[2]) if len(parts) > 2 else 0
    pack = db.get_sticker_pack(pack_id)
    if not pack:
        return await callback.answer("❌ Paket topilmadi", show_alert=True)
    from data import paywall
    if pack[3] and not paywall.has(callback.from_user.id, "stickers_all"):
        await callback.answer()
        return await callback.message.edit_text(
            paywall.offer_text("stickers_all", "👑 Premium stikerlar to'plami. Barcha premium paketlar bir marta ochiladi.\n"),
            reply_markup=paywall.offer_kb("stickers_all", f"stcat_{pack[2]}"))
    language = _lang(callback.from_user.id)
    stickers = db.get_pack_stickers(pack_id)

    if not stickers and callback.from_user.id not in ADMINS:
        await callback.answer("❌ Bu paketda hozircha stiker yo'q", show_alert=True)
        return

    markup = InlineKeyboardBuilder()
    pages = max(1, (len(stickers) + ST_PER_PAGE - 1) // ST_PER_PAGE)
    page = min(page, pages - 1)
    chunk = stickers[page * ST_PER_PAGE:(page + 1) * ST_PER_PAGE]
    for idx, (row_id, file_id, title) in enumerate(chunk, page * ST_PER_PAGE + 1):
        label = title if title else f"Stiker #{idx}"
        markup.row(InlineKeyboardButton(text=f"💫 {label}", callback_data=f"stsendpk_{row_id}"))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"stpk_{pack_id}_{page - 1}"))
    if page + 1 < pages:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"stpk_{pack_id}_{page + 1}"))
    if nav:
        markup.row(*nav)
    if callback.from_user.id in ADMINS:
        markup.row(icon_button(styled_text("add", "Stiker qo'shish"),
                               callback_data=f"staddpk_{pack_id}", style_key="add"))
<<<<<<< HEAD
    markup.row(_back_button("stpack_list", callback.from_user.id))
=======
    markup.row(icon_button("♻️ Orqaga", callback_data="stpack_list", style_key="back"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4

    pack_title = pack[1]

    try:
        await callback.message.edit_text(
            f"📦 <b>{html.escape(str(pack_title))}</b> ({len(stickers)} ta stiker) · {page + 1}/{pages}\n\n"
            "Stikerni bosing - darhol yuboriladi.\n"
            "💡 Yuborilgan stikerni ustiga bosib <b>Add to Favorites</b> qiling!",
            parse_mode="HTML",
            reply_markup=markup.as_markup()
        )
    except Exception:
        await callback.message.answer(
            f"📦 <b>{html.escape(str(pack_title))}</b> ({len(stickers)} ta stiker)",
            parse_mode="HTML",
            reply_markup=markup.as_markup()
        )
    await callback.answer()


@dp.callback_query(F.data.startswith("stsendpk_"))
async def send_pack_sticker(callback: CallbackQuery):
    row_id = int(callback.data.replace("stsendpk_", ""))
    row = db.get_pack_sticker_file(row_id)
    if not row:
        await callback.answer("❌ Stiker topilmadi", show_alert=True)
        return
    pack_id, file_id, title = row
    from data import paywall
    pack = db.get_sticker_pack(pack_id)
    if pack and pack[3] and not paywall.has(callback.from_user.id, "stickers_all"):
        await callback.answer()
        return await callback.message.edit_text(
            paywall.offer_text("stickers_all", "👑 Premium stikerlar to'plami. Barcha premium paketlar bir marta ochiladi.\n"),
            reply_markup=paywall.offer_kb("stickers_all", f"stcat_{pack[2]}"))
    try:
        await bot.send_sticker(chat_id=callback.from_user.id, sticker=file_id)
        await callback.answer("✅ Yuborildi! Add to Favorites qiling 💡")
    except Exception as e:
        logger.warning(f"Paket stikerni yuborishda xato: {e}")
        await callback.answer("❌ Yuborilmadi", show_alert=True)


# ---------------- Admin: paket yaratish/qo'shish ----------------

@dp.message(F.text == "/stimport", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_import_curated_stickers(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("⏳ Telegram trend paketlari tekshirilmoqda, stiker va emojelar import qilinmoqda...")
    _verified_cache["at"] = 0
    try:
        count, emoji_count = await import_curated_stickers()
    except Exception:
        logger.exception("Admin sticker import failed")
        await message.answer("❌ Telegram'dan stikerlarni olib bo'lmadi. Bot logini tekshiring.")
        return
    status = "✅ 500+ stiker tayyor" if count >= 500 else f"⚠️ Hozircha {count} ta; 500 taga yetmadi"
    verified_curated = sum(1 for pack in _verified_cache["packs"]
                           if pack["name"] in CURATED_STICKER_IMPORTS)
    await message.answer(
        f"{status}\n"
        f"📦 Tekshirilgan katalog paketlari: {verified_curated}/{len(CURATED_STICKER_IMPORTS)}\n"
        f"😀 Emoji bilan: {emoji_count} ta stiker\n\n"
        "Menyu → Mashhur stikerlar bo'limini oching.")

@dp.message(F.text.startswith("/stpacks"), IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_list_packs(message: Message, state: FSMContext):
    await state.clear()
    packs = db.get_sticker_packs()
    if not packs:
        await message.answer("Paketlar yo'q. Masalan: /stpack love premium Sevgi stikerlari")
        return
    lines = []
    for pid, title, count in packs:
        pack = db.get_sticker_pack(pid)
        category = STICKER_CATEGORIES.get(pack[2], "Stikerlar") if pack else "Stikerlar"
        premium = " · 👑 Premium (10 ⭐)" if pack and pack[3] else " · Bepul"
        lines.append(f"{pid}. <b>{html.escape(str(title))}</b> — {category}{premium} ({count} ta)")
    text = "📦 <b>Paketlar:</b>\n\n" + "\n".join(lines)
    text += "\n\nO'chirish: /stdelpack <id>"
    await message.answer(text, parse_mode="HTML")


@dp.message(F.text.startswith("/stdelpack"), IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_delete_pack(message: Message, state: FSMContext):
    await state.clear()
    try:
        pack_id = int(message.text.split()[1])
    except (IndexError, ValueError):
        await message.answer("Foydalanish: /stdelpack <id>")
        return
    db.delete_sticker_pack(pack_id)
    await message.answer(f"🗑 Paket #{pack_id} o'chirildi.")


@dp.message(F.text.startswith("/stpack "), IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_create_pack(message: Message, state: FSMContext):
    await state.clear()
    args = message.text.split(maxsplit=3)
    if (len(args) < 3 or args[1] not in STICKER_CATEGORIES
            or args[2].lower() not in {"premium", "free"}):
        await message.answer(
            "Foydalanish: <code>/stpack love premium Sevgi stikerlari</code>\n"
            "Bo'limlar: love, funny, money, mood, top. Uchinchi so'z premium yoki free bo'lsin.",
            parse_mode="HTML")
        return
    category = args[1]
    is_premium = args[2].lower() == "premium"
    title = args[3].strip() if len(args) > 3 else ""
    if not title:
        await message.answer("Paket nomini ham yozing. Masalan: /stpack love premium Sevgi stikerlari")
        return
    db.add_sticker_pack(title, message.from_user.id, category, is_premium)
    packs = db.get_sticker_packs()
    new_id = packs[-1][0] if packs else None
    await message.answer(
        f"✅ {'👑 Premium' if is_premium else '📦 Bepul'} paket yaratildi: <b>{html.escape(title)}</b> (id: {new_id})\n\n"
        f"Stiker qo'shish: <code>/stadd {new_id}</code>",
        parse_mode="HTML"
    )


@dp.message(F.text.startswith("/stadd "), IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_add_sticker_start(message: Message, state: FSMContext):
    try:
        pack_id = int(message.text.split()[1])
    except (IndexError, ValueError):
        await message.answer("Foydalanish: /stadd <pack_id>")
        return
    packs = db.get_sticker_packs()
    if not any(pid == pack_id for pid, _, _ in packs):
        await message.answer("❌ Bunday paket yo'q. /stpacks bilan ro'yxatni ko'ring.")
        return
    await state.clear()
    await state.set_state(StickerAdminStates.AddingSticker)
    await state.update_data(pack_id=pack_id)
    await message.answer(
        f"➕ Paket #{pack_id}ga stiker qo'shish rejimi.\n"
        "Endi botga stikerlarni yuboring (bir nechta yuborishingiz mumkin).\n"
        "Bitirish uchun: /stadd_done"
    )


@dp.message(F.text == "/stadd_done", StickerAdminStates.AddingSticker)
async def admin_add_sticker_done(message: Message, state: FSMContext):
    data = await state.get_data()
    pack_id = data.get("pack_id")
    count = db.count_pack_stickers(pack_id)
    await state.clear()
    await message.answer(f"✅ Bajarildi! Paket #{pack_id}da jami {count[0] if count else 0} ta stiker.")


@dp.message(StickerAdminStates.AddingSticker, F.sticker)
async def admin_add_sticker(message: Message, state: FSMContext):
    data = await state.get_data()
    pack_id = data.get("pack_id")
    sticker = message.sticker
    title = sticker.emoji or f"Stiker"
    try:
        db.add_pack_sticker(pack_id, sticker.file_id, title)
        count = db.count_pack_stickers(pack_id)
        await message.answer(f"➕ Qo'shildi! (jami {count[0] if count else 1} ta)")
    except Exception as e:
        logger.warning(f"Pak stiker qo'shishda xato: {e}")
        await message.answer("❌ Saqlanmadi, qayta urinib ko'ring.")


# "➕ Stiker qo'shish" tugmasi (admin)
@dp.callback_query(F.data.startswith("staddpk_"))
async def add_sticker_via_button(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMINS:
        await callback.answer("❌ Faqat admin", show_alert=True)
        return
    pack_id = int(callback.data.replace("staddpk_", ""))
    await state.clear()
    await state.set_state(StickerAdminStates.AddingSticker)
    await state.update_data(pack_id=pack_id)
    await callback.message.answer(
        f"➕ Paket #{pack_id}ga stiker qo'shish rejimi.\n"
        "Endi botga stikerlarni yuboring.\nBitirish: /stadd_done"
    )
    await callback.answer()


# ---------------- Telegram statik paketlari ----------------

@dp.callback_query(F.data == "stpack_static")
@dp.callback_query(F.data.startswith("sttr_"))
async def static_packs(callback: CallbackQuery):
    from data import paywall
    page = int(callback.data[5:]) if callback.data.startswith("sttr_") else 0
    if page >= FREE_PAGES and not paywall.has(callback.from_user.id, "stickers_all"):
        await callback.answer()
        return await callback.message.edit_text(
            paywall.offer_text("stickers_all", f"🆓 Birinchi {FREE_PAGES} sahifa bepul.\n"),
            reply_markup=paywall.offer_kb("stickers_all", f"sttr_{FREE_PAGES - 1}"))
    await callback.answer("⏳")
    packs = await verified_packs() or [dict(p, count=0) for p in STATIC_PACKS]
    pages = max(1, (len(packs) + TR_PER_PAGE - 1) // TR_PER_PAGE)
    page = min(page, pages - 1)
    markup = InlineKeyboardBuilder()
    for p in packs[page * TR_PER_PAGE:(page + 1) * TR_PER_PAGE]:
        markup.row(InlineKeyboardButton(text=f"{p['title']} ({p['count']} ta)" if p["count"] else p["title"],
                                        url=f"https://t.me/addstickers/{p['name']}"))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"sttr_{page - 1}"))
    if page + 1 < pages:
        locked = page + 1 >= FREE_PAGES and not paywall.has(callback.from_user.id, "stickers_all")
        nav.append(InlineKeyboardButton(text="➡️ 🔒 10 ⭐" if locked else "➡️", callback_data=f"sttr_{page + 1}"))
    if nav:
        markup.row(*nav)
<<<<<<< HEAD
    markup.row(_back_button("st_menu", callback.from_user.id))
=======
    markup.row(icon_button("♻️ Orqaga", callback_data="st_menu", style_key="back"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    text = ("🌍 <b>Telegram trend paketlari</b>\n\n"
            "Paketni bosing va <b>ADD STICKERS</b> tugmasini bosing — butun paket bir bosishda o'rnatiladi!\n\n"
            f"📄 {page + 1}/{pages}")
    try:
        await callback.message.edit_text(text, parse_mode="HTML", reply_markup=markup.as_markup())
    except Exception:
        await callback.message.answer(text, parse_mode="HTML", reply_markup=markup.as_markup())


# ---------------- ⭐ Umumiy stikerlar kolleksiyasi (faqat admin qo'shadi) ----------------

SH_PER_PAGE = 5
TR_PER_PAGE = 5
from data.paywall import FREE_PAGES  # 4 => 3 marta ➡️ bepul, keyingisi 10 ⭐


def _shared_markup(page: int, is_admin: bool, language: str, user_id: int = 0):
    rows = db.get_shared_stickers()
    start = page * SH_PER_PAGE
    chunk = rows[start:start + SH_PER_PAGE]

    markup = InlineKeyboardBuilder()
    if chunk:
        for row_id, file_id, title in chunk:
            markup.row(icon_button(
                f"💫 {title}",
                callback_data=f"stshsend_{row_id}",
            ))
        nav = []
        if page > 0:
            nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"stshpg_{page-1}"))
        if start + SH_PER_PAGE < len(rows):
            from data import paywall
            locked = page + 1 >= FREE_PAGES and not paywall.has(user_id, "stickers_all")
            nav.append(InlineKeyboardButton(text="➡️ 🔒 10 ⭐" if locked else "➡️",
                                            callback_data=f"stshpg_{page+1}"))
        if nav:
            markup.row(*nav)
        if is_admin:
            markup.row(icon_button(
                styled_text("add", "Stiker qo'shish"),
                callback_data="stshadd",
                style_key="add",
            ))
            markup.row(icon_button(
                styled_text("delete", "O'chirish rejimi"),
                callback_data="stshdel_0",
                style_key="delete",
            ))
    else:
        if is_admin:
            markup.row(icon_button(
                styled_text("add", "Birinchi stikerni qo'shish"),
                callback_data="stshadd",
                style_key="add",
            ))
<<<<<<< HEAD
    markup.row(_back_btn("st_menu", language))
=======
    markup.row(icon_button(
        "♻️ Orqaga",
        callback_data="st_menu",
        style_key="back",
    ))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    return markup, len(rows)


async def _show_shared(callback: CallbackQuery, page: int = 0):
    language = _lang(callback.from_user.id)
    is_admin = callback.from_user.id in ADMINS
    markup, total = _shared_markup(page, is_admin, language, callback.from_user.id)

    text = (
        f"⭐ <b>Stikerlar kolleksiyasi</b> ({total} ta) · 📄 {page + 1}/{max(1, (total + SH_PER_PAGE - 1) // SH_PER_PAGE)}\n\n"
        "Stikerni bosing - darhol yuboriladi.\n"
        "💡 Yuborilgan stikerni ustiga bosib <b>Add to Favorites</b> qilsangiz, "
        "doim qo'lingizda bo'ladi!\n"
    )
    if is_admin:
        text += "\n👑 <i>Admin bo'limi: ➕ qo'shish yoki 🗑 o'chirish mumkin (faqat sizga ko'rinadi)</i>"

    try:
        await callback.message.edit_text(text, parse_mode="HTML", reply_markup=markup.as_markup())
    except Exception:
        await callback.message.answer(text, parse_mode="HTML", reply_markup=markup.as_markup())
    await callback.answer()


@dp.callback_query(F.data == "st_shared")
async def shared_stickers(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await _show_shared(callback, 0)


@dp.callback_query(F.data.startswith("stshpg_"))
async def shared_stickers_page(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    page = int(callback.data.replace("stshpg_", ""))
    from data import paywall
    if page >= FREE_PAGES and not paywall.has(callback.from_user.id, "stickers_all"):
        try:
            await callback.message.edit_text(paywall.offer_text("stickers_all") +
                                             f"\n\n🆓 Birinchi {FREE_PAGES} sahifa bepul.",
                                             reply_markup=paywall.offer_kb("stickers_all", f"stshpg_{FREE_PAGES - 1}"))
        except Exception:
            pass
        return await callback.answer()
    await _show_shared(callback, page)


@dp.callback_query(F.data.startswith("stshsend_"))
async def send_shared_sticker(callback: CallbackQuery):
    row_id = int(callback.data.replace("stshsend_", ""))
    row = db.get_shared_sticker_file(row_id)
    if not row:
        await callback.answer("❌ Stiker topilmadi", show_alert=True)
        return
    _, file_id, title = row
    try:
        await bot.send_sticker(chat_id=callback.from_user.id, sticker=file_id)
        await callback.answer("✅ Yuborildi! Add to Favorites qiling 💡")
    except Exception as e:
        logger.warning(f"Umumiy stikerni yuborishda xato: {e}")
        await callback.answer("❌ Yuborilmadi, stiker eski bo'lishi mumkin", show_alert=True)


# --- Admin: umumiy kolleksiyaga stiker qo'shish ---

@dp.callback_query(F.data == "stshadd")
async def add_shared_start(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMINS:
        await callback.answer("❌ Faqat admin qo'sha oladi", show_alert=True)
        return
    await state.clear()
    await state.set_state(StickerAdminStates.AddingShared)
    await callback.message.answer(
        "➕ <b>Stiker qo'shish rejimi</b>\n\n"
        "Endi shu chatga stikerlarni yuboring (oddiy yoki forward qilib).\n"
        "Har biri kolleksiyaga qo'shiladi - nechta xohlasangiz shuncha.\n\n"
        "✅ Bitirish: <code>/stshdone</code> yukidagi tugma bilan",
        parse_mode="HTML",
        reply_markup=_shared_done_markup(),
    )
    await callback.answer()


def _shared_done_markup():
    markup = InlineKeyboardBuilder()
    markup.row(icon_button(
        styled_text("back", "Bajarildi"),
        callback_data="stshdone",
        style_key="back",
    ))
    return markup.as_markup()


@dp.message(F.text == "/stshdone", StickerAdminStates.AddingShared)
async def add_shared_done_cmd(message: Message, state: FSMContext):
    await state.clear()
    total = db.count_shared_stickers()
    await message.answer(f"✅ Bajarildi! Kolleksiyada jami {total} ta stiker.")


@dp.callback_query(F.data == "stshdone")
async def add_shared_done_cb(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMINS:
        await callback.answer("❌ Faqat admin", show_alert=True)
        return
    await state.clear()
    try:
        await callback.message.delete()
    except Exception:
        pass
    total = db.count_shared_stickers()
    await callback.message.answer(f"✅ Bajarildi! Kolleksiyada jami {total} ta stiker.")
    await callback.answer()


@dp.message(StickerAdminStates.AddingShared, F.sticker)
async def add_shared_sticker(message: Message, state: FSMContext):
    sticker = message.sticker
    title = sticker.emoji or (sticker.set_name or "Stiker")
    try:
        db.add_shared_sticker(sticker.file_id, title, message.from_user.id)
    except Exception as e:
        logger.warning(f"Umumiy stiker qo'shishda xato: {e}")
        await message.answer("❌ Saqlanmadi, qayta urinib ko'ring.")
        return
    total = db.count_shared_stickers()
    await message.answer(f"➕ Qo'shildi! ({html.escape(title)})\nKolleksiyada jami: {total} ta")


@dp.message(StickerAdminStates.AddingShared)
async def add_shared_hint(message: Message, state: FSMContext):
    """Stiker emas boshqa narsa yuborilsa - izoh beramiz. Buyruqlar keyingi handlerga o'tadi."""
    if message.text and message.text.startswith("/"):
        return  # None qaytadi - aiogram keyingi mos handlerni qidiradi
    await message.answer("📥 Aynan STIKER yuboring (oddiy yoki forward). Bitirish: /stshdone")


# --- Admin: umumiy kolleksiyadan o'chirish ---

@dp.callback_query(F.data.startswith("stshdel_"))
async def delete_shared_mode(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMINS:
        await callback.answer("❌ Faqat admin", show_alert=True)
        return
    await state.clear()
    page = int(callback.data.replace("stshdel_", ""))
    rows = db.get_shared_stickers()
    start = page * SH_PER_PAGE
    chunk = rows[start:start + SH_PER_PAGE]

    if not chunk:
        await callback.answer("❌ Kolleksiya bo'sh", show_alert=True)
        return

    markup = InlineKeyboardBuilder()
    for row_id, file_id, title in chunk:
        markup.row(icon_button(
            f"🗑 {title}",
            callback_data=f"stshr_{row_id}",
            style_key="delete",
        ))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"stshdel_{page-1}"))
    if start + SH_PER_PAGE < len(rows):
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"stshdel_{page+1}"))
    if nav:
        markup.row(*nav)
<<<<<<< HEAD
    markup.row(_back_button("st_shared", callback.from_user.id))
=======
    markup.row(icon_button("♻️ Orqaga", callback_data="st_shared", style_key="back"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4

    try:
        await callback.message.edit_text(
            "🗑 <b>Qaysi stikerni o'chiramiz?</b> (bosing)",
            parse_mode="HTML",
            reply_markup=markup.as_markup()
        )
    except Exception:
        await callback.message.answer(
            "🗑 <b>Qaysi stikerni o'chiramiz?</b> (bosing)",
            parse_mode="HTML",
            reply_markup=markup.as_markup()
        )
    await callback.answer()


@dp.callback_query(F.data.startswith("stshr_"))
async def delete_shared_confirm(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id not in ADMINS:
        await callback.answer("❌ Faqat admin", show_alert=True)
        return
    await state.clear()
    row_id = int(callback.data.replace("stshr_", ""))
    db.delete_shared_sticker(row_id)
    await callback.answer("🗑 O'chirildi!")
    await _show_shared(callback, 0)


# ---------------- Admin: /stadd_shared buyrug'i (klaviaturasiz qo'shish) ----------------

@dp.message(F.text == "/stadd_shared", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_add_shared_cmd(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(StickerAdminStates.AddingShared)
    await message.answer(
        "➕ <b>Stiker qo'shish rejimi</b>\n\n"
        "Stikerlarni yuboring (oddiy yoki forward).\n"
        "Bitirish: /stshdone",
        parse_mode="HTML",
        reply_markup=_shared_done_markup(),
    )


# ---------------- Inline rejim ----------------
# BotFather'da /setinline yoqilgan bo'lishi kerak.

from aiogram.types import InlineQuery, InlineQueryResultCachedSticker

@dp.inline_query()
async def inline_stickers(query: InlineQuery):
    """Inline rejim: admin to'plagan umumiy kolleksiyadan qidirish.
    BotFather'da /setinline yoqilgan bo'lishi kerak."""
    q = (query.query or "").strip()
    if q:
        rows = db.search_shared_stickers(q)
    else:
        rows = db.get_shared_stickers()

    results = []
    for row_id, file_id, title in (rows or [])[:20]:
        results.append(InlineQueryResultCachedSticker(
            id=str(row_id),
            sticker_file_id=file_id,
        ))
<<<<<<< HEAD
    await query.answer(results, cache_time=10, is_personal=True)
=======
    await query.answer(results, cache_time=10, is_personal=True)
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
