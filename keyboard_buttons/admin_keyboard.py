<<<<<<< HEAD
from keyboard_buttons.icons import btn
=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
import data.colors  # noqa: F401
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import json

language = InlineKeyboardMarkup(
    inline_keyboard=[
        [
<<<<<<< HEAD
            InlineKeyboardButton(text="O'zbek", callback_data="uz", style="primary",
                                 icon_custom_emoji_id="5299024495393152378"),
            InlineKeyboardButton(text="English", callback_data="us", style="primary",
                                 icon_custom_emoji_id="5298503021938910232"),
            InlineKeyboardButton(text="Русский", callback_data="ru", style="primary",
                                 icon_custom_emoji_id="5449631487882185410"),
=======
        InlineKeyboardButton(text= "O'zbek 🇺🇿", callback_data="uz"),
        InlineKeyboardButton(text= "English 🇺🇸", callback_data="us"),
        InlineKeyboardButton(text= "Русский 🇷🇺", callback_data="ru")
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        ]
    ]
)

# Markaziy matnlar moduli orqali yuklanadi
from data.texts import get_texts

texts = get_texts()

<<<<<<< HEAD

def _strip(text: str) -> str:
    """Matn boshidagi oddiy emoji va belgilarni olib tashlaydi."""
    i = 0
    while i < len(text) and not text[i].isalnum():
        i += 1
    return text[i:].strip()


# Menyu matnlaridan oddiy emojilarni olib tashlaymiz (faqat premium emoji qoladi).
# Handlerlar ham shu texts dan foydalangani uchun ular o'z-o'zidan moslashadi.
for _lang in texts:
    _menu = texts[_lang].get("menu", {})
    for _key, _value in _menu.items():
        if _key.startswith("menu_button_") and isinstance(_value, str):
            _menu[_key] = _strip(_value)


def t(text: str) -> str:
    return text


=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
def create_menu_buttons(language):
    button_texts = texts[language]["menu"]

    menu_buttons = ReplyKeyboardMarkup(
        keyboard=[
<<<<<<< HEAD
            # Nick yaratish | Mashhur Stikerlar
            [
                btn(t(button_texts["menu_button_11"]), "primary", icon_custom_emoji_id="5215409994765216011"),
                btn(t(button_texts["menu_button_1"]), "primary", icon_custom_emoji_id="5240221556977735080"),
            ],
            # Top nik | O'yinlar
            [
                btn(t(button_texts["menu_button_2"]), "primary", icon_custom_emoji_id="5215646372585317699"),
                btn(t(button_texts["menu_button_8"]), "success", icon_custom_emoji_id="5467583879948803288"),
            ],
            # Anonim xabar | Parol generator
            [
                btn(t(button_texts["menu_button_9"]), "primary", icon_custom_emoji_id="5237748003707592977"),
                btn(t(button_texts["menu_button_10"]), "primary", icon_custom_emoji_id="5411578313862849438"),
            ],
            # Qollanma | Tilni ozgartirish
            [
                btn(t(button_texts["menu_button_4"]), "primary", icon_custom_emoji_id="5199889486196036864"),
                btn(t(button_texts["menu_button_5"]), "primary", icon_custom_emoji_id="5197506896038241655"),
            ],
            # AI yordamchi | AI Studio
            [
                btn("AI yordamchi", "success", icon_custom_emoji_id="5215348671222163944"),
                btn("AI Studio", "primary", icon_custom_emoji_id="5217910456005470492"),
            ],
            # AI O'yinlar | Donat
            [
                btn("AI O'yinlar", "success", icon_custom_emoji_id="5289896074981450054"),
                btn("Donat", "danger", icon_custom_emoji_id="5240005404158628064"),
            ],
            # Admin
            [
                btn(t(button_texts["menu_button_3"]), "danger", icon_custom_emoji_id="5215341657540568442"),
            ],
=======
            [KeyboardButton(text=button_texts["menu_button_11"]), KeyboardButton(text=button_texts["menu_button_1"])],
            [KeyboardButton(text=button_texts["menu_button_2"]), KeyboardButton(text=button_texts["menu_button_8"])],
            [KeyboardButton(text=button_texts["menu_button_9"]), KeyboardButton(text=button_texts["menu_button_10"])],
            [KeyboardButton(text=button_texts["menu_button_4"]), KeyboardButton(text=button_texts["menu_button_5"])],
            [KeyboardButton(text="🤖 AI yordamchi", style="success"), KeyboardButton(text="✨ AI Studio", style="primary")],
            [KeyboardButton(text="🎲 AI O'yinlar", style="success"), KeyboardButton(text="💝 Donat", style="danger")],
            [KeyboardButton(text=button_texts["menu_button_3"])]
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        ],
        resize_keyboard=True,
    )
    return menu_buttons

menu_button_uz = create_menu_buttons("uz")
menu_button_us = create_menu_buttons("us")
menu_button_ru = create_menu_buttons("ru")


admin_button = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Foydalanuvchilar soni"),
            KeyboardButton(text="Reklama yuborish"),
        ],
        [
            KeyboardButton(text="Kanal qoshish"),
            KeyboardButton(text="Kanallar royhati"),
        ],
        [
            KeyboardButton(text="🔑 Gemini API", style="primary"),
            KeyboardButton(text="💳 Kartalar", style="success"),
        ],
    ],
   resize_keyboard=True,
   input_field_placeholder="Menudan birini tanlang"
)

def create_back_button(language):
<<<<<<< HEAD
    back_text = _strip(texts[language]["back_button"]) or "Orqaga"
    back_button = ReplyKeyboardMarkup(
        keyboard=[
            [
                btn(back_text, icon_custom_emoji_id="5215540531706242540"),
=======
    back_text = texts[language]["back_button"]
    back_button = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=back_text),
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
            ]
        ],
        resize_keyboard=True
    )
<<<<<<< HEAD
    return back_button
=======
    return back_button
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
