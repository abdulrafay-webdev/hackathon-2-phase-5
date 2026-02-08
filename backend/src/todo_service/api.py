from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session
from ..core.db import get_db
from .models import Task, TaskCreate, TaskUpdate
from .events import publish_task_created, schedule_reminder

app = FastAPI()

@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task.from_orm(task)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    # Side effects
    publish_task_created(db_task)
    schedule_reminder(db_task)
    
    return db_task

@app.get("/tasks", response_model=list[Task])
def list_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()
