# services/idempotency_service.py
from services.cache import cache

def idem_key(txnid, userid, merchantid):
    return f"idem:{txnid}:{userid}:{merchantid}"

def get_cached_decision(key):
    return cache.get(key)

def store_decision(key, response, ttl):
    cache.set(key, response, ttl)
