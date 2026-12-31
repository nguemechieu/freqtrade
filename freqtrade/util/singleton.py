from threading import RLock
from typing import Any


class SingletonMeta(type):
    """
    A thread-safe implementation of Singleton.
    Use as metaclass to create singleton classes.
    """

    _instances: dict = {}
    _lock = RLock()

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        with cls._lock:
            if cls not in cls._instances:
                cls._instances[cls] = super().__call__(*args, **kwargs)
            return cls._instances[cls]
