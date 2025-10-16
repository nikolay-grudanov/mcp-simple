"""Асинхронный API клиент с использованием aiohttp.

Предоставляет методы для выполнения HTTP запросов GET и POST с аутентификацией,
обработкой ошибок и логированием.
"""

import logging
from typing import Any, Dict, Optional

import aiohttp

from .config import settings

logger = logging.getLogger(__name__)


class ApiClient:
    """Асинхронный HTTP клиент для взаимодействия с API.

    Использует aiohttp для выполнения запросов с поддержкой аутентификации,
    таймаутов и обработки ошибок.

    Attributes:
        base_url (str): Базовый URL API.
        auth (aiohttp.BasicAuth): Объект аутентификации.
        timeout (aiohttp.ClientTimeout): Таймаут для запросов.
    """

    def __init__(self, base_url: Optional[str] = None, timeout: int = 30) -> None:
        """Инициализация API клиента.

        Args:
            base_url (Optional[str]): Базовый URL API. Если не указан,
                используется из настроек.
            timeout (int): Таймаут запросов в секундах. По умолчанию 30.
        """
        self.base_url = base_url or settings.api_url
        self.auth = aiohttp.BasicAuth(settings.api_username, settings.api_password)
        self.timeout = aiohttp.ClientTimeout(total=timeout)
        logger.info("API клиент инициализирован с URL: %s", self.base_url)

    async def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Выполняет асинхронный GET запрос.

        Args:
            endpoint (str): Конечная точка API (добавляется к base_url).
            params (Optional[Dict[str, Any]]): Параметры запроса.

        Returns:
            Dict[str, Any]: JSON ответ от сервера.

        Raises:
            aiohttp.ClientError: Ошибка при выполнении запроса.
            ValueError: Ошибка валидации ответа.
        """
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug("Выполнение GET запроса к %s с параметрами: %s", url, params)

        try:
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                async with session.get(url, params=params, auth=self.auth) as response:
                    response.raise_for_status()
                    data = await response.json()
                    logger.info("GET запрос выполнен успешно: %s", url)
                    return data
        except aiohttp.ClientResponseError as e:
            logger.error("Ошибка ответа сервера: %s - %s", e.status, e.message)
            raise
        except aiohttp.ClientError as e:
            logger.error("Ошибка клиента: %s", str(e))
            raise
        except ValueError as e:
            logger.error("Ошибка парсинга JSON: %s", str(e))
            raise

    async def post(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Выполняет асинхронный POST запрос.

        Args:
            endpoint (str): Конечная точка API (добавляется к base_url).
            data (Optional[Dict[str, Any]]): Данные формы для отправки.
            json (Optional[Dict[str, Any]]): JSON данные для отправки.

        Returns:
            Dict[str, Any]: JSON ответ от сервера.

        Raises:
            aiohttp.ClientError: Ошибка при выполнении запроса.
            ValueError: Ошибка валидации ответа.
        """
        url = f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        logger.debug("Выполнение POST запроса к %s с данными: %s", url, json or data)

        try:
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                async with session.post(
                    url, data=data, json=json, auth=self.auth
                ) as response:
                    response.raise_for_status()
                    result = await response.json()
                    logger.info("POST запрос выполнен успешно: %s", url)
                    return result
        except aiohttp.ClientResponseError as e:
            logger.error("Ошибка ответа сервера: %s - %s", e.status, e.message)
            raise
        except aiohttp.ClientError as e:
            logger.error("Ошибка клиента: %s", str(e))
            raise
        except ValueError as e:
            logger.error("Ошибка парсинга JSON: %s", str(e))
            raise
