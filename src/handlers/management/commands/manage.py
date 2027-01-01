from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.utils.i18n import gettext

from components.management.buttons.inline import ManageInlineKeyboard

router = Router(name=__name__)


@router.message(Command("manage"))
async def manage_command_handler(message: Message) -> None:
    await message.reply(
        text=gettext("Please, choose an action"),
        reply_markup=ManageInlineKeyboard(),
    )
