from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.enums import ChatMemberStatus, ChatType
from aiogram.types import ChatMemberUpdated, TelegramObject

from database.models import User


class UserStatusUpdaterMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        if isinstance(event, ChatMemberUpdated) and event.chat.type == ChatType.PRIVATE:
            data["database_user"], data["created"] = await User.update_or_create(
                telegram_id=event.chat.id,
                defaults=dict(chat_status=ChatMemberStatus(event.new_chat_member.status)),
            )

        return await handler(event, data)


class GroupStatusUpdaterMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        if isinstance(event, ChatMemberUpdated) and event.chat.type in {ChatType.GROUP, ChatType.SUPERGROUP}:
            data["database_user"], data["created"] = await User.update_or_create(
                telegram_id=event.chat.id,
                defaults=dict(
                    chat_type=ChatType(event.chat.type),
                    chat_status=ChatMemberStatus(event.new_chat_member.status),
                ),
            )

        return await handler(event, data)
