# services/cac_service.py
from datetime import date
from services.cache import cache

def cac_key(userid):
    return f"cac:{userid}:{date.today().isoformat()}"

def can_grant_monetary(userid, persona, amount, cap):
    key = cac_key(userid)
    current = cache.get(key) or 0

    if current + amount > cap:
        return False

    cache.set(key, current + amount, 86400)
    return True
