"""Промпты MCP сервера."""

import logging
from typing import TYPE_CHECKING

from fastmcp import FastMCP

if TYPE_CHECKING:
    pass

logger = logging.getLogger(__name__)


def user_analysis() -> str:
    """Генерирует шаблон промпта для анализа пользователя.

    Returns:
        str: Текстовый шаблон для анализа данных пользователя.
    """
    logger.info("Генерация шаблона для анализа пользователя")
    template = (
        "Проанализируйте следующие данные пользователя и предоставьте краткий отчет:\n"
        "Имя: {user_name}\n"
        "Возраст: {user_age}\n"
        "Интересы: {user_interests}\n"
        "Дополнительная информация: {additional_info}"
    )
    return template


def content_generation() -> str:
    """Генерирует шаблон промпта для создания контента.

    Returns:
        str: Текстовый шаблон для генерации контента.
    """
    logger.info("Генерация шаблона для создания контента")
    template = (
        "Создайте контент на тему '{topic}' в стиле '{style}'.\n"
        "Длина: {length}\n"
        "Целевая аудитория: {audience}\n"
        "Ключевые слова: {keywords}"
    )
    return template


def api_integration() -> str:
    """Генерирует шаблон промпта для интеграции API.

    Returns:
        str: Текстовый шаблон для интеграции с API.
    """
    logger.info("Генерация шаблона для интеграции API")
    template = (
        "Опишите процесс интеграции с API '{api_name}'.\n"
        "Базовый URL: {base_url}\n"
        "Методы: {methods}\n"
        "Аутентификация: {auth_type}\n"
        "Примеры использования: {examples}"
    )
    return template


def data_summary() -> str:
    """Генерирует шаблон промпта для суммирования данных.

    Returns:
        str: Текстовый шаблон для суммирования данных.
    """
    logger.info("Генерация шаблона для суммирования данных")
    template = (
        "Создайте краткое резюме следующих данных:\n"
        "{data}\n"
        "Формат вывода: {output_format}\n"
        "Ключевые моменты для включения: {key_points}"
    )
    return template


def register_prompts(server: FastMCP) -> None:
    """Регистрирует промпты на MCP сервере.

    Args:
        server (FastMCP): Экземпляр MCP сервера.
    """
    logger.info("Регистрация промптов на сервере")

    # Регистрация промптов
    server.prompt(user_analysis)
    server.prompt(content_generation)
    server.prompt(api_integration)
    server.prompt(data_summary)

    logger.info("Все промпты зарегистрированы успешно")
