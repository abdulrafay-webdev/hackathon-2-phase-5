from dapr.clients import DaprClient
from dapr.ext.fastapi import DaprActor

class DaprService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DaprService, cls).__new__(cls)
            cls._instance.client = DaprClient()
        return cls._instance

    def get_client(self) -> DaprClient:
        return self.client

    def publish_event(self, topic: str, data: dict):
        with self.client as c:
            c.publish_event(
                pubsub_name='todo-pubsub',
                topic_name=topic,
                data=json.dumps(data),
                data_content_type='application/json'
            )

import json
