import time
from collections import defaultdict

class RateLimiter:
    def __init__(self, limit: int, window_seconds: int):
        self.limit = limit
        self.window = window_seconds
        self.storage = defaultdict(list)

    def is_allowed(self, key: str) -> bool:
        now = time.time()
        requests = self.storage[key]

        # удаляем старые запросы / last zapros
        self.storage[key] = [t for t in requests if now - t < self.window]

        if len(self.storage[key]) >= self.limit:
            return False

        self.storage[key].append(now)
        return True
