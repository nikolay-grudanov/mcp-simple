"""Инструменты MCP сервера."""

import logging
from typing import Any, Dict
from pydantic import Field

from fastmcp import FastMCP

from .api_client import ApiClient

logger = logging.getLogger(__name__)

# Глобальный экземпляр API клиента
api_client = ApiClient()


async def add(a: float = Field(..., description="Первое число для сложения."), b: float = Field(..., description="Второе число для сложения.")) -> float:
    """Выполняет сложение двух чисел через API.

    Args:
        a (float): Первое число для сложения.
        b (float): Второе число для сложения.

    Returns:
        float: Результат сложения чисел.

    Raises:
        Exception: Ошибка при выполнении запроса к API.
    """
    logger.info("Выполнение операции сложения: %s + %s", a, b)

    try:
        data = {"a": a, "b": b}
        # result = await api_client.post("add", json=data)
        # logger.info("Операция сложения выполнена успешно: %s", result.get("result"))
        # return result["result"]
        result = a + b
        logger.info("Операция сложения выполнена успешно: %s", result)
        return result
    except Exception as e:
        logger.error("Ошибка при выполнении операции сложения: %s", str(e))
        raise


async def multiply(a: float, b: float) -> float:
    """Выполняет умножение двух чисел через API.

    Args:
        a (float): Первое число для умножения.
        b (float): Второе число для умножения.

    Returns:
        float: Результат умножения чисел.

    Raises:
        Exception: Ошибка при выполнении запроса к API.
    """
    logger.info("Выполнение операции умножения: %s * %s", a, b)

    try:
        data = {"a": a, "b": b}
        result = await api_client.post("multiply", json=data)
        logger.info("Операция умножения выполнена успешно: %s", result.get("result"))
        return result["result"]
    except Exception as e:
        logger.error("Ошибка при выполнении операции умножения: %s", str(e))
        raise


async def fetch_user_data(user_id: int) -> Dict[str, Any]:
    """Получает данные пользователя по ID через API.

    Args:
        user_id (int): Идентификатор пользователя.

    Returns:
        Dict[str, Any]: Данные пользователя.

    Raises:
        Exception: Ошибка при выполнении запроса к API.
    """
    logger.info("Получение данных пользователя с ID: %s", user_id)

    try:
        result = await api_client.get(f"users/{user_id}")
        logger.info("Данные пользователя получены успешно")
        return result
    except Exception as e:
        logger.error("Ошибка при получении данных пользователя: %s", str(e))
        raise


async def fetch_posts() -> Dict[str, Any]:
    """Получает список всех постов через API.

    Returns:
        Dict[str, Any]: Список постов.

    Raises:
        Exception: Ошибка при выполнении запроса к API.
    """
    logger.info("Получение списка постов")

    try:
        result = await api_client.get("posts")
        logger.info("Список постов получен успешно")
        return result
    except Exception as e:
        logger.error("Ошибка при получении списка постов: %s", str(e))
        raise


async def create_post(title: str, body: str, user_id: int) -> Dict[str, Any]:
    """Создает новый пост через API.

    Args:
        title (str): Заголовок поста.
        body (str): Содержимое поста.
        user_id (int): Идентификатор автора поста.

    Returns:
        Dict[str, Any]: Данные созданного поста.

    Raises:
        Exception: Ошибка при выполнении запроса к API.
    """
    logger.info("Создание нового поста с заголовком: %s", title)

    try:
        data = {"title": title, "body": body, "userId": user_id}
        result = await api_client.post("posts", json=data)
        logger.info("Пост создан успешно с ID: %s", result.get("id"))
        return result
    except Exception as e:
        logger.error("Ошибка при создании поста: %s", str(e))
        raise


def register_tools(server: FastMCP) -> None:
    """Регистрирует инструменты на MCP сервере.

    Args:
        server (FastMCP): Экземпляр MCP сервера.
    """
    logger.info("Регистрация инструментов на сервере")

    # Регистрация инструментов
    server.tool(add)
    server.tool(multiply)
    server.tool(fetch_user_data)
    server.tool(fetch_posts)
    server.tool(create_post)

    logger.info("Все инструменты зарегистрированы успешно")
