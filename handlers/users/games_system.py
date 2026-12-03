"""Brauzer o'yinlari (Poki) — Telegram ichida WebApp sifatida ochiladi.

O'yinlar ro'yxati data/games.json da: har bir rasm va havola tekshirilgan.
"""
import html
import json
import logging
import os
import random
<<<<<<< HEAD
import re
=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4

from aiogram import F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import (CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup,
                           InputMediaPhoto, Message, WebAppInfo)

from data.texts import get_texts
from loader import db, dp

logger = logging.getLogger(__name__)
texts = get_texts()

_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "games.json")
with open(_PATH, encoding="utf-8") as f:
    GAMES: list[dict] = json.load(f)

CATEGORIES = sorted({g["category"] for g in GAMES}, key=lambda c: [g["category"] for g in GAMES].index(c))

<<<<<<< HEAD
# --- Custom emoji ID lar (matn uchun) ---
E_GAME = "5467583879948803288"
E_NOTE = "5217682607990418294"
E_FOLDER = "6039348811363520645"
E_PAGE = "5136764066924070873"
E_PHONE = "5215593209480127710"
E_CATS_TITLE = "5188613771114879469"
E_ALL = "5298711671450150501"   # 🌐 Barchasi

# kategoriya emojisi -> custom emoji ID (kalitlar games.json dagi bilan bir xil)
CAT_EMOJI_IDS = {
    "🏃": "5328192679157210719",   # Runner
    "⚡": "5300897857048454230",   # Action
    "🔫": "5377725257081696849",   # Shooter
    "🤪": "5411362113799071386",   # Ko'p o'yinchi
    "🧠": "5237799019329105246",   # Platformer
    "🏍": "5375286291183184841",   # Poyga (motor)
    "🚗": "5875145601682771643",   # Poyga (mashina)
    "🕹": "5193064907716728490",   # Arkada
    "🧩": "6024065724291488135",   # Boshqotirma
    "🏪": "5879814368572478751",   # Simulyator
    "♟": "5352698130460612539",   # Stol o'yinlari
    "🃏": "5260687273711669184",   # Karta o'yinlari
    "🎱": "6172284929712332560",   # Sport (bilyard)
    "🏈": "6030815299756890346",   # Sport (amerika futboli)
    "🏀": "5384327463629233871",   # Sport (basketbol)
    "⚽": "5375159220280762629",   # Sport (futbol)
}

# --- Custom emoji ID lar (tugmalar uchun) ---
BTN_PLAY = "5226639616257331466"
BTN_PREV = "6039539366177541657"   # ⬅️ orqaga
BTN_RANDOM = "5375106606931419838"
BTN_NEXT = "5877468380125990242"   # ➡️ oldinga
BTN_CATS = "5936254100017515732"
BTN_BACK = "5983279327574233274"


def _tg(emoji_id: str, fallback: str) -> str:
    return f'<tg-emoji emoji-id="{emoji_id}">{fallback}</tg-emoji>'


def _split_cat(category: str):
    """'🏃 Runner' -> ('🏃', 'Runner')"""
    parts = category.split(" ", 1)
    if len(parts) == 2 and not parts[0].isalnum():
        return parts[0], parts[1]
    return "", category


def _plain(text: str) -> str:
    """Tugma matnidan boshidagi emojini olib tashlaydi."""
    return re.sub(r"^[^\w]+", "", text).strip()

=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4

def _lang(user_id: int) -> str:
    user = db.select_user_by_id(telegram_id=user_id)
    return user[2] if user else "uz"


def _ids(cat: int) -> list[int]:
    """cat = -1 barcha o'yinlar, aks holda CATEGORIES indeksi."""
    if cat < 0:
        return list(range(len(GAMES)))
    return [i for i, g in enumerate(GAMES) if g["category"] == CATEGORIES[cat]]


def card(pos: int, cat: int, lang: str):
    ids = _ids(cat)
    pos %= len(ids)
    g = GAMES[ids[pos]]
<<<<<<< HEAD

    cat_emoji, cat_name = _split_cat(g["category"])
    if cat_emoji in CAT_EMOJI_IDS:
        cat_icon = _tg(CAT_EMOJI_IDS[cat_emoji], cat_emoji)
    else:
        cat_icon = html.escape(cat_emoji)

    caption = (f"{_tg(E_GAME, '🎮')} <b>{html.escape(g['name'])}</b>\n\n"
               f"{_tg(E_NOTE, '📝')} {html.escape(g['description'])}\n\n"
               f"{_tg(E_FOLDER, '📂')} {cat_icon}{html.escape(cat_name)}\n"
               f"{_tg(E_PAGE, '📄')}{pos + 1}/{len(ids)}\n\n"
               f"{_tg(E_PHONE, '📱')} Telegram ichida ochiladi — yuklab olish shart emas!")

    b = InlineKeyboardButton
    back_text = _plain(texts.get(lang, {}).get("back_button", "Orqaga")) or "Orqaga"
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [b(text="O'ynash", web_app=WebAppInfo(url=g["url"]), style="success",
           icon_custom_emoji_id=BTN_PLAY)],
        [b(text=" ", callback_data=f"gm:{cat}:{pos - 1}", style="primary",
           icon_custom_emoji_id=BTN_PREV),
         b(text="Tasodifiy", callback_data=f"gm:{cat}:r",
           icon_custom_emoji_id=BTN_RANDOM),
         b(text=" ", callback_data=f"gm:{cat}:{pos + 1}", style="primary",
           icon_custom_emoji_id=BTN_NEXT)],
        [b(text="Kategoriyalar", callback_data="gm:cats",
           icon_custom_emoji_id=BTN_CATS)],
        [b(text=back_text, callback_data="back_to_menu", style="danger",
           icon_custom_emoji_id=BTN_BACK)],
