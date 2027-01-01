from typing import List

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from filters.management.callback_data import ManageCallbackData


class ManageInlineKeyboard(InlineKeyboardMarkup):
    inline_keyboard: List[List[InlineKeyboardButton]] = [
        [
            InlineKeyboardButton(
                text="Broadcast",
                callback_data=ManageCallbackData(action="broadcast").pack(),
            ),
        ],
    ]
