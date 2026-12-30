import asyncio
import logging

from typing import Final

from core.application import Application
from core.loader import bot, dispatcher, database


async def main() -> None:
    application: Final[Application] = Application(
        bot=bot,
        dispatcher=dispatcher,
        database=database
    )
    await application.run()

if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    asyncio.run(main())
