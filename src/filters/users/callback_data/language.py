from aiogram.filters.callback_data import CallbackData
from pydantic import Field


class LanguageCallbackData(CallbackData, prefix="language"):
    language_code: str = Field(
        default="en",
        description="Language code"
    )