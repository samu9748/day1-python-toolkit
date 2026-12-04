import time
import functools
from .logger import get_logger

log = get_logger()


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        log.info(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        log.info(f"{func.__name__} finished")
        return result
    return wrapper


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        log.info(f"{func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper


def handle_errors(default=None):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                log.error(f"{func.__name__} failed: {e}")
                return default
        return wrapper
    return decorator


def retry(times=3, delay=1, backoff=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    log.warning(f"Attempt {attempt}/{times} failed: {e}")
                    if attempt == times:
                        raise
                    time.sleep(wait)
                    wait *= backoff
        return wrapper
    return decorator


def cache(ttl=60):
    store = {}
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args):
            now = time.time()
            if args in store and now - store[args][1] < ttl:
                log.info(f"CACHE HIT {func.__name__}{args}")
                return store[args][0]
            log.info(f"CACHE MISS {func.__name__}{args}")
            value = func(*args)
            store[args] = (value, now)
            return value
        return wrapper
    return decorator