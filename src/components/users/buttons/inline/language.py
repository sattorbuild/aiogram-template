from typing import List

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from filters.users.callback_data import LanguageCallbackData


class LanguageInlineKeyboard(InlineKeyboardMarkup):
    inline_keyboard: List[List[InlineKeyboardButton]] = [
        [
            InlineKeyboardButton(
                text="Özbekça 🇺🇿",
                callback_data=LanguageCallbackData(language_code="uz").pack(),
            ),
        ],
        [
            InlineKeyboardButton(
                text="English 🇬🇧",
                callback_data=LanguageCallbackData(language_code="en").pack(),
            ),
        ],
        [
            InlineKeyboardButton(
                text="Русский 🇷🇺",
                callback_data=LanguageCallbackData(language_code="ru").pack(),
            ),
        ],
    ]