=======
    caption = (f"🎮 <b>{html.escape(g['name'])}</b>\n\n"
               f"📝 {html.escape(g['description'])}\n\n"
               f"📂 {html.escape(g['category'])}\n"
               f"📄 {pos + 1}/{len(ids)}\n\n"
               "📱 Telegram ichida ochiladi — yuklab olish shart emas!")
    b = InlineKeyboardButton
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [b(text="▶️ O'ynash", web_app=WebAppInfo(url=g["url"]), style="success")],
        [b(text="⬅️", callback_data=f"gm:{cat}:{pos - 1}", style="primary"),
         b(text="🎲 Tasodifiy", callback_data=f"gm:{cat}:r"),
         b(text="➡️", callback_data=f"gm:{cat}:{pos + 1}", style="primary")],
        [b(text="📂 Kategoriyalar", callback_data="gm:cats")],
        [b(text=texts.get(lang, {}).get("back_button", "♻️ Asosiy menyu"), callback_data="back_to_menu", style="danger")],
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    ])
    return g["image"], caption, kb


def cats_kb():
    b = InlineKeyboardButton
<<<<<<< HEAD
    rows = [[b(text=f"Barchasi ({len(GAMES)})", callback_data="gm:-1:0",
               style="success", icon_custom_emoji_id=E_ALL)]]
    pair = []
    for i, c in enumerate(CATEGORIES):
        emoji, name = _split_cat(c)
        eid = CAT_EMOJI_IDS.get(emoji)
        if eid:
            btn = b(text=f"{name} ({len(_ids(i))})", callback_data=f"gm:{i}:0",
                    style="primary", icon_custom_emoji_id=eid)
        else:
            btn = b(text=f"{c} ({len(_ids(i))})", callback_data=f"gm:{i}:0", style="primary")
        pair.append(btn)
=======
    rows = [[b(text=f"🌐 Barchasi ({len(GAMES)})", callback_data="gm:-1:0", style="success")]]
    pair = []
    for i, c in enumerate(CATEGORIES):
        pair.append(b(text=f"{c} ({len(_ids(i))})", callback_data=f"gm:{i}:0", style="primary"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        if len(pair) == 2:
            rows.append(pair)
            pair = []
    if pair:
        rows.append(pair)
    return InlineKeyboardMarkup(inline_keyboard=rows)


<<<<<<< HEAD
@dp.message(F.text.in_(["🎮 O'yinlar", "🎮 Games", "🎮 Игры", "O'yinlar", "Games", "Игры"]), StateFilter("*"))
=======
@dp.message(F.text.in_(["🎮 O'yinlar", "🎮 Games", "🎮 Игры"]), StateFilter("*"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
async def games_menu_handler(message: Message, state: FSMContext):
    await state.clear()
    photo, caption, kb = card(0, -1, _lang(message.from_user.id))
    try:
        await message.answer_photo(photo=photo, caption=caption, reply_markup=kb)
    except Exception as e:
        logger.warning("O'yin rasmi yuborilmadi: %s", e)
        await message.answer(caption, reply_markup=kb)


@dp.callback_query(F.data == "gm:cats")
async def games_categories(c: CallbackQuery):
<<<<<<< HEAD
    await c.message.answer(
        f"{_tg(E_CATS_TITLE, '📂')} <b>Kategoriyani tanlang:</b>",
        reply_markup=cats_kb(),
    )
=======
    await c.message.answer("📂 <b>Kategoriyani tanlang:</b>", reply_markup=cats_kb())
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    await c.answer()


@dp.callback_query(F.data.startswith("gm:"))
async def games_nav(c: CallbackQuery, state: FSMContext):
    await state.clear()
    _, cat, pos = c.data.split(":")
    cat = int(cat)
    pos = random.randrange(len(_ids(cat))) if pos == "r" else int(pos)
    photo, caption, kb = card(pos, cat, _lang(c.from_user.id))
    await c.answer()
    try:
        if c.message.photo:
            await c.message.edit_media(InputMediaPhoto(media=photo, caption=caption), reply_markup=kb)
            return
    except Exception as e:
        logger.warning("edit_media xato: %s", e)
    try:
        await c.message.answer_photo(photo=photo, caption=caption, reply_markup=kb)
    except Exception:
        await c.message.answer(caption, reply_markup=kb)
    if not c.message.photo:
        try:
            await c.message.delete()
        except Exception:
<<<<<<< HEAD
            pass
=======
            pass
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
