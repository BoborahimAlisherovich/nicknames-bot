import time

from aiogram.dispatcher.middlewares.base import BaseMiddleware
from aiogram.types import Message


class ThrottlingMiddleware(BaseMiddleware):
    """Spamdan himoya.

    time.monotonic() ishlatiladi: serverda soat (NTP/timezone) o'zgarsa ham
    hisob buzilmaydi. Avval time.time() orqaga surilganda foydalanuvchi uzoq vaqt
    "Juda ko'p so'rov!" xabarini olib, bot ishlamay qolardi.
    """

    WARN_EVERY = 5.0      # ogohlantirish xabari ko'pi bilan 5 soniyada bir marta
    MAX_TRACKED = 20_000  # xotira cheksiz o'smasligi uchun

    def __init__(self, slow_mode_delay=0.5):
        self.slow_mode_delay = slow_mode_delay
        self.last_request: dict[int, float] = {}
        self.last_warning: dict[int, float] = {}
        super().__init__()

    async def __call__(self, handler, event: Message, data):
        # To'lov tasdig'i hech qachon tashlab yuborilmasin
        if event.from_user is None or event.successful_payment:
            return await handler(event, data)

        user_id = event.from_user.id
        now = time.monotonic()
        if now - self.last_request.get(user_id, -1e9) < self.slow_mode_delay:
            if now - self.last_warning.get(user_id, -1e9) >= self.WARN_EVERY:
                self.last_warning[user_id] = now
                await event.reply("Juda ko'p so'rov! Biroz kuting.")
            return

        if len(self.last_request) > self.MAX_TRACKED:
            self.last_request.clear()
            self.last_warning.clear()
        self.last_request[user_id] = now
        return await handler(event, data)
