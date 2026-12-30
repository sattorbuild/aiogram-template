from aiogram import Router

from handlers.users import commands, callback_query

router = Router(name=__name__)
router.include_routers(commands.router, callback_query.router)
