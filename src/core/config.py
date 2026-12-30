from pydantic import Field, Secret, SecretStr, RedisDsn, PostgresDsn, MySQLDsn
from pydantic_settings import BaseSettings, SettingsConfigDict

class EnvironmentSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

class TelegramSettings(EnvironmentSettings):
    token: SecretStr = Field(
        alias="TELEGRAM_BOT_TOKEN",
        description="Telegram bot token",
    )
    admin_id: int = Field(
        alias="TELEGRAM_BOT_ADMIN_ID",
        description="Telegram admin id",
    )

class DatabaseSettings(EnvironmentSettings):
    url: Secret[PostgresDsn | MySQLDsn] = Field(
        alias="DATABASE_URL",
        description="Database connection string",
    )


class CacheSettings(EnvironmentSettings):
    url: Secret[RedisDsn] = Field(
        alias="CACHE_URL",
        description="Redis connection string",
    )

class Settings(EnvironmentSettings):
    telegram: TelegramSettings = Field(
        default_factory=TelegramSettings,
        description="Telegram bot settings",
    )
    database: DatabaseSettings = Field(
        default_factory=DatabaseSettings,
        description="Database settings",
    )
    cache: CacheSettings = Field(
        default_factory=CacheSettings,
        description="Cache settings",
    )

settings = Settings()
