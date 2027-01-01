from aiogram import Router

from filters.common import IsAdmin
from handlers.management import commands

router = Router(name=__name__)
router.message.filter(IsAdmin())
router.callback_query.filter(IsAdmin())
router.include_router(commands.router)
