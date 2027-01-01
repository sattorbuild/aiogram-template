from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.dispatcher.middlewares.user_context import EventContext
from aiogram.enums import ChatType
from aiogram.types import TelegramObject

from database.models import User


class UserRegisterMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        context: EventContext = data["event_context"]

        if context.chat and context.chat.type == ChatType.PRIVATE:
            data["database_user"], data["created"] = await User.get_or_create(
                telegram_id=context.chat.id,
                defaults=dict(is_premium=bool(context.user and context.user.is_premium)),
            )

        return await handler(event, data)


class GroupRegisterMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        context: EventContext = data["event_context"]

        if context.chat and context.chat.type in {ChatType.GROUP, ChatType.SUPERGROUP}:
            data["database_user"], data["created"] = await User.get_or_create(
                telegram_id=context.chat.id,
                defaults=dict(chat_type=ChatType(context.chat.type)),
            )

        return await handler(event, data)
