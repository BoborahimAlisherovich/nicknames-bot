"""Mashhur stikerlar — TO'PLAMLAR tizimi.

FOYDALANUVCHI:
- "Mashhur Stikerlar" → to'plamlar ro'yxati (sahifalangan). Har bir tugma = bitta
  Telegram to'plami. Bepul to'plam tugmasi bosilsa Telegram to'plamni to'liq ochadi,
  "Stikerlarni qo'shish" bilan hammasi bir bosishda o'rnatiladi (har bir stiker uchun
  alohida tugma yo'q).
- 🔒 Pullik to'plam → narxi ko'rsatiladi → Telegram Stars bilan to'lanadi → doimiy ochiladi.

ADMIN (ro'yxat ostidagi tugmalar, /admin → "🧩 Stiker to'plamlari", yoki /stpacks):
- ➕ To'plam qo'shish: to'plamdan istalgan stikerni (yoki t.me/addstickers/... havolasini)
  yuboring → tugmadagi nomni yozing → Bepul / Pullik (Stars soni) tanlang.
- ⚙️ Boshqarish: nomini, narxini o'zgartirish, o'chirish, nechta sotilganini ko'rish.

Bot katalogi (CURATED_PACKS) ishga tushganda bazaga qo'shiladi; admin qo'shgan
to'plamlar ro'yxat boshida turadi. Admin o'chirgan katalog to'plami qayta qo'shilmaydi.
"""
import asyncio
import html
import logging
import math
import re
import time

from aiogram import F
from aiogram.dispatcher.event.bases import SkipHandler
from aiogram.exceptions import TelegramBadRequest, TelegramRetryAfter
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (CallbackQuery, InlineKeyboardButton, InlineQuery, InlineQueryResultCachedSticker,
                           LabeledPrice, Message, PreCheckoutQuery)
from aiogram.utils.keyboard import InlineKeyboardBuilder

from data import paywall
from data.config import ADMINS
from filterss.admin import IsBotAdminFilter
from loader import bot, db, dp

logger = logging.getLogger(__name__)

# ---------------- Sozlamalar ----------------
PER_PAGE = 10            # bir sahifada nechta to'plam
TITLE_MAX = 40           # tugmadagi nom uzunligi
MAX_PRICE = 10_000       # Stars
LEGACY_PRICE = 10        # eski "premium" to'plamlar narxi (ko'chirishda)
REFRESH_EVERY = 24 * 3600  # stikerlar sonini Telegram'dan yangilash oralig'i

E_FIRE = "5472423702501006989"
E_BOX = "5334754611796388000"
E_BACK = "5215540531706242540"
E_STAR = paywall.STAR_ID

ADMIN_MENU_TEXT = "🧩 Stiker to'plamlari"

