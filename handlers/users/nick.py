from aiogram.types import Message, InlineKeyboardButton, CallbackQuery
from loader import dp, db
from aiogram.filters import StateFilter
from aiogram import types, F
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.state import State, StatesGroup
from keyboard_buttons.admin_keyboard import create_back_button, create_menu_buttons, texts
from handlers.users.nick_ai import get_theme_buttons, generate_nicks, format_nicks_list
import html

from handlers.users import nick_styles

PAGE = 10


<<<<<<< HEAD
ICONS = {
    "🔤": "5298595857657014437", "✨": "5363992034728229166",
    "🎮": "5319120041780726017", "🥷": "5947405845162629459",
    "💖": "5465540480538254161", "🖤": "5341798298032294517",
    "😂": "5472363852131736400",
}
CROWN_MIX = "5226648085932840189"     # "Premium dizayn" tugmasi
CROWN_THEME = "5807868868886009920"   # "Premium" mavzu tugmasi


def ibtn(text, cb):
    """Matn boshidagi emojini premium ikonkaga almashtiradi."""
    clean = text.replace("\ufe0f", "").strip()
    first, _, rest = clean.partition(" ")
    icon = CROWN_MIX if (first == "👑" and cb.startswith("nst:mix")) else \
           CROWN_THEME if first == "👑" else ICONS.get(first)
    if icon and rest:
        return InlineKeyboardButton(text=rest, callback_data=cb, icon_custom_emoji_id=icon)
    return InlineKeyboardButton(text=text, callback_data=cb)


def sections_markup():
    mk = InlineKeyboardBuilder()
    mk.row(*[ibtn(t, f"nst:{k}:0:0") for k, (t, _) in list(nick_styles.SECTIONS.items())[:2]])
    mk.row(ibtn(nick_styles.SECTIONS["mix"][0], "nst:mix:0:0"))
    return mk


def add_theme_rows(markup):
    tb = get_theme_buttons()
    for i in range(0, len(tb), 2):
        markup.row(*[ibtn(f"{e} {l}", cb) for cb, e, l in tb[i:i + 2]])


SECTION_TEXT = (
    "<tg-emoji emoji-id='5310301743777586987'>✍️</tg-emoji> <b>{name}</b> <b>uchun bo'limni tanlang:</b>\n\n"
    "<tg-emoji emoji-id='5298595857657014437'>🔤</tg-emoji> <b>Shriftlar</b> · "
    "<tg-emoji emoji-id='5363992034728229166'>✨</tg-emoji> <b>Bezakli — bepul</b>\n"
    "<tg-emoji emoji-id='5244864167516604673'>👑</tg-emoji> <b>Premium dizayn — 10</b> "
    "<tg-emoji emoji-id='5229100877331074997'>⭐️</tg-emoji>\n"
    "<tg-emoji emoji-id='5300898922200340354'>🤖</tg-emoji> <b>Pastdagi mavzular — AI ijodiy niklar</b>"
)

=======
def sections_markup():
    mk = InlineKeyboardBuilder()
    mk.row(*[InlineKeyboardButton(text=t, callback_data=f"nst:{k}:0:0")
             for k, (t, _) in list(nick_styles.SECTIONS.items())[:2]])
    mk.row(InlineKeyboardButton(text=nick_styles.SECTIONS["mix"][0], callback_data="nst:mix:0:0"))
    return mk

>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
class NickState(StatesGroup):
    WaitingForName = State()

# Fetch button texts from languages.json
nick_button_texts = [
    texts["uz"]["menu"]["menu_button_11"],
    texts["us"]["menu"]["menu_button_11"],
    texts["ru"]["menu"]["menu_button_11"]
]

<<<<<<< HEAD
_BOT = "<tg-emoji emoji-id='5300898922200340354'>🤖</tg-emoji>"
_BOLT = "<tg-emoji emoji-id='5300897857048454230'>⚡️</tg-emoji>"

