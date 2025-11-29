import pytest
import time
from falsafa_content.base.exceptions import RetryableError
from falsafa_content.base.retry import retry

def test_retry_succeeds_after_retries(monkeypatch):
    call_count = {"n": 0}

    # Mock time.sleep to avoid actual delays
    monkeypatch.setattr(time, "sleep", lambda x: None)

    @retry
    def flaky_fn():
        call_count["n"] += 1
        if call_count["n"] < 3:
            raise RetryableError("Temporary fail")
        return "success"

    result = flaky_fn()
    assert result == "success"
    assert call_count["n"] == 3  # retried twice before success

def test_retry_fails_after_max_retries(monkeypatch):
    call_count = {"n": 0}
    monkeypatch.setattr(time, "sleep", lambda x: None)

    @retry
    def always_fail():
        call_count["n"] += 1
        raise RetryableError("Fail")

    with pytest.raises(RetryableError):
        always_fail()
    assert call_count["n"] == 3  # max_retries = 3

def test_retry_raises_non_retryable(monkeypatch):
    call_count = {"n": 0}
    monkeypatch.setattr(time, "sleep", lambda x: None)

    @retry
    def bad_fn():
        call_count["n"] += 1
        raise ValueError("Non-retryable")

    with pytest.raises(ValueError):
        bad_fn()
    assert call_count["n"] == 1  # should not retry non-retryable
