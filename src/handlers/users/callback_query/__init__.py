from aiogram import Router

from handlers.users.callback_query import language

router = Router(name=__name__)
router.include_router(language.router)