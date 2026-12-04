"""Umumiy xato ushlagich.

"query is too old" kabi xatolar foydalanuvchi uchun zararsiz: Telegram tugma bosilgandan
keyin javobni ~15 soniya kutadi. Bot qayta ishga tushganda yoki sekin AI javobida shu muddat
o'tib ketadi. Ular endi traceback bilan logni to'ldirmaydi; boshqa xatolar to'liq yoziladi.
"""
import logging

from aiogram.exceptions import TelegramBadRequest
from aiogram.types import ErrorEvent

from loader import dp

logger = logging.getLogger(__name__)

HARMLESS = (
    "query is too old",
    "query id is invalid",
    "message is not modified",
    "message to delete not found",
    "message can't be deleted",
)


@dp.errors()
async def global_error_handler(event: ErrorEvent):
    exc = event.exception
    if isinstance(exc, TelegramBadRequest) and any(s in str(exc).lower() for s in HARMLESS):
        logger.info("Zararsiz Telegram xatosi (update %s): %s", event.update.update_id, exc)
        return True
    logger.error("Update %s ishlovida xato: %r", event.update.update_id, exc, exc_info=exc)
    return True
