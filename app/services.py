import aioredis
from datetime import datetime, timedelta
from models.rewards import RewardRequest, RewardResponse
from app.config import settings
from uuid import uuid4
import asyncio  # for in-mem fallback

class InMemoryCache:
    data = {}

class RewardService:
    def __init__(self):
        self.redis = None  # aioredis.from_url() if available
        self.policy = settings.policy
        self.personas = {"user1": "NEW"}  # mock

    async def get_cache(self, key: str):
        if self.redis:
            val = await self.redis.get(key)
            return val.decode() if val else None
        return InMemoryCache.data.get(key)

    async def set_cache(self, key: str, value: str, ttl: int = None):
        ttl = ttl or settings.cache_ttl
        if self.redis:
            await self.redis.set(key, value, ex=ttl)
        else:
            InMemoryCache.data[key] = value

    async def compute_reward(self, req: RewardRequest) -> RewardResponse:
        persona = self.personas.get(req.userid, "RETURNING")
        multipliers = self.policy["persona_multipliers"][persona]
        xp_per_rupee = self.policy["xp_per_rupee"]
        max_xp = self.policy["max_xp_per_txn"]
        
        xp = min(req.amount * xp_per_rupee * multipliers, max_xp)
        
        today = date.today().isoformat()
        cac_key = f"cac:{req.userid}:{today}"
        daily_cac = float(await self.get_cache(cac_key) or 0)
        if daily_cac > self.policy["daily_cac_cap"][persona]:
            reasoncodes = ["CAC_EXCEEDED"]
            rewardtype = "XP"
        else:
            rewardtype = "GOLD"  # example
            # update cac etc.
        
        decision = RewardResponse(
            decisionid=uuid4(),
            policyversion=self.policy["version"],
            rewardtype=rewardtype,
            rewardvalue=10,  # logic here
            xp=int(xp),
            reasoncodes=reasoncodes or [],
            meta={"persona": persona}
        )
        return decision