AI_THINKING = {
    "uz": f"{_BOT} <b>AI ishlayapti... ijodiy niklar yaratilmoqda (5-10 sekund)</b>",
    "us": f"{_BOT} <b>AI is working... generating creative nicks (5-10 seconds)</b>",
    "ru": f"{_BOT} <b>AI работает... создаю креативные ники (5-10 секунд)</b>",
=======
AI_THINKING = {
    "uz": "🤖 AI ishlayapti... ijodiy niklar yaratilmoqda (5-10 sekund)",
    "us": "🤖 AI is working... generating creative nicks (5-10 seconds)",
    "ru": "🤖 AI работает... создаю креативные ники (5-10 секунд)",
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
}
AI_SOURCE = {
    "uz": "🤖 AI yaratdi",
    "us": "🤖 Made by AI",
    "ru": "🤖 Создано AI",
}
LOCAL_SOURCE = {
    "uz": "⚡ Lokal generator",
    "us": "⚡ Local generator",
    "ru": "⚡ Локальный генератор",
}
<<<<<<< HEAD


def premium_title(text: str) -> str:
    """format_nicks_list tayyorlagan matndagi birinchi 🤖/⚡ ni premium emojiga almashtiradi."""
    text = text.replace("⚡️", "⚡")
    for emo, eid in (("🤖", "5300898922200340354"), ("⚡", "5300897857048454230")):
        if emo in text:
            return text.replace(emo, f"<tg-emoji emoji-id='{eid}'>{emo}</tg-emoji>", 1)
    return text

ICON_NEXT = "5877468380125990242"
ICON_PREV = "6039539366177541657"
ICON_REFRESH = "5877410604225924969"


def ai_nav_markup(theme_key: str, page: int, total_pages: int):
    markup = InlineKeyboardBuilder()
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="\u2800", callback_data=f"aipage_{theme_key}_{page - 1}",
                                        icon_custom_emoji_id=ICON_PREV))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text="\u2800", callback_data=f"aipage_{theme_key}_{page + 1}",
                                        icon_custom_emoji_id=ICON_NEXT))
    if nav:
        markup.row(*nav)
    markup.row(InlineKeyboardButton(text="Yana generatsiya", callback_data=f"aigen_{theme_key}",
                                    icon_custom_emoji_id=ICON_REFRESH))
    return markup.as_markup()
=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
CHOOSE_THEME = {
    "uz": "🎨 Kayfiyat/mavzu tanlang — AI sizga mos ijodiy niklar yaratadi:",
    "us": "🎨 Pick a vibe/theme — AI will create creative nicks for you:",
    "ru": "🎨 Выберите настроение/тему — AI создаст креативные ники:",
}

# Use state="*" to ensure the menu button works regardless of current state
@dp.message(F.text.in_(nick_button_texts), StateFilter("*"))
async def ask_nick_name(message: types.Message, state: FSMContext):
    # Clear any previous state
    await state.clear()
    await state.set_state(NickState.WaitingForName)

    telegram_id = message.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"

    prompt = {
<<<<<<< HEAD
        "uz": "<b><tg-emoji emoji-id='5215409994765216011'>📋</tg-emoji> Ismingizni yozib yuboring — fontlardan tashqari endi <tg-emoji emoji-id='5255883984151276991'>🤖</tg-emoji> AI ijodiy niklar ham yaratib beradi:</b>",
=======
        "uz": "✍️ Ismingizni yozib yuboring — fontlardan tashqari endi 🤖 AI ijodiy niklar ham yaratib beradi:",
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        "us": "✍️ Send your name — besides fonts, 🤖 AI now creates creative nicknames too:",
        "ru": "✍️ Напишите своё имя — теперь 🤖 AI тоже создаёт креативные ники:"
    }

    await message.answer(
        prompt.get(language, prompt["us"]),
        reply_markup=create_back_button(language)
    )

@dp.message(NickState.WaitingForName)
async def generate_short_nicks(message: types.Message, state: FSMContext):
    name = message.text
    telegram_id = message.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"

    # Check for back button
    back_btn_text = texts[language]["back_button"]
<<<<<<< HEAD
    BACK_TEXTS = {back_btn_text, "♻️ Orqaga", "♻️ Back", "♻️ Назад", "Orqaga", "Back", "Назад"}
    if name in BACK_TEXTS:
=======
    if name == back_btn_text:
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        await state.clear()
        home_msg = {"uz": "🏠 Bosh menyu", "us": "🏠 Home page", "ru": "🏠 Главное меню"}
        await message.answer(home_msg.get(language, home_msg["us"]), reply_markup=create_menu_buttons(language))
        return

    # Filter out commands
    if name.startswith('/'):
        # If user starts over, let it proceed to next handlers
        await state.clear()
        return

    # Update data (name saqlanadi - AI generatsiyada ishlatiladi)
    await state.update_data(name=name)

    # Kayfiyat/mavzu tanlash (AI). Eski shrift ro'yxati olib tashlandi -
    # foydalanuvchi faqat mavzu tanlaydi.
    markup = sections_markup()