# ---------------- Bot katalogi ----------------
# Telegram'da mavjudligi tekshirilgan mashhur to'plamlar: (to'plam nomi, tugmadagi nom).
# Tartib = ro'yxatdagi tartib. Yangi qo'shish uchun shu yerga yozing yoki admin paneldan qo'shing.
CURATED_PACKS = [
    # Telegram'ning rasmiy harakatli to'plamlari
    ("UtyaDuck", "🦆 Utya o'rdak"),
    ("UtyaDuckFull", "🦆 Utya o'rdak 2"),
    ("HotCherry", "🍒 Hot Cherry"),
    ("ResistanceDog", "🐶 Resistance Dog"),
    ("MrCat", "🐱 Cathbert mushuk"),
    ("Monkey", "🐵 Ko'k maymuncha"),
    ("Turtle", "🐢 Donnie toshbaqa"),
    ("Hedgehog", "🦔 Tipratikan"),
    ("Koala", "🐨 La Koala"),
    ("Chick", "🐥 Jo'jacha"),
    ("Birds", "🐦 Qushchalar"),
    ("LoveBirds", "💕 Sevishgan qushlar"),
    ("TeddyBear", "🧸 Scarf Ace ayiqcha"),
    ("Snowman", "⛄ Qor odam"),
    ("Banana", "🍌 Banan"),
    ("wizard", "🧙 Sehrgar"),
    ("Mushroom", "🍄 Qo'ziqorin"),
    ("Ladybug", "🐞 Xonqizi"),
    ("Snail", "🐌 Shilliqqurt Shelldon"),
    ("Giraffe", "🦒 Jirafa"),
    ("Princess", "👸 Malika"),
    ("Butterfly", "✨ Yaltiroq qo'ng'iz"),
    ("Zombie", "🧟 Zombi"),
    # Emojilar
    ("AnimatedEmojies", "😀 Harakatli emojilar"),
    ("EmojiAnimations", "🎬 Emoji animatsiyalari"),
    ("appleemoji", "🙂 Emoji stikerlar"),
    ("sticker_vk", "😊 Smayliklar"),
    ("LoveCatsEmoji", "😻 Sevib qolgan mushuklar"),
    # Sevgi va yoqimtoy juftliklar
    ("BubuDudu", "❤️ Bubu & Dudu"),
    ("Milkmochaanimated", "🐻 Milk & Mocha (harakatli)"),
    ("MilkAndMocha", "🧸 Milk & Mocha"),
    ("GomaPeachCat", "🍑 Peach Cat (harakatli)"),
    ("peachmochi", "🍑 Mochi Mochi Peach"),
    ("PeachGoma", "🍑 Peach & Goma"),
    ("boboandtoto", "🐻 Bobo & Toto"),
    ("inlove", "💑 Sevishganlar"),
    ("ARFworld", "🦭 Sappy Seals"),
    # Yoqimtoy personajlar
    ("Betakkuma", "🐻 Betakkuma"),
    ("Korilakkuma", "🧸 Korilakkuma"),
    ("Brown", "🐻 Brown ayiq"),
    ("cinnamoroll2", "☁️ Cinnamoroll"),
    ("Hello_kitty", "🎀 Hello Kitty"),
    ("sanrio", "🌸 Sanrio"),
    ("chiikawa", "🐹 Chiikawa"),
    ("Kanahei", "🐰 Piske & Usagi"),
    ("usagyuuun", "🐇 Usagyuuun"),
    ("tonton_friends", "🐷 Tonton Friends"),
    ("Pusheen", "🐱 Pusheen"),
    ("Onionhead", "🧅 Onion Head"),
    ("MimiAndNeko", "🐱 Mimi & Neko"),
    ("pandabear", "🐼 Yururin Panda"),
    ("ChickBaby", "🐣 Baby Chick"),
    ("Senya", "🐱 Senya"),
    ("Mochi", "🍡 Mochi"),
    # Hayvonlar
    ("AnimatedDog", "🐕 Harakatli kuchukcha"),
    ("Funnyanimals", "🐾 Kulgili hayvonlar"),
    ("Animals", "🦁 Hayvonot bog'i"),
    ("PopCat", "🐈 Pop Cat"),
    ("Floppa", "😼 Floppa"),
    ("Lazy_cat", "😴 Dangasa mushuk"),
    ("Doggos", "🐶 Kuchukchalar"),
    ("sobachki", "🐕 Itlar"),
    ("ShibaInu2", "🐕 Shiba Inu"),
    ("FoxyFox", "🦊 Foxy tulki"),
    ("koalas", "🐨 Koalalar"),
    ("kapibara", "🦫 Kapibara"),
    ("Penguins", "🐧 Pingvinlar"),
    ("CuteBunny", "🐰 Yoqimtoy quyoncha"),
    ("BunnyBun", "🐰 Bun quyoncha"),
    ("rabbit", "🐇 Robert quyon"),
    ("CuteBear", "🐻 Yoqimtoy ayiqcha"),
    ("octopus", "🐙 Otto sakkizoyoq"),
    ("ghosts", "👻 Arvohchalar"),
    ("Dino_dino", "🦖 Dino"),
    ("Hampter", "🐹 Hampter"),
    ("CatJam", "🎵 Cat Jam"),
    ("ChristmasDuck", "🎄 Bayram o'rdaklari"),
    ("Dog_724c3_by_TgEmodziBot", "🐶 Oq kuchukcha"),
    # Mashhur VK personajlari
    ("spotty_vk", "🐶 Spotty"),
    ("tigerpersik_vk", "🐯 Tigr bolasi Persik"),
    ("Persik_vk", "🐱 Persik mushuk"),
    ("ruffy_vk", "🐶 Ruffy kuchukcha"),
    ("plushie_vk", "🦉 Plusha boyo'g'li"),
    ("kotik_vk", "🐱 Mushukcha"),
    ("kotya_vk", "😺 Kotya"),
    ("vasya_vk", "😺 Vasya mushuk"),
    ("mia_vk", "🐱 Miya"),
    ("shiba_vk", "🐕 Shiba"),
    ("bobby_vk", "🐶 Bobby"),
    ("pryanik_vk", "🍪 Pryanik"),
    ("bublik_vk", "🥯 Bublik"),
    ("sirnik_vk", "🧀 Sirnik"),
    ("bear_vk", "🐻 Ayiqcha"),
    ("Penguin_VK", "🐧 Peng pingvin"),
    ("duck_vk", "🦆 Utya (VK)"),
    ("fox_vk", "🦊 Tulkicha"),
    ("koala_vk", "🐨 Dariy koala"),
    ("bunnies_vk", "🐇 Quyonchalar"),
    ("bunny_vk", "🐰 Bunny"),
    ("seal_vk", "🦭 Sonya tyulen"),
    ("Kotiki_VK", "🐈 Mushuklar"),
    # Multfilmlar va filmlar
    ("Mashaandthebear", "👧 Masha va Ayiq"),
    ("smeshariki_vk", "🔵 Smeshariki"),
    ("luntik", "💜 Luntik"),
    ("barboskiny", "🐕 Barboskinlar"),
    ("cheburashka_vk", "🐒 Cheburashka"),
    ("prostokvashino", "🐱 Prostokvashino"),
    ("tomjerry", "🐭 Tom va Jerri"),
    ("Spongebobsquarepants", "🧽 SpongeBob"),
    ("simpsons", "🍩 Simpsonlar"),
    ("HomerSimpson", "🍩 Homer Simpson"),
    ("Rick_And_Morty", "🧪 Rick and Morty"),
    ("RickAndMorty", "🧪 Rick and Morty 2"),
    ("ToyStory", "🤠 Toy Story"),
    ("Pixar", "🎬 Pixar"),
    ("LiloStitch", "💙 Lilo & Stitch"),
    ("WinniePooh", "🍯 Vinni Pux"),
    ("Totoro", "🌳 Totoro"),
    ("Peanuts", "🐶 Snoopy"),
    ("LooneyTunes", "🐰 Looney Tunes"),
    # O'yinlar, anime, qahramonlar
    ("pokemon", "⚡ Pokemon"),
    ("Sonic", "💨 Sonic"),
    ("Minecraft", "⛏ Minecraft"),
    ("Avengers", "🦸 Qasoskorlar"),
    ("SpiderMan", "🕷 O'rgimchak odam"),
    ("BabyYoda", "👽 Baby Yoda"),
    ("DemonSlayer", "⚔️ Demon Slayer"),
    ("Jujutsukaisen", "🌀 Jujutsu Kaisen"),
    # Memlar
    ("ClassicMemes", "😂 Klassik memlar"),
    ("Memes", "😂 Memlar (harakatli)"),
    ("ragefaces", "😡 Rage Faces"),
    ("Trollface", "😏 Trollface"),
]

# Eski katalogdagi juda kichik/mos kelmaydigan to'plamlar (1-5 stiker yoki faqat premium emoji)
RETIRED_SETS = {"panda", "hamster", "hearts", "cutecats", "dmjduckxemoji"}

LINK_RE = re.compile(r"(?:https?://)?(?:t\.me|telegram\.me|telegram\.dog)/(?:addstickers|addemoji)/([A-Za-z0-9_]{1,64})")
NAME_RE = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,63}")

_bg_tasks: set[asyncio.Task] = set()


class PackAdmin(StatesGroup):
    source = State()    # to'plamdan stiker yoki havola kutilmoqda
    title = State()     # tugmadagi nom
    kind = State()      # bepul / pullik
    price = State()     # Stars soni
    rename = State()    # mavjud to'plam nomini o'zgartirish
    reprice = State()   # mavjud to'plam narxini o'zgartirish


