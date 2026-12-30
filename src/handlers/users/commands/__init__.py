from aiogram import Router

from handlers.users.commands import start, language

router = Router(name=__name__)
router.include_routers(start.router, language.router)