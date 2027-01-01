from aiogram import Router

from handlers import common, users, management

router = Router(name=__name__)
router.include_routers(common.router, users.router, management.router)
