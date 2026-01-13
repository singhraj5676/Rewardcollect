from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_idempotent_reward():
    payload = {
        "txnid": "txn_idem_1",
        "userid": "user1",
        "merchantid": "m1",
        "amount": 100,
        "txntype": "PAY",
        "ts": "2024-01-01T10:00:00Z"
    }

    r1 = client.post("/reward/decide", json=payload).json()
    r2 = client.post("/reward/decide", json=payload).json()

    assert r1 == r2
