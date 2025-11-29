import pytest
from falsafa_content.base.exceptions import RetryableError
from falsafa_content.abase.retry import retry 

@pytest.mark.asyncio
async def test_retry_retries_then_succeeds():
    """Test that the function retries on RetryableError and eventually succeeds."""
    attempts = 0

    async def flaky_fn():
        nonlocal attempts
        attempts += 1
        if attempts < 2:  # fail the first time
            raise RetryableError("Temporary error")
        return "success"

    decorated = retry(flaky_fn)
    result = await decorated()
    assert result == "success"
    assert attempts == 2  # retried once


@pytest.mark.asyncio
async def test_retry_exceeds_max_retries():
    """Test that the function raises RetryableError after exceeding max_retries."""
    attempts = 0

    async def always_fail():
        nonlocal attempts
        attempts += 1
        raise RetryableError("Always fails")

    decorated = retry(always_fail)
    with pytest.raises(RetryableError):
        await decorated()
    assert attempts == 3  # retried MAX_RETRIES times


@pytest.mark.asyncio
async def test_retry_passes_non_retryable_error():
    """Test that non-RetryableError exceptions are propagated immediately."""
    async def bad_fn():
        raise ValueError("Bad value")

    decorated = retry(bad_fn)
    with pytest.raises(ValueError):
        await decorated()
