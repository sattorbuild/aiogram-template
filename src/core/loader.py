from typing import Final

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage

from core.config import settings
from database.connection import DatabaseConnection

bot: Final[Bot] = Bot(
    token=settings.telegram.token.get_secret_value(),
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML,
    )
)
storage: Final[RedisStorage] = RedisStorage.from_url(
    url=str(settings.cache.url.get_secret_value()),
)
dispatcher: Final[Dispatcher] = Dispatcher(storage=storage)
database: DatabaseConnection = DatabaseConnection(
    database_url=str(settings.database.url.get_secret_value()),
)
