from typing import Tuple

from tortoise import Tortoise

class DatabaseConnection:
    def __init__(
        self,
        database_url: str,
        tortoise: Tortoise = Tortoise(),
        models: Tuple[str, ...] = ("database.models",)
    ) -> None:
        self.database_url = database_url
        self.models = models
        self.tortoise = tortoise

    async def connect(self) -> None:
        await self.tortoise.init(
            config=dict(
                connections=dict(
                    default=self.database_url,
                ),
                apps=dict(
                    models=dict(
                        models=list(self.models),
                        default_connection="default"
                    ),
                ),
            ),
        )
        await Tortoise.generate_schemas(safe=True)

    async def disconnect(self) -> None:
        await self.tortoise.close_connections()
