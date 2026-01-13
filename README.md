# Reward Decision Service

A low-latency, deterministic reward decision microservice built using FastAPI.
The service evaluates transaction requests and returns reward outcomes such as XP or monetary rewards while enforcing idempotency and daily CAC limits.

---

## Features

- Deterministic reward decision engine
- Idempotent request handling
- Config-driven reward policies
- Persona-based XP calculation
- Daily CAC (Customer Acquisition Cost) enforcement
- Cache-first design (in-memory, Redis-ready)
- Unit tested and load tested

---

## API

### POST /reward/decide

#### Request
```json
{
  "txnid": "txn_001",
  "userid": "user1",
  "merchantid": "m1",
  "amount": 100,
  "txntype": "PAY",
  "ts": "2024-01-01T10:00:00Z"
}

###Response

{
  "decisionid": "uuid",
  "policyversion": "v1.3",
  "rewardtype": "XP",
  "rewardvalue": 150,
  "xp": 150,
  "reasoncodes": [],
  "meta": {
    "persona": "NEW"
  }
}
####Setup

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload


###Running Tests

pytest -v


###Load Testing
pip install locust
locust
Target:
~300 requests/sec locally

p95 latency < 50ms

p99 latency < 80ms