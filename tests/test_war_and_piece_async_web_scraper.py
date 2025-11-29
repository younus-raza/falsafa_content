import pytest
import asyncio
from unittest.mock import AsyncMock, Mock, patch

from falsafa_content.war_and_piece_async_web_scraper import WarAndPeaceScraper
from falsafa_content.base.exceptions import RetryableError


@pytest.mark.asyncio
async def test_fetch_success():
    scraper = WarAndPeaceScraper(output_file="dummy.txt")

    async with scraper:
        mock_resp = AsyncMock()
        mock_resp.status = 200
        mock_resp.text = AsyncMock(return_value="hello world")
        mock_resp.raise_for_status = Mock(return_value=None)

        # Configure the async context manager returned by session.get()
        mock_cm = AsyncMock()
        mock_cm.__aenter__.return_value = mock_resp
        mock_cm.__aexit__.return_value = None

        with patch.object(scraper.session, "get", return_value=mock_cm):
            result = await scraper._fetch("http://example.com")
            assert result == "hello world"


@pytest.mark.asyncio
async def test_fetch_retries_once_then_succeeds():
    scraper = WarAndPeaceScraper(output_file="dummy.txt")

    async with scraper:
        # First call = retryable error
        error_resp = AsyncMock()
        error_resp.status = 500
        error_resp.text = AsyncMock(return_value="err")
        error_resp.raise_for_status = Mock(return_value=None)

        # Second call = works
        ok_resp = AsyncMock()
        ok_resp.status = 200
        ok_resp.text = AsyncMock(return_value="ok")
        ok_resp.raise_for_status = Mock(return_value=None)

        # Configure the async context manager returned by session.get()
        mock_cm_err = AsyncMock()
        mock_cm_err.__aenter__.return_value = error_resp
        mock_cm_err.__aexit__.return_value = None

        # Configure the async context manager returned by session.get()
        mock_cm_ok = AsyncMock()
        mock_cm_ok.__aenter__.return_value = ok_resp
        mock_cm_ok.__aexit__.return_value = None

        with patch.object(scraper.session, "get", side_effect=[mock_cm_err, mock_cm_ok]):
            result = await scraper._fetch("http://example.com")
            assert result == "ok"