# ---------------- Yordamchilar ----------------

def is_admin(user_id: int) -> bool:
    return user_id in ADMINS


def item_key(pack_id: int) -> str:
    return f"stpack:{pack_id}"


def pack_link(pack: dict) -> str | None:
    if not pack.get("source_name"):
        return None
    kind = "addemoji" if pack.get("set_type") == "custom_emoji" else "addstickers"
    return f"https://t.me/{kind}/{pack['source_name']}"


def price_label(pack: dict) -> str:
    return "Bepul" if pack["price"] <= 0 else f"{pack['price']} ⭐"


def owned_pack_ids(user_id: int) -> set[int]:
    paywall._ensure()
    rows = db.execute("SELECT item FROM Unlocks WHERE user_id = ? AND item LIKE 'stpack:%'",
                      (user_id,), fetchall=True) or []
    return {int(item.split(":", 1)[1]) for (item,) in rows if item.split(":", 1)[1].isdigit()}


def has_access(user_id: int, pack: dict, owned: set[int] | None = None) -> bool:
    if pack["price"] <= 0 or is_admin(user_id):
        return True
    if owned is not None:
        return pack["id"] in owned
    return paywall.has(user_id, item_key(pack["id"]))


def tge(emoji_id: str, fallback: str) -> str:
    return f"<tg-emoji emoji-id='{emoji_id}'>{fallback}</tg-emoji>"


def back_button(callback_data: str, text: str = "Orqaga") -> InlineKeyboardButton:
    return InlineKeyboardButton(text=text, callback_data=callback_data, icon_custom_emoji_id=E_BACK)


def cancel_markup():
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="❌ Bekor qilish", callback_data="stadd:cancel"))
    return mk.as_markup()


async def show(target: Message | CallbackQuery, text: str, markup):
    """Callback bo'lsa xabarni tahrirlaydi, aks holda yangi xabar yuboradi."""
    if isinstance(target, CallbackQuery):
        try:
            await target.message.edit_text(text, reply_markup=markup, disable_web_page_preview=True)
            return
        except TelegramBadRequest as e:
            if "message is not modified" in str(e):
                return
        await target.message.answer(text, reply_markup=markup, disable_web_page_preview=True)
    else:
        await target.answer(text, reply_markup=markup, disable_web_page_preview=True)


def parse_price(text: str) -> int | None:
    digits = (text or "").replace(" ", "").replace(",", "").replace("⭐", "")
    if not digits.isdigit():
        return None
    value = int(digits)
    return value if 1 <= value <= MAX_PRICE else None


# ---------------- Katalog: ko'chirish va yangilash ----------------

def _migrate_legacy():
    """Eski tizimdan (kategoriya + alohida stikerlar) to'plamlar tizimiga bir martalik o'tish."""
    paywall._ensure()
    titles = {name.lower(): title for name, title in CURATED_PACKS}
    order = {name.lower(): float(i) for i, (name, _) in enumerate(CURATED_PACKS)}
    for pack in db.list_packs(active_only=False):
        source = (pack["source_name"] or "").lower()
        curated = bool(source) and not pack["created_by"]
        fields = {"origin": "curated" if curated else "admin"}
        if curated:
            fields["position"] = order.get(source, 500.0 + pack["id"])
            if source in titles:
                fields["title"] = titles[source]
            if source in RETIRED_SETS:
                fields["is_active"] = 0
        else:
            fields["position"] = -float(pack["id"])  # admin to'plamlari ro'yxat boshida
        if pack["is_premium"] and pack["price"] <= 0:
            # Eski "premium" to'plam pullik bo'lib qoladi; avval "Barcha stikerlar"ni
            # sotib olganlar uchun u bepul ochiq qoladi.
            fields["price"] = LEGACY_PRICE
            db.execute("INSERT OR IGNORE INTO Unlocks(user_id, item, paid, charge_id) "
                       "SELECT user_id, ?, 0, 'legacy' FROM Unlocks WHERE item = 'stickers_all'",
                       (item_key(pack["id"]),), commit=True)
        db.update_pack(pack["id"], **fields)


def sync_catalog():
    """Tarmoqsiz va tez: ko'chirish (bir marta) + katalogdagi yangi to'plamlarni qo'shish."""
    if db.get_setting("stpacks_v2") is None:
        _migrate_legacy()
        db.set_setting("stpacks_v2", "1")
    for index, (name, title) in enumerate(CURATED_PACKS):
        if db.get_pack_by_set(name) is None:
            db.create_pack(title, name, "regular", 0, 0, 0, "curated", float(index))


async def refresh_from_telegram(force: bool = False):
    """Stikerlar soni/turini Telegram'dan yangilaydi (fon rejimida, sutkada bir marta).
    Telegram'da o'chirib yuborilgan to'plamlar ro'yxatdan yashiriladi."""
    last = float(db.get_setting("stpacks_refreshed_at") or 0)
    if not force and 0 <= time.time() - last < REFRESH_EVERY:
        return
    sem = asyncio.Semaphore(4)

    async def one(pack: dict):
        async with sem:
            for _ in range(2):
                try:
                    st = await bot.get_sticker_set(name=pack["source_name"], request_timeout=20)
                except TelegramRetryAfter as e:
                    await asyncio.sleep(e.retry_after + 1)
                    continue
                except TelegramBadRequest as e:
                    if "STICKERSET_INVALID" in str(e).upper():
                        logger.warning("Stiker to'plami Telegram'da yo'q, yashirildi: %s", pack["source_name"])
                        db.update_pack(pack["id"], is_active=0)
                    return
                except Exception as e:  # tarmoq xatosi - keyingi safar urinamiz
                    logger.info("To'plamni yangilab bo'lmadi (%s): %s", pack["source_name"], e)
                    return
                db.update_pack(pack["id"], sticker_count=len(st.stickers), set_type=st.sticker_type,
                               source_name=st.name)
                return

    packs = [p for p in db.list_packs() if p["source_name"]]
    await asyncio.gather(*(one(p) for p in packs))
    db.set_setting("stpacks_refreshed_at", str(time.time()))
    logger.info("Stiker to'plamlari yangilandi: %s ta faol", db.count_packs())


