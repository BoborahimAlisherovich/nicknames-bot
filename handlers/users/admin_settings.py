"""Admin panel: Gemini API kalitini va karta raqamlarini qo'shish/almashtirish."""
import html

from aiogram import F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message

from data import settings
from filterss.admin import IsBotAdminFilter
from loader import ADMINS, db, dp


class Adm(StatesGroup):
    api_key = State()
    card = State()
    owner = State()


<<<<<<< HEAD
PREMIUM = {
    "⚡": "5300897857048454230", "🇬🇧": "5202196682497859879", "🤖": "5255883984151276991",
    "🧩": "5260683090413525139", "🔢": "5415801095643506813", "❓": "5188540541922480562",
    "🔤": "5298595857657014437", "🎬": "5375464961822695044", "✂": "5237808360882977239",
    "🎲": "5375098145845851916",
    "📚": "5373098009640836781", "🧠": "5237799019329105246",
    "✍": "5458382591121964689", "➡": "5877468380125990242", "🎯": "5310278924616356636", "🏀": "5305314298904453400",
    "⚽": "5375159220280762629", "🎳": "5370853837689070338", "🎰": "5247001029710479057",
    "🏆": "5424767999515040992",
    "🟢": "5852777287451151788", "🟡": "5852855309827051115", "🔴": "5852753450382659113",
    "🔁": "5877410604225924969",
}


E_BOLT = "<tg-emoji emoji-id='5300897857048454230'>⚡️</tg-emoji>"
E_OK = "<tg-emoji emoji-id='5197688912457245639'>✅</tg-emoji>"
E_NO = "<tg-emoji emoji-id='5852812849780362931'>❌</tg-emoji>"
E_STAR = "<tg-emoji emoji-id='5346309121794659890'>⭐️</tg-emoji>"


def b(text, cb, style=None):
    kw = {}
    if style:
        kw["style"] = style
    clean = text.replace("\ufe0f", "").lstrip()
    for emo, eid in PREMIUM.items():
        if clean.startswith(emo):
            rest = clean[len(emo):].strip()
            if rest:                       # matn bo'sh bo'lib qolmasin
                text = rest
            kw["icon_custom_emoji_id"] = eid
            break
    return InlineKeyboardButton(text=text, callback_data=cb, **kw)
=======
def b(text, cb, style=None):
    return InlineKeyboardButton(text=text, callback_data=cb, **({"style": style} if style else {}))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4


def mask(k: str) -> str:
    return f"{k[:6]}…{k[-4:]}" if len(k) > 12 else ("✅ bor" if k else "❌ yo'q")


# ------------------------------------------------------------- Gemini API
def api_view():
    k = settings.gemini_key()
    text = f"🔑 <b>Gemini API kalit</b>\n\nHozirgi: <code>{html.escape(mask(k))}</code>"
    rows = [[b("✏️ Qo'shish / Almashtirish", "adm:api_set", "success")]]
    if k:
        rows.append([b("🧪 Tekshirish", "adm:api_test", "primary"), b("🗑 O'chirish", "adm:api_del", "danger")])
    return text, InlineKeyboardMarkup(inline_keyboard=rows)


