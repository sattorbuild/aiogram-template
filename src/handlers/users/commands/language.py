from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.i18n import gettext

from components.users.buttons.inline import LanguageInlineKeyboard

router = Router(name=__name__)


@router.message(Command("lang"))
async def language_command_handler(message: Message) -> None:
    await message.reply(
        text=gettext("Please, choose a language"),
        reply_markup=LanguageInlineKeyboard(),
    )
