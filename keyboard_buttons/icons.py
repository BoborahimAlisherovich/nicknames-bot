from aiogram.types import KeyboardButton


def btn(text, style=None, **kwargs):
    if style:
        return KeyboardButton(text=text, style=style, **kwargs)
    return KeyboardButton(text=text, **kwargs)