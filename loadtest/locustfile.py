import json
from pathlib import Path

from locust import HttpUser, between, task

BODY = json.loads(Path("sample_request.json").read_text())


class Client(HttpUser):
    wait_time = between(0.05, 0.2)

    @task
    def predict(self):
        self.client.post("/predict", json=BODY)