<<<<<<< HEAD
    add_theme_rows(markup)

    await message.answer(
        SECTION_TEXT.format(name=html.escape(name)),
=======
    theme_buttons = get_theme_buttons()
    # 2 tadan qator
    for i in range(0, len(theme_buttons), 2):
        row = []
        for cb, emoji, label in theme_buttons[i:i+2]:
            row.append(InlineKeyboardButton(text=f"{emoji} {label}", callback_data=cb))
        markup.row(*row)

    await message.answer(
        f"✍️ <b>{html.escape(name)}</b> uchun bo'limni tanlang:\n\n"
        "🔤 Shriftlar · ✨ Bezakli — bepul\n👑 Premium dizayn — 10 ⭐\n"
        "🤖 Pastdagi mavzular — AI ijodiy niklar",
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        reply_markup=markup.as_markup()
    )


async def _render_ai_result(message, callback, name: str, theme_key: str, language: str, page: int = 0):
    """AI lokal/zaxira generatsiya va natijani ko'rsatish (callback orqali ishlatilmaydi - aigen handlerida bajeriladi)."""
    pass


@dp.callback_query(F.data.startswith("aigen_"))
async def ai_generate(callback: CallbackQuery, state: FSMContext):
    theme_key = callback.data.replace("aigen_", "")
    data = await state.get_data()
    name = data.get("name")
    if not name:
        await callback.answer("❌ Avval ismingizni yuboring!", show_alert=True)
        return

    user = db.select_user_by_id(telegram_id=callback.from_user.id)
    language = user[2] if user else "uz"

    await callback.message.answer(AI_THINKING.get(language, AI_THINKING["uz"]))

    # natijalarni to'liq ko'rsatish
    nicks, source = await generate_nicks(name, theme_key, language, count=20)
    source_label = AI_SOURCE.get(language, "🤖 AI") if source == "ai" else LOCAL_SOURCE.get(language, "⚡ Local")
    title = f"{source_label} · {theme_key.title()}"

    page_size = 10
    total_pages = (len(nicks) + page_size - 1) // page_size
    paginated = nicks[0:page_size]

<<<<<<< HEAD
    text = premium_title(format_nicks_list(paginated, title))

    await callback.message.answer(text, parse_mode="HTML", reply_markup=ai_nav_markup(theme_key, 0, total_pages))
=======
    text = format_nicks_list(paginated, title)

    markup = InlineKeyboardBuilder()
    nav = []
    if total_pages > 1:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"aipage_{theme_key}_1"))
    if nav:
        markup.row(*nav)
    markup.row(InlineKeyboardButton(
        text="🔄 Yana generatsiya",
        callback_data=f"aigen_{theme_key}"
    ))

    await callback.message.answer(text, parse_mode="HTML", reply_markup=markup.as_markup())
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    # ismni saqlab qolish (keyingi generatsiyalar uchun)
    await state.update_data(name=name)
    await callback.answer()


@dp.callback_query(F.data.startswith("aipage_"))
async def ai_page(callback: CallbackQuery, state: FSMContext):
    parts = callback.data.split("_")
    # aipage_{theme}_{page}
    theme_key = parts[1]
    page = int(parts[2])
    data = await state.get_data()
    name = data.get("name")
    if not name:
        await callback.answer("❌ Ma'lumot vaqti o'tib ketgan.", show_alert=True)
        return

    user = db.select_user_by_id(telegram_id=callback.from_user.id)
    language = user[2] if user else "uz"

    # saqlangan natijalar yo'q - qayta generatsiya (local tez, AI sekinroq)
    nicks, source = await generate_nicks(name, theme_key, language, count=20)
    source_label = AI_SOURCE.get(language, "🤖 AI") if source == "ai" else LOCAL_SOURCE.get(language, "⚡ Local")
    title = f"{source_label} · {theme_key.title()}"

    page_size = 10
    total_pages = (len(nicks) + page_size - 1) // page_size
    paginated = nicks[page*page_size:(page+1)*page_size]

<<<<<<< HEAD
    text = premium_title(format_nicks_list(paginated, title))
    markup = ai_nav_markup(theme_key, page, total_pages)

    try:
        await callback.message.edit_text(text, parse_mode="HTML", reply_markup=markup)
    except Exception:
        await callback.message.answer(text, parse_mode="HTML", reply_markup=markup)
=======
    text = format_nicks_list(paginated, title)
    markup = InlineKeyboardBuilder()
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton(text="⬅️", callback_data=f"aipage_{theme_key}_{page-1}"))
    if page < total_pages - 1:
        nav.append(InlineKeyboardButton(text="➡️", callback_data=f"aipage_{theme_key}_{page+1}"))
    if nav:
        markup.row(*nav)
    markup.row(InlineKeyboardButton(text="🔄 Yana generatsiya", callback_data=f"aigen_{theme_key}"))

    try:
        await callback.message.edit_text(text, parse_mode="HTML", reply_markup=markup.as_markup())
    except Exception:
        await callback.message.answer(text, parse_mode="HTML", reply_markup=markup.as_markup())
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    await callback.answer()


