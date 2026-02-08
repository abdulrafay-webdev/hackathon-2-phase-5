from fastapi import FastAPI, Body
from dapr.ext.fastapi import DaprApp
from pydantic import BaseModel
import logging

app = FastAPI()
dapr_app = DaprApp(app)
logger = logging.getLogger("reminder_service")

class ReminderPayload(BaseModel):
    task_id: str
    title: str

@dapr_app.subscribe(pubsub='todo-pubsub', topic='reminder.triggered')
def reminder_handler(event_data: ReminderPayload):
    # In a real app, this would send an email/push notification
    logger.info(f"REMINDER TRIGGERED for task {event_data.task_id}: {event_data.title}")
    print(f"*** ALERT: Task Due! {event_data.title} ***")

# Dapr Job Handler (if using bindings or service invocation from Dapr sidecar)
# For Dapr Jobs API (alpha), the sidecar calls us back.
# We might need a specific endpoint if we registered the job with an invocation target.
@app.post("/job/reminder")
async def handle_job_reminder(payload: dict = Body(...)):
    logger.info(f"Dapr Job callback received: {payload}")
    return {"status": "success"}
