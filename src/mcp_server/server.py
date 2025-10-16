"""MCP сервер с использованием FastMCP.

Предоставляет инструменты, промпты и ресурсы для взаимодействия с API.
"""

import logging
from typing import Any

from fastmcp import FastMCP

from . import prompts, resources, tools
from .config import settings

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def create_server() -> FastMCP:
    """Создает и настраивает MCP сервер.

    Returns:
        FastMCP: Инициализированный MCP сервер.
    """
    logger.info("Создание MCP сервера: %s", settings.server_name)
    server = FastMCP(settings.server_name)

    # Регистрация инструментов
    logger.debug("Регистрация инструментов")
    tools.register_tools(server)

    # Регистрация промптов
    logger.debug("Регистрация промптов")
    prompts.register_prompts(server)

    # Регистрация ресурсов
    logger.debug("Регистрация ресурсов")
    resources.register_resources(server)

    logger.info("MCP сервер создан и настроен")
    return server


def main() -> None:
    """Главная функция для запуска MCP сервера.

    Инициализирует сервер и запускает его в режиме stdio.
    """
    try:
        logger.info("Запуск MCP сервера")
        server = create_server()
        server.run()
        logger.info("MCP сервер остановлен")
    except Exception as e:
        logger.error("Ошибка при запуске сервера: %s", str(e))
        raise


if __name__ == "__main__":
    main()
