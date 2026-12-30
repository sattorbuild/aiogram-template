from aiogram import Router
from aiogram.types import CallbackQuery
from aiogram.utils.i18n import gettext

from database.models import User
from filters.users.callback_data import LanguageCallbackData

router = Router(name=__name__)


@router.callback_query(LanguageCallbackData.filter())
async def language_callback_query_handler(
    callback_query: CallbackQuery,
    callback_data: LanguageCallbackData,
    database_user: User,
) -> None:
    database_user.language_code = callback_data.language_code
    await database_user.save(update_fields=["language_code"])

    await callback_query.answer(
        text=gettext("Language updated successfully!")
    )
