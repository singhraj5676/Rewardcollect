from pydantic import BaseModel
from uuid import UUID
from typing import List, Any
from datetime import datetime

class RewardRequest(BaseModel):
    txnid: str
    userid: str
    merchantid: str
    amount: float
    txntype: str
    ts: datetime

class RewardResponse(BaseModel):
    decisionid: UUID
    policyversion: str
    rewardtype: str  # XP, CHECKOUT, GOLD
    rewardvalue: int
    xp: int
    reasoncodes: List[str]
    meta: dict[str, Any]
