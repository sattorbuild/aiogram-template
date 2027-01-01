from aiogram import Router

from handlers.common import error

router = Router(name=__name__)
router.include_router(error.router)
