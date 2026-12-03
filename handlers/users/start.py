import json
<<<<<<< HEAD
import html
=======
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
from aiogram.types import Message, CallbackQuery
from loader import dp, db
from aiogram.filters import CommandStart, StateFilter
from keyboard_buttons.admin_keyboard import create_menu_buttons, language
from aiogram.fsm.context import FSMContext

# JSON matnlarini yuklash (markaziy modul orqali)
from data.texts import get_texts

texts = get_texts()

# /start komanda uchun handler
# /start komanda uchun handler
@dp.message(CommandStart(), StateFilter("*"))
async def start_command(message: Message, state: FSMContext):
    # If the user is starting via an anonymous link, let anonymous_system handle it
    parts = message.text.split(" ")
    if len(parts) > 1 and parts[1].startswith(("anon_", "known_")):
        reveal_identity = parts[1].startswith("known_")
        token = parts[1].split("_", 1)[1]
        from handlers.users.anonymous_system import is_rate_limited, AnonimStates, decode_anonymous_token

        target_id = decode_anonymous_token(token)
        if target_id:
            if is_rate_limited(message.from_user.id):
                await message.answer("⏱️ Iltimos, biroz kuting! Juda ko'p xabar yuboryapsiz.")
                return
            await state.clear()
            if not db.select_user_by_id(telegram_id=message.from_user.id):
                db.add_user(full_name=message.from_user.full_name, telegram_id=message.from_user.id, language="uz")
            await state.set_state(AnonimStates.AnonimXabarYuborish)
            await state.update_data(anon_token=token, reveal_identity=reveal_identity)
            if reveal_identity:
                await message.answer(
                    "⚠️ <b>Bu linkdagi xabar anonim emas.</b> Qabul qiluvchi profilingizni ko'ra oladi.\n\n"
                    "Xabaringizni yozib yuboring:",
                    parse_mode="HTML")
            else:
                await message.answer("🕵️ Anonim xabaringizni yuboring.\n\n📝 Xabaringizni yozib yuboring:")
            return
        else:
            await message.answer("❌ Noto'g'ri yoki tugagan anonim havola.")
            return

    # State tozalash
    await state.clear()

    # Foydalanuvchi ma'lumotlarini olish
    full_name = message.from_user.full_name
    telegram_id = message.from_user.id

    # Foydalanuvchini ma'lumotlar bazasidan tekshirish
    user = db.select_user_by_id(telegram_id=telegram_id)
    if user:
        # Agar foydalanuvchi bazada mavjud bo'lsa
        selected_language = user[2]  # Ma'lumotlar bazasidagi til
<<<<<<< HEAD

        # Kanalga obuna bo'lmagan bo'lsa - avval obuna so'raladi
        from handlers.users.admin import is_subscribed, send_subscription_prompt
        if not await is_subscribed(telegram_id):
            if await send_subscription_prompt(message):
                return

        await message.answer(
            text=texts[selected_language]["welcome_message"].format(full_name=html.escape(full_name)),
=======
        await message.answer(
            text=texts[selected_language]["welcome_message"],
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
            parse_mode='html',
            reply_markup=create_menu_buttons(selected_language)
        )
    else:
<<<<<<< HEAD
        # Til tanlanmaguncha bazaga QO'SHILMAYDI.
        # Foydalanuvchi bazaga faqat til tugmasi bosilganda qo'shiladi (edit funksiyasi).
        await message.answer(
            text=texts["uz"]["start_message"],
=======
        # Foydalanuvchini bazaga qo'shish
        db.add_user(full_name=full_name, telegram_id=telegram_id, language="uz")

        # Boshlang'ich xabarni yuborish
        await message.answer(
            text=texts["uz"]["start_message"], 
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
            parse_mode="html",
            reply_markup=language
        )
        
# Til tanlash tugmasi uchun callback handler
@dp.callback_query(lambda c: c.data in ["uz", "us", "ru"])
async def edit(callback: CallbackQuery, state: FSMContext):
    # State tozalash
    await state.clear()

    # Callback xabarini o'chirish
    await callback.message.delete()

    # Tanlangan tilni olish
    selected_language = callback.data
    full_name = callback.from_user.full_name
    telegram_id = callback.from_user.id

    # Foydalanuvchi ma'lumotlarini yangilash
    user = db.select_user_by_id(telegram_id=telegram_id)
    if user is None:
        db.add_user(full_name=full_name, telegram_id=telegram_id, language=selected_language)
    else:
        db.update_user_language(telegram_id=telegram_id, language=selected_language)

    # Tanlangan til haqida xabar yuborish
<<<<<<< HEAD
    await callback.message.answer(texts[selected_language]["selected_language"], parse_mode='html')

    # Kanalga obuna bo'lmagan bo'lsa - avval obuna so'raladi, menyu keyin chiqadi
    from handlers.users.admin import is_subscribed, send_subscription_prompt
    if not await is_subscribed(telegram_id):
        if await send_subscription_prompt(callback.message):
            return

    # Foydalanuvchini kutib olish xabarini yuborish
    await callback.message.answer(
        text=texts[selected_language]["welcome_message"].format(full_name=html.escape(full_name)),
=======
    await callback.message.answer(texts[selected_language]["selected_language"])

    # Foydalanuvchini kutib olish xabarini yuborish
    await callback.message.answer(
        text=texts[selected_language]["welcome_message"].format(full_name=full_name),
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
        parse_mode='html',
        reply_markup=create_menu_buttons(selected_language)
    )

# Tilni o'zgartirish xabari uchun tekshiruvchi funksiya
def language_message(message_text):
    possible_texts = [
        texts.get(lang, {}).get("menu", {}).get("menu_button_5", "")
        for lang in texts
    ]
    return message_text in possible_texts

# Tilni o'zgartirish uchun handler
@dp.message(lambda message: language_message(message.text), StateFilter("*"))
async def language_us(message: Message, state: FSMContext):
    # State tozalash
    await state.clear()

    # Foydalanuvchi ma'lumotlarini olish
    telegram_id = message.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)

    language_u = "uz"
    if user:
        language_u = user[2]  # Ma'lumotlar bazasidagi til

    # Xabar yuborish
    text = texts.get(language_u, {}).get("start_message", "Tilga mos matn topilmadi.")
    await message.answer(text, parse_mode='html', reply_markup=language)
