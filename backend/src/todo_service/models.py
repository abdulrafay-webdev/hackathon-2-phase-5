from typing import Optional, List
from uuid import UUID, uuid4
from datetime import datetime
from sqlmodel import Field, SQLModel, Column
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from sqlalchemy import String

class TaskBase(SQLModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    priority: str = Field(default="Medium")
    tags: List[str] = Field(default=[], sa_column=Column(ARRAY(String)))
    recurrence_rule: Optional[str] = None
    is_complete: bool = False

class Task(TaskBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    title: Optional[str] = None
    priority: Optional[str] = None
    is_complete: Optional[bool] = None
