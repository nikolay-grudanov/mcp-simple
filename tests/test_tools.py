"""Тесты для инструментов MCP сервера."""

import pytest
from typing import Any, Dict
from unittest.mock import AsyncMock, patch

from src.mcp_server.tools import (
    add,
    multiply,
    fetch_user_data,
    fetch_posts,
    create_post,
)


class TestAdd:
    """Тесты для функции add."""

    @pytest.mark.asyncio
    async def test_add_success(self) -> None:
        """Тест успешного сложения двух чисел."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value={"result": 5.0})

            result = await add(2.0, 3.0)

            assert result == 5.0
            mock_client.post.assert_called_once_with("add", json={"a": 2.0, "b": 3.0})

    @pytest.mark.asyncio
    async def test_add_with_negative_numbers(self) -> None:
        """Тест сложения с отрицательными числами."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value={"result": -1.0})

            result = await add(2.0, -3.0)

            assert result == -1.0
            mock_client.post.assert_called_once_with("add", json={"a": 2.0, "b": -3.0})

    @pytest.mark.asyncio
    async def test_add_with_floats(self) -> None:
        """Тест сложения с дробными числами."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value={"result": 5.5})

            result = await add(2.5, 3.0)

            assert result == 5.5
            mock_client.post.assert_called_once_with("add", json={"a": 2.5, "b": 3.0})

    @pytest.mark.asyncio
    async def test_add_api_error(self) -> None:
        """Тест обработки ошибки API при сложении."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(side_effect=Exception("API Error"))

            with pytest.raises(Exception, match="API Error"):
                await add(2.0, 3.0)


class TestMultiply:
    """Тесты для функции multiply."""

    @pytest.mark.asyncio
    async def test_multiply_success(self) -> None:
        """Тест успешного умножения двух чисел."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value={"result": 6.0})

            result = await multiply(2.0, 3.0)

            assert result == 6.0
            mock_client.post.assert_called_once_with("multiply", json={"a": 2.0, "b": 3.0})

    @pytest.mark.asyncio
    async def test_multiply_with_zero(self) -> None:
        """Тест умножения на ноль."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value={"result": 0.0})

            result = await multiply(5.0, 0.0)

            assert result == 0.0
            mock_client.post.assert_called_once_with("multiply", json={"a": 5.0, "b": 0.0})

    @pytest.mark.asyncio
    async def test_multiply_with_negative_numbers(self) -> None:
        """Тест умножения с отрицательными числами."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value={"result": -6.0})

            result = await multiply(2.0, -3.0)

            assert result == -6.0
            mock_client.post.assert_called_once_with("multiply", json={"a": 2.0, "b": -3.0})

    @pytest.mark.asyncio
    async def test_multiply_api_error(self) -> None:
        """Тест обработки ошибки API при умножении."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(side_effect=Exception("API Error"))

            with pytest.raises(Exception, match="API Error"):
                await multiply(2.0, 3.0)


class TestFetchUserData:
    """Тесты для функции fetch_user_data."""

    @pytest.mark.asyncio
    async def test_fetch_user_data_success(self) -> None:
        """Тест успешного получения данных пользователя."""
        expected_data: Dict[str, Any] = {
            "id": 1,
            "name": "John Doe",
            "email": "john@example.com"
        }

        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.get = AsyncMock(return_value=expected_data)

            result = await fetch_user_data(1)

            assert result == expected_data
            mock_client.get.assert_called_once_with("users/1")

    @pytest.mark.asyncio
    async def test_fetch_user_data_different_id(self) -> None:
        """Тест получения данных пользователя с другим ID."""
        expected_data: Dict[str, Any] = {
            "id": 42,
            "name": "Jane Smith",
            "email": "jane@example.com"
        }

        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.get = AsyncMock(return_value=expected_data)

            result = await fetch_user_data(42)

            assert result == expected_data
            mock_client.get.assert_called_once_with("users/42")

    @pytest.mark.asyncio
    async def test_fetch_user_data_api_error(self) -> None:
        """Тест обработки ошибки API при получении данных пользователя."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.get = AsyncMock(side_effect=Exception("API Error"))

            with pytest.raises(Exception, match="API Error"):
                await fetch_user_data(1)


class TestFetchPosts:
    """Тесты для функции fetch_posts."""

    @pytest.mark.asyncio
    async def test_fetch_posts_success(self) -> None:
        """Тест успешного получения списка постов."""
        expected_data: Dict[str, Any] = {
            "posts": [
                {"id": 1, "title": "Post 1", "body": "Content 1"},
                {"id": 2, "title": "Post 2", "body": "Content 2"}
            ]
        }

        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.get = AsyncMock(return_value=expected_data)

            result = await fetch_posts()

            assert result == expected_data
            mock_client.get.assert_called_once_with("posts")

    @pytest.mark.asyncio
    async def test_fetch_posts_empty_list(self) -> None:
        """Тест получения пустого списка постов."""
        expected_data: Dict[str, Any] = {"posts": []}

        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.get = AsyncMock(return_value=expected_data)

            result = await fetch_posts()

            assert result == expected_data
            mock_client.get.assert_called_once_with("posts")

    @pytest.mark.asyncio
    async def test_fetch_posts_api_error(self) -> None:
        """Тест обработки ошибки API при получении постов."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.get = AsyncMock(side_effect=Exception("API Error"))

            with pytest.raises(Exception, match="API Error"):
                await fetch_posts()


class TestCreatePost:
    """Тесты для функции create_post."""

    @pytest.mark.asyncio
    async def test_create_post_success(self) -> None:
        """Тест успешного создания поста."""
        expected_data: Dict[str, Any] = {
            "id": 101,
            "title": "New Post",
            "body": "Post content",
            "userId": 1
        }

        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value=expected_data)

            result = await create_post("New Post", "Post content", 1)

            assert result == expected_data
            mock_client.post.assert_called_once_with(
                "posts",
                json={"title": "New Post", "body": "Post content", "userId": 1}
            )

    @pytest.mark.asyncio
    async def test_create_post_with_different_data(self) -> None:
        """Тест создания поста с другими данными."""
        expected_data: Dict[str, Any] = {
            "id": 102,
            "title": "Another Post",
            "body": "Different content",
            "userId": 2
        }

        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(return_value=expected_data)

            result = await create_post("Another Post", "Different content", 2)

            assert result == expected_data
            mock_client.post.assert_called_once_with(
                "posts",
                json={"title": "Another Post", "body": "Different content", "userId": 2}
            )

    @pytest.mark.asyncio
    async def test_create_post_api_error(self) -> None:
        """Тест обработки ошибки API при создании поста."""
        with patch("src.mcp_server.tools.api_client") as mock_client:
            mock_client.post = AsyncMock(side_effect=Exception("API Error"))

            with pytest.raises(Exception, match="API Error"):
                await create_post("New Post", "Post content", 1)