@dp.message(F.text == "🔑 Gemini API", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def api_menu(m: Message, state: FSMContext):
    await state.clear()
    t, k = api_view()
    await m.answer(t, reply_markup=k)


@dp.callback_query(F.data == "adm:api_set", IsBotAdminFilter(ADMINS))
async def api_set(c: CallbackQuery, state: FSMContext):
    await state.set_state(Adm.api_key)
    await c.message.answer("🔑 Yangi Gemini API kalitini yuboring\n(https://aistudio.google.com/apikey)\n\n/cancel — bekor qilish")
    await c.answer()


@dp.message(Adm.api_key, F.text, IsBotAdminFilter(ADMINS))
async def api_save(m: Message, state: FSMContext):
    await state.clear()
    if m.text.startswith("/"):
        return await m.answer("Bekor qilindi")
    key = m.text.strip()
    try:
        await m.delete()  # kalit chatda ochiq qolmasin
    except Exception:
        pass
    db.set_setting("gemini_key", key)
    from handlers.users.studio import ai
    ok = await ai("Bir so'zda: salom")
    await m.answer(f"✅ Kalit saqlandi: <code>{html.escape(mask(key))}</code>\n"
                   + ("🟢 AI ishlayapti" if ok else "🔴 AI javob bermadi — kalitni tekshiring"))


@dp.callback_query(F.data == "adm:api_test", IsBotAdminFilter(ADMINS))
async def api_test(c: CallbackQuery):
    await c.answer("⏳")
    from handlers.users.studio import ai
    res = await ai("Bir so'zda: salom")
    await c.message.answer(f"🟢 Ishlayapti: {html.escape(res)}" if res else "🔴 AI javob bermadi")


@dp.callback_query(F.data == "adm:api_del", IsBotAdminFilter(ADMINS))
async def api_del(c: CallbackQuery):
    db.set_setting("gemini_key", "")
    t, k = api_view()
    await c.message.edit_text(t, reply_markup=k)
    await c.answer("O'chirildi")


# ------------------------------------------------------------- Kartalar
def cards_view():
    items = settings.cards()
    owner = settings.card_owner()
    lines = "\n".join(f"{i + 1}. <code>{html.escape(n)}</code>" for i, n in enumerate(items)) or "— karta yo'q"
    text = f"💳 <b>Donat kartalari</b>\n\n{lines}\n\n👤 Egasi: {html.escape(owner) or '—'}"
    rows = [[b(f"🗑 {n}", f"adm:cdel:{i}", "danger")] for i, n in enumerate(items)]
    rows.append([b("➕ Karta qo'shish", "adm:cadd", "success"), b("👤 Egasini o'zgartirish", "adm:owner", "primary")])
    return text, InlineKeyboardMarkup(inline_keyboard=rows)


@dp.message(F.text == "💳 Kartalar", IsBotAdminFilter(ADMINS), StateFilter("*"))
async def cards_menu(m: Message, state: FSMContext):
    await state.clear()
    t, k = cards_view()
    await m.answer(t, reply_markup=k)


@dp.callback_query(F.data == "adm:cadd", IsBotAdminFilter(ADMINS))
async def card_add(c: CallbackQuery, state: FSMContext):
    await state.set_state(Adm.card)
    await c.message.answer("💳 Karta raqamini yuboring (16 raqam)\nMasalan: 8600 1234 5678 9012\n\n/cancel — bekor qilish")
    await c.answer()


@dp.message(Adm.card, F.text, IsBotAdminFilter(ADMINS))
async def card_save(m: Message, state: FSMContext):
    if m.text.startswith("/"):
        await state.clear()
        return await m.answer("Bekor qilindi")
    digits = "".join(ch for ch in m.text if ch.isdigit())
    if len(digits) != 16:
        return await m.answer("❗ Karta raqami 16 ta raqamdan iborat bo'lishi kerak. Qaytadan yuboring:")
    await state.clear()
    num = " ".join(digits[i:i + 4] for i in range(0, 16, 4))
    items = settings.cards()
    if num not in items:
        settings.set_cards(items + [num])
    t, k = cards_view()
    await m.answer("✅ Karta qo'shildi\n\n" + t, reply_markup=k)


@dp.callback_query(F.data.startswith("adm:cdel:"), IsBotAdminFilter(ADMINS))
async def card_del(c: CallbackQuery):
    items = settings.cards()
    i = int(c.data.split(":")[2])
    if 0 <= i < len(items):
        items.pop(i)
        settings.set_cards(items)
    t, k = cards_view()
    await c.message.edit_text(t, reply_markup=k)
    await c.answer("O'chirildi")


@dp.callback_query(F.data == "adm:owner", IsBotAdminFilter(ADMINS))
async def owner_set(c: CallbackQuery, state: FSMContext):
    await state.set_state(Adm.owner)
    await c.message.answer("👤 Karta egasining ism-familiyasini yuboring:\n\n/cancel — bekor qilish")
    await c.answer()


@dp.message(Adm.owner, F.text, IsBotAdminFilter(ADMINS))
async def owner_save(m: Message, state: FSMContext):
    await state.clear()
    if m.text.startswith("/"):
        return await m.answer("Bekor qilindi")
    db.set_setting("card_owner", m.text.strip()[:64])
    t, k = cards_view()
    await m.answer("✅ Saqlandi\n\n" + t, reply_markup=k)
