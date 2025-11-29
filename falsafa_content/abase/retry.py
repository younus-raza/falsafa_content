from typing import (
    Awaitable,
    Callable,
    ParamSpec,
    TypeVar,
)
import asyncio
from functools import wraps
from ..base.exceptions import RetryableError


P = ParamSpec("P")
T = TypeVar("T")

MAX_RETRIES = 3
DELAY = 1
BACKOFF = 2

def retry(fn: Callable[P, Awaitable[T]]) -> Callable[P, Awaitable[T]]:
    """A decorator that retries the decorated async function on RetryableError.
    Defaults to MAX_RETRIES=3, DELAY=1 second, with exponential BACKOFF=2 seconds.
    """
    @wraps(fn)
    async def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        last_err = None
        current_delay = DELAY
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                result = await fn(*args, **kwargs)
                return result
            except RetryableError as e:
                last_err = e
                if attempt < MAX_RETRIES:
                    await asyncio.sleep(current_delay)
                    current_delay *= BACKOFF
            except Exception as e:
                raise e
        raise last_err
    return wrapper
