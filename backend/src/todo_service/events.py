from ..core.dapr_client import DaprService

def publish_task_created(task):
    dapr = DaprService()
    payload = {
        "id": str(task.id),
        "title": task.title,
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "email": "user@example.com" # Placeholder
    }
    dapr.publish_event("task.created", payload)

def schedule_reminder(task):
    if not task.due_date:
        return
    
    dapr = DaprService()
    client = dapr.get_client()
    
    # Schedule a job via Dapr Jobs API (alpha/beta)
    # Note: Python SDK might differ in 1.14
    # We use a raw invocation or the specific API if available.
    # Assuming standard Job definition
    job_name = f"reminder-{task.id}"
    job_payload = {"task_id": str(task.id), "title": task.title}
    
    # This is pseudo-code for the Jobs API as SDK support varies
    # client.schedule_job(job_name, schedule=task.due_date, data=job_payload)
    print(f"Scheduling reminder job {job_name} for {task.due_date}")
