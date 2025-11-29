import asyncio
import os
import pytest
from unittest.mock import AsyncMock

from falsafa_content.abase.batch import batch_results_to_file

@pytest.mark.asyncio
async def test_batch_results_to_file(tmp_path):
    # Temporary file
    file_path = tmp_path / "output.txt"

    # Fake async function
    async def fake_fn(url):
        await asyncio.sleep(0)  # simulate async
        return f"content for {url}"

    # Preprocessor function
    def preprocessor(text):
        return text.upper()

    urls = ["url1", "url2", "url3"]

    # Get wrapper
    wrapper = batch_results_to_file(fake_fn, urls, file_path, batch_size=2, preprocessor=preprocessor)

    # Run the wrapper
    await wrapper()

    # Read back file
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    # Expected content
    expected_content = "CONTENT FOR URL1\n\nCONTENT FOR URL2\n\nCONTENT FOR URL3"

    assert content == expected_content
