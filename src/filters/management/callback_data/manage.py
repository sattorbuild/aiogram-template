from aiogram.filters.callback_data import CallbackData
from pydantic import Field


class ManageCallbackData(CallbackData, prefix="manage"):
    action: str = Field(
        default="broadcast",
        description="Management action"
    )