@dp.callback_query(F.data.startswith("nst:"))
async def nick_section(callback: CallbackQuery, state: FSMContext):
    _, kind, page, seed = callback.data.split(":")
    page = int(page)
    name = (await state.get_data()).get("name")
    if not name:
        return await callback.answer("❌ Avval ismingizni yuboring!", show_alert=True)
    if kind == "mix":
        from data import paywall
        if not paywall.has(callback.from_user.id, "nick_premium"):
            await callback.message.edit_text(paywall.offer_text("nick_premium"),
                                             reply_markup=paywall.offer_kb("nick_premium", "nst_back"))
            return await callback.answer()
    items = nick_styles.build(kind, name, seed)
    pages = (len(items) + PAGE - 1) // PAGE
    page %= pages
    chunk = items[page * PAGE:(page + 1) * PAGE]
    title, desc = nick_styles.SECTIONS[kind]
<<<<<<< HEAD
    t_emoji, _, t_name = title.partition(" ")
    t_icon = {"🔤": "5298595857657014437", "✨": "5363992034728229166",
              "👑": "5244864167516604673"}.get(t_emoji.replace("\ufe0f", ""))
    head = (f"<tg-emoji emoji-id='{t_icon}'>{t_emoji}</tg-emoji> <b>{t_name}</b>"
            if t_icon and t_name else f"<b>{title}</b>")
    lines = [f"{head} — <i>{desc}</i>",
             "<tg-emoji emoji-id='5197576216810402324'>👆</tg-emoji> Nikni bosing — nusxalanadi\n"]
    for i, (label, nick) in enumerate(chunk, page * PAGE + 1):
        tag = f" <i>({html.escape(label)})</i>" if label else ""
        lines.append(f"{i}. <code>{html.escape(nick)}</code>{tag}")
    lines.append(f"\n<tg-emoji emoji-id='5136764066924070873'>📄</tg-emoji> {page + 1}/{pages} · Jami: {len(items)}")

    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="\u2800", callback_data=f"nst:{kind}:{page - 1}:{seed}",
                                icon_custom_emoji_id="6039539366177541657"),
           InlineKeyboardButton(text="\u2800", callback_data=f"nst:{kind}:{page + 1}:{seed}",
                                icon_custom_emoji_id="5877468380125990242"))
    if kind == "mix":
        mk.row(InlineKeyboardButton(text="Yangi dizaynlar", callback_data=f"nst:mix:0:{int(seed) + 1}",
                                    icon_custom_emoji_id="6012661228910939253"))
    mk.row(InlineKeyboardButton(text="Boshqa bo'lim", callback_data="nst_back"))
=======
    lines = [f"{title} — <i>{desc}</i>", "👆 Nikni bosing — nusxalanadi\n"]
    for i, (label, nick) in enumerate(chunk, page * PAGE + 1):
        tag = f" <i>({html.escape(label)})</i>" if label else ""
        lines.append(f"{i}. <code>{html.escape(nick)}</code>{tag}")
    lines.append(f"\n📄 {page + 1}/{pages} · Jami: {len(items)}")

    mk = InlineKeyboardBuilder()
    mk.row(InlineKeyboardButton(text="⬅️", callback_data=f"nst:{kind}:{page - 1}:{seed}"),
           InlineKeyboardButton(text="➡️", callback_data=f"nst:{kind}:{page + 1}:{seed}"))
    if kind == "mix":
        mk.row(InlineKeyboardButton(text="🔄 Yangi dizaynlar", callback_data=f"nst:mix:0:{int(seed) + 1}"))
    mk.row(InlineKeyboardButton(text="📂 Boshqa bo'lim", callback_data="nst_back"))
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    try:
        await callback.message.edit_text("\n".join(lines), reply_markup=mk.as_markup())
    except Exception:
        await callback.message.answer("\n".join(lines), reply_markup=mk.as_markup())
    await callback.answer()


@dp.callback_query(F.data == "nst_back")
async def nick_sections_back(callback: CallbackQuery, state: FSMContext):
    name = (await state.get_data()).get("name")
    if not name:
        return await callback.answer("❌ Avval ismingizni yuboring!", show_alert=True)
    markup = sections_markup()
<<<<<<< HEAD
    add_theme_rows(markup)
    await callback.message.edit_text(SECTION_TEXT.format(name=html.escape(name)), reply_markup=markup.as_markup())
=======
    tb = get_theme_buttons()
    for i in range(0, len(tb), 2):
        markup.row(*[InlineKeyboardButton(text=f"{e} {l}", callback_data=cb) for cb, e, l in tb[i:i + 2]])
    await callback.message.edit_text(f"✍️ <b>{html.escape(name)}</b> uchun bo'limni tanlang:", reply_markup=markup.as_markup())
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
    await callback.answer()
