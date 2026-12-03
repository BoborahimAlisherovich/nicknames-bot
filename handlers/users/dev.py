from aiogram import types
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from loader import dp

DEV_TEXT = (
    "<tg-emoji emoji-id='5444965061749644170'>😷</tg-emoji> <b>Bot dasturchisi: Asilbek Abdunabiyev</b>\n\n"
    "<tg-emoji emoji-id='5274099962655816924'>❗️</tg-emoji> "
    "<b><u><i>Eslatma: Bot dasturchisini bu botga hech qanday aloqasi yo'q!</i></u></b>\n\n"
    "<blockquote><tg-emoji emoji-id='5409048419211682843'>💲</tg-emoji> "
    "Siz ham o'z telegram botingizni yaratib daromad qilishni boshlang! "
    "Botlarga rasmiy ravishda avtomatik to'lov tizimlari qo'shilgan.</blockquote>\n\n"
    "<tg-emoji emoji-id='5406745015365943482'>👇</tg-emoji> "
    "Sizga ham shunday turdagi bot kerak bo'lsa bizga murojaat qilishingiz mumkin!"
)

DEV_LINK = "https://t.me/Dasturchim"


@dp.message(Command("dev"), StateFilter("*"))
async def dev_info(message: types.Message, state: FSMContext):
    await state.clear()
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Ma'lumot olish", url=DEV_LINK, style="primary")]
    ])
    await message.answer(DEV_TEXT, reply_markup=kb)