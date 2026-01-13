from locust import HttpUser, task, between
import uuid

class RewardUser(HttpUser):
    wait_time = between(0.001, 0.005)

    @task
    def reward_decide(self):
        txn_id = str(uuid.uuid4())  # unique txn → new decision

        self.client.post(
            "/reward/decide",
            json={
                "txnid": txn_id,
                "userid": "user1",
                "merchantid": "m1",
                "amount": 100,
                "txntype": "PAY",
                "ts": "2024-01-01T10:00:00Z"
            }
        )
