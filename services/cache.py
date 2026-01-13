# services/cache.py
import time

class InMemoryCache:
    def __init__(self):
        self.store = {}

    def get(self, key):
        val = self.store.get(key)
        if not val:
            return None
        data, expiry = val
        if expiry < time.time():
            del self.store[key]
            return None
        return data

    def set(self, key, value, ttl):
        self.store[key] = (value, time.time() + ttl)


cache = InMemoryCache()
