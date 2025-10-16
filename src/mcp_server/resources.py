"""Ресурсы MCP сервера."""

import logging
from datetime import datetime
from typing import TYPE_CHECKING, Any, Dict, List

from fastmcp import FastMCP

from .config import settings

if TYPE_CHECKING:
    pass

logger = logging.getLogger(__name__)

# Глобальные переменные для статистики использования
_usage_stats = {
    "total_requests": 0,
    "successful_requests": 0,
    "failed_requests": 0,
    "last_request_time": None,
}


def server_info() -> Dict[str, Any]:
    """Возвращает информацию о сервере.

    Returns:
        Dict[str, Any]: Словарь с информацией о сервере, включая название,
            версию, время запуска и статус.
    """
    logger.info("Получение информации о сервере")
    info = {
        "name": settings.server_name,
        "version": "1.0.0",
        "start_time": datetime.now().isoformat(),
        "status": "running",
        "description": "MCP сервер для взаимодействия с API",
    }
    logger.debug("Информация о сервере: %s", info)
    return info


def api_docs() -> Dict[str, Any]:
    """Возвращает документацию API сервера.

    Returns:
        Dict[str, Any]: Словарь с документацией API, включая доступные
            эндпоинты, методы и примеры использования.
    """
    logger.info("Получение документации API")
    docs = {
        "version": "1.0.0",
        "base_url": settings.api_url,
        "endpoints": {
            "add": {
                "method": "POST",
                "description": "Выполняет сложение двух чисел",
                "parameters": {"a": "float", "b": "float"},
                "response": {"result": "float"},
            },
            "multiply": {
                "method": "POST",
                "description": "Выполняет умножение двух чисел",
                "parameters": {"a": "float", "b": "float"},
                "response": {"result": "float"},
            },
            "users/{id}": {
                "method": "GET",
                "description": "Получает данные пользователя по ID",
                "parameters": {"id": "int"},
                "response": {"user_data": "dict"},
            },
            "posts": {
                "method": "GET",
                "description": "Получает список всех постов",
                "parameters": {},
                "response": {"posts": "list"},
            },
            "posts": {
                "method": "POST",
                "description": "Создает новый пост",
                "parameters": {"title": "str", "body": "str", "userId": "int"},
                "response": {"post_data": "dict"},
            },
        },
        "authentication": {
            "type": "basic",
            "username": settings.api_username,
            "password": "[HIDDEN]",
        },
    }
    logger.debug("Документация API получена")
    return docs


def usage_stats() -> Dict[str, Any]:
    """Возвращает статистику использования сервера.

    Returns:
        Dict[str, Any]: Словарь со статистикой использования, включая
            общее количество запросов, успешные и неудачные запросы,
            время последнего запроса.
    """
    logger.info("Получение статистики использования")
    stats = _usage_stats.copy()
    logger.debug("Статистика использования: %s", stats)
    return stats


def available_prompts() -> List[str]:
    """Возвращает список доступных промптов.

    Returns:
        List[str]: Список имен доступных промптов на сервере.
    """
    logger.info("Получение списка доступных промптов")
    prompts = [
        "user_analysis",
        "content_generation",
        "api_integration",
        "data_summary",
    ]
    logger.debug("Доступные промпты: %s", prompts)
    return prompts


def configuration() -> Dict[str, Any]:
    """Возвращает текущую конфигурацию сервера.

    Returns:
        Dict[str, Any]: Словарь с настройками сервера, включая API URL,
            имя пользователя и название сервера.
    """
    logger.info("Получение конфигурации сервера")
    config = {
        "api_url": settings.api_url,
        "api_username": settings.api_username,
        "server_name": settings.server_name,
    }
    logger.debug("Конфигурация сервера получена (пароль скрыт)")
    return config


def register_resources(server: FastMCP) -> None:
    """Регистрирует ресурсы на MCP сервере.

    Args:
        server (FastMCP): Экземпляр MCP сервера.
    """
    logger.info("Регистрация ресурсов на сервере")

    # Регистрация ресурсов
    server.resource("server://info")(server_info)
    server.resource("server://api-docs")(api_docs)
    server.resource("server://usage-stats")(usage_stats)
    server.resource("server://available-prompts")(available_prompts)
    server.resource("server://configuration")(configuration)

    logger.info("Все ресурсы зарегистрированы успешно")