async def _refresh_safely():
    try:
        await refresh_from_telegram()
    except Exception:
        logger.exception("Stiker to'plamlarini yangilashda xato")


@dp.startup()
async def _stickers_startup():
    try:
        sync_catalog()
    except Exception:
        logger.exception("Stiker katalogini tayyorlashda xato")
    # Tarmoq so'rovlari botni bloklamasligi uchun fon rejimida (bot darhol javob bera boshlaydi)
    task = asyncio.create_task(_refresh_safely())
    _bg_tasks.add(task)
    task.add_done_callback(_bg_tasks.discard)


# ---------------- To'plamlar ro'yxati ----------------

def list_view(user_id: int, page: int, manage: bool = False):
    total = db.count_packs()
    pages = max(1, math.ceil(total / PER_PAGE))
    page = min(max(page, 0), pages - 1)
    packs = db.list_packs(PER_PAGE, page * PER_PAGE)
    owned = owned_pack_ids(user_id) if not is_admin(user_id) else set()
    prefix = "stm" if manage else "stl"
    mode = ":m" if manage else ""

    mk = InlineKeyboardBuilder()
    for pack in packs:
        title = pack["title"]
        link = pack_link(pack)
        if manage:
            mk.row(InlineKeyboardButton(text=f"{title} · {price_label(pack)}",
                                        callback_data=f"stp:{pack['id']}:{page}{mode}"))
        elif not has_access(user_id, pack, owned):
            mk.row(InlineKeyboardButton(text=f"🔒 {title} · {pack['price']} ⭐",
                                        callback_data=f"stp:{pack['id']}:{page}"))
        elif link:
            # Bir bosishda Telegram to'plamni to'liq ochadi
            label = f"✅ {title}" if pack["price"] > 0 and not is_admin(user_id) else title
            mk.row(InlineKeyboardButton(text=label, url=link))
        else:
            mk.row(InlineKeyboardButton(text=title, callback_data=f"stp:{pack['id']}:{page}"))

    if pages > 1:
        nav = []
        if page > 0:
            nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"{prefix}:{page - 1}"))
        nav.append(InlineKeyboardButton(text=f"{page + 1}/{pages}", callback_data="stnoop"))
        if page + 1 < pages:
            nav.append(InlineKeyboardButton(text="➡️", callback_data=f"{prefix}:{page + 1}"))
        mk.row(*nav)

    if is_admin(user_id):
        mk.row(InlineKeyboardButton(text="➕ To'plam qo'shish", callback_data="stadd"),
               InlineKeyboardButton(text="👁 Ko'rinish" if manage else "⚙️ Boshqarish",
                                    callback_data=f"{'stl' if manage else 'stm'}:{page}"))
    mk.row(back_button("back_to_menu"))

    if manage:
        text = (f"⚙️ <b>To'plamlarni boshqarish</b>\n\n"
                f"📦 <b>{total}</b> ta to'plam · 📄 {page + 1}/{pages}\n\n"
                "To'plamni tanlang: nomini, narxini o'zgartirish yoki o'chirish mumkin.")
    else:
        text = (f"{tge(E_FIRE, '🔥')} <b>Mashhur stikerlar</b>\n\n"
                f"{tge(E_BOX, '📦')} <b>{total}</b> ta to'plam · 📄 {page + 1}/{pages}\n\n"
                "👆 To'plam nomini bosing — Telegram uni to'liq ochadi. "
                "<b>«Stikerlarni qo'shish»</b> tugmasi bilan butun to'plam bir bosishda o'rnatiladi.\n"
                f"🔒 — pullik to'plam, {tge(E_STAR, '⭐')} Telegram Stars bilan bir marta ochiladi.")
        if is_admin(user_id):
            text += "\n\n👑 <i>Admin: ➕ to'plam qo'shish yoki ⚙️ boshqarish (faqat sizga ko'rinadi).</i>"
    return text, mk.as_markup()


MENU_TEXTS = ["Mashhur Stikerlar", "🔥 Popular Stickers", "Popular Stickers",
              "🔥 Популярные стикеры", "Популярные стикеры"]


@dp.message(F.text.in_(MENU_TEXTS), StateFilter("*"))
async def stickers_menu(message: Message, state: FSMContext):
    await state.clear()
    text, markup = list_view(message.from_user.id, 0)
    await show(message, text, markup)


