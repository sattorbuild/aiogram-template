from aiogram.filters import Filter
from aiogram.types import CallbackQuery, Message, User

from core.config import settings


class IsAdmin(Filter):
    async def __call__(
        self,
        event: Message | CallbackQuery,
        event_from_user: User | None = None,
    ) -> bool:
        if event_from_user is None:
            return False

        return bool(event_from_user.id == settings.telegram.admin_id)
