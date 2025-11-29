from functools import wraps
import time
from .exceptions import RetryableError

MAX_RETRIES = 3
DELAY = 1
BACKOFF = 2

def retry(fn):
    """A decorator that retries the decorated function on RetryableError.
    Defaults to MAX_RETRIES=3, DELAY=1 second, with exponential BACKOFF=2 seconds.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        last_err = None
        current_delay = DELAY
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                result = fn(*args, **kwargs)
                return result
            except RetryableError as e:
                last_err = e
                if attempt < MAX_RETRIES:
                    time.sleep(current_delay)
                    current_delay *= BACKOFF
            except Exception as e:
                raise e
        raise last_err
    return wrapper
