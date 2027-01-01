import logging

from aiogram import Router
from aiogram.types import ErrorEvent

router = Router(name=__name__)
logger = logging.getLogger(__name__)


@router.error()
async def error_handler(event: ErrorEvent) -> None:
    logger.critical(
        "Critical error caused by %(exception)s",
        dict(exception=event.exception),
        exc_info=True,
    )
