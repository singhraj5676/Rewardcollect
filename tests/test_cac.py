def test_cac_cap_blocks_monetary_reward(client):
    payload = {
        "txnid": "txn_cac_1",
        "userid": "user1",
        "merchantid": "m1",
        "amount": 1000,  # high amount to exceed cap
        "txntype": "PAY",
        "ts": "2024-01-01T10:00:00Z"
    }

    response = client.post("/reward/decide", json=payload).json()

    assert response["rewardtype"] == "XP"
