# services/persona_service.py
PERSONA_MAP = {
    "user1": "NEW",
    "user2": "RETURNING",
    "user3": "POWER"
}

def get_persona(userid):
    return PERSONA_MAP.get(userid, "RETURNING")
