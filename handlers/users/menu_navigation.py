<<<<<<< HEAD
from aiogram.types import CallbackQuery
from loader import dp, db
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder
import json
from keyboard_buttons.admin_keyboard import create_menu_buttons

from data.texts import get_texts

texts = get_texts()

# Handle back to main menu
@dp.callback_query(lambda c: c.data == "back_to_menu")
async def back_to_main_menu(callback: CallbackQuery, state: FSMContext):
    # Clear all states completely
    await state.clear()
    await state.set_data({})

    telegram_id = callback.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"

    full_name = callback.from_user.full_name

    # Send enhanced welcome message
    welcome_text = texts.get(language, {}).get("welcome_message", "Welcome!")

    # MUHIM: inline xabarni edit_text qilib Reply klaviatura berib bo'lmaydi
    # (Telegram cheklovi) - shuning uchun eski xabarni o'chirib, yangisidan yuboramiz
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(
        text=welcome_text.format(full_name=full_name),
        parse_mode='HTML',
        reply_markup=create_menu_buttons(language)
    )
    await callback.answer()

# Handle premium features navigation
@dp.callback_query(lambda c: c.data == "premium_features")
async def premium_features_menu(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    
    telegram_id = callback.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"
    
    keyboard = InlineKeyboardBuilder()
    
    premium_text = {
        "uz": "👑 Premium niklar",
        "us": "👑 Premium Nicks",
        "ru": "👑 Премиум ники"
    }

    fonts_text = {
        "uz": "🎨 Chiroyli shriftlar",
        "us": "🎨 Stylish Fonts",
        "ru": "🎨 Стильные шрифты"
    }
    
    keyboard.row(
        InlineKeyboardButton(text=premium_text.get(language, premium_text["us"]), callback_data="premium_nicknames_main"),
        InlineKeyboardButton(text=fonts_text.get(language, fonts_text["us"]), callback_data="premium_fonts_main")
    )
    
    # Back button
    back_text = texts.get(language, {}).get("back_button", "♻️ Orqaga")
    keyboard.row(InlineKeyboardButton(text=back_text, callback_data="back_to_menu"))
    
    features_text = {
        "uz": "🌟 Premium xususiyatlar:\n\n• 🎨 Ko'plab Unicode shrift uslublari\n• 👑 17+ premium nik kategoriyalari\n• ✨ Maxsus tuzilgan nik kompozitsiyalari\n• 💎 Gaming, TikTok, Anime, O'zbek va boshqalar\n• ⚡ Bitta bosishda yaratish\n• 🎯 Emoji reaktsiyalar va stikerlar",
        "us": "🌟 Premium features:\n\n• 🎨 A wide range of Unicode font styles\n• 👑 17+ premium nickname categories\n• ✨ Curated nickname compositions\n• 💎 Gaming, TikTok, Anime, Uzbek & more\n• ⚡ One-click creation\n• 🎯 Emoji reactions and stickers",
        "ru": "🌟 Премиум функции:\n\n• 🎨 Множество стилей Unicode\n• 👑 17+ премиум категорий ников\n• ✨ Авторские композиции никнеймов\n• 💎 Игры, TikTok, аниме, Узбекистан и другие\n• ⚡ Создание в одно нажатие\n• 🎯 Реакции эмодзи и стикеры"
    }
    
    await callback.message.edit_text(
        text=features_text.get(language, features_text["us"]),
        reply_markup=keyboard.as_markup()
    )
    await callback.answer()

# Handle premium nicknames main
@dp.callback_query(lambda c: c.data == "premium_nicknames_main")
async def premium_nicknames_main(callback: CallbackQuery, state: FSMContext):
    from .premium_handler import premium_nicknames_handler
    
    # Create a mock message object
    class MockMessage:
        def __init__(self, from_user, text):
            self.from_user = from_user
            self.text = text
    
    mock_message = MockMessage(callback.from_user, "👑 Premium Nicks")
    await premium_nicknames_handler(mock_message, state)

# Handle premium fonts main  
@dp.callback_query(lambda c: c.data == "premium_fonts_main")
async def premium_fonts_main(callback: CallbackQuery, state: FSMContext):
    from .premium_handler import premium_fonts_handler
    
    # Create a mock message object
    class MockMessage:
        def __init__(self, from_user, text):
            self.from_user = from_user
            self.text = text
    
    mock_message = MockMessage(callback.from_user, "🎨 Stylish Fonts")
    await premium_fonts_handler(mock_message, state)
=======
from aiogram.types import CallbackQuery
from loader import dp, db
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder
import json
from keyboard_buttons.admin_keyboard import create_menu_buttons

from data.texts import get_texts

texts = get_texts()

# Handle back to main menu
@dp.callback_query(lambda c: c.data == "back_to_menu")
async def back_to_main_menu(callback: CallbackQuery, state: FSMContext):
    # Clear all states completely
    await state.clear()
    await state.set_data({})

    telegram_id = callback.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"

    full_name = callback.from_user.full_name

    # Send enhanced welcome message
    welcome_text = texts.get(language, {}).get("welcome_message", "Welcome!")

    # MUHIM: inline xabarni edit_text qilib Reply klaviatura berib bo'lmaydi
    # (Telegram cheklovi) - shuning uchun eski xabarni o'chirib, yangisidan yuboramiz
    try:
        await callback.message.delete()
    except Exception:
        pass
    await callback.message.answer(
        text=welcome_text.format(full_name=full_name),
        parse_mode='HTML',
        reply_markup=create_menu_buttons(language)
    )
    await callback.answer()

# Handle premium features navigation
@dp.callback_query(lambda c: c.data == "premium_features")
async def premium_features_menu(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    
    telegram_id = callback.from_user.id
    user = db.select_user_by_id(telegram_id=telegram_id)
    language = user[2] if user else "uz"
    
    keyboard = InlineKeyboardBuilder()
    
    premium_text = {
        "uz": "👑 Premium niklar",
        "us": "👑 Premium Nicks",
        "ru": "👑 Премиум ники"
    }

    fonts_text = {
        "uz": "🎨 Chiroyli shriftlar",
        "us": "🎨 Stylish Fonts",
        "ru": "🎨 Стильные шрифты"
    }
    
    keyboard.row(
        InlineKeyboardButton(text=premium_text.get(language, premium_text["us"]), callback_data="premium_nicknames_main"),
        InlineKeyboardButton(text=fonts_text.get(language, fonts_text["us"]), callback_data="premium_fonts_main")
    )
    
    # Back button
    back_text = texts.get(language, {}).get("back_button", "♻️ Orqaga")
    keyboard.row(InlineKeyboardButton(text=back_text, callback_data="back_to_menu"))
    
    features_text = {
        "uz": "🌟 Premium xususiyatlar:\n\n• 🎨 Ko'plab Unicode shrift uslublari\n• 👑 17+ premium nik kategoriyalari\n• ✨ Maxsus tuzilgan nik kompozitsiyalari\n• 💎 Gaming, TikTok, Anime, O'zbek va boshqalar\n• ⚡ Bitta bosishda yaratish\n• 🎯 Emoji reaktsiyalar va stikerlar",
        "us": "🌟 Premium features:\n\n• 🎨 A wide range of Unicode font styles\n• 👑 17+ premium nickname categories\n• ✨ Curated nickname compositions\n• 💎 Gaming, TikTok, Anime, Uzbek & more\n• ⚡ One-click creation\n• 🎯 Emoji reactions and stickers",
        "ru": "🌟 Премиум функции:\n\n• 🎨 Множество стилей Unicode\n• 👑 17+ премиум категорий ников\n• ✨ Авторские композиции никнеймов\n• 💎 Игры, TikTok, аниме, Узбекистан и другие\n• ⚡ Создание в одно нажатие\n• 🎯 Реакции эмодзи и стикеры"
    }
    
    await callback.message.edit_text(
        text=features_text.get(language, features_text["us"]),
        reply_markup=keyboard.as_markup()
    )
    await callback.answer()

# Handle premium nicknames main
@dp.callback_query(lambda c: c.data == "premium_nicknames_main")
async def premium_nicknames_main(callback: CallbackQuery, state: FSMContext):
    from .premium_handler import premium_nicknames_handler
    
    # Create a mock message object
    class MockMessage:
        def __init__(self, from_user, text):
            self.from_user = from_user
            self.text = text
    
    mock_message = MockMessage(callback.from_user, "👑 Premium Nicks")
    await premium_nicknames_handler(mock_message, state)

# Handle premium fonts main  
@dp.callback_query(lambda c: c.data == "premium_fonts_main")
async def premium_fonts_main(callback: CallbackQuery, state: FSMContext):
    from .premium_handler import premium_fonts_handler
    
    # Create a mock message object
    class MockMessage:
        def __init__(self, from_user, text):
            self.from_user = from_user
            self.text = text
    
    mock_message = MockMessage(callback.from_user, "🎨 Stylish Fonts")
    await premium_fonts_handler(mock_message, state)
>>>>>>> 9f31a27f637786350dd134e68518095af3a410b4
