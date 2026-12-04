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


def sections_markup(user_id: int | None = None):
    from data import paywall
    mk = InlineKeyboardBuilder()
    mk.row(*[ibtn(t, f"nst:{k}:0:0") for k, (t, _) in list(nick_styles.SECTIONS.items())[:2]])
    premium = nick_styles.SECTIONS["mix"][0]
    if user_id and paywall.has(user_id, "nick_premium"):
        premium = "👑 Premium dizayn ✅"
    mk.row(ibtn(premium, "nst:mix:0:0"))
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

class NickState(StatesGroup):
    WaitingForName = State()

# Fetch button texts from languages.json
nick_button_texts = [
    texts["uz"]["menu"]["menu_button_11"],
    texts["us"]["menu"]["menu_button_11"],
    texts["ru"]["menu"]["menu_button_11"]
]

_BOT = "<tg-emoji emoji-id='5300898922200340354'>🤖</tg-emoji>"
_BOLT = "<tg-emoji emoji-id='5300897857048454230'>⚡️</tg-emoji>"

AI_THINKING = {
    "uz": f"{_BOT} <b>AI ishlayapti... ijodiy niklar yaratilmoqda (5-10 sekund)</b>",
    "us": f"{_BOT} <b>AI is working... generating creative nicks (5-10 seconds)</b>",
    "ru": f"{_BOT} <b>AI работает... создаю креативные ники (5-10 секунд)</b>",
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
        "uz": "<b><tg-emoji emoji-id='5215409994765216011'>📋</tg-emoji> Ismingizni yozib yuboring — fontlardan tashqari endi <tg-emoji emoji-id='5255883984151276991'>🤖</tg-emoji> AI ijodiy niklar ham yaratib beradi:</b>",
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
    if not name:
        return await message.answer("✍️ Ismingizni matn ko'rinishida yozib yuboring.")
    telegram_id = message.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"

    # Check for back button
    back_btn_text = texts[language]["back_button"]
    BACK_TEXTS = {back_btn_text, "♻️ Orqaga", "♻️ Back", "♻️ Назад", "Orqaga", "Back", "Назад"}
    if name in BACK_TEXTS:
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

    # To'lovdan keyin ism so'ralgan bo'lsa - darhol premium dizaynlar
    from data import paywall
    if (await state.get_data()).get("premium_next") and paywall.has(telegram_id, "nick_premium"):
        await state.update_data(premium_next=False)
        text, markup = section_view("mix", name, 0, "0")
        return await message.answer(text, reply_markup=markup)

    # Kayfiyat/mavzu tanlash (AI). Eski shrift ro'yxati olib tashlandi -
    # foydalanuvchi faqat mavzu tanlaydi.
    markup = sections_markup(telegram_id)
    add_theme_rows(markup)

    await message.answer(
        SECTION_TEXT.format(name=html.escape(name)),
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

    # Telegram tugma javobini ~15 soniya kutadi, AI esa sekinroq bo'lishi mumkin -
    # shuning uchun darhol javob beramiz (aks holda "query is too old" xatosi).
    await callback.answer()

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

    text = premium_title(format_nicks_list(paginated, title))

    await callback.message.answer(text, parse_mode="HTML", reply_markup=ai_nav_markup(theme_key, 0, total_pages))
    # ismni saqlab qolish (keyingi generatsiyalar uchun)
    await state.update_data(name=name)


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

    await callback.answer("⏳")  # AI'dan oldin - "query is too old" bo'lmasligi uchun

    user = db.select_user_by_id(telegram_id=callback.from_user.id)
    language = user[2] if user else "uz"

    # saqlangan natijalar yo'q - qayta generatsiya (local tez, AI sekinroq)
    nicks, source = await generate_nicks(name, theme_key, language, count=20)
    source_label = AI_SOURCE.get(language, "🤖 AI") if source == "ai" else LOCAL_SOURCE.get(language, "⚡ Local")
    title = f"{source_label} · {theme_key.title()}"

    page_size = 10
    total_pages = (len(nicks) + page_size - 1) // page_size
    paginated = nicks[page*page_size:(page+1)*page_size]

    text = premium_title(format_nicks_list(paginated, title))
    markup = ai_nav_markup(theme_key, page, total_pages)

    try:
        await callback.message.edit_text(text, parse_mode="HTML", reply_markup=markup)
    except Exception:
        await callback.message.answer(text, parse_mode="HTML", reply_markup=markup)


def section_view(kind: str, name: str, page: int, seed: str, intro: str = ""):
    """Bo'lim sahifasi: (matn, tugmalar). Callback va to'lovdan keyingi xabar uchun umumiy."""
    items = nick_styles.build(kind, name, seed)
    pages = (len(items) + PAGE - 1) // PAGE
    page %= pages
    chunk = items[page * PAGE:(page + 1) * PAGE]
    title, desc = nick_styles.SECTIONS[kind]
    if kind == "mix":
        title = "👑 Premium dizayn"
    t_emoji, _, t_name = title.partition(" ")
    t_icon = {"🔤": "5298595857657014437", "✨": "5363992034728229166",
              "👑": "5244864167516604673"}.get(t_emoji.replace("\ufe0f", ""))
    head = (f"<tg-emoji emoji-id='{t_icon}'>{t_emoji}</tg-emoji> <b>{t_name}</b>"
            if t_icon and t_name else f"<b>{title}</b>")
    lines = [intro] if intro else []
    lines += [f"{head} — <i>{desc}</i>",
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
    return "\n".join(lines), mk.as_markup()


@dp.callback_query(F.data.startswith("nst:"))
async def nick_section(callback: CallbackQuery, state: FSMContext):
    _, kind, page, seed = callback.data.split(":")
    name = (await state.get_data()).get("name")
    if not name:
        return await callback.answer("❌ Avval ismingizni yuboring!", show_alert=True)
    if kind == "mix":
        from data import paywall
        if not paywall.has(callback.from_user.id, "nick_premium"):
            sample = nick_styles.mix(name)[0][1]
            extra = (f"✍️ <b>{html.escape(name)}</b> uchun {len(nick_styles.PREMIUM_RECIPES)} ta premium dizayn tayyor.\n"
                     f"Namuna: <code>{html.escape(sample)}</code>\n"
                     "To'lovdan so'ng eng zo'rlari shu yerning o'zida darhol chiqadi.\n")
            await callback.message.edit_text(paywall.offer_text("nick_premium", extra),
                                             reply_markup=paywall.offer_kb("nick_premium", "nst_back"))
            return await callback.answer()
    text, markup = section_view(kind, name, int(page), seed)
    try:
        await callback.message.edit_text(text, reply_markup=markup)
    except Exception:
        await callback.message.answer(text, reply_markup=markup)
    await callback.answer()


async def show_premium_after_payment(message: Message, state: FSMContext):
    """«Premium nik dizaynlari» to'langach: kiritilgan ism uchun eng zo'r dizaynlarni darhol ko'rsatadi."""
    name = (await state.get_data()).get("name")
    intro = "<tg-emoji emoji-id='5244864167516604673'>👑</tg-emoji> <b>Premium ochildi! Eng zo'r dizaynlaringiz:</b>\n"
    if name:
        text, markup = section_view("mix", name, 0, "0", intro=intro)
        return await message.answer(text, reply_markup=markup)
    # Ism saqlanmagan (masalan bot qayta ishga tushgan) - ismni so'raymiz, keyin darhol premium chiqadi
    user = db.select_user_by_id(telegram_id=message.from_user.id)
    language = user[2] if user else "uz"
    await state.set_state(NickState.WaitingForName)
    await state.update_data(premium_next=True)
    await message.answer("👑 <b>Premium dizaynlar ochildi!</b>\n\n"
                         "✍️ Ismingizni yozib yuboring — eng zo'r premium dizaynlar darhol chiqadi.",
                         reply_markup=create_back_button(language))


@dp.callback_query(F.data == "nst_back")
async def nick_sections_back(callback: CallbackQuery, state: FSMContext):
    name = (await state.get_data()).get("name")
    if not name:
        return await callback.answer("❌ Avval ismingizni yuboring!", show_alert=True)
    markup = sections_markup(callback.from_user.id)
    add_theme_rows(markup)
    await callback.message.edit_text(SECTION_TEXT.format(name=html.escape(name)), reply_markup=markup.as_markup())
    await callback.answer()
