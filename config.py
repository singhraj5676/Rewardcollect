from pydantic_settings import BaseSettings
from typing import Dict, Any
from consts import const

class Settings(BaseSettings):
    policy_file: str = "policy.json"
    cache_ttl: int = 86400  # 24h
    # Load dynamic policy
    @property
    def policy(self) -> Dict[str, Any]:
        import json
        with open(self.policy_file) as f:
            return json.load(f)

settings = Settings()

DATABASE_CONFIG = {
    "host": const.RDS_HOST,
    "username": const.RDS_USERNAME,
    "password": const.RDS_PASSWORD,
    "port": const.RDS_PORT,
    "database": const.RDS_DATABASE
}
