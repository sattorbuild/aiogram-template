from typing import Dict, Any

from aiogram.types import TelegramObject
from aiogram.utils.i18n import I18nMiddleware as AiogramI18nMiddleware

from database.models import User


class I18nMiddleware(AiogramI18nMiddleware):
    async def get_locale(
        self,
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> str:
        user: User | None = data.get("database_user")

        return getattr(user, "language_code", self.i18n.default_locale)
