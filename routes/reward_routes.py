# routes/reward_routes.py
from fastapi import APIRouter
from schemas.reward_schemas import RewardRequest, RewardResponse
from services.idempotency_service import *
from services.decision_service import decide_reward
from config import settings

router = APIRouter()

@router.post("/decide", response_model=RewardResponse)
def reward_decide(req: RewardRequest):
    key = idem_key(req.txnid, req.userid, req.merchantid)

    cached = get_cached_decision(key)
    if cached:
        return cached

    decision = decide_reward(req)
    store_decision(key, decision, settings.cache_ttl)
    return decision

