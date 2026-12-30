from aiogram import Router

from handlers import users

router = Router(name=__name__)
router.include_router(users.router)