from typing import Final

from aiogram import Bot, Dispatcher
from aiogram.enums import UpdateType
from aiogram.utils.i18n import I18n

from database.connection import DatabaseConnection
from handlers import router
from middlewares import (
    UserRegisterMiddleware,
    GroupRegisterMiddleware,
    UserStatusUpdaterMiddleware, GroupStatusUpdaterMiddleware, I18nMiddleware,
)


class Application:
    def __init__(
        self,
        bot: Bot,
        dispatcher: Dispatcher,
        database: DatabaseConnection,
    ) -> None:
        self.bot: Final[Bot] = bot
        self.dispatcher: Final[Dispatcher] = dispatcher
        self.database: Final[DatabaseConnection] = database
        self.dispatcher.update.outer_middleware(UserRegisterMiddleware())
        self.dispatcher.update.outer_middleware(GroupRegisterMiddleware())
        self.dispatcher.my_chat_member.outer_middleware(UserStatusUpdaterMiddleware())
        self.dispatcher.my_chat_member.outer_middleware(GroupStatusUpdaterMiddleware())
        self.dispatcher.update.outer_middleware(
            I18nMiddleware(
                i18n=I18n(
                    path="locales",
                    default_locale="en",
                    domain="messages",
                )
            )
        )
        self.dispatcher.include_router(router=router)

    async def run(self) -> None:
        try:
            await self.database.connect()
            await self.dispatcher.start_polling(
                self.bot,
                allowed_updates=[*self.dispatcher.resolve_used_update_types(), UpdateType.MY_CHAT_MEMBER]
            )
        finally:
            await self.database.disconnect()