@dp.callback_query(F.data.regexp(r"^st[lm]:\d+$"))
async def stickers_page(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    manage = callback.data.startswith("stm:") and is_admin(callback.from_user.id)
    text, markup = list_view(callback.from_user.id, int(callback.data.split(":")[1]), manage)
    await show(callback, text, markup)
    await callback.answer()


# Eski xabarlardagi tugmalar (oldingi versiya) ham yangi ro'yxatni ochadi
@dp.callback_query(F.data.in_({"st_menu", "stpack_list", "stpack_static"})
                   | F.data.startswith(("stcat_", "stpk_", "sttr_", "stsendpk_", "staddpk_")))
async def legacy_sticker_buttons(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    text, markup = list_view(callback.from_user.id, 0)
    await show(callback, text, markup)
    await callback.answer()


@dp.callback_query(F.data == "stnoop")
async def noop(callback: CallbackQuery):
    await callback.answer()


@dp.message(F.text.in_({ADMIN_MENU_TEXT, "/stpacks"}), IsBotAdminFilter(ADMINS), StateFilter("*"))
async def admin_packs_menu(message: Message, state: FSMContext):
    await state.clear()
    text, markup = list_view(message.from_user.id, 0, manage=True)
    await show(message, text, markup)


# ---------------- Bitta to'plam ----------------

def admin_card(pack: dict, page: int):
    link = pack_link(pack)
    kind = "premium emoji" if pack["set_type"] == "custom_emoji" else "stiker"
    sales = paywall.count_sales(item_key(pack["id"]))
    text = (f"⚙️ <b>{html.escape(pack['title'])}</b>\n\n"
            f"🔗 {link or 'Telegram to‘plamiga bog‘lanmagan (eski usulda qo‘shilgan)'}\n"
            f"📦 {pack['sticker_count'] or '—'} ta {kind}\n"
            f"💰 Narxi: <b>{price_label(pack)}</b>\n"
            f"🛒 Sotilgan: {sales} marta\n"
            f"🏷 {'Bot katalogidan' if pack['origin'] == 'curated' else 'Admin qo‘shgan'}")
    mk = InlineKeyboardBuilder()
    if link:
        mk.row(InlineKeyboardButton(text="👀 To'plamni ochish", url=link))
    mk.row(InlineKeyboardButton(text="✏️ Nomini o'zgartirish", callback_data=f"sten:{pack['id']}:{page}"),
           InlineKeyboardButton(text="⭐ Narxi", callback_data=f"stpr:{pack['id']}:{page}"))
    mk.row(InlineKeyboardButton(text="⬆️ Birinchi o'ringa", callback_data=f"sttop:{pack['id']}:{page}"),
           InlineKeyboardButton(text="🗑 O'chirish", callback_data=f"stdl:{pack['id']}:{page}"))
    mk.row(back_button(f"stm:{page}"))
    return text, mk.as_markup()


def buy_card(pack: dict, page: int):
    count = f"📦 {pack['sticker_count']} ta stiker\n" if pack["sticker_count"] else ""
    text = (f"🔒 <b>{html.escape(pack['title'])}</b>\n\n"
            f"{count}"
            f"💰 Narxi: <b>{pack['price']}</b> {tge(E_STAR, '⭐')} — bir martalik to'lov\n\n"
            "To'lovdan so'ng to'plam siz uchun doimiy ochiladi va uni bir bosishda Telegram'ga qo'shasiz.")
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text=f"{pack['price']} Stars bilan sotib olish", callback_data=f"stbuy:{pack['id']}",
                                style="success", icon_custom_emoji_id=E_STAR))
    mk.row(back_button(f"stl:{page}"))
    return text, mk.as_markup()


def open_card(pack: dict, page: int):
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="➕ To'plamni qo'shish", url=pack_link(pack)))
    mk.row(back_button(f"stl:{page}"))
    return (f"✅ <b>{html.escape(pack['title'])}</b>\n\n"
            "Tugmani bosing va <b>«Stikerlarni qo'shish»</b>ni tanlang."), mk.as_markup()


