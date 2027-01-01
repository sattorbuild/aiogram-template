from aiogram import Router

from handlers.management.commands import manage

router = Router(name=__name__)
router.include_router(manage.router)
