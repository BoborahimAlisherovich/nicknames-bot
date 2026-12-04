from loader import dp,bot,db,ADMINS
from aiogram import Bot,Dispatcher
from aiogram import F
import asyncio
import logging
import sys
import handlers
from menucommands.set_bot_commands  import set_default_commands

@dp.startup()
async def on_startup_notify(bot: Bot):
    for admin in ADMINS:
        try:
            await bot.send_message(chat_id=int(admin),text="Bot ishga tushdi")
        except Exception as err:
            logging.exception(err)

#bot ishdan to'xtadi xabarini yuborish
@dp.shutdown()
async def off_startup_notify(bot: Bot):
    for admin in ADMINS:
        try:
            await bot.send_message(chat_id=int(admin),text="Bot ishdan to'xtadi!")
        except Exception as err:
            logging.exception(err)


def setup_middlewares(dispatcher: Dispatcher, bot: Bot) -> None:
    """MIDDLEWARE"""
    from middlewares.throttling import ThrottlingMiddleware

    # Spamdan himoya qilish uchun klassik ichki o'rta dastur. So'rovlar orasidagi asosiy vaqtlar 0,5 soniya
    dispatcher.message.middleware(ThrottlingMiddleware(slow_mode_delay=0.5))



async def main() -> None:
    await set_default_commands(bot)
    db.create_table_users()
    db.create_table_settings()
    db.create_table_channels()
    db.create_table_anon_tokens()
    db.create_table_anon_messages()
    db.create_table_stickers()
    db.create_table_sticker_packs()
    db.create_table_shared_stickers()
    setup_middlewares(dispatcher=dp, bot=bot)
    # Bot o'chiq turgan paytda yig'ilib qolgan eski so'rovlarni tashlab yuboramiz.
    # Aks holda deploy/restartdan keyin eski tugma bosishlariga javob berib bo'lmaydi
    # ("query is too old and response timeout expired") va spam-himoya ishlab ketadi.
    await bot.delete_webhook(drop_pending_updates=True)
    print("Bot muvaffaqiyatli ishga tushdi va xabarlarni kutyapti...")
    await dp.start_polling(bot)




if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    asyncio.run(main())