@dp.callback_query(F.data.regexp(r"^stp:\d+:\d+(:m)?$"))
async def open_pack(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    _, pack_id, page, *_ = callback.data.split(":")
    pack, page, user_id = db.get_pack(int(pack_id)), int(page), callback.from_user.id
    if not pack or not pack["is_active"]:
        await callback.answer("❌ Bu to'plam endi mavjud emas", show_alert=True)
        text, markup = list_view(user_id, page)
        return await show(callback, text, markup)

    if is_admin(user_id):
        text, markup = admin_card(pack, page)
    elif not has_access(user_id, pack):
        text, markup = buy_card(pack, page)
    elif pack_link(pack):
        text, markup = open_card(pack, page)
    else:
        # Eski usulda (alohida stikerlar bilan) qo'shilgan to'plam: bitta stikerni yuboramiz,
        # uni bosganda Telegram butun to'plamni ko'rsatadi.
        file_id = db.first_pack_sticker(pack["id"])
        if not file_id:
            return await callback.answer("Bu to'plam hozircha bo'sh", show_alert=True)
        await bot.send_sticker(user_id, file_id)
        return await callback.answer("👇 Stikerni bosing — butun to'plam ochiladi")
    await show(callback, text, markup)
    await callback.answer()


# ---------------- Sotib olish (Telegram Stars) ----------------

@dp.callback_query(F.data.regexp(r"^stbuy:\d+$"))
async def buy_pack(callback: CallbackQuery, state: FSMContext):
    pack = db.get_pack(int(callback.data.split(":")[1]))
    if not pack or not pack["is_active"]:
        return await callback.answer("❌ Bu to'plam endi mavjud emas", show_alert=True)
    if has_access(callback.from_user.id, pack):
        text, markup = open_card(pack, 0) if pack_link(pack) else list_view(callback.from_user.id, 0)
        await show(callback, text, markup)
        return await callback.answer("✅ Bu to'plam sizda allaqachon ochiq")
    # To'lov xabari boshqa bo'lim holatiga tushib qolmasligi uchun
    await state.clear()
    await callback.answer()
    count = f"{pack['sticker_count']} ta stiker. " if pack["sticker_count"] else ""
    await bot.send_invoice(
        chat_id=callback.from_user.id,
        title=pack["title"][:32],
        description=f"«{pack['title']}» stiker to'plami. {count}Bir marta to'lanadi — doimiy ochiq."[:255],
        payload=item_key(pack["id"]),
        currency="XTR",
        provider_token="",
        prices=[LabeledPrice(label=pack["title"][:32], amount=pack["price"])],
    )


@dp.pre_checkout_query(F.invoice_payload.startswith("stpack:"))
async def pack_pre_checkout(query: PreCheckoutQuery):
    try:
        pack = db.get_pack(int(query.invoice_payload.split(":")[1]))
    except (ValueError, IndexError):
        pack = None
    if not pack or not pack["is_active"]:
        return await query.answer(ok=False, error_message="Bu to'plam endi sotuvda emas.")
    if pack["price"] <= 0:
        return await query.answer(ok=False, error_message="Bu to'plam endi bepul — ro'yxatdan oching.")
    if paywall.has(query.from_user.id, item_key(pack["id"])):
        return await query.answer(ok=False, error_message="Bu to'plam sizda allaqachon ochiq.")
    await query.answer(ok=True)


async def pack_paid(message: Message):
    """Stiker to'plami to'lovi. handlers/payments.py chaqiradi."""
    payment = message.successful_payment
    pack_id = int(payment.invoice_payload.split(":")[1])
    paywall.grant(message.from_user.id, item_key(pack_id), payment.total_amount,
                  payment.telegram_payment_charge_id)
    pack = db.get_pack(pack_id)
    title = html.escape(pack["title"]) if pack else f"#{pack_id}"
    mk = InlineKeyboardBuilder()
    if pack and pack_link(pack):
        mk.row(InlineKeyboardButton(text="➕ To'plamni qo'shish", url=pack_link(pack)))
    mk.row(InlineKeyboardButton(text="📦 Barcha to'plamlar", callback_data="stl:0"))
    await message.answer(f"✅ To'lov qabul qilindi! <b>{title}</b> to'plami endi siz uchun ochiq.\n\n"
                         "Tugmani bosing va <b>«Stikerlarni qo'shish»</b>ni tanlang. Rahmat! 💝",
                         reply_markup=mk.as_markup())
    for admin_id in ADMINS:
        try:
            await bot.send_message(admin_id, f"🔓 Stiker to'plami sotildi: <b>{title}</b> — {payment.total_amount} ⭐\n"
                                             f"👤 {html.escape(message.from_user.full_name)} "
                                             f"(<code>{message.from_user.id}</code>)")
        except Exception:
            pass


# ---------------- Admin: to'plam qo'shish ----------------

async def start_add(target: Message, state: FSMContext):
    await state.clear()
    await state.set_state(PackAdmin.source)
    await target.answer(
        "➕ <b>Yangi to'plam qo'shish</b>\n\n"
        "1️⃣ To'plamdagi <b>istalgan stikerni</b> yuboring (forward ham bo'ladi)\n"
        "yoki havolasini yuboring, masalan:\n<code>https://t.me/addstickers/UtyaDuck</code>",
        reply_markup=cancel_markup(), disable_web_page_preview=True)


@dp.callback_query(F.data == "stadd")
async def add_pack_button(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    await callback.answer()
    await start_add(callback.message, state)


@dp.message(F.text == "/addpack", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def add_pack_command(message: Message, state: FSMContext):
    await start_add(message, state)


@dp.callback_query(F.data == "stadd:cancel")
async def add_pack_cancel(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.answer("Bekor qilindi")
    try:
        await callback.message.edit_text("❌ Bekor qilindi.")
    except TelegramBadRequest:
        pass


@dp.message(F.text == "/cancel", StateFilter(PackAdmin))
async def add_pack_cancel_cmd(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("❌ Bekor qilindi.")


def _is_command(message: Message) -> bool:
    return bool(message.text and message.text.startswith("/"))


@dp.message(PackAdmin.source)
async def add_pack_source(message: Message, state: FSMContext):
    if _is_command(message):
        raise SkipHandler()  # boshqa buyruqlar o'z handleriga o'tsin
    name = None
    if message.sticker:
        name = message.sticker.set_name
        if not name:
            return await message.answer("Bu stiker hech qaysi to'plamga tegishli emas. Boshqasini yuboring.")
    elif message.text:
        text = message.text.strip()
        match = LINK_RE.search(text)
        if match:
            name = match.group(1)
        elif NAME_RE.fullmatch(text):
            name = text
    if not name:
        return await message.answer("📥 To'plamdagi stikerni yoki t.me/addstickers/... havolasini yuboring.",
                                    reply_markup=cancel_markup(), disable_web_page_preview=True)

    try:
        sticker_set = await bot.get_sticker_set(name=name, request_timeout=20)
    except TelegramBadRequest:
        return await message.answer("❌ Bunday to'plam Telegram'da topilmadi. Boshqasini yuboring.",
                                    reply_markup=cancel_markup())
    except Exception as e:
        logger.warning("getStickerSet xatosi (%s): %s", name, e)
        return await message.answer("⚠️ Telegram hozir javob bermadi. Qaytadan yuboring.",
                                    reply_markup=cancel_markup())

    existing = db.get_pack_by_set(sticker_set.name)
    note = ""
    if existing and existing["is_active"]:
        note = (f"ℹ️ Bu to'plam ro'yxatda bor edi (<b>{html.escape(existing['title'])}</b>). "
                "Saqlaganingizdan so'ng u yangi nom va narx bilan <b>birinchi o'ringa</b> chiqadi.\n\n")

    await state.update_data(set_name=sticker_set.name, set_type=sticker_set.sticker_type,
                            count=len(sticker_set.stickers), tg_title=sticker_set.title,
                            existing_id=existing["id"] if existing else None)
    await state.set_state(PackAdmin.title)
    keep = sticker_set.title[:TITLE_MAX]
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text=f"«{keep}» qoldirish", callback_data="stadd:keep"))
    mk.row(InlineKeyboardButton(text="❌ Bekor qilish", callback_data="stadd:cancel"))
    await message.answer(
        f"✅ Topildi: <b>{html.escape(sticker_set.title)}</b> · {len(sticker_set.stickers)} ta stiker\n\n"
        f"{note}"
        f"2️⃣ Tugmada ko'rinadigan <b>nomni</b> yozing (≤{TITLE_MAX} belgi).\n"
        "Masalan: <code>🐱 Yoqimtoy mushuklar</code>",
        reply_markup=mk.as_markup())


async def ask_kind(target: Message, state: FSMContext, title: str):
    await state.update_data(title=title)
    await state.set_state(PackAdmin.kind)
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="🆓 Bepul", callback_data="stadd:free"),
           InlineKeyboardButton(text="⭐ Pullik", callback_data="stadd:paid"))
    mk.row(InlineKeyboardButton(text="❌ Bekor qilish", callback_data="stadd:cancel"))
    await target.answer(f"Nomi: <b>{html.escape(title)}</b>\n\n3️⃣ To'plam <b>bepulmi yoki pullik</b>?",
                        reply_markup=mk.as_markup())


@dp.message(PackAdmin.title, F.text)
async def add_pack_title(message: Message, state: FSMContext):
    title = message.text.strip()
    if not title or len(title) > TITLE_MAX:
        return await message.answer(f"Nom 1–{TITLE_MAX} belgidan iborat bo'lsin. Qaytadan yozing.")
    await ask_kind(message, state, title)


@dp.callback_query(F.data == "stadd:keep", PackAdmin.title)
async def add_pack_keep_title(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    await callback.answer()
    await ask_kind(callback.message, state, data["tg_title"][:TITLE_MAX])


@dp.callback_query(F.data == "stadd:free", PackAdmin.kind)
async def add_pack_free(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await finish_add(callback.message, state, callback.from_user.id, 0)


@dp.callback_query(F.data == "stadd:paid", PackAdmin.kind)
async def add_pack_paid(callback: CallbackQuery, state: FSMContext):
    await state.set_state(PackAdmin.price)
    await callback.answer()
    await callback.message.answer(f"4️⃣ Narxini yozing — nechta {tge(E_STAR, '⭐')} Stars (1–{MAX_PRICE}):\n"
                                  "Masalan: <code>25</code>", reply_markup=cancel_markup())


@dp.message(PackAdmin.price, F.text)
async def add_pack_price(message: Message, state: FSMContext):
    price = parse_price(message.text)
    if price is None:
        return await message.answer(f"❗ 1 dan {MAX_PRICE} gacha butun son yozing.")
    await finish_add(message, state, message.from_user.id, price)


async def finish_add(target: Message, state: FSMContext, admin_id: int, price: int):
    data = await state.get_data()
    await state.clear()
    if "set_name" not in data:
        return await target.answer("Jarayon eskirgan. Qaytadan ➕ To'plam qo'shish bosing.")
    fields = dict(title=data["title"], source_name=data["set_name"], set_type=data["set_type"],
                  sticker_count=data["count"], price=price, position=db.top_pack_position())
    if data.get("existing_id"):  # ro'yxatda bor yoki avval o'chirilgan to'plam - yangilab, boshiga chiqaramiz
        pack_id = data["existing_id"]
        db.update_pack(pack_id, is_active=1, origin="admin", **fields)
    else:
        pack_id = db.create_pack(data["title"], data["set_name"], data["set_type"], data["count"], price,
                                 admin_id, "admin", fields["position"])
    pack = db.get_pack(pack_id)
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="👀 Ko'rish", url=pack_link(pack)),
           InlineKeyboardButton(text="⚙️ Sozlash", callback_data=f"stp:{pack_id}:0:m"))
    mk.row(InlineKeyboardButton(text="➕ Yana qo'shish", callback_data="stadd"))
    await target.answer(f"✅ <b>To'plam qo'shildi!</b>\n\n"
                        f"🏷 {html.escape(pack['title'])}\n"
                        f"💰 {price_label(pack)}\n"
                        f"📦 {pack['sticker_count']} ta stiker\n\n"
                        "«Mashhur stikerlar» ro'yxatida <b>birinchi</b> bo'lib turibdi.",
                        reply_markup=mk.as_markup())


# ---------------- Admin: tahrirlash / o'chirish ----------------

def _parse_pack_cb(data: str) -> tuple[int, int]:
    _, pack_id, page = data.split(":")
    return int(pack_id), int(page)


@dp.callback_query(F.data.regexp(r"^sten:\d+:\d+$"))
async def rename_start(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    pack_id, page = _parse_pack_cb(callback.data)
    pack = db.get_pack(pack_id)
    if not pack:
        return await callback.answer("❌ Topilmadi", show_alert=True)
    await state.set_state(PackAdmin.rename)
    await state.update_data(pack_id=pack_id, page=page)
    await callback.answer()
    await callback.message.answer(f"✏️ Yangi nomni yozing (≤{TITLE_MAX} belgi).\n"
                                  f"Hozirgi: <b>{html.escape(pack['title'])}</b>", reply_markup=cancel_markup())


@dp.message(PackAdmin.rename, F.text)
async def rename_finish(message: Message, state: FSMContext):
    title = message.text.strip()
    if not title or len(title) > TITLE_MAX:
        return await message.answer(f"Nom 1–{TITLE_MAX} belgidan iborat bo'lsin.")
    data = await state.get_data()
    await state.clear()
    db.update_pack(data["pack_id"], title=title)
    text, markup = admin_card(db.get_pack(data["pack_id"]), data.get("page", 0))
    await message.answer("✅ Nomi o'zgardi.\n\n" + text, reply_markup=markup, disable_web_page_preview=True)


@dp.callback_query(F.data.regexp(r"^stpr:\d+:\d+$"))
async def reprice_start(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    pack_id, page = _parse_pack_cb(callback.data)
    pack = db.get_pack(pack_id)
    if not pack:
        return await callback.answer("❌ Topilmadi", show_alert=True)
    await state.set_state(PackAdmin.reprice)
    await state.update_data(pack_id=pack_id, page=page)
    mk = InlineKeyboardBuilder()
    if pack["price"] > 0:
        mk.row(InlineKeyboardButton(text="🆓 Bepul qilish", callback_data=f"stfree:{pack_id}:{page}"))
    mk.row(InlineKeyboardButton(text="❌ Bekor qilish", callback_data="stadd:cancel"))
    await callback.answer()
    await callback.message.answer(f"⭐ <b>{html.escape(pack['title'])}</b> — hozir: {price_label(pack)}\n\n"
                                  f"Yangi narxni yozing (1–{MAX_PRICE} Stars):", reply_markup=mk.as_markup())


@dp.message(PackAdmin.reprice, F.text)
async def reprice_finish(message: Message, state: FSMContext):
    price = parse_price(message.text)
    if price is None:
        return await message.answer(f"❗ 1 dan {MAX_PRICE} gacha butun son yozing.")
    data = await state.get_data()
    await state.clear()
    db.update_pack(data["pack_id"], price=price)
    text, markup = admin_card(db.get_pack(data["pack_id"]), data.get("page", 0))
    await message.answer("✅ Narx yangilandi.\n\n" + text, reply_markup=markup, disable_web_page_preview=True)


@dp.callback_query(F.data.regexp(r"^stfree:\d+:\d+$"))
async def make_free(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    await state.clear()
    pack_id, page = _parse_pack_cb(callback.data)
    db.update_pack(pack_id, price=0)
    text, markup = admin_card(db.get_pack(pack_id), page)
    await show(callback, text, markup)
    await callback.answer("🆓 Endi bepul")


@dp.callback_query(F.data.regexp(r"^sttop:\d+:\d+$"))
async def move_to_top(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    await state.clear()
    pack_id, _ = _parse_pack_cb(callback.data)
    if not db.get_pack(pack_id):
        return await callback.answer("❌ Topilmadi", show_alert=True)
    db.update_pack(pack_id, position=db.top_pack_position())
    await callback.answer("⬆️ Ro'yxat boshiga chiqarildi")
    text, markup = list_view(callback.from_user.id, 0, manage=True)
    await show(callback, text, markup)


@dp.callback_query(F.data.regexp(r"^stdl:\d+:\d+$"))
async def delete_ask(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    pack_id, page = _parse_pack_cb(callback.data)
    pack = db.get_pack(pack_id)
    if not pack:
        return await callback.answer("❌ Topilmadi", show_alert=True)
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="🗑 Ha, o'chirish", callback_data=f"stdly:{pack_id}:{page}"),
           InlineKeyboardButton(text="Yo'q", callback_data=f"stp:{pack_id}:{page}:m"))
    await show(callback, f"🗑 <b>{html.escape(pack['title'])}</b> ro'yxatdan o'chirilsinmi?", mk.as_markup())
    await callback.answer()


@dp.callback_query(F.data.regexp(r"^stdly:\d+:\d+$"))
async def delete_confirm(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    pack_id, page = _parse_pack_cb(callback.data)
    db.update_pack(pack_id, is_active=0)
    await callback.answer("🗑 O'chirildi")
    text, markup = list_view(callback.from_user.id, page, manage=True)
    await show(callback, text, markup)


@dp.callback_query(F.data.startswith("stadd:"))
async def stale_flow_button(callback: CallbackQuery):
    await callback.answer("Bu jarayon tugagan. Qaytadan boshlang.", show_alert=True)


@dp.message(StateFilter(PackAdmin.title, PackAdmin.price, PackAdmin.rename, PackAdmin.reprice))
async def flow_hint(message: Message):
    if _is_command(message):
        raise SkipHandler()
    await message.answer("✍️ Javobni matn bilan yozing yoki ❌ Bekor qilish tugmasini bosing.",
                         reply_markup=cancel_markup())


# ---------------- Inline rejim uchun umumiy stikerlar (faqat admin boshqaradi) ----------------
# BotFather'da /setinline yoqilgan bo'lsa, @bot_nomi yozilganda shu stikerlar chiqadi.
# Admin: /stadd_shared (qo'shish), /stshared (ko'rish va o'chirish).

class SharedAdmin(StatesGroup):
    adding = State()


SH_PER_PAGE = 8


def _shared_done_markup():
    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="✅ Bajarildi", callback_data="stshdone"))
    return mk.as_markup()


@dp.message(F.text == "/stadd_shared", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def shared_add_start(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(SharedAdmin.adding)
    await message.answer("➕ <b>Inline stikerlar</b>\n\nStikerlarni yuboring (oddiy yoki forward).\n"
                         "Bitirish: /stshdone", reply_markup=_shared_done_markup())


@dp.message(F.text == "/stshdone", SharedAdmin.adding)
async def shared_add_done_cmd(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(f"✅ Bajarildi! Jami {db.count_shared_stickers()} ta stiker.")


@dp.callback_query(F.data == "stshdone")
async def shared_add_done_cb(callback: CallbackQuery, state: FSMContext):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    await state.clear()
    await callback.message.answer(f"✅ Bajarildi! Jami {db.count_shared_stickers()} ta stiker.")
    await callback.answer()


@dp.message(SharedAdmin.adding, F.sticker)
async def shared_add_sticker(message: Message):
    sticker = message.sticker
    title = sticker.emoji or sticker.set_name or "Stiker"
    db.add_shared_sticker(sticker.file_id, title, message.from_user.id)
    await message.answer(f"➕ Qo'shildi! Jami: {db.count_shared_stickers()} ta")


@dp.message(SharedAdmin.adding)
async def shared_add_hint(message: Message):
    if _is_command(message):
        raise SkipHandler()
    await message.answer("📥 Aynan STIKER yuboring. Bitirish: /stshdone")


async def _shared_view(target, page: int):
    rows = db.get_shared_stickers() or []
    pages = max(1, math.ceil(len(rows) / SH_PER_PAGE))
    page = min(max(page, 0), pages - 1)
    mk = InlineKeyboardBuilder()
    for row_id, _file_id, title in rows[page * SH_PER_PAGE:(page + 1) * SH_PER_PAGE]:
        mk.row(InlineKeyboardButton(text=f"🗑 {title}", callback_data=f"stshr_{row_id}_{page}"))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"stshpg_{page - 1}"))
    if page + 1 < pages:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"stshpg_{page + 1}"))
    if nav:
        mk.row(*nav)
    text = (f"⭐ <b>Inline stikerlar</b> ({len(rows)} ta) · 📄 {page + 1}/{pages}\n\n"
            "O'chirish uchun bosing. Qo'shish: /stadd_shared")
    await show(target, text, mk.as_markup())


@dp.message(F.text == "/stshared", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def shared_list(message: Message, state: FSMContext):
    await state.clear()
    await _shared_view(message, 0)


@dp.callback_query(F.data.startswith("stshpg_"))
async def shared_page(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        return await callback.answer()
    await _shared_view(callback, int(callback.data.split("_")[1]))
    await callback.answer()


@dp.callback_query(F.data.startswith("stshr_"))
async def shared_delete(callback: CallbackQuery):
    if not is_admin(callback.from_user.id):
        return await callback.answer("❌ Faqat admin", show_alert=True)
    _, row_id, *rest = callback.data.split("_")
    db.delete_shared_sticker(int(row_id))
    await callback.answer("🗑 O'chirildi")
    await _shared_view(callback, int(rest[0]) if rest else 0)


@dp.inline_query()
async def inline_stickers(query: InlineQuery):
    q = (query.query or "").strip()
    rows = db.search_shared_stickers(q) if q else db.get_shared_stickers()
    results = [InlineQueryResultCachedSticker(id=str(row_id), sticker_file_id=file_id)
               for row_id, file_id, _title in (rows or [])[:20]]
    await query.answer(results, cache_time=10, is_personal=True)
