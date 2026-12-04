"""Barcha Telegram Stars to'lovlari (successful_payment) shu yerdan tarqatiladi.

Bu modul handlers/__init__.py da BIRINCHI import qilinadi. Sabab: handlerlar ro'yxatga
olingan tartibda tekshiriladi. Avval to'lov handlerlari oxirida turardi, shuning uchun
foydalanuvchi biror jarayonda bo'lsa (masalan nik uchun ism kutilayotganda) to'lov
xabarini o'sha jarayon handleri ushlab olib yiqilardi: Stars yechilardi, lekin funksiya
ochilmasdi. Endi to'lov har doim birinchi bo'lib qayta ishlanadi.
"""
from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from loader import dp


@dp.message(F.successful_payment)
async def successful_payment(message: Message, state: FSMContext):
    # Modullar shu paytga kelib to'liq yuklangan bo'ladi (import ichkarida - aylana importsiz)
    payload = message.successful_payment.invoice_payload or ""
    if payload.startswith("stpack:"):
        from handlers.users.stikers import pack_paid
        return await pack_paid(message)

    from handlers.users.studio import paid
    await paid(message)
    if payload == "unlock:nick_premium":
        from handlers.users.nick import show_premium_after_payment
        await show_premium_after_payment(message, state)
