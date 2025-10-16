"""Конфигурация приложения с использованием Pydantic Settings."""

import logging
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """Настройки приложения MCP Simple.

    Загружает конфигурацию из переменных окружения и файла .env.

    Attributes:
        api_url (str): URL API для подключения.
        api_username (str): Имя пользователя для аутентификации API.
        api_password (str): Пароль для аутентификации API.
        server_name (str): Название сервера, по умолчанию "MCP Simple".
    """

    api_url: str = Field(
        ..., validation_alias="API_URL", description="URL API для подключения"
    )
    api_username: str = Field(
        ..., validation_alias="USERNAME", description="Имя пользователя для аутентификации API"
    )
    api_password: str = Field(
        ..., validation_alias="PASSWORD", description="Пароль для аутентификации API"
    )
    server_name: str = Field(default="MCP Simple", description="Название сервера")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    def __init__(self, **kwargs):
        """Инициализация настроек с логированием."""
        super().__init__(**kwargs)
        logger.info("Настройки загружены успешно")
        logger.debug(f"API URL: {self.api_url}")
        logger.debug(f"Username: {self.api_username}")
        logger.debug("Password: [HIDDEN]")


# Глобальный экземпляр настроек
settings = Settings()
