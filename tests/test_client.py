
import pytest
import httpx

from unittest.mock import AsyncMock

from app.client import fetch_post
from app.models import Post


@pytest.mark.asyncio
async def test_fetch_post_success():

    fake_post = {
        "userId": 1,
        "id": 1,
        "title": "Test title",
        "body": "Test body"
    }

    client = AsyncMock()

    response = httpx.Response(
        200,
        json=fake_post,
        request=httpx.Request("GET", "https://example.com")
    )

    client.get.return_value = response

    result = await fetch_post(client, 1)

    assert isinstance(result, Post)
    assert result.id == 1
    assert result.title == "Test title"


@pytest.mark.asyncio
async def test_fetch_post_retries_on_server_error():

    client = AsyncMock()

    request = httpx.Request("GET", "https://example.com")

    failed_response = httpx.Response(
        500,
        request=request
    )

    successful_response = httpx.Response(
        200,
        json={
            "userId": 1,
            "id": 1,
            "title": "Recovered",
            "body": "Success after retry"
        },
        request=request
    )

    client.get.side_effect = [
        httpx.HTTPStatusError(
            "Server error",
            request=request,
            response=failed_response
        ),
        successful_response
    ]

    result = await fetch_post(client, 1)

    assert result is not None
    assert result.id == 1
    assert client.get.call_count == 2
    

@pytest.mark.asyncio
async def test_fetch_post_does_not_retry_on_404():

    client = AsyncMock()

    request = httpx.Request("GET", "https://example.com")
    response = httpx.Response(404, request=request)

    client.get.side_effect = httpx.HTTPStatusError(
        "Not found",
        request=request,
        response=response
    )

    result = await fetch_post(client, 1)

    assert result is None
    assert client.get.call_count == 1


@pytest.mark.asyncio
async def test_fetch_post_returns_none_after_all_retries():

    client = AsyncMock()

    request = httpx.Request("GET", "https://example.com")
    response = httpx.Response(500, request=request)

    error = httpx.HTTPStatusError(
        "Server error",
        request=request,
        response=response
    )

    client.get.side_effect = error

    result = await fetch_post(client, 1)

    assert result is None
    assert client.get.call_count == 3


@pytest.mark.asyncio
async def test_fetch_post_retries_on_timeout():

    client = AsyncMock()

    fake_post = {
        "userId": 1,
        "id": 1,
        "title": "Recovered",
        "body": "Success after timeout"
    }

    response = httpx.Response(
        200,
        json=fake_post,
        request=httpx.Request("GET", "https://example.com")
    )

    client.get.side_effect = [
        httpx.TimeoutException("Request timed out"),
        response
    ]

    result = await fetch_post(client, 1)

    assert result is not None
    assert result.id == 1
    assert client.get.call_count == 2


