# services/decision_service.py
import uuid
import random
from services.persona_service import get_persona
from services.cac_service import can_grant_monetary
from config import settings

def decide_reward(req):
    policy = settings.policy
    persona = get_persona(req.userid)

    reward_type = weighted_choice(policy["reward_weights"])

    # CAC enforcement
    if reward_type in ("CHECKOUT", "GOLD"):
        allowed = can_grant_monetary(
            req.userid,
            persona,
            req.amount,
            policy["daily_cac_cap"][persona]
        )
        if not allowed:
            reward_type = "XP"

    xp = calculate_xp(req.amount, persona, policy)

    return {
        "decisionid": uuid.uuid4(),
        "policyversion": policy["policy_version"],
        "rewardtype": reward_type,
        "rewardvalue": xp if reward_type == "XP" else int(req.amount),
        "xp": xp,
        "reasoncodes": [],
        "meta": {"persona": persona}
    }

def calculate_xp(amount, persona, policy):
    raw = amount * policy["xp_per_rupee"] * policy["persona_multipliers"][persona]
    return int(min(raw, policy["max_xp_per_txn"]))

def weighted_choice(weights):
    return random.choices(
        population=list(weights.keys()),
        weights=list(weights.values())
    )[0]
